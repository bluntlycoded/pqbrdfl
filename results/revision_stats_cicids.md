# Revision statistics: cicids

Values in %, mean ± 95% t-interval half-width over seeds.

## Paired: PQ-BRDFL minus baseline (same seeds)

| Attack | Metric | Baseline | n | PQ-BRDFL | Baseline | Diff (95% CI) | Wilcoxon p | Holm p |
|---|---|---|---|---|---|---|---|---|
| alie | accuracy | fedavg | 10 | 96.54 | 97.22 | -0.67 ± 0.29 | 0.00195 | 0.0156 |
| alie | accuracy | dfl_gossip | 10 | 96.54 | 97.04 | -0.50 ± 0.31 | 0.00977 | 0.0488 |
| alie | accuracy | median | 10 | 96.54 | 96.87 | -0.32 ± 0.32 | 0.0488 | 0.195 |
| alie | accuracy | trimmed_mean | 10 | 96.54 | 97.17 | -0.63 ± 0.23 | 0.00195 | 0.0156 |
| alie | accuracy | krum | 10 | 96.54 | 96.61 | -0.07 ± 0.26 | 0.625 | 1 |
| alie | accuracy | fltrust | 10 | 96.54 | 97.06 | -0.52 ± 0.43 | 0.0645 | 0.195 |
| alie | accuracy | cc | 10 | 96.54 | 97.16 | -0.62 ± 0.25 | 0.00195 | 0.0156 |
| alie | accuracy | mk_cc | 10 | 96.54 | 96.46 | 0.08 ± 0.28 | 0.625 | 1 |
| backdoor | backdoor_asr | fedavg | 10 | 89.73 | 99.68 | -9.95 ± 19.23 | 0.25 | 1 |
| backdoor | backdoor_asr | dfl_gossip | 10 | 89.73 | 97.51 | -7.78 ± 20.18 | 0.641 | 1 |
| backdoor | backdoor_asr | median | 10 | 89.73 | 99.63 | -9.90 ± 19.21 | 0.312 | 1 |
| backdoor | backdoor_asr | trimmed_mean | 10 | 89.73 | 99.71 | -9.98 ± 19.20 | 0.312 | 1 |
| backdoor | backdoor_asr | krum | 10 | 89.73 | 45.55 | 44.18 ± 27.55 | 0.0117 | 0.0938 |
| backdoor | backdoor_asr | fltrust | 10 | 89.73 | 89.34 | 0.39 ± 26.85 | 0.496 | 1 |
| backdoor | backdoor_asr | cc | 10 | 89.73 | 99.73 | -10.00 ± 19.33 | 0.188 | 1 |
| backdoor | backdoor_asr | mk_cc | 10 | 89.73 | 90.64 | -0.91 ± 2.06 | 0.812 | 1 |
| gaussian | accuracy | fedavg | 10 | 96.44 | 97.18 | -0.74 ± 0.50 | 0.00391 | 0.0273 |
| gaussian | accuracy | dfl_gossip | 10 | 96.44 | 96.90 | -0.45 ± 0.46 | 0.0645 | 0.193 |
| gaussian | accuracy | median | 10 | 96.44 | 97.24 | -0.80 ± 0.45 | 0.00391 | 0.0273 |
| gaussian | accuracy | trimmed_mean | 10 | 96.44 | 97.18 | -0.73 ± 0.48 | 0.00391 | 0.0273 |
| gaussian | accuracy | krum | 10 | 96.44 | 93.36 | 3.08 ± 1.62 | 0.00391 | 0.0273 |
| gaussian | accuracy | fltrust | 10 | 96.44 | 96.92 | -0.47 ± 0.65 | 0.557 | 0.863 |
| gaussian | accuracy | cc | 10 | 96.44 | 97.17 | -0.72 ± 0.47 | 0.00195 | 0.0156 |
| gaussian | accuracy | mk_cc | 10 | 96.44 | 96.53 | -0.09 ± 0.23 | 0.432 | 0.863 |
| ipm | accuracy | fedavg | 10 | 96.34 | 15.24 | 81.09 ± 7.72 | 0.00195 | 0.0156 |
| ipm | accuracy | dfl_gossip | 10 | 96.34 | 35.14 | 61.19 ± 13.60 | 0.00195 | 0.0156 |
| ipm | accuracy | median | 10 | 96.34 | 96.32 | 0.01 ± 0.73 | 0.275 | 0.551 |
| ipm | accuracy | trimmed_mean | 10 | 96.34 | 95.97 | 0.36 ± 0.35 | 0.0488 | 0.195 |
| ipm | accuracy | krum | 10 | 96.34 | 93.22 | 3.12 ± 1.78 | 0.00195 | 0.0156 |
| ipm | accuracy | fltrust | 10 | 96.34 | 96.91 | -0.57 ± 0.93 | 0.275 | 0.551 |
| ipm | accuracy | cc | 10 | 96.34 | 96.00 | 0.34 ± 0.32 | 0.0547 | 0.195 |
| ipm | accuracy | mk_cc | 10 | 96.34 | 96.63 | -0.29 ± 0.25 | 0.0371 | 0.186 |
| labelflip | accuracy | fedavg | 10 | 96.45 | 96.80 | -0.35 ± 0.60 | 0.275 | 0.826 |
| labelflip | accuracy | dfl_gossip | 10 | 96.45 | 96.70 | -0.25 ± 0.46 | 0.375 | 0.826 |
| labelflip | accuracy | median | 10 | 96.45 | 97.32 | -0.87 ± 0.38 | 0.00195 | 0.0156 |
| labelflip | accuracy | trimmed_mean | 10 | 96.45 | 97.25 | -0.80 ± 0.46 | 0.00195 | 0.0156 |
| labelflip | accuracy | krum | 10 | 96.45 | 90.58 | 5.87 ± 4.18 | 0.00195 | 0.0156 |
| labelflip | accuracy | fltrust | 10 | 96.45 | 96.58 | -0.13 ± 0.50 | 0.557 | 0.826 |
| labelflip | accuracy | cc | 10 | 96.45 | 97.22 | -0.77 ± 0.44 | 0.00195 | 0.0156 |
| labelflip | accuracy | mk_cc | 10 | 96.45 | 96.61 | -0.16 ± 0.25 | 0.131 | 0.523 |
| scaled_backdoor | backdoor_asr | fedavg | 10 | 30.71 | 100.00 | -69.28 ± 7.29 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | dfl_gossip | 10 | 30.71 | 99.92 | -69.21 ± 7.33 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | median | 10 | 30.71 | 99.67 | -68.96 ± 7.27 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | trimmed_mean | 10 | 30.71 | 99.82 | -69.11 ± 7.28 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | krum | 10 | 30.71 | 19.23 | 11.48 ± 7.05 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | fltrust | 10 | 30.71 | 89.34 | -58.63 ± 18.87 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | cc | 10 | 30.71 | 99.84 | -69.13 ± 7.34 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | mk_cc | 10 | 30.71 | 29.17 | 1.54 ± 2.06 | 0.16 | 0.16 |
| signflip | accuracy | fedavg | 10 | 96.52 | 40.59 | 55.93 ± 21.02 | 0.00195 | 0.0156 |
| signflip | accuracy | dfl_gossip | 10 | 96.52 | 17.67 | 78.85 ± 17.95 | 0.00195 | 0.0156 |
| signflip | accuracy | median | 10 | 96.52 | 96.53 | -0.01 ± 0.39 | 0.557 | 1 |
| signflip | accuracy | trimmed_mean | 10 | 96.52 | 96.42 | 0.10 ± 0.40 | 0.322 | 1 |
| signflip | accuracy | krum | 10 | 96.52 | 93.22 | 3.30 ± 1.78 | 0.00195 | 0.0156 |
| signflip | accuracy | fltrust | 10 | 96.52 | 96.76 | -0.24 ± 0.84 | 0.922 | 1 |
| signflip | accuracy | cc | 10 | 96.52 | 96.50 | 0.02 ± 0.45 | 0.695 | 1 |
| signflip | accuracy | mk_cc | 10 | 96.52 | 96.61 | -0.09 ± 0.18 | 0.432 | 1 |

