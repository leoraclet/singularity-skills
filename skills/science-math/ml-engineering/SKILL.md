---
name: ml-engineering
description: Building, evaluating, and shipping machine-learning models without fooling yourself — problem framing and baselines, data splits and leakage, metrics that match the decision, reproducibility and experiment tracking, training debugging, LLM and generative-model evaluation, and production concerns (train/serve skew, drift, monitoring). Use when training or fine-tuning a model, designing an ML or LLM evaluation, reviewing ML results or a notebook, debugging a model that trains badly, or deploying and monitoring a model. Mots-clés FR — apprentissage automatique, machine learning, entraînement de modèle, fuite de données, jeu de validation, métriques, suivi d'expériences, évaluation de LLM, mise en production, dérive des données, surapprentissage, ingénierie ML
license: MIT
---

# ML Engineering

Most ML failures are evaluation failures: the number looked good because the test leaked or
measured the wrong thing. Statistics basics are in `data-analysis-statistics`.

## 1. Frame it, then beat a baseline

- Write the decision the model serves and its cost of errors (false positive vs false negative).
- Baselines first: majority class / mean, a heuristic rule, linear or logistic regression,
  gradient-boosted trees (XGBoost/LightGBM/CatBoost) for tabular data. Deep nets on tabular data
  rarely beat well-tuned GBDTs. No baseline, no claim. If a heuristic gets most of the value,
  ship it first and build the data/serving pipeline around it; the first model stays simple.

## 2. Splits and leakage (check before trusting any number)

- Split **before** any fitting. Scalers, imputers, encoders, feature selection, and
  oversampling are fit on train only: put them in a `Pipeline` so CV does it per fold
  (samplers like SMOTE need `imblearn.pipeline.Pipeline`; sklearn's rejects them).
- Split by the unit that must generalize: `GroupKFold` by user/patient/device; time order for
  forecasting (`TimeSeriesSplit`, train past → test future); near-duplicates de-duplicated across splits.
- Target leakage: features that exist only after the outcome (status fields, IDs encoding time,
  aggregates over the future). Suspiciously high scores mean leakage until proven otherwise.
- Test set touched once at the end. Hyperparameter search uses validation/CV only; with no
  separate test set, report **nested CV** (the score of the CV that picked the hyperparameters
  is optimistically biased).
- LLMs: check benchmark contamination (eval items in pretraining or fine-tune data).

## 3. Metrics that match the decision

- Imbalanced classes: PR-AUC, precision/recall at the operating threshold; accuracy and ROC-AUC
  can look great while the minority class fails. Choose the threshold from costs, on validation
  (sklearn `TunedThresholdClassifierCV`); never leave 0.5 by default for an imbalanced problem.
- Report per-slice metrics (segment, region, device, demographic) and confidence intervals
  (bootstrap); small test sets have wide intervals.
- Probabilities used as probabilities need calibration (reliability plot, Brier score;
  `CalibratedClassifierCV` with sigmoid for small data, isotonic only with ample data, ~1,000+
  calibration samples). Resampling/class weights distort probabilities: recalibrate after.

## 4. Reproducibility

Pin data version (DVC, lakeFS, or immutable snapshot paths + hash), code commit, environment
lockfile, seeds (`random`, `numpy`, framework), and config. sklearn: integer `random_state`
on CV splitters (comparable folds); one seeded `np.random.RandomState` passed to estimators
rather than `np.random.seed`. PyTorch: `torch.manual_seed`, `torch.use_deterministic_algorithms(True)`,
`cudnn.benchmark = False`, and `worker_init_fn` + seeded `generator` on `DataLoader`; even then,
bitwise equality across library versions, GPUs, or CPU vs GPU is not guaranteed, so compare
runs with a tolerance and report variance over 3+ seeds. Track runs (MLflow, or
Weights & Biases if already used): params, metrics, artifacts, data hash. A result you can't
re-run is an anecdote.

## 5. Debugging training

1. Overfit one small batch to ~zero loss. If it can't, the bug is in the model/loss/data
   pipeline, not the hyperparameters.
2. Check inputs: visualize a batch after augmentation; labels aligned with inputs; normalization.
3. Loss NaN/exploding: learning rate, gradient clipping, mixed-precision overflow, log(0).
4. Learning-rate range test before tuning anything else; then batch size and regularization.
5. Train vs validation curves: both bad → underfit/bug; gap → overfit/leak/shift.

## 6. LLM and generative evaluation

- Build a fixed eval set from real inputs (including failures and edge cases) with expected
  properties; version it. Start with 50-200 graded examples, not vibes on five prompts.
- Prefer programmatic checks (exact match, schema validity, unit tests, citations resolve).
  LLM-as-judge only with a rubric, **validated against human labels** (agreement rate), with
  position/verbosity bias controlled (swap order, pairwise).
- Re-run the eval on every prompt, model, or retrieval change; compare to the previous run.

## 7. Production

- Train/serve skew: the same feature code for training and serving (shared library or feature
  store); log the features actually used at serving time and train on those logs where
  possible; measure the gap at each stage (train vs holdout vs next-day vs live).
- Silent failures: stale upstream tables and dropping feature coverage degrade a model without
  errors; alert on per-feature null rate and freshness. Measure how fast quality decays with
  model age to set the retraining cadence.
- Pre-export sanity gate: block a model whose offline metric on a fixed holdout regresses.
- Monitor input drift, prediction distribution, latency, and delayed ground-truth metrics;
  alert on change, retrain on evidence, keep the previous model for rollback.
- Shadow or canary a new model before full traffic.

For deploying models to microcontrollers and edge accelerators (int8 quantization, TFLM, ExecuTorch, NPUs), see `edge-ai-tinyml`.
For feature and training-data pipelines (idempotent backfills, data quality tests), see `data-engineering`; for image and video models, see `computer-vision`.

For forecasting specifics (baselines, rolling-origin backtests, MASE, intervals), see `time-series-forecasting`.
Serving and fine-tuning open-weight LLMs on your own GPUs or Mac: see `local-llm-inference`.

Data and legal limits: minimise personal data and check the legal basis (`gdpr-compliance`), test for bias across relevant groups, and check whether the use case is regulated (`ai-act-compliance`).

Reimplementing or reproducing a method from a paper (official code, missing details, tolerance, licenses): `paper-implementation`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The model beats a stated baseline on an untouched, leakage-checked test split with intervals and
per-slice metrics, the run is reproducible from recorded data/code/config, and (if deployed)
monitoring and rollback exist.
