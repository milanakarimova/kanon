# kanōn

*sparse statistical learning · rule interpretability · empirical replication*

## Abstract

Can the advantage of an interpretable rule model survive the move from a known synthetic relationship to a real educational dataset? Kanōn studies that question with paired evaluation, sparse rule selection, and a separate reproducibility pilot using Fokkema's actual R PRE package.

## Research positioning and contribution

Fokkema & Strobl (2020) explain PRE as a framework for interpretable prediction. Bénard et al. (2021) explicitly study stability of learned rule lists, and Raikovskaia et al. (2026) show that label noise can change rule interpretations. Thus neither rule stability nor interpretation drift is a new research topic. The specific contribution here is a paired, reproducible synthetic-to-empirical comparison of a deliberately fixed rule dictionary, including negative findings and sensitivity to descriptive performance margins. A future research question is whether different rules have equivalent coverage, rather than identical text; this remains a proposal, not a completed experiment.

## Methodology

Synthetic: 30 independent simulated training samples at each of n=100, 300, 700, each with its own 1,000-observation test set. Empirical: 30 random holdouts of 395 mathematics records; fixed rule dictionary and five-fold LASSO CV on training only; G1/G2 excluded. The audit pivots by split before comparing models and varies the descriptive margin. It does not perform a formal equivalence or significance test.

## Results

| Study | Result |
|---|---|
| Synthetic, 90 paired fits | Mean rule RMSE 1.0043–1.0245 across the three sizes; true interaction was in the predefined dictionary |
| UCI Student Performance (395 records), 30 holdouts | Linear RMSE 4.3130; sparse-rule RMSE 4.3174 |
| Paired audit | Sparse lower on 14/30; linear lower on 16/30; 28/30 absolute differences at most 0.10 RMSE |
| Mean difference (linear minus sparse) | −0.00448 grade-point RMSE, across-split SD 0.05824 |

![Paired audit](audit_results/audit.svg)

## Reproduce

```sh
python -m pip install -r requirements.txt
python run.py
python study.py
python empirical.py
python audit.py
python tests/test_reproducibility.py
python tests/test_empirical.py
python tests/test_audit.py
```

External data may be provided as a verified local CSV using the empirical script argument and DATA_FILE environment variable for tests. See [full experiment documentation](docs/EXPERIMENTS.md) for dataset provenance, all prior result tables, and source limitations. The [pre/](pre/) directory contains the R PRE pilot, source, tests, and related literature. See [experiments](docs/EXPERIMENTS.md) for its reproducibility commands.

The paired-audit test passed locally. Prior Python empirical and reproduction checks also passed locally; GitHub workflow results are a separate verification step.

## Limitations and responsible interpretation

The correct synthetic interaction is included in the rule dictionary. The real dataset is small; test sets overlap. The fixed-dictionary Python model is not PRE. The R pilot is separate and should not be reported as a completed empirical PRE result until its workflow is independently confirmed. No deployment or student assessment is intended.

## Related literature and datasets

- [Fokkema & Strobl (2020), Psychological Methods](https://doi.org/10.1037/met0000256)
- [Fokkema (2020), Journal of Statistical Software](https://doi.org/10.18637/jss.v092.i12)
- [Bénard et al. (2021), AISTATS](https://proceedings.mlr.press/v130/benard21a.html)
- [Raikovskaia et al. (2026), Scientific Reports](https://doi.org/10.1038/s41598-026-37070-4)
- [Cortez (2008), UCI Student Performance](https://doi.org/10.24432/C5TG7T)

## Research status

This is an undergraduate exploratory research portfolio, not a peer-reviewed paper. Code and analysis were prepared with AI assistance and should be independently reviewed. The contributions are specific empirical comparisons and audit artifacts, not claims that a method or finding is globally unprecedented.
