"""Accumulated leakage of the public sketches.

Each validation attempt publishes k + 1 = 129 linear measurements of a client's
update y (k Rademacher projections R y and the sum 1^T y) plus its norm.  An
aborted attempt is re-run under a fresh challenge, so the same y is measured
again; across rounds the client's updates change but stay correlated.

For every client and round we record the true update y_i^r of a 40-round FedAvg
run (y = local update minus the previous aggregate, as the protocol shares it)
and give the adversary, for a = 1, 2, 4 attempts per round (4 = max_retries+1):

  minnorm  the minimum-norm estimate consistent with the measurements (as in P3)
  lmmse    a Bayesian estimate with a prior the adversary builds itself: it
           trains S local updates per round from the current global model on
           auxiliary data with random Dirichlet label skew (here drawn from the
           test split, i.e. data from the true distribution -- favourable to the
           adversary), then applies the LMMSE estimator under that prior
  prior    the prior mean alone (no leakage): what the global model already tells

Reported: cosine of each estimate to the true update, and Spearman correlation
between the last-layer bias of the estimate and the client's true class
distribution (the P2 inference), per round and averaged over the first T' rounds
(accumulation across rounds).  Random-vector and true-update rows bracket it.
That raw score is confounded: every client's class mix resembles the global one,
so even the prior (identical for all clients) scores high.  The client-specific
score centres estimates and class mixes across clients first and is the one to
read; the prior scores 0 on it by construction.

    python -m experiments.privacy_accum --dataset insdn --seeds 0 1 2 3 4 5 6 7 8 9
"""

from __future__ import annotations

import argparse
import json
import time
import warnings
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

warnings.filterwarnings("ignore")

from pqbrdfl.agg.protocol import challenge  # noqa: E402
from pqbrdfl.crypto.backend import get_backend  # noqa: E402
from pqbrdfl.fl.data import load, partition  # noqa: E402
from pqbrdfl.fl.model import MLP  # noqa: E402

ATTEMPTS = (1, 2, 4)
T_PRIME = (1, 5, 10, 20, 40)


def _spearman(a, b):
    r = spearmanr(a, b).correlation
    return float(r) if np.isfinite(r) else float("nan")


