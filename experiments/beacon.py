"""Committee capture when the sortition seed can be steered (assumption A5).

A5 asks for an unbiased beacon.  The chain beacon derives a round's seed from an
earlier certificate, so corrupt members can steer it by aborting attempts:

* within a round, each of the R + 1 attempts draws its own committee;
* once an attempt is decoded, a corrupt member sees its certificate and can
  accept it or abort, so it sees up to R + 1 candidate seeds per round;
* a skipped round (all attempts aborted) leaves the seed unchanged, so the
  adversary can plan past it.  With at most kappa consecutive skipped rounds the
  seed is one of (kappa + 1)(R + 1) certificates.

This gives G = (kappa + 1)(R + 1)^2 candidate committees for a round, and a
capture probability of at most G H, with H the hypergeometric probability of one
draw.  An external beacon leaves only the retries, G = R + 1.  The count assumes
that a certificate cannot be evaluated before its aggregate is decoded.

The simulation uses the implemented hash, seed derivation and sortition: per
trial it draws the certificates, derives the retry seeds from each, and checks
whether any candidate committee has more than t Byzantine members.

    python -m experiments.beacon          # about 10 minutes on 6 workers
"""

from __future__ import annotations

import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from pqbrdfl.agg.committee import candidate_draws, capture_probability, select_committee
from pqbrdfl.crypto import channel as ch
from pqbrdfl.crypto.backend import get_backend
from pqbrdfl.crypto.domains import D

R_MAX = 3
ROUNDS = 40
CONFIGS = [  # (N, f, m, t): the N = 20 settings and the N = 60 committee experiment
    (20, 4, 9, 4), (20, 6, 13, 6),
    (60, 6, 13, 6), (60, 12, 13, 6), (60, 12, 17, 8), (60, 12, 21, 5), (60, 12, 22, 7),
]
# label -> (number of candidate seeds, attempts per seed)
CASES = {"unbiased": (1, 1), "external": (1, R_MAX + 1),
         "chain_k0": (R_MAX + 1, R_MAX + 1), "chain_k3": (4 * (R_MAX + 1), R_MAX + 1)}


def _simulate(args):
    n, f, m, t, seeds, attempts, trials, seed = args
    H = get_backend("fips").H
    rng = np.random.default_rng(seed)
    ids = [f"sw{i:02d}" for i in range(n)]
    byz = set(ids[:f])                      # sortition is symmetric in the ids
    hits = 0
    for k in range(trials):
        captured = False
        for _ in range(seeds):
            base = rng.bytes(32)
            for a in range(attempts):
                s = base if a == 0 else H(D.ROUND, ch.enc(base, "retry", a), 32)
                if sum(x in byz for x in select_committee(H, s, k, ids, m)) > t:
                    captured = True
                    break
            if captured:
                break
        hits += captured
    return hits


def main():
    trials = int(os.environ.get("BEACON_TRIALS", "24000"))
    workers = int(os.environ.get("BEACON_WORKERS", "6"))
    chunks = 4 * workers
    out = {"model": __doc__, "max_retries": R_MAX, "rounds_per_run": ROUNDS, "trials": trials, "rows": []}
    assert CASES["chain_k0"][0] * CASES["chain_k0"][1] == candidate_draws(R_MAX, 0)
    assert CASES["chain_k3"][0] * CASES["chain_k3"][1] == candidate_draws(R_MAX, 3)
    t0 = time.time()
    with ProcessPoolExecutor(workers) as ex:
        for n, f, m, t in CONFIGS:
            p = capture_probability(n, f, m, t)
            row = {"N": n, "f": f, "m": m, "t": t, "p_draw": p, "cases": {}}
            for ci, (name, (seeds, attempts)) in enumerate(CASES.items()):
                G = seeds * attempts
                pg = 1.0 - (1.0 - p) ** G
                cell = {"G": G, "analytic_per_round": pg, "union_bound_per_round": min(1.0, G * p),
                        "union_bound_per_run": min(1.0, ROUNDS * G * p)}
                if p > 0:
                    per = trials // chunks
                    jobs = [(n, f, m, t, seeds, attempts, per, [n, m, ci, c]) for c in range(chunks)]
                    e = sum(ex.map(_simulate, jobs)) / (per * chunks)
                    cell.update(empirical_per_round=e, empirical_se=float(np.sqrt(e * (1 - e) / (per * chunks))),
                                empirical_trials=per * chunks)
                row["cases"][name] = cell
            out["rows"].append(row)
            print(f"N={n} f={f} m={m} t={t} " + " ".join(
                f"{k}(G={c['G']}): {c['analytic_per_round']:.3g}" + (f"/sim {c['empirical_per_round']:.3g}" if p > 0 else "")
                for k, c in row["cases"].items()), flush=True)
    out["wall_seconds"] = time.time() - t0
    Path("results").mkdir(exist_ok=True)
    Path("results/beacon_grinding.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
