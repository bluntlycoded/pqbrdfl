"""Steering the sortition seed: retries, skipped rounds and the draw count."""

import numpy as np

from pqbrdfl.agg import protocol as P
from pqbrdfl.agg.committee import candidate_draws, select_committee

IDS = [f"a{i:02d}" for i in range(20)]


def _net(mode="chain"):
    return P.AggregationNetwork(IDS, P.AggConfig(m=9, t=4, norm_mode="sketch", decode_policy="abort",
                                                 k_proj=128, robust="mkcc", beacon_mode=mode))


def _round(net, rnd, corrupt=()):
    rng = np.random.default_rng(rnd)
    ups = {a: rng.normal(0, 0.01, 30) for a in IDS}
    return P.run_round_with_retries(net, rnd, ups, np.zeros(30),
                                    member_behavior={a: P.M_CORRUPT_AGG for a in corrupt}, rng=rng)


def test_candidate_draws():
    assert candidate_draws(3, external=True) == 4
    assert [candidate_draws(3, k) for k in range(4)] == [16, 32, 48, 64]


def test_skipped_round_keeps_the_seed_so_the_next_committee_is_predictable():
    net = _net()
    seed = net.beacon
    predicted = select_committee(net.backend.H, seed, 2, IDS, 9)
    res = _round(net, 1, corrupt=IDS)
    assert res.aggregate is None and res.attempts == net.cfg.max_retries + 1
    assert net.beacon == seed
    eligible = [a for a in IDS if a not in net.banned]
    assert select_committee(net.backend.H, net.beacon, 2, eligible, 9) == [a for a in predicted if a in eligible][:9]


def test_completed_round_changes_the_seed():
    net = _net()
    seed = net.beacon
    assert _round(net, 1).aggregate is not None
    assert net.beacon != seed


def test_external_beacon_differs_per_round_and_ignores_the_certificate():
    net = _net("external")
    b2 = net.external_beacon(2)
    assert b2 != net.external_beacon(1)
    _round(net, 1)
    assert net.external_beacon(2) == b2


def test_removing_corrupt_agents_never_adds_corrupt_members():
    net = _net()
    corrupt = set(IDS[:6])
    for r in range(50):
        full = select_committee(net.backend.H, net.beacon, r, IDS, 9)
        less = select_committee(net.backend.H, net.beacon, r, [a for a in IDS if a != IDS[r % 6]], 9)
        assert len(corrupt & set(less)) <= len(corrupt & set(full))
