"""Supplementary Data 1: one row per run with its configuration and final metrics.

    python -m experiments.export_per_seed            # writes results/per_seed_results.csv
"""

from __future__ import annotations

import csv
import glob
import json
from pathlib import Path

KEYS = ["dataset", "experiment", "aggregator", "attack", "byz_frac", "n_agents", "alpha", "m", "t",
        "protocol_attack", "member_attack", "norm_mode", "decode_policy", "telemetry", "tamper_frac",
        "beacon_mode", "seed"]
METRICS = ["accuracy", "macro_f1", "precision", "recall", "f1", "fpr", "auc", "backdoor_asr"]


def main():
    rows = []
    for f in sorted(glob.glob("results/*/*/*.json")):
        parts = Path(f).parts
        if len(parts) < 4 or parts[1] not in ("insdn", "cicids"):
            continue
        try:
            r = json.loads(Path(f).read_text())
        except json.JSONDecodeError:
            continue
        c = r.get("config", {})
        row = {k: c.get(k, "") for k in KEYS}
        row["dataset"], row["experiment"] = parts[1], parts[2]
        row.update({m: r["final"].get(m, "") for m in METRICS})
        row["wall_seconds"] = round(r.get("wall_seconds", 0.0), 2)
        rows.append(row)
    out = Path("results/per_seed_results.csv")
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=KEYS + METRICS + ["wall_seconds"])
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} runs -> {out}")


if __name__ == "__main__":
    main()
