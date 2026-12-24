# PQ-BRDFL: code and results

Code, tests and per-run results for the manuscript "Post-Quantum Byzantine-Resilient Federated Learning for SDN Intrusion Detection" (under review). Every table and figure in the manuscript is generated from the JSON files in `results/`, so nothing is typed by hand.

## What is here

| Path | Contents |
|---|---|
| `pqbrdfl/` | The protocol. Crypto backends (standard FIPS 203/204 through liboqs, an optional Ascon backend, a classical baseline), Shamir sharing, committee aggregation, the robust rules, the federated-learning simulator, the attacks and the local backdoor check. |
| `experiments/` | Experiment runners, and the scripts that turn results into the manuscript's tables and figures. |
| `tests/` | 228 automated tests. |
| `results/` | One JSON file per run (4,361 JSON files in total, including summaries), `per_seed_results.csv` with one row per run, and the generated table text. |
| `data/CICIDS2017/` | The CICIDS2017 subsample used in the manuscript. |
| `paper/` | The generated LaTeX tables and figures. |
| `docs/DATASETS.md` | Where to get the two datasets, their licences, SHA-256 hashes and the expected file layout. |
| `requirements-pqbrdfl.txt` | Pinned Python packages. |

## Setup

Python 3.13.3 was used. The FIPS backend needs the liboqs C library (0.15 or newer) on the system.

```bash
pip install -r requirements-pqbrdfl.txt
python -m pytest tests/            # 228 tests, about 30 seconds
```

## Data

Both datasets are public. `docs/DATASETS.md` lists the official links, licences, SHA-256 hashes and where files go.

* **InSDN** is not included. Download it from the official page and put the three CSV files in `data/InSDN/`.
* **CICIDS2017**: the 56,661-flow subsample used in the manuscript is included at `data/CICIDS2017/CICIDS2017.csv` (SHA-256 `03ba3626a0f9bb73b90c56772893e68b0577285130891cd7d811542c17b032dd`). It is derived from the public CSV flows of CICIDS2017 (Sharafaldin et al., ICISSP 2018, doi:10.5220/0006639801080116). We do not know how it was drawn from the full release. The dataset's terms ask users to cite that paper.

## Reproduce

Regenerate every table and figure from the included results. No dataset is needed for this step. The LaTeX tables are written to `paper/tables/`; this includes the execution-time table (`paper/tables/runtime.tex`), which reads the wall-clock time stored in each result file.

```bash
python -m experiments.make_tables --dataset insdn  --latex
python -m experiments.make_tables --dataset cicids --latex
python -m experiments.revision_stats --dataset insdn
python -m experiments.revision_stats --dataset cicids
python -m experiments.make_revision_tables
python -m experiments.make_figures
python -m experiments.export_per_seed
```

The main experiments use ten seeds (0-9). The adaptive-attack and partition experiments use five, the N = 60 committee experiment four, the beacon comparison and the wrap-around demonstration three. Tables report the mean and the half-width of the 95% t-interval over seeds.

Rerun the experiments. This needs the datasets. Times are for one Apple M2 laptop with 4-5 workers.

| Command | Time |
|---|---|
| `python -m experiments.run_experiments --exp all --dataset insdn --seeds 0 1 2 3 4 5 6 7 8 9` | about 4 h |
| `python -m experiments.run_experiments --exp all --dataset cicids --seeds 0 1 2 3 4 5 6 7 8 9` | about 1.5 h |
| `python -m experiments.run_experiments --exp adaptive,partition --dataset insdn --seeds 0 1 2 3 4` (and `cicids`) | about 2.5 h and 2 h |
| `python -m experiments.run_experiments --exp beacon --dataset insdn --seeds 0 1 2` | about 40 min |
| `python -m experiments.run_experiments --exp wrapdemo --dataset insdn` (and `cicids`) | about 5 min each |
| `POSTHOC_SEEDS="0 1 2 3 4 5 6 7 8 9" python -m experiments.backdoor_posthoc pqbrdfl` | about 1.5 h |
| `python -m experiments.privacy_accum --dataset insdn` (and `cicids`) | about 45 min each |
| `python -m experiments.beacon` | about 10 min |
| `python -m experiments.overhead_e2e` (on an idle machine) | about 5 min |
| `python -m experiments.privacy --dataset insdn` (and `cicids`) | about 2 min each |
| `python -m experiments.overhead` | about 10 min |

## Notes

* Plaintext runs are bit-for-bit reproducible from the seed. Protocol runs are reproducible only statistically, because ML-DSA signing is randomized and the range-check seed hashes the signed commitments. Two regenerated runs differed by 0.02 to 0.03 accuracy points.
* Every experiment uses the standard FIPS backend. The Ascon backend is optional, not FIPS-compliant, and was validated for correctness only.
* `--dataset synthetic` generates SDN-like flows for smoke tests. Nothing produced on it should be reported as a result.

## Versions

* **v1.1.2**: corrects the count of candidate committees for the implemented (chain) beacon. A skipped round leaves the sortition seed unchanged, so an adversary can plan past it: with at most kappa consecutive skipped rounds there are 16(kappa + 1) candidates per round, not 20. `experiments/beacon.py` now simulates the implemented seed derivation, `candidate_draws` gives the count, and `tests/test_beacon.py` covers it. The protocol and all training results are unchanged.
* **v1.1.1**: release archived on Zenodo. Same code and results as v1.1.0; only the version entries in `README.md` and `CITATION.cff` changed.
* **v1.1.0**: seven more seeds (3-9) for the main experiments; adaptive attacks (Min-Max, Min-Sum, Min-Max backdoor); other data partitions and N = 40; an external-beacon mode and a bound and simulation for the implemented beacon; accumulated leakage of the public sketches; end-to-end cost; paired statistics and a per-round log of multi-Krum's selection. Tables now show 95% t-intervals instead of standard deviations. Fixes the ablation table: without wrap vectors, row E1 equals F, not G.
* **v1.0.2**: Zenodo archive of v1.0.1.
* **v1.0.1**: adds the execution-time table of the revised manuscript (`write_runtime_latex` in `experiments/make_tables.py`). It is computed from the `wall_seconds` field of the existing result files; no experiment was rerun and no result file changed.
* **v1.0.0**: code, tests and per-run results of the original submission.

## Licence

The code is released under the MIT licence (`LICENSE`). The included CICIDS2017 subsample remains subject to the terms of the original dataset.
