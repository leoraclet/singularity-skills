---
name: paper-appraisal
description: Reading and critically judging a single scientific paper or preprint. Use when asked whether a study is reliable, to review or critique a paper, to check if a result is trustworthy before relying on it, to spot statistical red flags or p-hacking, to assess risk of bias of a trial or cohort, to check whether a journal is predatory or a paper is retracted, to judge an ML paper's claims, or to summarise a paper's strengths and weaknesses for a journal club. Mots-clés FR — lecture critique d'article, analyse critique, cet article est-il fiable, évaluer une étude, biais d'une étude, niveau de preuve, revue critique, journal prédateur, article rétracté, p-hacking, valeur p, club de lecture, journal club, relire un preprint
license: MIT
---

# Paper Appraisal

One paper at a time: what it claims, how strong the evidence is, what could make it wrong.
Pooling many papers or rating a whole body of evidence: `deep-research` (GRADE). Choosing and
running the statistics yourself: `data-analysis-statistics`. Reproducing it: `paper-implementation`.

## Hard rules

- Judge the **methods and data**, not the journal, the abstract, the press release or the
  authors' fame. Abstracts overstate (spin) in a large share of trials with null primary outcomes.
- Separate **what was shown** from **what is claimed**. Most errors live in the gap.
- Report a verdict with a confidence level and the 1-3 issues that drive it, not a list of 20 nits.
- Check retraction and correction status before anything else (step 1). It takes one minute.

## 1. Status checks (before reading)