## Multi-Krum selection failures (per round)

| Exp | Aggregator | Attack | f/N | N | alpha | runs | rounds | any Byz. selected | Byz. majority | Byz. share | Byz. weight |
|---|---|---|---|---|---|---|---|---|---|---|---|
| byzantine | mk_cc | alie | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.400 |  |
| byzantine | mk_cc | backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.889 | 0.000 | 0.190 |  |
| byzantine | mk_cc | gaussian | 0.2 | 20 | 0.5 | 7 | 280 | 0.004 | 0.000 | 0.000 |  |
| byzantine | mk_cc | ipm | 0.2 | 20 | 0.5 | 7 | 280 | 0.014 | 0.000 | 0.003 |  |
| byzantine | mk_cc | labelflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.546 | 0.000 | 0.064 |  |
| byzantine | mk_cc | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzantine | mk_cc | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzantine | pqbrdfl | alie | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.400 | 0.400 |
| byzantine | pqbrdfl | backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.868 | 0.000 | 0.185 | 0.179 |
| byzantine | pqbrdfl | gaussian | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzantine | pqbrdfl | ipm | 0.2 | 20 | 0.5 | 7 | 279 | 0.007 | 0.000 | 0.001 | 0.000 |
| byzantine | pqbrdfl | labelflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.529 | 0.000 | 0.064 | 0.058 |
| byzantine | pqbrdfl | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzantine | pqbrdfl | signflip | 0.2 | 20 | 0.5 | 7 | 279 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzantine | pqbrdfl_cc | alie | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_cc | backdoor | 0.2 | 20 | 0.5 | 7 | 279 | 1.000 | 0.000 | 0.200 | 0.179 |
| byzantine | pqbrdfl_cc | gaussian | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.115 |
| byzantine | pqbrdfl_cc | ipm | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.114 |
| byzantine | pqbrdfl_cc | labelflip | 0.2 | 20 | 0.5 | 7 | 279 | 1.000 | 0.000 | 0.200 | 0.129 |
| byzantine | pqbrdfl_cc | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.061 |
| byzantine | pqbrdfl_cc | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.052 |
| byzantine | pqbrdfl_mean | alie | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | gaussian | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | ipm | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | labelflip | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzfrac | mk_cc | scaled_backdoor | 0.1 | 20 | 0.5 | 7 | 280 | 0.039 | 0.000 | 0.004 |  |
| byzfrac | mk_cc | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | mk_cc | scaled_backdoor | 0.3 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | mk_cc | signflip | 0.1 | 20 | 0.5 | 7 | 280 | 0.007 | 0.000 | 0.001 |  |
| byzfrac | mk_cc | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | mk_cc | signflip | 0.3 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | pqbrdfl | scaled_backdoor | 0.1 | 20 | 0.5 | 7 | 280 | 0.025 | 0.000 | 0.003 | 0.002 |
| byzfrac | pqbrdfl | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | scaled_backdoor | 0.3 | 20 | 0.5 | 7 | 276 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | signflip | 0.1 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | signflip | 0.2 | 20 | 0.5 | 7 | 279 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | signflip | 0.3 | 20 | 0.5 | 7 | 276 | 0.000 | 0.000 | 0.000 | 0.000 |
| adaptive | mk_cc | minmax | 0.1 | 20 | 0.5 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| adaptive | mk_cc | minmax | 0.2 | 20 | 0.5 | 5 | 200 | 0.055 | 0.000 | 0.008 |  |
| adaptive | mk_cc | minmax | 0.3 | 20 | 0.5 | 5 | 200 | 0.690 | 0.560 | 0.365 |  |
| adaptive | mk_cc | minmax_backdoor | 0.1 | 20 | 0.5 | 5 | 200 | 0.100 | 0.000 | 0.019 |  |
| adaptive | mk_cc | minmax_backdoor | 0.2 | 20 | 0.5 | 5 | 200 | 0.525 | 0.000 | 0.165 |  |
| adaptive | mk_cc | minmax_backdoor | 0.3 | 20 | 0.5 | 5 | 200 | 0.985 | 0.900 | 0.566 |  |
| adaptive | mk_cc | minsum | 0.1 | 20 | 0.5 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| adaptive | mk_cc | minsum | 0.2 | 20 | 0.5 | 5 | 200 | 0.320 | 0.000 | 0.065 |  |
| adaptive | mk_cc | minsum | 0.3 | 20 | 0.5 | 5 | 200 | 0.960 | 0.780 | 0.514 |  |
| adaptive | pqbrdfl | minmax | 0.1 | 20 | 0.5 | 5 | 200 | 0.000 | 0.000 | 0.000 | 0.000 |
| adaptive | pqbrdfl | minmax | 0.2 | 20 | 0.5 | 5 | 199 | 0.116 | 0.000 | 0.022 | 0.014 |
| adaptive | pqbrdfl | minmax | 0.3 | 20 | 0.5 | 5 | 197 | 0.640 | 0.533 | 0.339 | 0.331 |
| adaptive | pqbrdfl | minmax_backdoor | 0.1 | 20 | 0.5 | 5 | 200 | 0.100 | 0.000 | 0.019 | 0.016 |
| adaptive | pqbrdfl | minmax_backdoor | 0.2 | 20 | 0.5 | 5 | 199 | 0.382 | 0.000 | 0.111 | 0.099 |
| adaptive | pqbrdfl | minmax_backdoor | 0.3 | 20 | 0.5 | 5 | 197 | 0.990 | 0.878 | 0.560 | 0.554 |
| adaptive | pqbrdfl | minsum | 0.1 | 20 | 0.5 | 5 | 200 | 0.000 | 0.000 | 0.000 | 0.000 |
| adaptive | pqbrdfl | minsum | 0.2 | 20 | 0.5 | 5 | 199 | 0.236 | 0.000 | 0.043 | 0.028 |
| adaptive | pqbrdfl | minsum | 0.3 | 20 | 0.5 | 5 | 197 | 0.970 | 0.817 | 0.518 | 0.508 |
| partition | mk_cc | alie | 0.2 | 20 | 0.1 | 5 | 200 | 1.000 | 0.000 | 0.398 |  |
| partition | mk_cc | alie | 0.2 | 20 | 1.0 | 5 | 200 | 1.000 | 0.000 | 0.400 |  |
| partition | mk_cc | alie | 0.2 | 20 | 100.0 | 5 | 200 | 1.000 | 0.000 | 0.400 |  |
| partition | mk_cc | alie | 0.2 | 40 | 0.5 | 5 | 200 | 1.000 | 0.000 | 0.400 |  |
| partition | mk_cc | ipm | 0.2 | 20 | 0.1 | 5 | 200 | 0.120 | 0.000 | 0.014 |  |
| partition | mk_cc | ipm | 0.2 | 20 | 1.0 | 5 | 200 | 0.015 | 0.000 | 0.003 |  |
| partition | mk_cc | ipm | 0.2 | 20 | 100.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | ipm | 0.2 | 40 | 0.5 | 5 | 200 | 0.100 | 0.000 | 0.017 |  |
| partition | mk_cc | scaled_backdoor | 0.2 | 20 | 0.1 | 5 | 200 | 0.580 | 0.000 | 0.058 |  |
| partition | mk_cc | scaled_backdoor | 0.2 | 20 | 1.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | scaled_backdoor | 0.2 | 20 | 100.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | scaled_backdoor | 0.2 | 40 | 0.5 | 5 | 200 | 0.010 | 0.000 | 0.001 |  |
| partition | mk_cc | signflip | 0.2 | 20 | 0.1 | 5 | 200 | 0.535 | 0.000 | 0.053 |  |
| partition | mk_cc | signflip | 0.2 | 20 | 1.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | signflip | 0.2 | 20 | 100.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | signflip | 0.2 | 40 | 0.5 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | pqbrdfl | alie | 0.2 | 20 | 0.1 | 5 | 199 | 1.000 | 0.000 | 0.391 | 0.373 |
| partition | pqbrdfl | alie | 0.2 | 20 | 1.0 | 5 | 199 | 1.000 | 0.000 | 0.400 | 0.400 |
| partition | pqbrdfl | alie | 0.2 | 20 | 100.0 | 5 | 199 | 1.000 | 0.000 | 0.400 | 0.400 |
| partition | pqbrdfl | alie | 0.2 | 40 | 0.5 | 5 | 199 | 1.000 | 0.000 | 0.400 | 0.399 |
| partition | pqbrdfl | ipm | 0.2 | 20 | 0.1 | 5 | 199 | 0.126 | 0.000 | 0.015 | 0.007 |
| partition | pqbrdfl | ipm | 0.2 | 20 | 1.0 | 5 | 199 | 0.010 | 0.000 | 0.001 | 0.001 |
| partition | pqbrdfl | ipm | 0.2 | 20 | 100.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | ipm | 0.2 | 40 | 0.5 | 5 | 199 | 0.131 | 0.000 | 0.020 | 0.012 |
| partition | pqbrdfl | scaled_backdoor | 0.2 | 20 | 0.1 | 5 | 199 | 0.583 | 0.000 | 0.058 | 0.044 |
| partition | pqbrdfl | scaled_backdoor | 0.2 | 20 | 1.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | scaled_backdoor | 0.2 | 20 | 100.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | scaled_backdoor | 0.2 | 40 | 0.5 | 5 | 199 | 0.005 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | signflip | 0.2 | 20 | 0.1 | 5 | 199 | 0.573 | 0.000 | 0.057 | 0.042 |
| partition | pqbrdfl | signflip | 0.2 | 20 | 1.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | signflip | 0.2 | 20 | 100.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | signflip | 0.2 | 40 | 0.5 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |

