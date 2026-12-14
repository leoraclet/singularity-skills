# Reproduction spec and deviation log

Fill before coding; keep it next to the code and update it as you go.

## Paper
- Citation, DOI / arXiv ID and version:
- Target result: table __, row __, metric __ = __ (± __, n runs = __)
- Official artefacts: code (URL, commit), data (URL, version, checksum), weights (URL), license of each:

## Method
- Pseudocode (with equation numbers):
- Variables: name, shape, units, where defined:

## Data
| Item | Value | Source (section / code line) |
|---|---|---|
| Dataset and version | | |
| Filtering / cleaning | | |
| Split (IDs or seed, ratio, level: sample / subject / time) | | |
| Preprocessing order | | |
| Augmentation | | |

## Configuration
| Hyperparameter | Value | Source | Tuned? (range) |
|---|---|---|---|
| Optimiser, LR, betas, eps, weight decay | | | |
| Schedule, warm-up | | | |
| Batch size (per device / global), accumulation | | | |
| Steps / epochs, early stopping | | | |
| Initialisation, regularisation, dropout | | | |
| Precision (fp32 / bf16), clipping | | | |

## Evaluation
- Metric definition and implementation (library + version):
- Checkpoint selection:
- Number of runs and aggregation:

## Gaps and assumptions (deviation log)
| # | Missing or conflicting detail | Assumption made | Why | Asked authors? (date, answer) | Impact observed |
|---|---|---|---|---|---|

## Results
| Setting | Paper | Ours (mean ± SD, n seeds) | Δ | Within tolerance (declared: __)? |
|---|---|---|---|---|

Verdict: reproduced / partially / not reproduced. Environment: OS, GPU, drivers, library lock file, commit.

## Paper-to-production checklist
- [ ] Re-evaluated on own data, held-out test set, against simple baseline and current system
- [ ] Latency, memory, cost per prediction measured on target hardware
- [ ] Robustness: distribution shift, noisy and edge-case inputs
- [ ] Research shortcuts removed (hard-coded paths, eval-only code, test-set peeking)
- [ ] Licenses of code, data and weights compatible with the product; patents checked if commercial
- [ ] Personal data: GDPR basis, minimisation, DPIA if high risk
- [ ] Monitoring of input drift and performance, retraining plan
- [ ] Provenance recorded: paper DOI, reference commit, deviation log
