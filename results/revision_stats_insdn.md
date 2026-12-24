# Revision statistics: insdn

Values in %, mean ± 95% t-interval half-width over seeds.

## Paired: PQ-BRDFL minus baseline (same seeds)

| Attack | Metric | Baseline | n | PQ-BRDFL | Baseline | Diff (95% CI) | Wilcoxon p | Holm p |
|---|---|---|---|---|---|---|---|---|
| alie | accuracy | fedavg | 10 | 99.41 | 99.49 | -0.08 ± 0.05 | 0.00391 | 0.0234 |
| alie | accuracy | dfl_gossip | 10 | 99.41 | 99.44 | -0.03 ± 0.05 | 0.375 | 0.75 |
| alie | accuracy | median | 10 | 99.41 | 99.38 | 0.03 ± 0.06 | 0.16 | 0.641 |
| alie | accuracy | trimmed_mean | 10 | 99.41 | 99.46 | -0.04 ± 0.06 | 0.193 | 0.641 |
| alie | accuracy | krum | 10 | 99.41 | 99.31 | 0.10 ± 0.09 | 0.0742 | 0.371 |
| alie | accuracy | fltrust | 10 | 99.41 | 99.13 | 0.28 ± 0.09 | 0.00195 | 0.0156 |
| alie | accuracy | cc | 10 | 99.41 | 99.48 | -0.07 ± 0.05 | 0.00195 | 0.0156 |
| alie | accuracy | mk_cc | 10 | 99.41 | 99.44 | -0.02 ± 0.05 | 0.557 | 0.75 |
| backdoor | backdoor_asr | fedavg | 10 | 32.24 | 99.81 | -67.57 ± 33.74 | 0.00977 | 0.0781 |
| backdoor | backdoor_asr | dfl_gossip | 10 | 32.24 | 95.68 | -63.44 ± 33.78 | 0.0273 | 0.109 |
| backdoor | backdoor_asr | median | 10 | 32.24 | 99.75 | -67.51 ± 33.67 | 0.00977 | 0.0781 |
| backdoor | backdoor_asr | trimmed_mean | 10 | 32.24 | 99.86 | -67.63 ± 33.72 | 0.00977 | 0.0781 |
| backdoor | backdoor_asr | krum | 10 | 32.24 | 33.28 | -1.04 ± 27.76 | 0.275 | 0.826 |
| backdoor | backdoor_asr | fltrust | 10 | 32.24 | 50.87 | -18.63 ± 29.04 | 0.375 | 0.826 |
| backdoor | backdoor_asr | cc | 10 | 32.24 | 99.84 | -67.60 ± 33.73 | 0.00977 | 0.0781 |
| backdoor | backdoor_asr | mk_cc | 10 | 32.24 | 32.81 | -0.58 ± 1.96 | 1 | 1 |
| gaussian | accuracy | fedavg | 10 | 99.47 | 99.46 | 0.02 ± 0.05 | 0.492 | 1 |
| gaussian | accuracy | dfl_gossip | 10 | 99.47 | 99.40 | 0.07 ± 0.04 | 0.00391 | 0.0234 |
| gaussian | accuracy | median | 10 | 99.47 | 99.48 | -0.01 ± 0.02 | 0.426 | 1 |
| gaussian | accuracy | trimmed_mean | 10 | 99.47 | 99.48 | -0.01 ± 0.02 | 0.375 | 1 |
| gaussian | accuracy | krum | 10 | 99.47 | 98.02 | 1.46 ± 0.70 | 0.00195 | 0.0156 |
| gaussian | accuracy | fltrust | 10 | 99.47 | 99.06 | 0.42 ± 0.05 | 0.00195 | 0.0156 |
| gaussian | accuracy | cc | 10 | 99.47 | 99.48 | -0.01 ± 0.02 | 0.625 | 1 |
| gaussian | accuracy | mk_cc | 10 | 99.47 | 99.40 | 0.07 ± 0.14 | 0.426 | 1 |
| ipm | accuracy | fedavg | 10 | 99.40 | 15.84 | 83.56 ± 6.68 | 0.00195 | 0.0156 |
| ipm | accuracy | dfl_gossip | 10 | 99.40 | 36.36 | 63.04 ± 13.27 | 0.00195 | 0.0156 |
| ipm | accuracy | median | 10 | 99.40 | 99.28 | 0.13 ± 0.15 | 0.084 | 0.168 |
| ipm | accuracy | trimmed_mean | 10 | 99.40 | 99.18 | 0.22 ± 0.16 | 0.0488 | 0.146 |
| ipm | accuracy | krum | 10 | 99.40 | 98.39 | 1.01 ± 0.48 | 0.00195 | 0.0156 |
| ipm | accuracy | fltrust | 10 | 99.40 | 99.08 | 0.32 ± 0.14 | 0.00391 | 0.0195 |
| ipm | accuracy | cc | 10 | 99.40 | 99.19 | 0.21 ± 0.14 | 0.0273 | 0.109 |
| ipm | accuracy | mk_cc | 10 | 99.40 | 99.47 | -0.06 ± 0.13 | 0.322 | 0.322 |
| labelflip | accuracy | fedavg | 10 | 99.45 | 99.20 | 0.26 ± 0.06 | 0.00195 | 0.0156 |
| labelflip | accuracy | dfl_gossip | 10 | 99.45 | 99.22 | 0.24 ± 0.05 | 0.00195 | 0.0156 |
| labelflip | accuracy | median | 10 | 99.45 | 99.39 | 0.07 ± 0.05 | 0.0273 | 0.082 |
| labelflip | accuracy | trimmed_mean | 10 | 99.45 | 99.39 | 0.07 ± 0.03 | 0.00586 | 0.0234 |
| labelflip | accuracy | krum | 10 | 99.45 | 98.23 | 1.22 ± 0.46 | 0.00195 | 0.0156 |
| labelflip | accuracy | fltrust | 10 | 99.45 | 99.04 | 0.41 ± 0.05 | 0.00195 | 0.0156 |
| labelflip | accuracy | cc | 10 | 99.45 | 99.39 | 0.07 ± 0.06 | 0.0273 | 0.082 |
| labelflip | accuracy | mk_cc | 10 | 99.45 | 99.45 | 0.01 ± 0.03 | 0.375 | 0.375 |
| scaled_backdoor | backdoor_asr | fedavg | 10 | 0.50 | 99.98 | -99.47 ± 0.65 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | dfl_gossip | 10 | 0.50 | 97.88 | -97.38 ± 3.30 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | median | 10 | 0.50 | 99.89 | -99.39 ± 0.74 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | trimmed_mean | 10 | 0.50 | 99.94 | -99.44 ± 0.69 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | krum | 10 | 0.50 | 0.79 | -0.29 ± 0.48 | 0.322 | 0.645 |
| scaled_backdoor | backdoor_asr | fltrust | 10 | 0.50 | 50.87 | -50.37 ± 27.62 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | cc | 10 | 0.50 | 99.94 | -99.43 ± 0.67 | 0.00195 | 0.0156 |
| scaled_backdoor | backdoor_asr | mk_cc | 10 | 0.50 | 0.69 | -0.19 ± 0.32 | 0.375 | 0.645 |
| signflip | accuracy | fedavg | 10 | 99.41 | 54.07 | 45.34 ± 13.04 | 0.00195 | 0.0156 |
| signflip | accuracy | dfl_gossip | 10 | 99.41 | 10.23 | 89.18 ± 11.46 | 0.00195 | 0.0156 |
| signflip | accuracy | median | 10 | 99.41 | 99.37 | 0.04 ± 0.11 | 0.131 | 0.262 |
| signflip | accuracy | trimmed_mean | 10 | 99.41 | 99.30 | 0.11 ± 0.12 | 0.084 | 0.252 |
| signflip | accuracy | krum | 10 | 99.41 | 98.39 | 1.02 ± 0.45 | 0.00195 | 0.0156 |
| signflip | accuracy | fltrust | 10 | 99.41 | 99.04 | 0.38 ± 0.11 | 0.00195 | 0.0156 |
| signflip | accuracy | cc | 10 | 99.41 | 99.33 | 0.08 ± 0.09 | 0.0488 | 0.195 |
| signflip | accuracy | mk_cc | 10 | 99.41 | 99.47 | -0.05 ± 0.09 | 0.232 | 0.262 |

