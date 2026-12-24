"""End-to-end per-round cost with one boundary for every method.

Run on an otherwise idle machine, one process.  Per round, on real InSDN updates:

  local_training_s   one agent's local epoch (agents train in parallel in a
                     deployment, so this is counted once, not n times)
  protocol phases    member keys, client share+seal, member open, member
                     validation (the 129 public projections), public decode,
                     multi-Krum + clipping, aggregation (commit-then-reveal)
  bytes              per message kind, plus per-agent upload and per-member download
  retries            the same round with corrupt committee members, which forces
                     aborts: attempts and the cost of each extra attempt

Network latency is NOT measured (all agents run on one machine).  It is
modelled as  steps * RTT + bottleneck_bytes / bandwidth,  with the sequential
communication steps read from the protocol and stated in the output.  These
rows are labelled "model" and must not be read as field measurements.

    python -m experiments.overhead_e2e
"""

from __future__ import annotations

import json
import platform
import time
from pathlib import Path

import numpy as np

from pqbrdfl.agg import protocol as P
from pqbrdfl.agg import robust
from pqbrdfl.fl.data import load, partition
from pqbrdfl.fl.model import MLP

# Sequential communication steps of one PQ-BRDFL round (abort policy, no disputes):
STEPS_PQBRDFL = ["members publish ephemeral ML-KEM keys", "clients send signed commitments and sealed shares",
                 "members publish signed projection scalars (129 per client)",
                 "members publish aggregate commitments", "members reveal aggregate shares",
                 "certificate / next beacon"]
STEPS_FEDAVG = ["clients upload updates", "server broadcasts the aggregate"]
RTT_MS = (1, 20, 50, 100)
BW_MBPS = (10, 100, 1000)
CONFIGS = [(20, 9, 4), (40, 17, 8), (60, 17, 8)]
REPS = 3


def _net_model(steps, bottleneck_bytes):
    return {f"rtt{r}ms_bw{b}Mbps": steps * r / 1000 + 8 * bottleneck_bytes / (b * 1e6)
            for r in RTT_MS for b in BW_MBPS}


def main():
    ds = load("insdn", None)
    out = {"machine": platform.platform(), "processor": platform.processor(),
           "python": platform.python_version(), "model_note": __doc__,
           "steps_pqbrdfl": STEPS_PQBRDFL, "steps_fedavg": STEPS_FEDAVG, "rows": []}
    for n, m, t in CONFIGS:
        rng = np.random.default_rng(0)
        parts = partition(ds.y_train, n, 0.5, rng)
        model = MLP(ds.n_features, ds.n_classes, seed=0)
        w = model.w.copy()
        local = [(ds.X_train[p[:4000]], ds.y_train[p[:4000]]) for p in parts]
        ids = [f"sw{i:02d}" for i in range(n)]
        tt = []
        ups = {}
        for a, (X, y) in zip(ids, local):
            t0 = time.perf_counter()
            ups[a] = model.train_local(w, X, y, 1, 3e-3, 128, rng) - w
            tt.append(time.perf_counter() - t0)
        center = np.zeros(model.dim)
        d = model.dim
        for label, member_attack in (("honest", None), ("corrupt_members", P.M_CORRUPT_AGG)):
            reps = []
            for rep in range(REPS):
                net = P.AggregationNetwork(ids, P.AggConfig(m=m, t=t, norm_mode="sketch", decode_policy="abort",
                                                            k_proj=128, robust="mkcc"))
                mb = {}
                if member_attack:
                    mb = {a: member_attack for a in ids[: max(1, n // 5)]}
                t0 = time.perf_counter()
                res = P.run_round_with_retries(net, 1, ups, center, member_behavior=mb,
                                               rng=np.random.default_rng(rep))
                reps.append((time.perf_counter() - t0, res))
            wall = float(np.median([r[0] for r in reps]))
            res = reps[0][1]
            b = res.bytes_by_kind
            per_agent_up = (b.get("shares", 0) + b.get("commit", 0) + b.get("zero_sharing", 0)) / n
            per_member_down = b.get("shares", 0) / m
            proj_bytes = b.get("member_scalars", 0)
            bottleneck = max(per_agent_up, per_member_down + b.get("member_agg", 0) / m)
            out["rows"].append({
                "method": "pqbrdfl", "scenario": label, "n": n, "m": m, "t": t, "d": d,
                "local_training_s_median": float(np.median(tt)),
                "protocol_round_s_median": wall, "attempts": int(res.attempts),
                "protocol_s_per_attempt": wall / res.attempts,
                "phases_s": res.time_by_phase, "bytes": b, "bytes_total": int(sum(b.values())),
                "per_agent_upload_bytes": per_agent_up, "per_member_download_bytes": per_member_down,
                "public_projection_bytes": proj_bytes,
                "round_s_compute": float(np.median(tt)) + wall,
                "round_s_with_network_MODEL": {k: float(np.median(tt)) + wall + v for k, v in
                                               _net_model(len(STEPS_PQBRDFL) * res.attempts, bottleneck).items()},
            })
            print(n, label, f"train {np.median(tt):.3f}s protocol {wall:.3f}s attempts {res.attempts} "
                  f"bytes {sum(b.values())/1e6:.1f} MB", flush=True)
        # plaintext baselines under the same boundary
        X_all = np.stack([ups[a] for a in ids])
        for name, fn, kw in (("fedavg", robust.fedavg, {}),
                             ("mk_cc", robust.mk_cc, {"f": n // 5, "R": rng.random((64, d)) < 0.5})):
            ts = []
            for _ in range(REPS * 3):
                t0 = time.perf_counter()
                fn(X_all, center=center, **kw)
                ts.append(time.perf_counter() - t0)
            up = 4 * d
            out["rows"].append({
                "method": name, "scenario": "honest", "n": n, "d": d,
                "local_training_s_median": float(np.median(tt)),
                "protocol_round_s_median": float(np.median(ts)), "attempts": 1,
                "per_agent_upload_bytes": up, "server_download_bytes": up * n,
                "round_s_compute": float(np.median(tt)) + float(np.median(ts)),
                "round_s_with_network_MODEL": {k: float(np.median(tt)) + float(np.median(ts)) + v for k, v in
                                               _net_model(len(STEPS_FEDAVG), up * n).items()},
            })
    Path("results").mkdir(exist_ok=True)
    Path("results/overhead_e2e.json").write_text(json.dumps(out, indent=1, default=str))
    print("wrote results/overhead_e2e.json")


if __name__ == "__main__":
    main()
