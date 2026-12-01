# kanōn

*statistical learning · sparse rules · synthetic education*

Can a short rule dictionary capture a nonlinear relationship more accurately than a linear baseline? This pilot uses a fictional data-generating process with a known interaction. The rule thresholds are fixed in advance; LASSO selects coefficients on the training sample only.

| Model | Held-out RMSE |
|---|---:|
| Linear regression | 1.7337 |
| Sparse rule regression | 1.0105 |

![Pilot results semantically retained](../results/summary.svg)

The interaction was deliberately present in the simulation. This is not evidence of superiority on real educational data, nor a full implementation of PRE. It is a small introduction to rule-based statistical learning inspired by [Fokkema (2020)](https://doi.org/10.18637/jss.v092.i12).

Run: `pip install -r requirements.txt`, then `python run.py`. Outputs include held-out RMSE, coefficients and a plot. The data are fictional.

## Extended study · sampling variability

The pilot uses a single split. To investigate whether its findings recur, `study.py` runs 30 independently generated training samples at each of three sample sizes (90 paired fits). A fixed grid of nine interaction rules is specified before fitting and LASSO tuning uses five-fold CV within each training sample. Each replicate has a separately generated test set of 1,000 observations.

| Training n | Linear RMSE | Rule RMSE | Paired gain (mean ± SD) |
|---:|---:|---:|---:|
| 100 | 1.8133 | 1.0245 | 0.7888 ± 0.0470 |
| 300 | 1.7850 | 1.0171 | 0.7679 ± 0.0311 |
| 700 | 1.7778 | 1.0043 | 0.7736 ± 0.0242 |

![Extended study](../study_results/study.svg)

The true interaction was selected in every replicate. However, the dictionary includes the true thresholds by design, so the exercise cannot establish rule recovery superiority in unknown data. Selection frequencies are descriptive; they are not inferential probabilities. This is a restricted educational analogue of the sparsity principle in PRE, not a replacement for the tree-derived PRE method.

Run `python study.py` to reproduce the extended study. See `study_results/replicates.csv` and `study_results/selection_frequency.csv` for the complete results.


## Prediction rule ensembles in R

The [pre/](../pre/) directory contains a separate reproducibility pilot using Marjolein Fokkema's actual R implementation. It includes its own README, literature notes, test script and five-seed experiment on simulated educational data. The Python studies above are a distinct fixed-dictionary illustration; they do not implement PRE.

To reproduce the R pilot, install R and the CRAN package \`pre\`, then run:

```sh
cd pre
Rscript tests/test_metrics.R
Rscript run.R
```

The R workflow also runs in GitHub Actions. Numerical results should be interpreted only after a successful run.


## Reproducibility and verification

Run `python study.py` for the extended study and `python tests/test_reproducibility.py` for the regression checks. The tests regenerate both experiments in an isolated temporary directory and compare every committed numerical CSV against the new output (relative tolerance 1e-7, absolute tolerance 1e-9); they also check the expected replicate count and generated figures. Both checks passed locally with Python 3.12.14 and the pinned dependencies. CI repeats these checks in GitHub Actions.

The experiments are educational simulations; no claims of novel algorithms, publication, or real-world validity are made. Code and analysis were prepared with AI assistance and should be independently reviewed before academic use.


## Empirical study · real data

[Student Performance, UCI](https://doi.org/10.24432/C5TG7T), mathematics subset (395 records). Thirty random holdouts compare a mean baseline (RMSE 4.5726), linear model (4.3130), and fixed sparse-rule model (4.3174). Only study time, travel time and prior failures enter the model; earlier grades are excluded. The synthetic advantage did not reproduce here. This is an informative negative result; the fixed dictionary is not the R PRE implementation, the feature set is restricted, and test sets overlap. Not a student-screening system.

![Empirical study](../empirical_results/empirical.svg)

Reproduce with `python empirical.py` and `python tests/test_empirical.py`. The script retrieves the documented public mirror and verifies its normalized SHA-256 fingerprint; alternatively, pass the matching CSV path as the first argument and set DATA_FILE to that path when running the tests. Raw records are not included in this repository. Both empirical tests passed locally; for external datasets the verified local file was supplied. This is a literature-informed empirical project, not a claim of a previously unpublished method.
