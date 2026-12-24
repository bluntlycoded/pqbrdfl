"""Seed-level statistics, paired tests and selection-failure frequencies.

  1. Seed-level results with 95% t-intervals for the principal comparisons.
  2. Paired comparisons PQ-BRDFL vs each baseline (same seed = same data split,
     Byzantine set and partition): mean difference, 95% paired-t CI, exact
     Wilcoxon signed-rank p, Holm-adjusted within each attack (8 baselines).
  3. Selection-failure frequencies from the per-round multi-Krum log:
       any      at least one Byzantine update selected
       majority Byzantine updates make up half or more of the selected set
                (A11 requires them to be a minority)
     and the Byzantine share of the aggregation weight (protocol runs).
  4. Summaries of the adaptive-attack and partition / federation-size grids.

    python -m experiments.revision_stats --dataset insdn
"""

from __future__ import annotations

import argparse
import glob
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

BASELINES = ["fedavg", "dfl_gossip", "median", "trimmed_mean", "krum", "fltrust", "cc", "mk_cc"]
MAIN = "pqbrdfl"


def _load(ds, exp):
    rows = []
    for f in glob.glob(f"results/{ds}/{exp}/*.json"):
        try:
            rows.append(json.load(open(f)))
        except json.JSONDecodeError:
            pass
    return rows


def ci95(x):
    x = np.asarray(x, float)
    n = len(x)
    if n < 2:
        return float(x.mean()) if n else float("nan"), float("nan"), n
    h = stats.t.ppf(0.975, n - 1) * x.std(ddof=1) / np.sqrt(n)
    return float(x.mean()), float(h), n


def holm(ps):
    order = np.argsort(ps)
    adj = np.empty(len(ps))
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (len(ps) - rank) * ps[i])
        adj[i] = min(1.0, run)
    return adj


def metric_of(attack):
    return "backdoor_asr" if "backdoor" in attack else "accuracy"


def seed_table(rows, keys):
    g = defaultdict(dict)
    for r in rows:
        c = r["config"]
        g[tuple(c[k] for k in keys)][c["seed"]] = r
    return g


def paired(ds):
    g = seed_table(_load(ds, "byzantine"), ["aggregator", "attack"])
    attacks = sorted({k[1] for k in g})
    out, ps = [], []
    for atk in attacks:
        met = metric_of(atk)
        main = g.get((MAIN, atk), {})
        for b in BASELINES:
            base = g.get((b, atk), {})
            common = sorted(set(main) & set(base))
            if len(common) < 3:
                continue
            x = np.array([main[s]["final"][met] for s in common]) * 100
            y = np.array([base[s]["final"][met] for s in common]) * 100
            dlt = x - y
            m, h, n = ci95(dlt)
            p = 1.0 if np.allclose(dlt, 0) else float(stats.wilcoxon(dlt, method="exact").pvalue) \
                if n <= 25 else float(stats.wilcoxon(dlt).pvalue)
            out.append({"attack": atk, "metric": met, "baseline": b, "n_seeds": n,
                        "pqbrdfl_mean": float(x.mean()), "baseline_mean": float(y.mean()),
                        "diff_mean": m, "diff_ci95": h, "wilcoxon_p": p,
                        "per_seed_pqbrdfl": x.tolist(), "per_seed_baseline": y.tolist()})
            ps.append(p)
    # Holm within each attack (8 baselines): with 10 seeds the smallest exact
    # Wilcoxon p is 2/1024, so one family over all attacks (40 tests) could
    # never reach 0.05 even when PQ-BRDFL wins on every seed.
    for atk in attacks:
        idx = [i for i, r in enumerate(out) if r["attack"] == atk]
        if idx:
            adj = holm(np.array([out[i]["wilcoxon_p"] for i in idx]))
            for i, a in zip(idx, adj):
                out[i]["wilcoxon_p_holm"] = float(a)
    return out