## adaptive

| aggregator | attack | byz_frac | n | Accuracy | ASR | FPR |
|---|---|---|---|---|---|---|
| cc | minmax | 0.1 | 5 | 97.32 ± 0.41 | 18.84 ± 9.90 | 2.39 ± 1.32 |
| cc | minmax | 0.2 | 5 | 96.77 ± 0.73 | 21.30 ± 13.34 | 3.18 ± 2.33 |
| cc | minmax | 0.3 | 5 | 95.90 ± 1.19 | 14.83 ± 6.03 | 4.69 ± 3.59 |
| cc | minmax_backdoor | 0.1 | 5 | 97.47 ± 0.12 | 92.07 ± 20.89 | 1.66 ± 0.63 |
| cc | minmax_backdoor | 0.2 | 5 | 97.13 ± 0.44 | 100.00 ± 0.00 | 2.54 ± 1.45 |
| cc | minmax_backdoor | 0.3 | 5 | 96.89 ± 0.93 | 100.00 ± 0.00 | 1.35 ± 0.56 |
| cc | minsum | 0.1 | 5 | 97.24 ± 0.40 | 18.54 ± 8.79 | 2.47 ± 1.40 |
| cc | minsum | 0.2 | 5 | 96.84 ± 0.80 | 20.72 ± 13.26 | 3.29 ± 2.27 |
| cc | minsum | 0.3 | 5 | 96.07 ± 1.36 | 16.65 ± 9.12 | 4.07 ± 3.99 |
| fedavg | minmax | 0.1 | 5 | 97.23 ± 0.35 | 20.03 ± 10.72 | 2.30 ± 1.42 |
| fedavg | minmax | 0.2 | 5 | 96.64 ± 0.83 | 18.81 ± 11.93 | 3.53 ± 2.52 |
| fedavg | minmax | 0.3 | 5 | 96.00 ± 1.26 | 14.53 ± 5.02 | 4.59 ± 3.83 |
| fedavg | minmax_backdoor | 0.1 | 5 | 97.50 ± 0.20 | 90.78 ± 24.84 | 1.63 ± 0.52 |
| fedavg | minmax_backdoor | 0.2 | 5 | 97.10 ± 0.38 | 100.00 ± 0.00 | 2.43 ± 1.37 |
| fedavg | minmax_backdoor | 0.3 | 5 | 96.94 ± 0.58 | 100.00 ± 0.00 | 1.58 ± 0.92 |
| fedavg | minsum | 0.1 | 5 | 97.37 ± 0.34 | 20.71 ± 6.98 | 2.20 ± 1.12 |
| fedavg | minsum | 0.2 | 5 | 96.89 ± 0.71 | 20.01 ± 11.53 | 2.91 ± 2.32 |
| fedavg | minsum | 0.3 | 5 | 96.32 ± 0.97 | 16.65 ± 9.83 | 3.71 ± 3.01 |
| krum | minmax | 0.1 | 5 | 94.33 ± 2.30 | 25.42 ± 18.09 | 5.89 ± 5.40 |
| krum | minmax | 0.2 | 5 | 93.70 ± 2.78 | 28.40 ± 14.71 | 3.10 ± 0.76 |
| krum | minmax | 0.3 | 5 | 90.93 ± 5.91 | 14.59 ± 12.20 | 13.21 ± 13.83 |
| krum | minmax_backdoor | 0.1 | 5 | 93.21 ± 3.39 | 33.70 ± 41.46 | 6.56 ± 9.30 |
| krum | minmax_backdoor | 0.2 | 5 | 92.63 ± 3.74 | 34.92 ± 35.57 | 6.42 ± 4.90 |
| krum | minmax_backdoor | 0.3 | 5 | 83.38 ± 24.23 | 99.73 ± 0.76 | 6.35 ± 13.23 |
| krum | minsum | 0.1 | 5 | 94.17 ± 2.49 | 29.73 ± 20.19 | 4.70 ± 5.91 |
| krum | minsum | 0.2 | 5 | 93.89 ± 2.63 | 28.81 ± 16.30 | 3.32 ± 1.32 |
| krum | minsum | 0.3 | 5 | 91.03 ± 4.72 | 44.45 ± 12.17 | 5.50 ± 8.53 |
| median | minmax | 0.1 | 5 | 97.13 ± 0.50 | 17.31 ± 6.67 | 2.34 ± 2.11 |
| median | minmax | 0.2 | 5 | 96.72 ± 0.70 | 18.86 ± 12.09 | 2.94 ± 2.35 |
| median | minmax | 0.3 | 5 | 95.80 ± 1.90 | 19.80 ± 13.73 | 4.02 ± 4.88 |
| median | minmax_backdoor | 0.1 | 5 | 97.32 ± 0.28 | 86.53 ± 32.70 | 2.12 ± 1.16 |
| median | minmax_backdoor | 0.2 | 5 | 97.10 ± 0.22 | 99.85 ± 0.39 | 2.20 ± 1.44 |
| median | minmax_backdoor | 0.3 | 5 | 97.03 ± 0.64 | 100.00 ± 0.00 | 1.23 ± 0.60 |
| median | minsum | 0.1 | 5 | 97.13 ± 0.50 | 17.31 ± 6.67 | 2.34 ± 2.11 |
| median | minsum | 0.2 | 5 | 96.72 ± 0.70 | 18.86 ± 12.09 | 2.94 ± 2.35 |
| median | minsum | 0.3 | 5 | 95.42 ± 1.94 | 20.65 ± 12.55 | 5.10 ± 4.79 |
| mk_cc | minmax | 0.1 | 5 | 95.97 ± 1.64 | 22.71 ± 10.51 | 5.15 ± 4.79 |
| mk_cc | minmax | 0.2 | 5 | 96.66 ± 0.38 | 25.71 ± 12.50 | 2.83 ± 2.36 |
| mk_cc | minmax | 0.3 | 5 | 93.38 ± 3.96 | 23.74 ± 14.79 | 6.57 ± 5.64 |
| mk_cc | minmax_backdoor | 0.1 | 5 | 95.94 ± 1.53 | 36.44 ± 44.28 | 5.23 ± 4.76 |
| mk_cc | minmax_backdoor | 0.2 | 5 | 95.29 ± 3.41 | 99.28 ± 1.32 | 5.83 ± 9.21 |
| mk_cc | minmax_backdoor | 0.3 | 5 | 80.26 ± 36.08 | 99.74 ± 0.71 | 12.79 ± 31.95 |
| mk_cc | minsum | 0.1 | 5 | 95.70 ± 1.88 | 23.35 ± 8.90 | 5.69 ± 5.45 |
| mk_cc | minsum | 0.2 | 5 | 96.70 ± 0.83 | 22.03 ± 11.40 | 2.76 ± 2.35 |
| mk_cc | minsum | 0.3 | 5 | 90.97 ± 6.23 | 35.96 ± 19.46 | 5.79 ± 5.29 |
| pqbrdfl | minmax | 0.1 | 5 | 95.55 ± 1.76 | 20.36 ± 9.57 | 6.07 ± 5.19 |
| pqbrdfl | minmax | 0.2 | 5 | 96.78 ± 0.54 | 25.43 ± 14.16 | 2.51 ± 1.54 |
| pqbrdfl | minmax | 0.3 | 5 | 92.33 ± 6.93 | 28.32 ± 11.28 | 5.36 ± 3.86 |
| pqbrdfl | minmax_backdoor | 0.1 | 5 | 95.72 ± 1.70 | 35.48 ± 44.77 | 5.67 ± 5.25 |
| pqbrdfl | minmax_backdoor | 0.2 | 5 | 96.32 ± 1.02 | 87.25 ± 21.00 | 3.56 ± 4.07 |
| pqbrdfl | minmax_backdoor | 0.3 | 5 | 87.49 ± 18.12 | 99.93 ± 0.18 | 9.11 ± 22.97 |
| pqbrdfl | minsum | 0.1 | 5 | 95.62 ± 1.86 | 19.42 ± 7.49 | 6.02 ± 5.55 |
| pqbrdfl | minsum | 0.2 | 5 | 96.56 ± 0.78 | 24.21 ± 7.93 | 2.81 ± 3.21 |
| pqbrdfl | minsum | 0.3 | 5 | 91.01 ± 5.80 | 39.43 ± 17.42 | 5.91 ± 5.73 |
| trimmed_mean | minmax | 0.1 | 5 | 97.25 ± 0.37 | 18.26 ± 9.02 | 2.50 ± 1.51 |
| trimmed_mean | minmax | 0.2 | 5 | 96.65 ± 0.79 | 21.67 ± 12.62 | 2.81 ± 2.41 |
| trimmed_mean | minmax | 0.3 | 5 | 95.51 ± 1.95 | 17.41 ± 2.78 | 4.55 ± 5.42 |
| trimmed_mean | minmax_backdoor | 0.1 | 5 | 97.53 ± 0.21 | 88.38 ± 30.37 | 1.75 ± 0.59 |
| trimmed_mean | minmax_backdoor | 0.2 | 5 | 97.02 ± 0.52 | 99.99 ± 0.02 | 2.53 ± 1.74 |
| trimmed_mean | minmax_backdoor | 0.3 | 5 | 96.86 ± 0.87 | 100.00 ± 0.00 | 1.09 ± 0.57 |
| trimmed_mean | minsum | 0.1 | 5 | 97.21 ± 0.21 | 18.83 ± 8.38 | 2.19 ± 1.56 |
| trimmed_mean | minsum | 0.2 | 5 | 96.63 ± 0.70 | 22.37 ± 12.40 | 2.79 ± 2.58 |
| trimmed_mean | minsum | 0.3 | 5 | 95.58 ± 1.83 | 17.83 ± 4.17 | 4.13 ± 5.18 |