## Multi-Krum selection failures (per round)

| Exp | Aggregator | Attack | f/N | N | alpha | runs | rounds | any Byz. selected | Byz. majority | Byz. share | Byz. weight |
|---|---|---|---|---|---|---|---|---|---|---|---|
| byzantine | mk_cc | alie | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.400 |  |
| byzantine | mk_cc | backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.586 | 0.000 | 0.090 |  |
| byzantine | mk_cc | gaussian | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzantine | mk_cc | ipm | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzantine | mk_cc | labelflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.246 | 0.000 | 0.025 |  |
| byzantine | mk_cc | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.004 | 0.000 | 0.000 |  |
| byzantine | mk_cc | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzantine | pqbrdfl | alie | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.400 | 0.400 |
| byzantine | pqbrdfl | backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.579 | 0.000 | 0.094 | 0.093 |
| byzantine | pqbrdfl | gaussian | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzantine | pqbrdfl | ipm | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzantine | pqbrdfl | labelflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.225 | 0.000 | 0.023 | 0.022 |
| byzantine | pqbrdfl | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzantine | pqbrdfl | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzantine | pqbrdfl_cc | alie | 0.2 | 20 | 0.5 | 7 | 279 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_cc | backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.187 |
| byzantine | pqbrdfl_cc | gaussian | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.103 |
| byzantine | pqbrdfl_cc | ipm | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.099 |
| byzantine | pqbrdfl_cc | labelflip | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.119 |
| byzantine | pqbrdfl_cc | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.059 |
| byzantine | pqbrdfl_cc | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.051 |
| byzantine | pqbrdfl_mean | alie | 0.2 | 20 | 0.5 | 7 | 279 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | gaussian | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | ipm | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | labelflip | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 279 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzantine | pqbrdfl_mean | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 1.000 | 0.000 | 0.200 | 0.200 |
| byzfrac | mk_cc | scaled_backdoor | 0.1 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | mk_cc | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.004 | 0.000 | 0.000 |  |
| byzfrac | mk_cc | scaled_backdoor | 0.3 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | mk_cc | signflip | 0.1 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | mk_cc | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | mk_cc | signflip | 0.3 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 |  |
| byzfrac | pqbrdfl | scaled_backdoor | 0.1 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | scaled_backdoor | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | scaled_backdoor | 0.3 | 20 | 0.5 | 7 | 276 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | signflip | 0.1 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | signflip | 0.2 | 20 | 0.5 | 7 | 280 | 0.000 | 0.000 | 0.000 | 0.000 |
| byzfrac | pqbrdfl | signflip | 0.3 | 20 | 0.5 | 7 | 276 | 0.000 | 0.000 | 0.000 | 0.000 |
| adaptive | mk_cc | minmax | 0.1 | 20 | 0.5 | 5 | 200 | 0.010 | 0.000 | 0.002 |  |
| adaptive | mk_cc | minmax | 0.2 | 20 | 0.5 | 5 | 200 | 0.345 | 0.000 | 0.106 |  |
| adaptive | mk_cc | minmax | 0.3 | 20 | 0.5 | 5 | 200 | 0.950 | 0.840 | 0.526 |  |
| adaptive | mk_cc | minmax_backdoor | 0.1 | 20 | 0.5 | 5 | 200 | 0.030 | 0.000 | 0.006 |  |
| adaptive | mk_cc | minmax_backdoor | 0.2 | 20 | 0.5 | 5 | 200 | 0.485 | 0.000 | 0.172 |  |
| adaptive | mk_cc | minmax_backdoor | 0.3 | 20 | 0.5 | 5 | 200 | 0.995 | 0.985 | 0.592 |  |
| adaptive | mk_cc | minsum | 0.1 | 20 | 0.5 | 5 | 200 | 0.155 | 0.000 | 0.026 |  |
| adaptive | mk_cc | minsum | 0.2 | 20 | 0.5 | 5 | 200 | 0.795 | 0.000 | 0.286 |  |
| adaptive | mk_cc | minsum | 0.3 | 20 | 0.5 | 5 | 200 | 1.000 | 0.985 | 0.595 |  |
| adaptive | pqbrdfl | minmax | 0.1 | 20 | 0.5 | 5 | 200 | 0.005 | 0.000 | 0.001 | 0.000 |
| adaptive | pqbrdfl | minmax | 0.2 | 20 | 0.5 | 5 | 198 | 0.278 | 0.000 | 0.075 | 0.061 |
| adaptive | pqbrdfl | minmax | 0.3 | 20 | 0.5 | 5 | 197 | 0.944 | 0.797 | 0.515 | 0.511 |
| adaptive | pqbrdfl | minmax_backdoor | 0.1 | 20 | 0.5 | 5 | 200 | 0.015 | 0.000 | 0.003 | 0.002 |
| adaptive | pqbrdfl | minmax_backdoor | 0.2 | 20 | 0.5 | 5 | 199 | 0.487 | 0.000 | 0.167 | 0.155 |
| adaptive | pqbrdfl | minmax_backdoor | 0.3 | 20 | 0.5 | 5 | 197 | 1.000 | 0.990 | 0.597 | 0.597 |
| adaptive | pqbrdfl | minsum | 0.1 | 20 | 0.5 | 5 | 200 | 0.140 | 0.000 | 0.025 | 0.021 |
| adaptive | pqbrdfl | minsum | 0.2 | 20 | 0.5 | 5 | 199 | 0.799 | 0.000 | 0.285 | 0.272 |
| adaptive | pqbrdfl | minsum | 0.3 | 20 | 0.5 | 5 | 197 | 1.000 | 0.995 | 0.598 | 0.598 |
| partition | mk_cc | alie | 0.2 | 20 | 0.1 | 5 | 200 | 1.000 | 0.000 | 0.400 |  |
| partition | mk_cc | alie | 0.2 | 20 | 1.0 | 5 | 200 | 1.000 | 0.000 | 0.400 |  |
| partition | mk_cc | alie | 0.2 | 20 | 100.0 | 5 | 200 | 1.000 | 0.000 | 0.400 |  |
| partition | mk_cc | alie | 0.2 | 40 | 0.5 | 5 | 200 | 1.000 | 0.000 | 0.400 |  |
| partition | mk_cc | ipm | 0.2 | 20 | 0.1 | 5 | 200 | 0.055 | 0.000 | 0.007 |  |
| partition | mk_cc | ipm | 0.2 | 20 | 1.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | ipm | 0.2 | 20 | 100.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | ipm | 0.2 | 40 | 0.5 | 5 | 200 | 0.005 | 0.000 | 0.000 |  |
| partition | mk_cc | scaled_backdoor | 0.2 | 20 | 0.1 | 5 | 200 | 0.415 | 0.000 | 0.043 |  |
| partition | mk_cc | scaled_backdoor | 0.2 | 20 | 1.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | scaled_backdoor | 0.2 | 20 | 100.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | scaled_backdoor | 0.2 | 40 | 0.5 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | signflip | 0.2 | 20 | 0.1 | 5 | 200 | 0.280 | 0.000 | 0.028 |  |
| partition | mk_cc | signflip | 0.2 | 20 | 1.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | signflip | 0.2 | 20 | 100.0 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | mk_cc | signflip | 0.2 | 40 | 0.5 | 5 | 200 | 0.000 | 0.000 | 0.000 |  |
| partition | pqbrdfl | alie | 0.2 | 20 | 0.1 | 5 | 199 | 1.000 | 0.000 | 0.400 | 0.398 |
| partition | pqbrdfl | alie | 0.2 | 20 | 1.0 | 5 | 199 | 1.000 | 0.000 | 0.400 | 0.400 |
| partition | pqbrdfl | alie | 0.2 | 20 | 100.0 | 5 | 199 | 1.000 | 0.000 | 0.400 | 0.400 |
| partition | pqbrdfl | alie | 0.2 | 40 | 0.5 | 5 | 199 | 1.000 | 0.000 | 0.400 | 0.400 |
| partition | pqbrdfl | ipm | 0.2 | 20 | 0.1 | 5 | 199 | 0.045 | 0.000 | 0.007 | 0.004 |
| partition | pqbrdfl | ipm | 0.2 | 20 | 1.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | ipm | 0.2 | 20 | 100.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | ipm | 0.2 | 40 | 0.5 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | scaled_backdoor | 0.2 | 20 | 0.1 | 5 | 199 | 0.397 | 0.000 | 0.042 | 0.027 |
| partition | pqbrdfl | scaled_backdoor | 0.2 | 20 | 1.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | scaled_backdoor | 0.2 | 20 | 100.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | scaled_backdoor | 0.2 | 40 | 0.5 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | signflip | 0.2 | 20 | 0.1 | 5 | 199 | 0.327 | 0.000 | 0.033 | 0.021 |
| partition | pqbrdfl | signflip | 0.2 | 20 | 1.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | signflip | 0.2 | 20 | 100.0 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |
| partition | pqbrdfl | signflip | 0.2 | 40 | 0.5 | 5 | 199 | 0.000 | 0.000 | 0.000 | 0.000 |

