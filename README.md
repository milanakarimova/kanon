# kanōn

*statistical learning · sparse rules · synthetic education*

Can a short rule dictionary capture a nonlinear relationship more accurately than a linear baseline? This pilot uses a fictional data-generating process with a known interaction. The rule thresholds are fixed in advance; LASSO selects coefficients on the training sample only.

| Model | Held-out RMSE |
|---|---:|
| Linear regression | 1.7337 |
| Sparse rule regression | 1.0105 |

![Pilot results](results/summary.svg)

The interaction was deliberately present in the simulation. This is not evidence of superiority on real educational data, nor a full implementation of PRE. It is a small introduction to rule-based statistical learning inspired by [Fokkema (2020)](https://doi.org/10.18637/jss.v092.i12).

Run: `pip install -r requirements.txt`, then `python run.py`. Outputs include held-out RMSE, coefficients and a plot. The data are fictional.