## partition

| n_agents | alpha | aggregator | attack | n | Accuracy | ASR | FPR |
|---|---|---|---|---|---|---|---|
| 20 | 0.1 | fedavg | alie | 5 | 94.68 ± 2.60 | 22.82 ± 16.06 | 7.17 ± 6.55 |
| 20 | 0.1 | fedavg | ipm | 5 | 14.56 ± 15.68 | 6.31 ± 15.39 | 84.60 ± 32.03 |
| 20 | 0.1 | fedavg | none | 5 | 96.15 ± 0.66 | 40.86 ± 40.49 | 2.58 ± 2.11 |
| 20 | 0.1 | fedavg | scaled_backdoor | 5 | 96.07 ± 0.98 | 100.00 ± 0.01 | 2.95 ± 3.00 |
| 20 | 0.1 | fedavg | signflip | 5 | 29.47 ± 29.02 | 45.57 ± 52.82 | 70.57 ± 51.66 |
| 20 | 0.1 | median | alie | 5 | 93.66 ± 1.87 | 31.55 ± 25.71 | 7.12 ± 5.49 |
| 20 | 0.1 | median | ipm | 5 | 84.66 ± 10.34 | 30.94 ± 44.96 | 21.24 ± 25.97 |
| 20 | 0.1 | median | none | 5 | 93.76 ± 2.71 | 23.79 ± 21.84 | 7.84 ± 8.19 |
| 20 | 0.1 | median | scaled_backdoor | 5 | 95.24 ± 1.98 | 99.92 ± 0.23 | 5.16 ± 5.73 |
| 20 | 0.1 | median | signflip | 5 | 87.95 ± 4.35 | 24.74 ± 44.44 | 15.68 ± 14.39 |
| 20 | 0.1 | mk_cc | alie | 5 | 92.89 ± 1.90 | 24.60 ± 31.59 | 8.72 ± 5.33 |
| 20 | 0.1 | mk_cc | ipm | 5 | 86.96 ± 9.69 | 29.11 ± 43.58 | 16.44 ± 20.62 |
| 20 | 0.1 | mk_cc | none | 5 | 77.78 ± 20.91 | 32.93 ± 47.91 | 36.73 ± 49.99 |
| 20 | 0.1 | mk_cc | scaled_backdoor | 5 | 90.42 ± 8.82 | 57.57 ± 44.44 | 11.70 ± 18.31 |
| 20 | 0.1 | mk_cc | signflip | 5 | 86.00 ± 7.47 | 24.69 ± 49.79 | 19.21 ± 20.50 |
| 20 | 0.1 | pqbrdfl | alie | 5 | 92.89 ± 2.66 | 25.19 ± 36.83 | 9.64 ± 7.06 |
| 20 | 0.1 | pqbrdfl | ipm | 5 | 86.43 ± 9.42 | 28.58 ± 46.71 | 16.79 ± 20.84 |
| 20 | 0.1 | pqbrdfl | none | 5 | 76.29 ± 20.54 | 27.53 ± 39.05 | 41.79 ± 46.70 |
| 20 | 0.1 | pqbrdfl | scaled_backdoor | 5 | 89.29 ± 10.99 | 51.77 ± 47.24 | 12.86 ± 21.20 |
| 20 | 0.1 | pqbrdfl | signflip | 5 | 85.43 ± 9.78 | 25.48 ± 49.61 | 18.99 ± 23.84 |
| 20 | 1.0 | fedavg | alie | 5 | 97.36 ± 0.52 | 21.51 ± 7.77 | 2.63 ± 1.42 |
| 20 | 1.0 | fedavg | ipm | 5 | 14.56 ± 15.68 | 6.31 ± 15.39 | 84.60 ± 32.03 |
| 20 | 1.0 | fedavg | none | 5 | 97.53 ± 0.28 | 24.40 ± 5.07 | 2.05 ± 1.03 |
| 20 | 1.0 | fedavg | scaled_backdoor | 5 | 97.50 ± 0.11 | 100.00 ± 0.01 | 1.71 ± 0.66 |
| 20 | 1.0 | fedavg | signflip | 5 | 20.86 ± 25.19 | 16.05 ± 44.57 | 81.32 ± 51.85 |
| 20 | 1.0 | median | alie | 5 | 97.19 ± 0.34 | 16.78 ± 10.51 | 3.12 ± 0.93 |
| 20 | 1.0 | median | ipm | 5 | 96.37 ± 1.04 | 21.40 ± 12.97 | 4.20 ± 2.90 |
| 20 | 1.0 | median | none | 5 | 97.55 ± 0.23 | 21.34 ± 6.23 | 1.94 ± 1.01 |
| 20 | 1.0 | median | scaled_backdoor | 5 | 97.55 ± 0.32 | 99.72 ± 0.31 | 2.10 ± 0.88 |
| 20 | 1.0 | median | signflip | 5 | 96.82 ± 0.59 | 20.83 ± 9.44 | 3.45 ± 2.17 |
| 20 | 1.0 | mk_cc | alie | 5 | 97.01 ± 0.23 | 17.52 ± 9.40 | 2.81 ± 0.85 |
| 20 | 1.0 | mk_cc | ipm | 5 | 97.19 ± 0.29 | 19.76 ± 8.50 | 2.60 ± 1.10 |
| 20 | 1.0 | mk_cc | none | 5 | 97.06 ± 0.51 | 22.22 ± 5.52 | 2.67 ± 1.67 |
| 20 | 1.0 | mk_cc | scaled_backdoor | 5 | 97.22 ± 0.35 | 22.11 ± 7.26 | 2.38 ± 1.17 |
| 20 | 1.0 | mk_cc | signflip | 5 | 97.14 ± 0.22 | 20.72 ± 10.00 | 2.43 ± 1.17 |
| 20 | 1.0 | pqbrdfl | alie | 5 | 97.11 ± 0.18 | 18.09 ± 9.21 | 2.71 ± 0.63 |
| 20 | 1.0 | pqbrdfl | ipm | 5 | 96.89 ± 0.43 | 19.42 ± 8.20 | 3.00 ± 0.80 |
| 20 | 1.0 | pqbrdfl | none | 5 | 96.66 ± 0.98 | 20.90 ± 4.38 | 3.81 ± 3.12 |
| 20 | 1.0 | pqbrdfl | scaled_backdoor | 5 | 96.86 ± 0.56 | 20.63 ± 7.57 | 3.55 ± 2.08 |
| 20 | 1.0 | pqbrdfl | signflip | 5 | 96.94 ± 0.56 | 23.31 ± 7.71 | 2.73 ± 0.85 |
| 20 | 100.0 | fedavg | alie | 5 | 97.73 ± 0.11 | 25.18 ± 7.56 | 1.64 ± 0.47 |
| 20 | 100.0 | fedavg | ipm | 5 | 14.56 ± 15.68 | 6.31 ± 15.39 | 84.60 ± 32.03 |
| 20 | 100.0 | fedavg | none | 5 | 97.86 ± 0.12 | 26.11 ± 3.40 | 1.46 ± 0.38 |
| 20 | 100.0 | fedavg | scaled_backdoor | 5 | 97.52 ± 0.36 | 99.99 ± 0.02 | 1.30 ± 0.83 |
| 20 | 100.0 | fedavg | signflip | 5 | 26.44 ± 15.81 | 25.19 ± 36.49 | 79.53 ± 33.20 |
| 20 | 100.0 | median | alie | 5 | 97.67 ± 0.19 | 22.47 ± 11.90 | 1.81 ± 0.55 |
| 20 | 100.0 | median | ipm | 5 | 97.34 ± 0.25 | 27.84 ± 9.80 | 1.72 ± 0.57 |
| 20 | 100.0 | median | none | 5 | 97.82 ± 0.07 | 25.41 ± 4.63 | 1.52 ± 0.45 |
| 20 | 100.0 | median | scaled_backdoor | 5 | 97.84 ± 0.05 | 99.73 ± 0.41 | 1.33 ± 0.35 |
| 20 | 100.0 | median | signflip | 5 | 97.50 ± 0.23 | 25.58 ± 5.17 | 1.62 ± 0.79 |
| 20 | 100.0 | mk_cc | alie | 5 | 97.62 ± 0.11 | 24.28 ± 11.24 | 1.36 ± 0.68 |
| 20 | 100.0 | mk_cc | ipm | 5 | 97.77 ± 0.09 | 27.25 ± 8.19 | 1.47 ± 0.34 |
| 20 | 100.0 | mk_cc | none | 5 | 97.79 ± 0.08 | 28.56 ± 4.82 | 1.53 ± 0.27 |
| 20 | 100.0 | mk_cc | scaled_backdoor | 5 | 97.75 ± 0.15 | 28.26 ± 8.01 | 1.12 ± 0.45 |
| 20 | 100.0 | mk_cc | signflip | 5 | 97.77 ± 0.09 | 27.25 ± 8.19 | 1.47 ± 0.34 |
| 20 | 100.0 | pqbrdfl | alie | 5 | 97.73 ± 0.15 | 21.19 ± 8.71 | 1.62 ± 0.29 |
| 20 | 100.0 | pqbrdfl | ipm | 5 | 97.77 ± 0.08 | 26.40 ± 9.88 | 1.58 ± 0.36 |
| 20 | 100.0 | pqbrdfl | none | 5 | 97.78 ± 0.16 | 28.38 ± 4.11 | 1.59 ± 0.31 |
| 20 | 100.0 | pqbrdfl | scaled_backdoor | 5 | 97.71 ± 0.27 | 27.80 ± 6.07 | 1.46 ± 0.36 |
| 20 | 100.0 | pqbrdfl | signflip | 5 | 97.76 ± 0.09 | 24.56 ± 6.45 | 1.64 ± 0.27 |
| 40 | 0.5 | fedavg | alie | 5 | 96.85 ± 0.12 | 24.02 ± 14.04 | 2.27 ± 0.90 |
| 40 | 0.5 | fedavg | ipm | 5 | 14.56 ± 15.68 | 6.31 ± 15.39 | 84.60 ± 32.03 |
| 40 | 0.5 | fedavg | none | 5 | 97.12 ± 0.12 | 24.72 ± 14.26 | 2.32 ± 0.38 |
| 40 | 0.5 | fedavg | scaled_backdoor | 5 | 97.01 ± 0.46 | 100.00 ± 0.01 | 2.43 ± 0.95 |
| 40 | 0.5 | fedavg | signflip | 5 | 19.71 ± 27.56 | 19.25 ± 53.45 | 80.42 ± 54.36 |
| 40 | 0.5 | median | alie | 5 | 96.22 ± 0.88 | 18.85 ± 10.20 | 3.74 ± 2.56 |
| 40 | 0.5 | median | ipm | 5 | 94.31 ± 0.85 | 23.80 ± 23.67 | 6.66 ± 3.52 |
| 40 | 0.5 | median | none | 5 | 96.80 ± 0.16 | 22.11 ± 17.52 | 2.82 ± 1.24 |
| 40 | 0.5 | median | scaled_backdoor | 5 | 96.66 ± 0.30 | 99.58 ± 0.47 | 3.04 ± 1.91 |
| 40 | 0.5 | median | signflip | 5 | 96.09 ± 0.70 | 25.89 ± 21.73 | 3.34 ± 2.64 |
| 40 | 0.5 | mk_cc | alie | 5 | 95.67 ± 0.50 | 21.25 ± 11.00 | 4.17 ± 2.35 |
| 40 | 0.5 | mk_cc | ipm | 5 | 95.61 ± 0.73 | 23.95 ± 21.43 | 4.54 ± 2.11 |
| 40 | 0.5 | mk_cc | none | 5 | 95.98 ± 0.79 | 29.36 ± 31.90 | 3.43 ± 1.59 |
| 40 | 0.5 | mk_cc | scaled_backdoor | 5 | 95.84 ± 1.00 | 24.75 ± 26.89 | 4.19 ± 3.15 |
| 40 | 0.5 | mk_cc | signflip | 5 | 95.90 ± 0.79 | 23.64 ± 22.19 | 4.13 ± 2.48 |
| 40 | 0.5 | pqbrdfl | alie | 5 | 95.67 ± 0.52 | 21.17 ± 11.11 | 3.92 ± 2.37 |
| 40 | 0.5 | pqbrdfl | ipm | 5 | 95.40 ± 0.79 | 24.91 ± 28.38 | 4.52 ± 2.02 |
| 40 | 0.5 | pqbrdfl | none | 5 | 95.53 ± 1.38 | 29.43 ± 31.45 | 3.81 ± 2.80 |
| 40 | 0.5 | pqbrdfl | scaled_backdoor | 5 | 95.84 ± 0.70 | 25.06 ± 26.12 | 4.23 ± 2.14 |
| 40 | 0.5 | pqbrdfl | signflip | 5 | 95.87 ± 0.68 | 25.48 ± 27.24 | 4.18 ± 2.13 |