## adaptive

| aggregator | attack | byz_frac | n | Accuracy | ASR | FPR |
|---|---|---|---|---|---|---|
| cc | minmax | 0.1 | 5 | 99.45 ± 0.08 | 0.03 ± 0.05 | 0.11 ± 0.03 |
| cc | minmax | 0.2 | 5 | 99.35 ± 0.07 | 0.25 ± 0.42 | 0.12 ± 0.03 |
| cc | minmax | 0.3 | 5 | 99.26 ± 0.15 | 1.46 ± 3.33 | 0.15 ± 0.04 |
| cc | minmax_backdoor | 0.1 | 5 | 99.47 ± 0.08 | 95.75 ± 6.03 | 0.10 ± 0.03 |
| cc | minmax_backdoor | 0.2 | 5 | 99.44 ± 0.10 | 99.99 ± 0.01 | 0.10 ± 0.04 |
| cc | minmax_backdoor | 0.3 | 5 | 99.30 ± 0.09 | 100.00 ± 0.00 | 0.12 ± 0.06 |
| cc | minsum | 0.1 | 5 | 99.46 ± 0.07 | 0.03 ± 0.03 | 0.10 ± 0.03 |
| cc | minsum | 0.2 | 5 | 99.39 ± 0.07 | 0.41 ± 0.87 | 0.12 ± 0.05 |
| cc | minsum | 0.3 | 5 | 99.33 ± 0.04 | 0.86 ± 1.88 | 0.15 ± 0.02 |
| fedavg | minmax | 0.1 | 5 | 99.45 ± 0.07 | 0.04 ± 0.05 | 0.11 ± 0.02 |
| fedavg | minmax | 0.2 | 5 | 99.36 ± 0.05 | 0.32 ± 0.62 | 0.13 ± 0.04 |
| fedavg | minmax | 0.3 | 5 | 99.26 ± 0.14 | 2.33 ± 5.61 | 0.15 ± 0.04 |
| fedavg | minmax_backdoor | 0.1 | 5 | 99.45 ± 0.09 | 98.15 ± 4.33 | 0.11 ± 0.04 |
| fedavg | minmax_backdoor | 0.2 | 5 | 99.41 ± 0.11 | 100.00 ± 0.00 | 0.12 ± 0.06 |
| fedavg | minmax_backdoor | 0.3 | 5 | 99.32 ± 0.09 | 100.00 ± 0.00 | 0.11 ± 0.06 |
| fedavg | minsum | 0.1 | 5 | 99.45 ± 0.08 | 0.03 ± 0.05 | 0.12 ± 0.03 |
| fedavg | minsum | 0.2 | 5 | 99.38 ± 0.06 | 0.33 ± 0.69 | 0.13 ± 0.04 |
| fedavg | minsum | 0.3 | 5 | 99.34 ± 0.04 | 0.15 ± 0.14 | 0.15 ± 0.04 |
| krum | minmax | 0.1 | 5 | 97.92 ± 1.08 | 0.12 ± 0.14 | 0.87 ± 1.06 |
| krum | minmax | 0.2 | 5 | 98.58 ± 0.19 | 0.32 ± 0.66 | 0.79 ± 0.72 |
| krum | minmax | 0.3 | 5 | 97.04 ± 1.36 | 0.64 ± 1.23 | 0.98 ± 1.17 |
| krum | minmax_backdoor | 0.1 | 5 | 97.66 ± 1.58 | 0.14 ± 0.18 | 0.86 ± 1.01 |
| krum | minmax_backdoor | 0.2 | 5 | 97.34 ± 1.75 | 0.22 ± 0.42 | 2.20 ± 3.56 |
| krum | minmax_backdoor | 0.3 | 5 | 97.79 ± 1.83 | 80.00 ± 55.51 | 0.35 ± 0.43 |
| krum | minsum | 0.1 | 5 | 97.61 ± 1.52 | 0.13 ± 0.16 | 1.49 ± 2.71 |
| krum | minsum | 0.2 | 5 | 98.15 ± 1.30 | 0.22 ± 0.26 | 0.80 ± 0.66 |
| krum | minsum | 0.3 | 5 | 93.27 ± 4.05 | 3.48 ± 6.52 | 3.65 ± 2.13 |
| median | minmax | 0.1 | 5 | 99.44 ± 0.12 | 0.04 ± 0.03 | 0.12 ± 0.03 |
| median | minmax | 0.2 | 5 | 99.32 ± 0.05 | 0.27 ± 0.38 | 0.15 ± 0.04 |
| median | minmax | 0.3 | 5 | 99.11 ± 0.19 | 1.22 ± 2.53 | 0.23 ± 0.12 |
| median | minmax_backdoor | 0.1 | 5 | 99.48 ± 0.07 | 85.17 ± 14.50 | 0.11 ± 0.04 |
| median | minmax_backdoor | 0.2 | 5 | 99.45 ± 0.07 | 99.98 ± 0.04 | 0.12 ± 0.03 |
| median | minmax_backdoor | 0.3 | 5 | 99.24 ± 0.10 | 100.00 ± 0.00 | 0.11 ± 0.06 |
| median | minsum | 0.1 | 5 | 99.44 ± 0.12 | 0.04 ± 0.03 | 0.12 ± 0.03 |
| median | minsum | 0.2 | 5 | 99.32 ± 0.05 | 0.27 ± 0.38 | 0.15 ± 0.04 |
| median | minsum | 0.3 | 5 | 99.11 ± 0.21 | 2.97 ± 4.55 | 0.24 ± 0.16 |
| mk_cc | minmax | 0.1 | 5 | 99.47 ± 0.05 | 0.02 ± 0.03 | 0.12 ± 0.04 |
| mk_cc | minmax | 0.2 | 5 | 99.41 ± 0.09 | 0.07 ± 0.08 | 0.17 ± 0.05 |
| mk_cc | minmax | 0.3 | 5 | 97.34 ± 2.15 | 6.47 ± 10.03 | 1.02 ± 0.57 |
| mk_cc | minmax_backdoor | 0.1 | 5 | 99.47 ± 0.07 | 0.04 ± 0.06 | 0.14 ± 0.06 |
| mk_cc | minmax_backdoor | 0.2 | 5 | 99.34 ± 0.22 | 76.78 ± 53.98 | 0.18 ± 0.06 |
| mk_cc | minmax_backdoor | 0.3 | 5 | 98.46 ± 0.78 | 100.00 ± 0.00 | 0.32 ± 0.44 |
| mk_cc | minsum | 0.1 | 5 | 99.46 ± 0.09 | 0.05 ± 0.09 | 0.13 ± 0.04 |
| mk_cc | minsum | 0.2 | 5 | 99.34 ± 0.12 | 0.38 ± 0.57 | 0.21 ± 0.09 |
| mk_cc | minsum | 0.3 | 5 | 96.90 ± 2.69 | 3.78 ± 5.73 | 1.35 ± 1.03 |
| pqbrdfl | minmax | 0.1 | 5 | 99.48 ± 0.10 | 0.03 ± 0.03 | 0.15 ± 0.05 |
| pqbrdfl | minmax | 0.2 | 5 | 99.42 ± 0.08 | 0.07 ± 0.10 | 0.21 ± 0.11 |
| pqbrdfl | minmax | 0.3 | 5 | 97.55 ± 1.49 | 4.22 ± 8.24 | 1.10 ± 1.23 |
| pqbrdfl | minmax_backdoor | 0.1 | 5 | 99.46 ± 0.08 | 0.04 ± 0.05 | 0.13 ± 0.02 |
| pqbrdfl | minmax_backdoor | 0.2 | 5 | 99.32 ± 0.18 | 68.27 ± 56.91 | 0.16 ± 0.11 |
| pqbrdfl | minmax_backdoor | 0.3 | 5 | 98.54 ± 0.76 | 100.00 ± 0.00 | 0.20 ± 0.16 |
| pqbrdfl | minsum | 0.1 | 5 | 99.49 ± 0.08 | 0.03 ± 0.03 | 0.15 ± 0.04 |
| pqbrdfl | minsum | 0.2 | 5 | 99.30 ± 0.11 | 0.19 ± 0.24 | 0.19 ± 0.08 |
| pqbrdfl | minsum | 0.3 | 5 | 97.09 ± 2.49 | 1.51 ± 2.83 | 1.50 ± 1.51 |
| trimmed_mean | minmax | 0.1 | 5 | 99.40 ± 0.08 | 0.03 ± 0.05 | 0.12 ± 0.03 |
| trimmed_mean | minmax | 0.2 | 5 | 99.34 ± 0.06 | 0.55 ± 0.78 | 0.15 ± 0.06 |
| trimmed_mean | minmax | 0.3 | 5 | 99.00 ± 0.14 | 1.09 ± 1.71 | 0.23 ± 0.08 |
| trimmed_mean | minmax_backdoor | 0.1 | 5 | 99.48 ± 0.07 | 94.37 ± 8.16 | 0.11 ± 0.03 |
| trimmed_mean | minmax_backdoor | 0.2 | 5 | 99.41 ± 0.06 | 100.00 ± 0.01 | 0.12 ± 0.05 |
| trimmed_mean | minmax_backdoor | 0.3 | 5 | 99.28 ± 0.11 | 100.00 ± 0.00 | 0.13 ± 0.06 |
| trimmed_mean | minsum | 0.1 | 5 | 99.41 ± 0.11 | 0.04 ± 0.06 | 0.12 ± 0.03 |
| trimmed_mean | minsum | 0.2 | 5 | 99.34 ± 0.06 | 0.52 ± 0.78 | 0.15 ± 0.06 |
| trimmed_mean | minsum | 0.3 | 5 | 99.03 ± 0.26 | 1.97 ± 4.47 | 0.22 ± 0.09 |

