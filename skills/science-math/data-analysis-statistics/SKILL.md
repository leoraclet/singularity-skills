---
name: data-analysis-statistics
description: Sound data analysis and statistical inference — data cleaning, exploratory analysis, choosing tests, effect sizes and uncertainty, A/B tests, regression, and avoiding p-hacking and misleading charts. Use when analyzing a dataset, running or interpreting experiments, computing statistics, comparing groups, building simple models, or reviewing someone's statistical claims. Also for significance, multiple comparisons across many metrics, false positives, lift and whether a result is real or noise. Mots-clés FR — statistiques, analyse de données, test statistique, p-valeur, intervalle de confiance, test A/B, régression, taille d'effet, nettoyage de données, comparaison de groupes, hypothèse, échantillon, corrélation, significativité, comparaisons multiples, faux positif, résultat significatif, plusieurs métriques
license: MIT
---

# Data Analysis and Statistics

## 1. Understand the data before analyzing

- Shape, types, units, granularity (one row = what?), time range, how it was collected.
- Missingness (how much, and is it random?), duplicates, impossible values, outliers. Decide
  and document the handling; never silently drop rows.
- Plot distributions and relationships first (histograms, scatter, time series). Summary
  statistics hide structure (Anscombe's quartet).
- Compute in code (pandas/polars, R, SQL) and print the answer. Don't eyeball large tables.
- Before any test that assumes "fixed location, fixed spread, random, normal" (most do), run the
  NIST **4-plot**: run-sequence plot (drift/shift), lag plot (autocorrelation), histogram, normal
  probability plot. Autocorrelated data makes standard errors far too small.

## 2. Ask the question correctly

- Descriptive, predictive, or causal? Observational data supports association; causal claims
  need an experiment or an explicit identification strategy (and named assumptions).
- Define the metric and analysis **before** looking at outcomes (pre-registration mindset).

## 3. Inference

- Report **effect size with a confidence interval**, not only a p-value. p < 0.05 is not
  "important"; p > 0.05 is not "no effect".
- Test choice: compare 2 groups → Welch's t-test for means (not Student's), or Mann-Whitney U
  (tests distribution shift, not means) for heavy tails/ordinal data; proportions → two-proportion z / Fisher's exact (small counts); >2 groups →
  ANOVA/Kruskal-Wallis then corrected post-hoc; paired data → paired tests; counts → Poisson/NB.
- When in doubt, **bootstrap** the CI (BCa or percentile, ≥ 2,000 resamples; resample units, not
  rows, if data are clustered).
- **Multiple comparisons**: many metrics/segments → false positives guaranteed. Correct (Holm,
  Benjamini-Hochberg) or designate one primary metric.
- Check assumptions: independence (clustered/repeated measures break it), distribution, equal
  variance.

## 4. Experiments (A/B)

- Power analysis up front for the minimum detectable effect → fixed sample size and duration
  (whole weeks, to cover weekly cycles); don't stop early when it "looks significant" (peeking
  inflates false positives) unless using sequential/always-valid methods.
- **SRM first**: chi-square test of observed vs. designed split; p < 0.001 → the experiment is
  broken (assignment, logging, bots); don't read any metric until it's explained.
- Randomize at the unit of analysis. Ratio metrics where the analysis unit differs from the
  randomization unit (clicks per page view, randomized by user) need the delta method or a
  cluster bootstrap; naive variance is too small.
- Variance reduction: CUPED (regress out the pre-period value of the metric) often cuts the
  needed sample substantially; covariates must be pre-treatment.
- Guardrail metrics (latency, errors, revenue) are checked even when the primary metric wins.
- Twyman's law: a surprisingly large effect is most likely a bug; audit it before reporting.

## 5. Regression and modeling

Hold out test data (time-based split for time series; no leakage of future/target info into
features). Compare against a trivial baseline. Inspect residuals. Correlated predictors make
coefficients unstable. Interpret coefficients only with the model's assumptions stated.

## Traps

Simpson's paradox (aggregate vs. segments disagree: check confounders) · survivorship and
selection bias · regression to the mean · base-rate neglect · correlation as causation ·
truncated y-axes and dual axes in charts · averages of ratios vs. ratio of sums · percent
vs. percentage points.

## Report

Question → data and caveats → method → result (effect, CI, n) → interpretation and its limits →
recommendation. Include the code or query so it can be reproduced.

For building the pipelines that feed an analysis, see `data-engineering`; for chart choice, color, and honest figures, see `data-visualization`.
Spreadsheet-based analysis (tables, XLOOKUP, pivots, Power Query, model hygiene): `spreadsheets-modeling`.

For time-ordered data and forecasts, see `time-series-forecasting`.
For R projects (renv, tidyverse, Quarto, Shiny, packages), see `r-programming`.

Website A/B test design and CRO process: `conversion-optimization`; marketing attribution, geo tests and MMM: `marketing-analytics`.

Spotting statistical red flags in someone else's paper (p-hacking, relative vs absolute risk, underpowered results): `paper-appraisal`.
- Planning the study before data exist (power analysis, randomisation, blinding, DOE, pre-registration): `experimental-design`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The question type (descriptive/predictive/causal) is stated, data handling is documented, every
headline number has an effect size, CI, and n, assumptions were checked (independence, SRM for
experiments, multiple comparisons), and the code or query reproduces the result.
