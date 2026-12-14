---
name: paper-implementation
description: Reproducing or implementing a method from a research paper in code. Use when asked to implement or reimplement an algorithm or model from a paper (arXiv, conference, journal), reproduce a paper's results, port a paper's code, locate a paper's official code, recover missing hyperparameters or preprocessing, get accuracy or metrics lower than reported in the paper, check the license of a paper's code, data or weights, or take a paper's method to production. Mots-clés FR — implémenter un article, reproduire un papier, reproductibilité, code d'un article, reproduire les résultats, hyperparamètres manquants, écart avec les résultats publiés, passer de l'article à la prod, réimplémentation, code officiel, licence du code, réplication
license: MIT
---

# Paper Implementation

Turn a paper into code that matches the reported results, or know precisely why it does not.
Judging whether the paper deserves it first: `paper-appraisal`. Training and evaluation
hygiene: `ml-engineering`. Statistics of the comparison: `data-analysis-statistics`.

## Hard rules

- **Reproduce the reported baseline before changing anything.** An improvement measured against
  your own broken baseline is worthless.
- **Write down every assumption** you make where the paper is silent, as you make it (deviation log).
- **Licenses first**: no license on code means all rights reserved; you may read it, not copy it
  into a product. Data and weights have their own terms (step 9).
- Never claim "reproduced" without the numeric comparison and tolerance (step 7).

## 1. Find the official artefacts (15 minutes, saves days)

In this order:
1. Paper itself: "code available at", footnotes, supplementary material, appendix, data availability statement.
2. Authors' GitHub/GitLab (first and last author pages, lab org), project page.
3. Hugging Face Papers (`huggingface.co/papers/<arXiv id>` links code, models, datasets); Papers
   with Code was shut down in July 2025 and redirects there; its historical data lives in public dumps.
4. Venue artefacts: ACM DL "artifacts" tab, OpenReview supplementary zip, Zenodo / Software
   Heritage / Figshare DOIs, CodeOcean capsules.
5. Later versions: arXiv v2+, the journal version (often fixes errors), errata, the authors'
   thesis (usually has the missing details).
6. Issues on the official repo: other people's reproduction problems and authors' answers.

Mark each artefact **official / third-party**; third-party reimplementations are evidence, not truth.

## 2. Extract the method into a spec

Before coding, fill [references/repro-spec.md](references/repro-spec.md):
- Algorithm as pseudocode with equation numbers; shapes and units of every tensor/variable.
- Data: source and version, filtering, splits (exact IDs or seed), preprocessing and normalisation
  order, augmentation, tokenisation.
- Model/config: architecture, initialisation, every hyperparameter with where it is stated
  (section/table/appendix/code), and its search range if tuned.
- Training: optimiser and its parameters, schedule and warm-up, batch size (per device vs global),
  epochs/steps, early stopping, gradient clipping, mixed precision, hardware and time.
- Evaluation: metric definition and implementation (library, averaging micro/macro, thresholds),
  which checkpoint (last or best on validation), test protocol, number of runs and how aggregated.
- Target numbers: table and row you will reproduce, with reported variance.

When paper and official code disagree, the code usually reflects what produced the numbers;
record both and follow the code for reproduction.

## 3. List the gaps and ask

Collect every unspecified item. Then:
- Look for them in the code, supplementary, thesis, issues.
- Email the corresponding author once with a numbered, specific list (they answer short concrete
  questions far more often than "can you share everything").
- Meanwhile pick defaults from the most likely source (the framework default of the authors'
  version, the cited baseline's setup) and log them as assumptions.

## 4. Set up for determinism

- Pin environment: language and library versions from the paper/code era (`requirements` lock,
  conda env, container); record CUDA/cuDNN and hardware.
- Seeds for every RNG (Python, NumPy, framework, data loader workers); enable deterministic
  algorithms (`torch.use_deterministic_algorithms(True)`, `CUBLAS_WORKSPACE_CONFIG`), accept the slowdown for the reference run.
- Bitwise reproducibility across GPU models or library versions is not guaranteed; plan for
  statistical agreement, not identical floats.
- Version data (checksums of the files you used) and code (commit hash per run); track runs
  (MLflow, Weights & Biases, or a CSV).

## 5. Build incrementally, test each piece

1. Run the official code as is, if it exists, and reproduce one number. This is the fastest
   path to the truth and calibrates your environment.
2. Implement your version module by module; unit-test against the official implementation on
   identical inputs (same weights, same batch) with `allclose` and a stated tolerance.
3. Sanity checks: overfit one small batch to near-zero loss; shapes and value ranges per layer;
   loss at initialisation matches theory (e.g. ln(C) for C-class cross-entropy).
4. Small-scale run (subset, fewer steps) to compare curves with the paper's figures before the full run.

## 6. Run and compare

- Same number of seeds as the paper, minimum 3, report mean ± SD (or CI).
- Use the paper's evaluation code if any; metric implementations differ (e.g. BLEU tokenisation,
  mAP definitions, F1 averaging).

