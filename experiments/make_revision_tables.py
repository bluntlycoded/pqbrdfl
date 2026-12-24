"""LaTeX tables for the experiments added in the revision.

Reads results/revision_stats_<ds>.json (experiments/revision_stats.py),
results/beacon_grinding.json, results/privacy_accum_<ds>.json and
results/overhead_e2e.json, and writes paper/tables/rev_*.tex.

    python -m experiments.revision_stats --dataset insdn
    python -m experiments.revision_stats --dataset cicids
    python -m experiments.make_revision_tables
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.stats import t as tdist

from pqbrdfl.agg.committee import candidate_draws, capture_probability as _capture

capture_probability = lru_cache(maxsize=None)(_capture)

OUT = Path("paper/tables")
AGG = {"fedavg": "FedAvg", "median": "Median", "trimmed_mean": "Trim.\\ mean", "krum": "Krum",
       "cc": "CC", "mk_cc": "MK+CC", "pqbrdfl": "\\textbf{\\PQ}"}
ATK = {"minmax": "Min-Max", "minsum": "Min-Sum", "minmax_backdoor": "Min-Max BD",
       "none": "None", "signflip": "Sign-flip", "scaled_backdoor": "Scaled BD", "alie": "ALIE", "ipm": "IPM",
       "gaussian": "Gaussian", "labelflip": "Label-flip", "backdoor": "Backdoor"}


def pm(m, h, d=1):
    return f"{m:.{d}f}" if not np.isfinite(h) else f"{m:.{d}f}$\\pm${h:.{d}f}"


def ci(x):
    x = np.asarray(x, float)
    return float(x.mean()), float(tdist.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x)))


def stats(ds):
    return json.loads(Path(f"results/revision_stats_{ds}.json").read_text())


def sci(p):
    if p == 0:
        return "0"
    if p >= 0.01:
        return f"{100 * p:.1f}\\%"
    e = int(np.floor(np.log10(p)))
    return f"${p / 10 ** e:.1f}\\times10^{{{e}}}$"


def beacon():
    b = json.loads(Path("results/beacon_grinding.json").read_text())
    L = ["\\begin{tabular}{@{}rrrrccccccc@{}}", "\\toprule",
         " & & & & A5 & External & \\multicolumn{2}{c}{Impl., $\\kappa=0$} & \\multicolumn{2}{c}{Impl., $\\kappa=3$} \\\\",
         "$N$ & $f$ & $m$ & $t$ & $G{=}1$ & $G{=}4$ & $G{=}16$ & sim. & $G{=}64$ & sim. \\\\", "\\midrule"]
    L[0] = "\\begin{tabular}{@{}rrrrcccccc@{}}"
    for r in b["rows"]:
        c = r["cases"]

        def sim(k):
            e = c[k].get("empirical_per_round")
            return "--" if e is None else sci(e)
        L.append(f"{r['N']} & {r['f']} & {r['m']} & {r['t']} & {sci(c['unbiased']['analytic_per_round'])} & "
                 f"{sci(c['external']['analytic_per_round'])} & {sci(c['chain_k0']['analytic_per_round'])} & {sim('chain_k0')} & "
                 f"{sci(c['chain_k3']['analytic_per_round'])} & {sim('chain_k3')} \\\\")
    L += ["\\botrule", "\\end{tabular}"]
    (OUT / "rev_beacon.tex").write_text("\n".join(L) + "\n")

    L = ["\\begin{tabular}{@{}rrccccc@{}}", "\\toprule",
         " & & A5 & \\multicolumn{4}{c}{Implemented beacon} \\\\",
         "$N$ & $f/N$ & $4H$ & $\\kappa=0$ & $\\kappa=3$ & $\\kappa^*$ & at $\\kappa^*$ \\\\", "\\midrule"]
    for n in (100, 200, 500, 1000):
        for frac in (0.1, 0.2, 0.3):
            f = int(round(frac * n))
            # bans limit skipped rounds only if every corrupt agent can be banned
            ks = f // 4 if f <= n // 4 else None

            def size(G):
                for t in range(1, n):
                    m = 2 * t + 1
                    if m > n:
                        break
                    if G * capture_probability(n, f, m, t) <= 1e-6:
                        return f"{m} ({t})"
                return "--"
            L.append(f"{n} & {frac} & {size(4)} & {size(candidate_draws(3, 0))} & {size(candidate_draws(3, 3))} & "
                     + (f"{ks} & {size(candidate_draws(3, ks))}" if ks is not None else "-- & --") + " \\\\")
    L += ["\\botrule", "\\end{tabular}"]
    (OUT / "rev_sizing_beacon.tex").write_text("\n".join(L) + "\n")


def adaptive(ds):
    s = stats(ds)
    cell = {}
    for r in s["adaptive"]:
        met = "backdoor_asr" if "backdoor" in r["attack"] else "accuracy"
        cell[(r["attack"], r["byz_frac"], r["aggregator"])] = pm(r[met], r[met + "_ci95"])
    sel = {(x["attack"], x["byz_frac"]): x for x in s["selection"]
           if x["exp"] == "adaptive" and x["aggregator"] == "pqbrdfl"}
    aggs = ["fedavg", "median", "trimmed_mean", "krum", "cc", "mk_cc", "pqbrdfl"]
    L = ["\\begin{tabular}{@{}llccccccc|cc@{}}", "\\toprule",
         "Attack & $f/N$ & " + " & ".join(AGG[a] for a in aggs) + " & Byz.\\ sel. & Byz.\\ maj. \\\\", "\\midrule"]
    for atk in ("minmax", "minsum", "minmax_backdoor"):
        for bf in (0.1, 0.2, 0.3):
            x = sel.get((atk, bf))
            sc = f"{100 * x['rounds_any_byz_selected']:.0f}\\% & {100 * x['rounds_byz_majority']:.0f}\\%" if x else "-- & --"
            frac = f"{bf}$^\\dagger$" if bf > 0.25 else f"{bf}"
            L.append(f"{ATK[atk]} & {frac} & " + " & ".join(cell.get((atk, bf, a), "--") for a in aggs) + f" & {sc} \\\\")
        if atk != "minmax_backdoor":
            L.append("\\midrule")
    L += ["\\botrule", "\\end{tabular}"]
    (OUT / f"rev_adaptive_{ds}.tex").write_text("\n".join(L) + "\n")


def selection():
    L = ["\\begin{tabular}{@{}lcccccc@{}}", "\\toprule",
         " & \\multicolumn{3}{c}{InSDN} & \\multicolumn{3}{c}{CICIDS2017} \\\\"
         "\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}",
         "Attack & Byz.\\ sel. & Byz.\\ maj. & Byz.\\ weight & Byz.\\ sel. & Byz.\\ maj. & Byz.\\ weight \\\\", "\\midrule"]
    rows = {}
    for ds in ("insdn", "cicids"):
        for x in stats(ds)["selection"]:
            if x["exp"] == "byzantine" and x["aggregator"] == "pqbrdfl":
                rows.setdefault(x["attack"], {})[ds] = x
    for atk in ("gaussian", "signflip", "labelflip", "backdoor", "scaled_backdoor", "alie", "ipm"):
        c = []
        for ds in ("insdn", "cicids"):
            x = rows.get(atk, {}).get(ds)
            c += [f"{100 * x['rounds_any_byz_selected']:.0f}\\%", f"{100 * x['rounds_byz_majority']:.0f}\\%",
                  f"{x['mean_byz_weight']:.2f}"] if x else ["--"] * 3
        L.append(f"{ATK[atk]} & " + " & ".join(c) + " \\\\")
    L += ["\\botrule", "\\end{tabular}"]
    (OUT / "rev_selection.tex").write_text("\n".join(L) + "\n")


def partition(ds):
    s = stats(ds)
    cell = {}
    for r in s["partition"]:
        met = "backdoor_asr" if "backdoor" in r["attack"] else "accuracy"
        cell[(r["n_agents"], r["alpha"], r["attack"], r["aggregator"])] = pm(r[met], r[met + "_ci95"])
    aggs = ["fedavg", "median", "mk_cc", "pqbrdfl"]
    L = ["\\begin{tabular}{@{}lllcccc@{}}", "\\toprule",
         "$N$ & $\\alpha$ & Attack & " + " & ".join(AGG[a] for a in aggs) + " \\\\", "\\midrule"]
    settings = [(20, 0.1), (20, 1.0), (20, 100.0), (40, 0.5)]
    for k, (n, al) in enumerate(settings):
        for atk in ("none", "signflip", "scaled_backdoor", "alie", "ipm"):
            L.append(f"{n} & {al:g} & {ATK[atk]} & " + " & ".join(cell.get((n, al, atk, a), "--") for a in aggs) + " \\\\")
        if k < len(settings) - 1:
            L.append("\\midrule")
    L += ["\\botrule", "\\end{tabular}"]
    (OUT / f"rev_partition_{ds}.tex").write_text("\n".join(L) + "\n")


def privacy():
    names = [("true_update", "True update (upper reference)"), ("prior_only", "Prior only, no leakage"),
             ("random", "Random vector"), ("minnorm_a1", "Minimum-norm, 1 attempt/round"),
             ("minnorm_a4", "Minimum-norm, 4 attempts/round"), ("lmmse_a1", "LMMSE, 1 attempt/round"),
             ("lmmse_a4", "LMMSE, 4 attempts/round")]
    L = ["\\begin{tabular}{@{}lcccccc@{}}", "\\toprule",
         " & \\multicolumn{3}{c}{InSDN} & \\multicolumn{3}{c}{CICIDS2017} \\\\"
         "\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}",
         "Estimate & 1 round & 10 rounds & 40 rounds & 1 round & 10 rounds & 40 rounds \\\\", "\\midrule"]
    data = {ds: json.loads(Path(f"results/privacy_accum_{ds}.json").read_text())["seeds"] for ds in ("insdn", "cicids")}
    for key, lab in names:
        c = []
        for ds in ("insdn", "cicids"):
            for tp in ("1", "10", "40"):
                m, h = ci([sd["client_specific_inference_by_Tprime"][key][tp] for sd in data[ds]])
                c.append(pm(m, h, 2))
        L.append(lab + " & " + " & ".join(c) + " \\\\")
    L += ["\\botrule", "\\end{tabular}"]
    (OUT / "rev_privacy.tex").write_text("\n".join(L) + "\n")


def cost():
    o = json.loads(Path("results/overhead_e2e.json").read_text())
    L = ["\\begin{tabular}{@{}rllcccccccc@{}}", "\\toprule",
         "$N$ & Method & Members & Train & Prot. & Att. & Up/agent & Down/member & Proj. & Total & Model \\\\",
         " & & & (ms) & (s) & & (kB) & (MB) & (kB) & (MB) & (s) \\\\", "\\midrule"]
    for r in o["rows"]:
        name = {"pqbrdfl": "\\PQ", "fedavg": "FedAvg", "mk_cc": "MK+CC (plain)"}[r["method"]]
        mem = {"honest": "honest", "corrupt_members": "20\\% corrupt"}[r["scenario"]] if r["method"] == "pqbrdfl" else "--"
        if r["method"] == "pqbrdfl":
            extra = (f"{r['per_member_download_bytes'] / 1e6:.2f} & {r['public_projection_bytes'] / 1e3:.0f} & "
                     f"{r['bytes_total'] / 1e6:.1f}")
        else:
            extra = f"-- & -- & {r['server_download_bytes'] / 1e6:.2f}"
        L.append(f"{r['n']} & {name} & {mem} & {1000 * r['local_training_s_median']:.1f} & "
                 f"{r['protocol_round_s_median']:.3f} & {r['attempts']} & {r['per_agent_upload_bytes'] / 1e3:.0f} & "
                 f"{extra} & {r['round_s_with_network_MODEL']['rtt50ms_bw100Mbps']:.2f} \\\\")
        if r["method"] == "mk_cc" and r["n"] != o["rows"][-1]["n"]:
            L.append("\\midrule")
    L += ["\\botrule", "\\end{tabular}"]
    (OUT / "rev_cost.tex").write_text("\n".join(L) + "\n")


def paired():
    L = ["\\begin{tabular}{@{}lcc@{}}", "\\toprule", "Outcome (of 56 comparisons per dataset) & InSDN & CICIDS2017 \\\\",
         "\\midrule"]
    cnt = {}
    for ds in ("insdn", "cicids"):
        P = stats(ds)["paired"]

        def good(r):
            return r["diff_mean"] > 0 if r["metric"] == "accuracy" else r["diff_mean"] < 0
        sig = [r for r in P if r["wilcoxon_p_holm"] < 0.05]
        eq = [r for r in P if r not in sig and abs(r["diff_mean"]) < 1.0]
        cnt[ds] = (sum(good(r) for r in sig), sum(not good(r) for r in sig), len(eq), len(P) - len(sig) - len(eq))
    labels = ["\\PQ\\ significantly better", "\\PQ\\ significantly worse",
              "Not significant, difference below 1 point", "Not significant, difference of 1 point or more"]
    for i, lab in enumerate(labels):
        L.append(f"{lab} & {cnt['insdn'][i]} & {cnt['cicids'][i]} \\\\")
    L += ["\\botrule", "\\end{tabular}"]
    (OUT / "rev_paired.tex").write_text("\n".join(L) + "\n")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    beacon()
    for ds in ("insdn", "cicids"):
        adaptive(ds)
        partition(ds)
    selection()
    privacy()
    cost()
    paired()
    print("\n".join(sorted(p.name for p in OUT.glob("rev_*.tex"))))


if __name__ == "__main__":
    main()