def run_seed(ds, seed, rounds=40, n_agents=20, alpha=0.5, lr=3e-3, k=128, S=32, aux_n=3000, B=None):
    rng = np.random.default_rng(seed)
    parts = partition(ds.y_train, n_agents, alpha, rng)
    local = [(ds.X_train[p[:4000]], ds.y_train[p[:4000]]) for p in parts]
    props = [np.bincount(y, minlength=ds.n_classes) / len(y) for _, y in local]
    aux = rng.choice(len(ds.y_test), size=min(aux_n, len(ds.y_test)), replace=False)
    Xa, ya = ds.X_test[aux], ds.y_test[aux]
    model = MLP(ds.n_features, ds.n_classes, seed=seed)
    w = model.w.copy()
    d = model.dim
    nb = model.sizes[-1]
    center = np.zeros(d)
    est_bias = {m: {a: [[] for _ in range(n_agents)] for a in ATTEMPTS} for m in ("minnorm", "lmmse")}
    prior_bias = [[] for _ in range(n_agents)]
    true_bias = [[] for _ in range(n_agents)]
    cos = {m: {a: [] for a in ATTEMPTS} for m in ("minnorm", "lmmse", "prior")}
    for r in range(1, rounds + 1):
        ups = np.stack([model.train_local(w, X, y, 1, lr, 128, rng) - w for X, y in local])
        Y = ups - center                                              # what is secret-shared
        # adversary's prior: S simulated updates on skewed auxiliary subsets
        sims = []
        for _ in range(S):
            pc = rng.dirichlet([alpha] * ds.n_classes)
            wts = pc[ya] / pc[ya].sum()
            idx = rng.choice(len(ya), size=min(1500, len(ya)), replace=True, p=wts)
            sims.append(model.train_local(w, Xa[idx], ya[idx], 1, lr, 128, rng) - w - center)
        sims = np.stack(sims)
        mu = sims.mean(0)
        Dl = (sims - mu).T / np.sqrt(S)                               # d x S, Sigma = Dl Dl^T + s2 I
        s2 = float(np.mean((sims - mu) ** 2)) * 1e-2
        mats = []
        for j in range(max(ATTEMPTS)):
            R, _ = challenge(B, bytes([seed % 256, r % 256, j, 7]) * 8, k, d)
            mats.append(np.vstack([R.astype(np.float64), np.ones((1, d))]))
        for a in ATTEMPTS:
            L = np.vstack(mats[:a])
            Z = Y @ L.T                                               # published measurements
            Lp = np.linalg.pinv(L)
            E_mn = Z @ Lp.T
            LD = L @ Dl
            K = LD @ LD.T + s2 * (L @ L.T)
            G = np.linalg.solve(K + 1e-9 * np.eye(K.shape[0]), (Z - mu @ L.T).T)   # (aK) x n
            E_lm = mu + (Dl @ (LD.T @ G) + s2 * (L.T @ G)).T
            for name, E in (("minnorm", E_mn), ("lmmse", E_lm)):
                for i in range(n_agents):
                    e, y = E[i], Y[i]
                    e = e / (np.linalg.norm(e) + 1e-12) * np.linalg.norm(y)   # norm is public
                    cos[name][a].append(float(e @ y / (np.linalg.norm(e) * np.linalg.norm(y) + 1e-12)))
                    est_bias[name][a][i].append((e + center)[-nb:])
        for i in range(n_agents):
            y = Y[i]
            cos["prior"][1].append(float(mu @ y / (np.linalg.norm(mu) * np.linalg.norm(y) + 1e-12)))
            prior_bias[i].append((mu + center)[-nb:])
            true_bias[i].append(ups[i][-nb:])
        agg = ups.mean(0)
        w = w + agg
        center = agg

    P = np.stack(props)

    def acc_inf(bias_lists):
        """Raw metric (as in P2/P3): Spearman(bias estimate, client's class mix).
        Confounded by the global class prevalence shared by all clients."""
        out = {}
        for tp in T_PRIME:
            out[str(tp)] = float(np.nanmean([_spearman(np.mean(b[:tp], 0), props[i])
                                             for i, b in enumerate(bias_lists)]))
        return out

    def acc_inf_client(bias_lists):
        """Client-specific metric: both the estimate and the true class mix are
        centred across clients first, so only what distinguishes this client from
        the others counts.  A vector identical for every client (the prior) scores
        0 by construction."""
        out = {}
        for tp in T_PRIME:
            Bm = np.stack([np.mean(b[:tp], 0) for b in bias_lists])
            Bc, Pc = Bm - Bm.mean(0), P - P.mean(0)
            rs = []
            for i in range(n_agents):
                if np.allclose(Bc[i], 0):
                    rs.append(0.0)
                else:
                    r = _spearman(Bc[i], Pc[i])
                    rs.append(0.0 if not np.isfinite(r) else r)
            out[str(tp)] = float(np.mean(rs))
        return out

    rnd = [[rng.normal(size=nb) for _ in range(rounds)] for _ in range(n_agents)]
    named = {"true_update": true_bias, "prior_only": prior_bias, "random": rnd,
             **{f"{m}_a{a}": est_bias[m][a] for m in est_bias for a in ATTEMPTS}}
    res = {"seed": seed, "d": d, "k": k, "rounds": rounds, "S": S,
           "measurements_per_attempt": k + 1,
           "cosine_mean": {m: {str(a): float(np.mean(v)) for a, v in c.items() if v} for m, c in cos.items()},
           "class_inference_by_Tprime": {k_: acc_inf(v) for k_, v in named.items()},
           "client_specific_inference_by_Tprime": {k_: acc_inf_client(v) for k_, v in named.items()}}
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="cicids")
    ap.add_argument("--seeds", type=int, nargs="+", default=list(range(10)))
    ap.add_argument("--rounds", type=int, default=40)
    args = ap.parse_args()
    ds = load(args.dataset, None)
    B = get_backend("fips")
    out = {"dataset": ds.name, "model": __doc__, "seeds": []}
    path = Path("results") / f"privacy_accum_{args.dataset}.json"
    for s in args.seeds:
        t0 = time.time()
        r = run_seed(ds, s, rounds=args.rounds, B=B)
        r["wall_seconds"] = time.time() - t0
        out["seeds"].append(r)
        cs = r["client_specific_inference_by_Tprime"]
        print(f"seed {s} {r['wall_seconds']:.0f}s client-specific inference T'=1/40: "
              + " ".join(f"{k}={v['1']:.2f}/{v['40']:.2f}" for k, v in cs.items()), flush=True)
        path.parent.mkdir(exist_ok=True)
        path.write_text(json.dumps(out, indent=1))
    print("wrote", path)


if __name__ == "__main__":
    main()
