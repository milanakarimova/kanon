# Prediction rule ensembles: a reproducibility study

A small undergraduate research project exploring whether interpretable models return similar rules when fitted repeatedly to synthetic educational data.

## Motivation

Prediction rule ensembles (PREs) combine rules extracted from trees with a sparse regression model. Fokkema and Strobl (2020) explain how this makes nonlinear models interpretable. However, a compact model is not necessarily a reproducible explanation.

Markovitch and Fokkema (2021) studied surrogate-based rule ensembling with an emphasis on accuracy and sparsity. Schroeder et al. (2024) found a trade-off between prediction and rule recovery under missing data. Raikovskaia et al. (2026) discuss interpretation drift under label noise. These studies motivate my interest in distinguishing predictive agreement from agreement between learned rules.

This repository is a preliminary educational experiment, not a claim of a novel algorithm or a published result. The initial scope is repeated fitting on synthetic data; structured label noise and semantic rule equivalence remain future research questions.

## Research question

When two PRE fits have similar predictive error, do their selected rules also agree?

## Experimental design

- Simulate a fictional student-score dataset with a known nonlinear association.
- Reserve a fixed, independent test sample.
- Fit a linear regression baseline and repeated PRE models using the same training data but different random seeds.
- Export test RMSE, MAE, the selected rule descriptions and exact rule-set Jaccard similarity.
- Record the R environment to make the experiment reproducible.

A rule is a model description, not a causal conclusion about students. Exact rule matching can underestimate agreement between nearly equivalent thresholds. This is a limitation of the current pilot, not a semantic stability metric.

## Run

Install R (4.1 or newer) and the package:

```r
install.packages("pre", repos = "https://cloud.r-project.org")
```

From the repository root:

```bash
Rscript tests/test_metrics.R
Rscript run.R
```

The script writes CSV files, a diagnostic plot and session information to `results/`. Results are generated locally rather than hard-coded. No empirical findings are claimed before execution.

## Files

| File | Purpose |
| --- | --- |
| `R/data.R` | Synthetic dataset generator |
| `R/metrics.R` | Evaluation helpers |
| `run.R` | Main pilot experiment |
| `tests/test_metrics.R` | Unit checks for evaluation |
| `docs/research-notes.md` | Literature and limitations |
| `results/` | Generated outputs (not committed) |

## References

1. Fokkema & Strobl (2020). *Fitting Prediction Rule Ensembles to Psychological Research Data*. [DOI](https://doi.org/10.1037/met0000256)
2. Markovitch & Fokkema (2021). *Improved prediction rule ensembling through model-based data generation*. [arXiv](https://arxiv.org/abs/2109.13672)
3. Schroeder et al. (2024). *Interpretable Prediction Rule Ensembles in the Presence of Missing Data*. [arXiv](https://arxiv.org/abs/2410.16187)
4. Raikovskaia et al. (2026). *Interpretation drift in explainable AI under label noise*. [DOI](https://doi.org/10.1038/s41598-026-37070-4)
5. Bénard et al. (2021). *Interpretable Random Forests via Rule Extraction*. [PMLR](https://proceedings.mlr.press/v130/benard21a.html)

PRE implementation: [marjoleinF/pre](https://github.com/marjoleinF/pre). This project is independent and is not affiliated with the authors or RC Trust.