## partition

| n_agents | alpha | aggregator | attack | n | Accuracy | ASR | FPR |
|---|---|---|---|---|---|---|---|
| 20 | 0.1 | fedavg | alie | 5 | 98.73 ± 0.29 | 0.62 ± 0.91 | 0.13 ± 0.11 |
| 20 | 0.1 | fedavg | ipm | 5 | 15.19 ± 12.25 | 0.97 ± 2.46 | 91.78 ± 21.08 |
| 20 | 0.1 | fedavg | none | 5 | 99.00 ± 0.14 | 0.17 ± 0.19 | 0.13 ± 0.09 |
| 20 | 0.1 | fedavg | scaled_backdoor | 5 | 98.75 ± 0.55 | 99.98 ± 0.05 | 0.43 ± 0.67 |
| 20 | 0.1 | fedavg | signflip | 5 | 44.56 ± 15.97 | 45.28 ± 63.45 | 40.00 ± 68.01 |
| 20 | 0.1 | median | alie | 5 | 98.35 ± 0.43 | 0.54 ± 0.54 | 0.17 ± 0.14 |
| 20 | 0.1 | median | ipm | 5 | 96.89 ± 1.15 | 0.93 ± 0.86 | 0.51 ± 0.57 |
| 20 | 0.1 | median | none | 5 | 98.83 ± 0.43 | 0.10 ± 0.11 | 0.18 ± 0.10 |
| 20 | 0.1 | median | scaled_backdoor | 5 | 98.66 ± 0.39 | 100.00 ± 0.01 | 0.11 ± 0.04 |
| 20 | 0.1 | median | signflip | 5 | 97.28 ± 2.71 | 0.98 ± 1.36 | 0.21 ± 0.27 |
| 20 | 0.1 | mk_cc | alie | 5 | 97.99 ± 1.04 | 1.43 ± 1.61 | 0.27 ± 0.23 |
| 20 | 0.1 | mk_cc | ipm | 5 | 94.92 ± 7.06 | 3.10 ± 8.00 | 0.38 ± 0.45 |
| 20 | 0.1 | mk_cc | none | 5 | 97.52 ± 2.98 | 1.21 ± 2.13 | 0.32 ± 0.33 |
| 20 | 0.1 | mk_cc | scaled_backdoor | 5 | 95.15 ± 5.72 | 21.66 ± 29.13 | 0.49 ± 0.93 |
| 20 | 0.1 | mk_cc | signflip | 5 | 95.60 ± 4.58 | 1.29 ± 2.91 | 0.43 ± 0.75 |
| 20 | 0.1 | pqbrdfl | alie | 5 | 98.21 ± 0.73 | 1.25 ± 1.28 | 0.51 ± 0.78 |
| 20 | 0.1 | pqbrdfl | ipm | 5 | 95.55 ± 4.88 | 0.98 ± 1.24 | 0.29 ± 0.49 |
| 20 | 0.1 | pqbrdfl | none | 5 | 96.84 ± 4.82 | 1.90 ± 3.68 | 0.39 ± 0.32 |
| 20 | 0.1 | pqbrdfl | scaled_backdoor | 5 | 94.95 ± 4.77 | 17.70 ± 22.99 | 0.74 ± 1.75 |
| 20 | 0.1 | pqbrdfl | signflip | 5 | 92.57 ± 6.95 | 0.85 ± 1.40 | 0.61 ± 1.12 |
| 20 | 1.0 | fedavg | alie | 5 | 99.51 ± 0.05 | 0.04 ± 0.07 | 0.10 ± 0.02 |
| 20 | 1.0 | fedavg | ipm | 5 | 15.19 ± 12.25 | 0.97 ± 2.46 | 91.78 ± 21.08 |
| 20 | 1.0 | fedavg | none | 5 | 99.57 ± 0.04 | 0.03 ± 0.07 | 0.11 ± 0.01 |
| 20 | 1.0 | fedavg | scaled_backdoor | 5 | 99.46 ± 0.11 | 100.00 ± 0.00 | 0.09 ± 0.02 |
| 20 | 1.0 | fedavg | signflip | 5 | 52.97 ± 33.51 | 11.00 ± 26.85 | 44.03 ± 63.64 |
| 20 | 1.0 | median | alie | 5 | 99.45 ± 0.10 | 0.09 ± 0.16 | 0.14 ± 0.01 |
| 20 | 1.0 | median | ipm | 5 | 99.43 ± 0.04 | 0.17 ± 0.21 | 0.15 ± 0.08 |
| 20 | 1.0 | median | none | 5 | 99.58 ± 0.01 | 0.03 ± 0.04 | 0.10 ± 0.01 |
| 20 | 1.0 | median | scaled_backdoor | 5 | 99.53 ± 0.05 | 99.95 ± 0.06 | 0.09 ± 0.02 |
| 20 | 1.0 | median | signflip | 5 | 99.45 ± 0.06 | 0.05 ± 0.08 | 0.14 ± 0.09 |
| 20 | 1.0 | mk_cc | alie | 5 | 99.50 ± 0.08 | 0.04 ± 0.06 | 0.11 ± 0.04 |
| 20 | 1.0 | mk_cc | ipm | 5 | 99.52 ± 0.06 | 0.04 ± 0.08 | 0.11 ± 0.04 |
| 20 | 1.0 | mk_cc | none | 5 | 99.52 ± 0.10 | 0.02 ± 0.03 | 0.13 ± 0.05 |
| 20 | 1.0 | mk_cc | scaled_backdoor | 5 | 99.52 ± 0.06 | 0.06 ± 0.13 | 0.14 ± 0.05 |
| 20 | 1.0 | mk_cc | signflip | 5 | 99.52 ± 0.06 | 0.04 ± 0.08 | 0.11 ± 0.04 |
| 20 | 1.0 | pqbrdfl | alie | 5 | 99.48 ± 0.09 | 0.02 ± 0.02 | 0.12 ± 0.03 |
| 20 | 1.0 | pqbrdfl | ipm | 5 | 99.53 ± 0.04 | 0.06 ± 0.12 | 0.13 ± 0.05 |
| 20 | 1.0 | pqbrdfl | none | 5 | 99.56 ± 0.04 | 0.03 ± 0.03 | 0.13 ± 0.03 |
| 20 | 1.0 | pqbrdfl | scaled_backdoor | 5 | 99.51 ± 0.06 | 0.04 ± 0.10 | 0.12 ± 0.03 |
| 20 | 1.0 | pqbrdfl | signflip | 5 | 99.50 ± 0.07 | 0.10 ± 0.23 | 0.12 ± 0.06 |
| 20 | 100.0 | fedavg | alie | 5 | 99.58 ± 0.02 | 0.09 ± 0.16 | 0.10 ± 0.01 |
| 20 | 100.0 | fedavg | ipm | 5 | 15.19 ± 12.25 | 0.97 ± 2.46 | 91.78 ± 21.08 |
| 20 | 100.0 | fedavg | none | 5 | 99.58 ± 0.03 | 0.03 ± 0.04 | 0.09 ± 0.01 |
| 20 | 100.0 | fedavg | scaled_backdoor | 5 | 99.54 ± 0.03 | 99.99 ± 0.02 | 0.10 ± 0.04 |
| 20 | 100.0 | fedavg | signflip | 5 | 26.26 ± 10.50 | 3.06 ± 4.10 | 95.13 ± 7.66 |
| 20 | 100.0 | median | alie | 5 | 99.53 ± 0.07 | 0.08 ± 0.15 | 0.11 ± 0.02 |
| 20 | 100.0 | median | ipm | 5 | 99.49 ± 0.08 | 0.17 ± 0.29 | 0.11 ± 0.03 |
| 20 | 100.0 | median | none | 5 | 99.59 ± 0.01 | 0.04 ± 0.07 | 0.10 ± 0.02 |
| 20 | 100.0 | median | scaled_backdoor | 5 | 99.57 ± 0.05 | 99.85 ± 0.14 | 0.08 ± 0.01 |
| 20 | 100.0 | median | signflip | 5 | 99.54 ± 0.06 | 0.12 ± 0.23 | 0.12 ± 0.03 |
| 20 | 100.0 | mk_cc | alie | 5 | 99.54 ± 0.05 | 0.09 ± 0.14 | 0.10 ± 0.03 |
| 20 | 100.0 | mk_cc | ipm | 5 | 99.57 ± 0.05 | 0.10 ± 0.19 | 0.09 ± 0.01 |
| 20 | 100.0 | mk_cc | none | 5 | 99.57 ± 0.03 | 0.09 ± 0.15 | 0.11 ± 0.01 |
| 20 | 100.0 | mk_cc | scaled_backdoor | 5 | 99.55 ± 0.05 | 0.06 ± 0.11 | 0.11 ± 0.03 |
| 20 | 100.0 | mk_cc | signflip | 5 | 99.57 ± 0.05 | 0.10 ± 0.19 | 0.09 ± 0.01 |
| 20 | 100.0 | pqbrdfl | alie | 5 | 99.53 ± 0.06 | 0.06 ± 0.10 | 0.11 ± 0.01 |
| 20 | 100.0 | pqbrdfl | ipm | 5 | 99.56 ± 0.05 | 0.05 ± 0.09 | 0.11 ± 0.01 |
| 20 | 100.0 | pqbrdfl | none | 5 | 99.57 ± 0.05 | 0.06 ± 0.09 | 0.10 ± 0.01 |
| 20 | 100.0 | pqbrdfl | scaled_backdoor | 5 | 99.58 ± 0.02 | 0.10 ± 0.21 | 0.10 ± 0.01 |
| 20 | 100.0 | pqbrdfl | signflip | 5 | 99.56 ± 0.02 | 0.12 ± 0.27 | 0.10 ± 0.02 |
| 40 | 0.5 | fedavg | alie | 5 | 99.45 ± 0.11 | 0.03 ± 0.06 | 0.11 ± 0.04 |
| 40 | 0.5 | fedavg | ipm | 5 | 15.19 ± 12.25 | 0.97 ± 2.46 | 91.78 ± 21.08 |
| 40 | 0.5 | fedavg | none | 5 | 99.49 ± 0.08 | 0.04 ± 0.07 | 0.12 ± 0.03 |
| 40 | 0.5 | fedavg | scaled_backdoor | 5 | 99.45 ± 0.06 | 100.00 ± 0.00 | 0.08 ± 0.02 |
| 40 | 0.5 | fedavg | signflip | 5 | 25.08 ± 15.90 | 14.29 ± 39.67 | 80.21 ± 54.93 |
| 40 | 0.5 | median | alie | 5 | 99.32 ± 0.08 | 0.37 ± 0.40 | 0.11 ± 0.04 |
| 40 | 0.5 | median | ipm | 5 | 99.12 ± 0.12 | 0.14 ± 0.19 | 0.19 ± 0.06 |
| 40 | 0.5 | median | none | 5 | 99.50 ± 0.07 | 0.10 ± 0.24 | 0.10 ± 0.03 |
| 40 | 0.5 | median | scaled_backdoor | 5 | 99.47 ± 0.04 | 99.95 ± 0.06 | 0.09 ± 0.02 |
| 40 | 0.5 | median | signflip | 5 | 99.34 ± 0.12 | 0.05 ± 0.04 | 0.13 ± 0.04 |
| 40 | 0.5 | mk_cc | alie | 5 | 99.35 ± 0.08 | 0.09 ± 0.14 | 0.14 ± 0.04 |
| 40 | 0.5 | mk_cc | ipm | 5 | 99.44 ± 0.10 | 0.03 ± 0.04 | 0.14 ± 0.04 |
| 40 | 0.5 | mk_cc | none | 5 | 99.43 ± 0.12 | 0.11 ± 0.26 | 0.17 ± 0.09 |
| 40 | 0.5 | mk_cc | scaled_backdoor | 5 | 99.42 ± 0.10 | 0.04 ± 0.07 | 0.14 ± 0.05 |
| 40 | 0.5 | mk_cc | signflip | 5 | 99.44 ± 0.10 | 0.03 ± 0.04 | 0.13 ± 0.04 |
| 40 | 0.5 | pqbrdfl | alie | 5 | 99.31 ± 0.06 | 0.10 ± 0.15 | 0.16 ± 0.06 |
| 40 | 0.5 | pqbrdfl | ipm | 5 | 99.42 ± 0.11 | 0.04 ± 0.06 | 0.14 ± 0.06 |
| 40 | 0.5 | pqbrdfl | none | 5 | 99.36 ± 0.07 | 0.11 ± 0.26 | 0.19 ± 0.08 |
| 40 | 0.5 | pqbrdfl | scaled_backdoor | 5 | 99.41 ± 0.06 | 0.04 ± 0.04 | 0.13 ± 0.07 |
| 40 | 0.5 | pqbrdfl | signflip | 5 | 99.42 ± 0.10 | 0.02 ± 0.02 | 0.15 ± 0.06 |
