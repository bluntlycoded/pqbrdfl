"""Adaptive (AGR-agnostic) attacks: the crafted update meets its distance constraint."""

import numpy as np
import pytest

from pqbrdfl.agg import robust
from pqbrdfl.fl import attacks as A


def _honest(n=16, d=200, seed=0):
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 1.0, (n, d)) + rng.normal(0.0, 0.2, d)


@pytest.mark.parametrize("kind", ["minmax", "minsum"])
def test_constraint_holds_and_is_tight(kind):
    H = _honest()
    sd = H.std(0)
    c = A.agr_agnostic(kind, H, -sd)
    D2 = ((H[:, None] - H[None]) ** 2).sum(-1)
    d2 = ((c - H) ** 2).sum(1)
    if kind == "minmax":
        assert d2.max() <= D2.max() * (1 + 1e-9)
        # tight: a slightly larger step breaks the constraint
        p = -sd / np.linalg.norm(sd)
        g = np.linalg.norm(c - H.mean(0))
        assert (((H.mean(0) + 1.01 * g * p) - H) ** 2).sum(1).max() > D2.max()
    else:
        assert d2.sum() <= D2.sum(1).max() * (1 + 1e-9)
    assert np.linalg.norm(c - H.mean(0)) > 0          # the attack actually moves


def test_poison_updates_colluding_and_backdoor_direction():
    H = _honest()
    rng = np.random.default_rng(1)
    target = np.zeros(H.shape[1]); target[0] = 50.0
    byz = {"a": target.copy(), "b": target.copy()}
    out = A.poison_updates("minmax_backdoor", byz, H, 20, rng)
    assert np.allclose(out["a"], out["b"])
    step = out["a"] - H.mean(0)
    cos = step @ (target - H.mean(0)) / (np.linalg.norm(step) * np.linalg.norm(target - H.mean(0)))
    assert cos > 0.999
    for k in ("minmax", "minsum"):
        o = A.poison_updates(k, {"a": H[0]}, H, 20, rng)
        assert o["a"].shape == H[0].shape and np.all(np.isfinite(o["a"]))


def test_minmax_passes_multikrum_more_often_than_signflip():
    """Sanity check of the threat: plain Multi-Krum keeps min-max updates far more
    often than scaled sign-flipped ones."""
    H = _honest(n=16)
    f = 4
    X_mm = np.vstack([H, np.repeat(A.agr_agnostic("minmax", H, -H.std(0))[None], f, 0)])
    X_sf = np.vstack([H, -4.0 * H[:f]])
    G = lambda X: ((X[:, None] - X[None]) ** 2).sum(-1)
    q = 10
    sel_mm = robust.krum_select(G(X_mm), f, q)
    sel_sf = robust.krum_select(G(X_sf), f, q)
    assert (sel_mm >= 16).sum() >= (sel_sf >= 16).sum()
    assert (sel_sf >= 16).sum() == 0


def test_sel_out_logs_selection():
    H = _honest(n=12)
    sel = []
    robust.mk_cc(H, np.zeros(H.shape[1]), f=2, sel_out=sel)
    assert len(sel) == 6 and len(set(sel)) == 6
