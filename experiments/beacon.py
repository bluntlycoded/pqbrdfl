"""Committee capture under beacon grinding (assumption A5).

Assumption A5 asks for an unbiased sortition beacon.  The evaluated design
derives round r's beacon from round r-1's certificate, so participants can
influence it.  This experiment measures what that influence is worth.

Grinding model: per round the adversary can make the sortition seed any one of
G candidates it can evaluate in advance and keeps the one that puts the most
Byzantine agents on the committee.  Capture = more than t Byzantine members.

* G = 1 is an unbiased beacon (A5; also the "external" beacon_mode).
* For the chain beacon, the influence we can identify in the implementation is
  forcing aborts: each abort re-draws the committee from H(beacon, "retry", a)
  (up to max_retries + 1 draws for the current round), and a corrupt member who
  sees the decoded aggregate can also abort to change the certificate that seeds
  the next round.  The beacon is updated only when an attempt completes, so the
  next round's seed is one of the R + 1 completing certificates or, if every
  attempt aborts, the unchanged beacon: R + 2 choices.  With R = max_retries
  this gives G <= (R + 1)(R + 2) = 20 candidate committees per round.  This count is a modelling assumption, stated as such;
  the measurement below covers G up to 1024.

The empirical rate uses the real sortition (select_committee with the FIPS
backend's H) over random seeds and is compared with the closed form
1 - (1 - p)^G, p the hypergeometric capture probability, which assumes the G
candidate committees are independent (random-oracle model).

    python -m experiments.beacon
"""

from __future__ import annotations

import json
import os
import time
from pathlib import Path

import numpy as np

from pqbrdfl.agg.committee import capture_probability, select_committee
from pqbrdfl.crypto.backend import get_backend

CONFIGS = [  # (N, f, m, t): the paper's N = 20 setting and the N = 60 committee experiment
    (20, 4, 9, 4), (20, 6, 13, 6),
    (60, 6, 13, 6), (60, 12, 13, 6), (60, 12, 17, 8), (60, 12, 21, 5), (60, 12, 22, 7),
]
G_EMP = [1, 4, 20, 64]
G_ALL = [1, 4, 20, 64, 256, 1024]
ROUNDS = 40


def empirical(H, n, f, m, t, G, trials, rng):
    ids = [f"sw{i:02d}" for i in range(n)]
    byz = set(ids[:f])                      # sortition is symmetric in the ids
    hits = 0
    for k in range(trials):
        best = 0
        for _ in range(G):
            com = select_committee(H, rng.bytes(32), k, ids, m)
            best = max(best, sum(a in byz for a in com))
            if best > t:
                break
        hits += best > t
    return hits / trials


def main():
    B = get_backend("fips")
    rng = np.random.default_rng(0)
    trials = int(os.environ.get("BEACON_TRIALS", "4000"))
    out = {"model": __doc__, "rounds_per_run": ROUNDS, "trials": trials, "rows": []}
    t0 = time.time()
    for n, f, m, t in CONFIGS:
        p = capture_probability(n, f, m, t)
        row = {"N": n, "f": f, "m": m, "t": t, "p_round_unbiased": p, "by_G": {}}
        for G in G_ALL:
            pg = 1.0 - (1.0 - p) ** G
            cell = {"analytic_per_round": pg, "analytic_per_run": 1.0 - (1.0 - pg) ** ROUNDS,
                    "union_bound_per_round": min(1.0, G * p)}
            if G in G_EMP and p > 0:
                e = empirical(B.H, n, f, m, t, G, trials, rng)
                se = np.sqrt(max(e * (1 - e), 1e-12) / trials)
                cell.update(empirical_per_round=e, empirical_se=float(se))
            row["by_G"][str(G)] = cell
        out["rows"].append(row)
        print(f"N={n} f={f} m={m} t={t} p={p:.3g} "
              + " ".join(f"G={G}:{c['analytic_per_round']:.3g}"
                         + (f"/emp {c['empirical_per_round']:.3g}" if 'empirical_per_round' in c else "")
                         for G, c in row["by_G"].items()), flush=True)
    out["wall_seconds"] = time.time() - t0
    Path("results").mkdir(exist_ok=True)
    Path("results/beacon_grinding.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