| Check | How |
|---|---|
| Retracted, corrected, expression of concern | Publisher page, Crossref (Retraction Watch data in the API; `update-to` field), [retractiondatabase.org](https://retractiondatabase.org/), PubPeer comments, Zotero flags retracted items |
| Peer review status | Preprint (arXiv, bioRxiv, medRxiv, SSRN) or published? A later published version may differ; compare |
| Venue | Journal in DOAJ (OA) or indexed in MEDLINE/Scopus/WoS? Unknown publisher with fast acceptance and APC spam: run Think. Check. Submit.; COPE membership. Being in a list is necessary, not sufficient |
| Funding and conflicts | Funding statement, ICMJE disclosure forms, Open Payments (US) / Transparence Santé (France) for clinicians; industry funding is associated with favourable conclusions (Cochrane review MR000033) |
| Registration | Trials: registry entry (ClinicalTrials.gov, ISRCTN, EU CTIS) dated **before** enrolment; observational / preclinical: OSF or protocol. Compare registered vs reported primary outcome |
| Data and code | Available? A "data on request" statement often means not available |
| Replication record | Later replications, failed replications, or meta-analyses citing it (forward citations, Scite "contrasting" statements as a lead) |

## 2. Read in three passes (Keshav)

1. **5-10 min**: title, abstract, headings, figures, conclusions. Write the claim in one sentence
   and the design. Decide if a deeper read is warranted.
2. **~1 h**: methods and results in full; every figure and table, axes, units, n per group,
   error bars (SD, SE or CI?). Note what is unclear.
3. **Deep** (if you will rely on it or reproduce it): rebuild the analysis in your head, check
   supplementary material, protocol, registry, data. Challenge each assumption.

## 3. Place the design on the evidence ladder

| Question | Strongest usual design | Bias tool |
|---|---|---|
| Does an intervention work | RCT (or systematic review of RCTs) | **RoB 2** (randomised trials) |
| Intervention effect, non-randomised | Cohort with target-trial emulation | **ROBINS-I V2** (released 2024-2025 with algorithms; verify current at riskofbias.info) |
| Effect of an exposure | Prospective cohort, case-control | **ROBINS-E**; Newcastle-Ottawa Scale (older, widely used, criticised for low reliability) |
| Diagnostic accuracy | Cross-sectional vs reference standard | **QUADAS-3** (Ann Intern Med 2026; supersedes QUADAS-2, still common in older reviews; QUADAS-C for comparative) |
| Prediction model | Development + external validation | **PROBAST** (PROBAST+AI for ML models, 2025) |
| Systematic review | Review of the above | **AMSTAR 2** (healthcare interventions); **ROBIS** |
| Mechanism | Experiment, animal study | SYRCLE RoB (animal) |
| Case report / series, expert opinion | lowest | describe only |

A good design badly executed loses rank. A design higher on the ladder is not a verdict.
Full domain lists for each tool: [references/appraisal-checklists.md](references/appraisal-checklists.md).

## 4. Internal validity questions (any design)

- **Selection**: who got in, who was excluded, who dropped out (and from which arm)? Attrition > 20%
  or differential attrition is a red flag.
- **Confounding**: what else differs between groups? Which confounders were adjusted for, chosen
  how (a priori DAG or data-driven)? Residual confounding (healthy-user effect, confounding by
  indication) for observational drug studies.
- **Measurement**: outcome assessors blinded? Objective vs self-reported outcome? Validated instrument?
- **Analysis**: intention-to-treat? Pre-specified primary outcome and analysis? Missing data handled how?
- **Immortal time, reverse causation, collider bias** (e.g. selecting only hospitalised patients).

## 5. Statistics red flags

| Flag | What to check |
|---|---|
| p just under 0.05, many tests, flexible endpoints | p-hacking / garden of forking paths; compare with the registered plan |
| Many outcomes or subgroups, no correction | Expect 1 false positive per 20 tests at α = 0.05; subgroup claims need an interaction test and prior rationale |
| Small n, large effect | Underpowered studies that hit significance overestimate effects (winner's curse, type M error) |
| Only p-values | Ask for the effect size with a 95% CI; is the CI compatible with a trivial effect? |
| "No significant difference" = "no effect" | Absence of evidence; look at the CI width, equivalence margins |
| Relative risk only | Convert to absolute risk difference and NNT; "50% reduction" from 2% to 1% is 1 point, NNT 100 |
| Screening/diagnostic claims | Base rate: PPV depends on prevalence; a 99%-specific test at 1% prevalence gives ~50% false positives |
| Improvement in an extreme group, no control | Regression to the mean |
| Surrogate endpoint | Is the surrogate validated for this intervention class? |
| Correlation from observational data framed as causal | Causal language ("reduces", "prevents") needs a design that supports it |
| Too-perfect data | Implausible SDs, identical baselines, impossible means (GRIM test), duplicated images |
| Composite outcome | Driven by the softest component? |

## 6. Reporting completeness

Check the paper against its reporting guideline (find it on the EQUATOR Network): CONSORT 2025
(trials, 30 items), SPIRIT 2025 (protocols), STROBE (observational), PRISMA 2020 (systematic
reviews), STARD 2015 (diagnostic), TRIPOD+AI 2024 (prediction models incl. ML), ARRIVE 2.0
(animal), CARE (case reports), CHEERS 2022 (health economics). A missing item is not proof of bias
but it is unverifiable; say so.

## 7. ML / AI papers

| Pitfall | Check |
|---|---|
| Data leakage | Split before preprocessing/feature selection; patient- or subject-level splits; no future data in time series; duplicates across splits |
| Benchmark contamination | Was the test set (or near-duplicates) in pre-training data? Results on a fresh or held-out set? |
| Weak or missing baselines | Simple baselines (logistic regression, gradient boosting, previous SOTA rerun with equal tuning budget) |
| Tuning on the test set | Separate validation set; how many configurations tried |
| Single seed, no variance | Mean ± SD over ≥ 3-5 seeds or CIs; differences inside the noise |
| Metric choice | Accuracy on imbalanced data; AUROC without calibration; LLM-as-judge without human agreement |
| External validity | Only one site/dataset; distribution shift untested |
| Compute and cost | Is the gain worth it vs baseline; is it reproducible without the authors' resources |

See also `ml-engineering` for the practitioner side.

## 8. Write the verdict

Template: [references/verdict-template.md](references/verdict-template.md). Use these levels:

| Verdict | Meaning |
|---|---|
| Reliable | Appropriate design, low risk of bias, claims match data; can be relied on, ideally with replication |
| Usable with caveats | Some concerns that could change magnitude but probably not direction |
| Weak | Serious concerns; hypothesis-generating only |
| Unreliable | Critical flaw, retraction, or claims not supported by the data |

## Traps

| Trap | Fix |
|---|---|
| Trusting the abstract's conclusion | Compare with the primary outcome result in the results section |
| High-impact journal = right | High-profile results replicate less than assumed (Open Science Collaboration 2015: ~36% of 100 psychology effects replicated significantly) |
| Preprint dismissed or accepted wholesale | Appraise it the same way; check for a published version and changes |
| Nitpicking reporting omissions as fatal | Weight by whether they could change the conclusion |
| Ignoring the comparator | Placebo vs active comparator vs usual care changes the meaning of the effect |
| Industry funding = wrong | It is a risk factor; judge the methods |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Retraction, peer review, registration, funding and venue checks recorded.
- Claim stated in one sentence; design identified and the matching bias tool applied domain by domain.
- Statistics checked against the red-flag table; absolute effects and CIs reported where relevant.
- Reporting guideline named and major missing items listed.
- Verdict (one of the four levels) with confidence and the 1-3 issues that drive it, in the template.