def selection(ds):
    out = []
    for exp in ("byzantine", "byzfrac", "adaptive", "partition"):
        g = defaultdict(list)
        for r in _load(ds, exp):
            sel = r.get("selection") or []
            if not sel or not r["byzantine"]:
                continue
            c = r["config"]
            g[(exp, c["aggregator"], c["attack"], c["byz_frac"], c.get("n_agents", 20), c.get("alpha", 0.5))].append(sel)
        for (exp, agg, atk, bf, n, al), runs in sorted(g.items()):
            flat = [s for run in runs for s in run if s["n_sel"] > 0]
            if not flat:
                continue
            any_ = np.mean([s["n_byz_sel"] > 0 for s in flat])
            maj = np.mean([s["n_byz_sel"] >= 0.5 * s["n_sel"] for s in flat])
            share = np.mean([s["n_byz_sel"] / s["n_sel"] for s in flat])
            bw = [s["byz_weight"] for s in flat if "byz_weight" in s]
            out.append({"exp": exp, "aggregator": agg, "attack": atk, "byz_frac": bf, "n_agents": n,
                        "alpha": al, "runs": len(runs), "rounds": len(flat),
                        "rounds_any_byz_selected": float(any_), "rounds_byz_majority": float(maj),
                        "mean_byz_share_of_selected": float(share),
                        "mean_byz_weight": float(np.mean(bw)) if bw else None})
    return out


def grid_summary(ds, exp, keys):
    g = defaultdict(list)
    for r in _load(ds, exp):
        c = r["config"]
        g[tuple(c[k] for k in keys)].append(r["final"])
    out = []
    for k, finals in sorted(g.items(), key=lambda kv: tuple(str(v) for v in kv[0])):
        row = dict(zip(keys, k))
        for met in ("accuracy", "backdoor_asr", "f1", "fpr"):
            m, h, n = ci95([f[met] * 100 for f in finals])
            row[met] = m; row[met + "_ci95"] = h; row["n_seeds"] = n
        out.append(row)
    return out


def fmt(m, h):
    return f"{m:.2f} ± {h:.2f}" if np.isfinite(h) else f"{m:.2f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="insdn")
    a = ap.parse_args()
    ds = a.dataset
    res = {"dataset": ds,
           "paired": paired(ds),
           "selection": selection(ds),
           "byzantine": grid_summary(ds, "byzantine", ["aggregator", "attack"]),
           "adaptive": grid_summary(ds, "adaptive", ["aggregator", "attack", "byz_frac"]),
           "partition": grid_summary(ds, "partition", ["n_agents", "alpha", "aggregator", "attack"]),
           "ablation": grid_summary(ds, "ablation", ["aggregator", "attack"])}
    Path("results").mkdir(exist_ok=True)
    Path(f"results/revision_stats_{ds}.json").write_text(json.dumps(res, indent=1))
    L = [f"# Revision statistics: {ds}", "", "Values in %, mean ± 95% t-interval half-width over seeds.", "",
         "## Paired: PQ-BRDFL minus baseline (same seeds)", "",
         "| Attack | Metric | Baseline | n | PQ-BRDFL | Baseline | Diff (95% CI) | Wilcoxon p | Holm p |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in res["paired"]:
        L.append(f"| {r['attack']} | {r['metric']} | {r['baseline']} | {r['n_seeds']} | {r['pqbrdfl_mean']:.2f} | "
                 f"{r['baseline_mean']:.2f} | {fmt(r['diff_mean'], r['diff_ci95'])} | {r['wilcoxon_p']:.3g} | "
                 f"{r.get('wilcoxon_p_holm', float('nan')):.3g} |")
    L += ["", "## Multi-Krum selection failures (per round)", "",
          "| Exp | Aggregator | Attack | f/N | N | alpha | runs | rounds | any Byz. selected | Byz. majority | Byz. share | Byz. weight |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in res["selection"]:
        bw = "" if r["mean_byz_weight"] is None else f"{r['mean_byz_weight']:.3f}"
        L.append(f"| {r['exp']} | {r['aggregator']} | {r['attack']} | {r['byz_frac']} | {r['n_agents']} | {r['alpha']} | "
                 f"{r['runs']} | {r['rounds']} | {r['rounds_any_byz_selected']:.3f} | {r['rounds_byz_majority']:.3f} | "
                 f"{r['mean_byz_share_of_selected']:.3f} | {bw} |")
    for name, keys in (("adaptive", ["aggregator", "attack", "byz_frac"]),
                       ("partition", ["n_agents", "alpha", "aggregator", "attack"])):
        L += ["", f"## {name}", "", "| " + " | ".join(keys) + " | n | Accuracy | ASR | FPR |",
              "|" + "---|" * (len(keys) + 4)]
        for r in res[name]:
            L.append("| " + " | ".join(str(r[k]) for k in keys) + f" | {r['n_seeds']} | "
                     f"{fmt(r['accuracy'], r['accuracy_ci95'])} | {fmt(r['backdoor_asr'], r['backdoor_asr_ci95'])} | "
                     f"{fmt(r['fpr'], r['fpr_ci95'])} |")
    Path(f"results/revision_stats_{ds}.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:40]))


if __name__ == "__main__":
    main()
