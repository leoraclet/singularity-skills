# ML Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [scikit-learn: common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) — leakage, pipelines, randomness; read before trusting a CV score.
- [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html) — `Pipeline`, `GroupKFold`, `TimeSeriesSplit`, calibration, metrics.
- [PyTorch docs](https://pytorch.org/docs/stable/) — training loops, AMP, reproducibility notes.
- [PyTorch: Reproducibility](https://docs.pytorch.org/docs/stable/notes/randomness.html) — seeds, deterministic algorithms, cuDNN, DataLoader workers, and what is never guaranteed.
- [scikit-learn: tuning the decision threshold](https://scikit-learn.org/stable/modules/classification_threshold.html) and [probability calibration](https://scikit-learn.org/stable/modules/calibration.html) — cost-based thresholds; sigmoid vs isotonic.
- [Google: Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml) — framing, baselines, train/serve skew, monitoring.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Tabular baselines | [XGBoost](https://xgboost.readthedocs.io/), [LightGBM](https://lightgbm.readthedocs.io/), [CatBoost](https://catboost.ai/) | Apache-2.0 / MIT / Apache-2.0; strongest tabular defaults |
| Imbalanced data in CV | [imbalanced-learn](https://imbalanced-learn.org/) | MIT; `imblearn.pipeline.Pipeline` for samplers |
| Hyperparameter search | [Optuna](https://optuna.org/) | MIT; pruning, works with any framework |
| Experiment tracking | [MLflow](https://mlflow.org/docs/latest/) | Apache-2.0; runs, artifacts, model registry |
| Experiment tracking (hosted) | [Weights & Biases](https://wandb.ai/) | Proprietary, free tier; use if the team already does |
| Data versioning | [DVC](https://dvc.org/doc), [lakeFS](https://lakefs.io/) | Apache-2.0; pin dataset versions to runs |
| Drift and monitoring | [Evidently](https://www.evidentlyai.com/) | Apache-2.0; data/prediction drift reports |
| LLM benchmark evals | [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | MIT; standard academic benchmarks |
| LLM task evals | [Inspect](https://inspect.aisi.org.uk/) | MIT; custom eval sets, scorers, model-graded rubrics |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Models, datasets, papers, Spaces | [hf-mcp-server](https://github.com/huggingface/hf-mcp-server) | Official (Hugging Face), MIT; remote at `https://huggingface.co/mcp` or local; token scopes control write access |
| MLflow traces and assessments | [MLflow MCP Server](https://mlflow.org/docs/latest/genai/mcp/) | Official (MLflow), Apache-2.0; experimental, MLflow 3.5.1+; traces only (can delete), use the MLflow client for runs and registry |
| Weights & Biases runs and Weave traces | [wandb-mcp-server](https://github.com/wandb/wandb-mcp-server) | Official (W&B), MIT; queries runs, metrics, reports; needs an API key |
| Hyperparameter studies | [optuna-mcp](https://github.com/optuna/optuna-mcp) | Official (Optuna), MIT; create studies, inspect trials and plots; stdio |
| Exploration and training in a notebook | [jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; edits and runs cells in a live Jupyter kernel; stdio or HTTP |

## Learning (books, courses, guides)
- [Karpathy, A Recipe for Training Neural Networks](https://karpathy.github.io/2019/04/25/recipe/) — overfit one batch, inspect data, debug training step by step.
- [Google Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook) — systematic hyperparameter tuning (stable, low activity).
- Chip Huyen, *Designing Machine Learning Systems* (O'Reilly, 2022) — production ML: data, features, deployment, monitoring.
- [fast.ai Practical Deep Learning](https://course.fast.ai/) — free hands-on course.
- [Hugging Face docs](https://huggingface.co/docs) — transformers, datasets, evaluation; course included.

## Communities / where experts answer
- [Cross Validated](https://stats.stackexchange.com/) — evaluation methodology and metrics.
- [PyTorch Forums](https://discuss.pytorch.org/) — framework and training issues.
- [Hugging Face Forums](https://discuss.huggingface.co/) — transformers and LLM fine-tuning.