## 7. Judge agreement

| Outcome | Rule of thumb |
|---|---|
| Reproduced | Your mean within the paper's reported spread (± 1-2 SD) or within a pre-declared tolerance (e.g. ≤ 1% relative for accuracy-like metrics when no spread is given) |
| Partially | Same ordering of methods and direction of effect, magnitude outside tolerance |
| Not reproduced | Different ordering/direction, or gap far beyond seed variance |

Declare the tolerance **before** looking at the final number. Use the vocabulary consistently:
reproducible = same data and code; replicable = new data, same method (NASEM 2019; ACM v1.1 swapped
its earlier terms to match).

## 8. When results do not match

Check in this order (most frequent first):
1. Evaluation mismatch: metric implementation, split, checkpoint selection, test-time augmentation.
2. Data: version, preprocessing order, deduplication, label mapping, leakage in the original.
3. Hyperparameters hidden in code: LR schedule, weight decay on biases/norms, batch size semantics
   with gradient accumulation or multiple GPUs, warm-up.
4. Library defaults that changed between versions (initialisation, epsilon, padding, tokenisers).
5. Seed variance: run more seeds; the paper may report the best run.
6. Compute: fewer steps or smaller batch than the paper.
Then ask the authors with your evidence, open an issue on the official repo, and report the
non-replication honestly (ML Reproducibility Challenge, ReScience C, a note in your report).

## 9. Licensing (code, data, models)

| Artefact | Check |
|---|---|
| Code | License file: MIT/BSD/Apache-2.0 permissive; GPL/AGPL copyleft (obligations on distribution, AGPL also on network use); none = no reuse rights |
| Data | Dataset license and terms of use (CC BY, CC BY-NC, research-only); personal data in the EU needs a GDPR legal basis even for research (CNIL reference methodologies MR-001 to MR-006 for health data) |
| Model weights | Often a separate license (OpenRAIL, Llama-style community licenses with use restrictions, non-commercial) |
| Algorithm | Can be patented independently of the code (search Espacenet / Google Patents); see `intellectual-property-france` |
| Paper figures/text | Copyright of the publisher or CC license of the article |

(Information, not legal advice.)

## 10. From paper to production

- Re-run on **your** data with a held-out test set; paper benchmarks rarely transfer as is.
- Compare against a simple baseline and the current production system on the same data.
- Measure latency, memory, cost per prediction, and robustness (shift, noisy inputs, edge cases).
- Remove research shortcuts: hard-coded paths, test-set peeking, eval-only preprocessing.
- Add monitoring of input drift and performance; plan retraining.
- Record the provenance: paper DOI, commit of reference implementation, deviations.
Checklist: [references/repro-spec.md](references/repro-spec.md) (last section).

## Reproducibility badges (ACM v1.1)

Artifacts Available (archived with a DOI, e.g. Zenodo), Artifacts Evaluated - Functional /
Reusable, Results Reproduced (author artefacts), Results Replicated (independent). To earn them
for your own work: archive code and data with a DOI, give a one-command run script, expected
outputs, hardware and time needed. Many venues (NeurIPS, ICML) also use reproducibility checklists.

## Traps

| Trap | Fix |
|---|---|
| Comparing your mean to their best seed | Ask or check; compare like with like |
| "Global batch 256" read as per-GPU | Recompute effective batch and LR scaling |
| Changing two things at once while debugging | One change per run, logged |
| Test set used for tuning during reproduction | Tune on validation only, as the paper should have |
| Trusting a popular third-party reimplementation | Verify it reproduces the paper's number first |
| Missing detail silently guessed | Deviation log entry, flagged in the report |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Official artefacts searched and labelled; licenses of code, data and weights recorded.
- Spec filled, gaps listed, authors asked if gaps matter, assumptions logged.
- Environment pinned, seeds and data checksums recorded, run tracked by commit.
- Baseline reproduced (or official code run) within a tolerance declared in advance, over ≥ 3 seeds.
- Comparison table (paper vs yours, mean ± SD) with a reproduced / partial / not verdict and the deviation log.
