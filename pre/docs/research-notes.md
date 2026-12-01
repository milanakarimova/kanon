# Research notes

## Why PREs?

The 2020 tutorial by Fokkema and Strobl describes interpretable prediction rules selected from tree ensembles. The 2021 work by Markovitch and Fokkema investigates surrogate data generation, focusing on predictive accuracy and sparsity. The missing-data study by Schroeder et al. (2024) shows that better prediction and better rule recovery do not always coincide.

I want to first understand the method and reproduce a small educational example. The 2026 interpretation-drift paper motivates studying explanation reliability beyond prediction error. SIRUS also shows that rule stability is an established research problem, so a comparison of repeated fits alone is not an original research contribution.

## Pilot protocol

The training and test data are independently simulated from the same fictional process. A fixed test set is used throughout. Five seeds isolate variability in the fitting procedure on one training sample. Pairwise Jaccard values are descriptive and dependent, so no confidence interval or significance claim is made from them.

The synthetic process includes one interaction. This helps illustrate why linear models and rule models can differ. It does not establish any real educational conclusion.

## Limitations and next questions

- The pilot examines algorithmic randomness, not sampling variability.
- Exact matching does not distinguish near-equivalent threshold rules from genuinely distinct explanations.
- The experiment has a single synthetic data-generating process.
- Structured annotation uncertainty and semantic agreement are proposed extensions, not implemented claims.
- Independent review and replication are needed before interpreting results as scientific evidence.

See the references in the README for the source literature.
