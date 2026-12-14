---
name: experimental-design
description: Designing your own experiment or test so the result can be trusted. Hypothesis and falsifiable prediction, variables and controls, randomisation and blinding, sample size and power analysis (G*Power, statsmodels, pwr), design of experiments (factorial, fractional factorial, response surface), pre-registration (OSF, AsPredicted), calibration, pilot runs, analysis plan before data, lab notebook, ethics and French rules (loi Jardé, CPP, CNIL, animal 3Rs), reporting (CONSORT, ARRIVE). Use when planning a study, lab test, user study or benchmark, asking how many samples or participants are needed, how to compare two treatments fairly, which factors to test, or whether an experiment needs ethics approval. Mots-clés FR — plan d'expérience, plan d'expériences, protocole expérimental, conception d'expérience, taille d'échantillon, calcul de puissance, randomisation, groupe contrôle, double aveugle, préenregistrement, cahier de laboratoire, plan factoriel, comité d'éthique, loi Jardé, CPP
license: MIT
---

# Experimental design

Goal: a protocol whose result answers the question **whichever way it comes out**, fixed before the
data exist. Website A/B tests: `conversion-optimization`. Analysing the data afterwards:
`data-analysis-statistics`. Model training experiments: `ml-engineering`. Writing up:
`academic-writing` or `technical-reports`. Is the question already answered? Check
`evidence-synthesis-consensus` first.

## 1. Question, hypothesis, prediction

1. State the question and the **decision** the result will drive.
2. Hypothesis (a causal claim) and a **falsifiable prediction** with a direction and the smallest
   effect that matters: "Coating B reduces wear by at least 10% vs A after 1,000 cycles".
   That minimum effect (SESOI) drives sample size; do not pick it from the effect you hope for.
3. Write what result would **refute** it. If none can, redesign.
4. Primary outcome: exactly one. Secondary outcomes: listed, and labelled exploratory.
5. Exploratory vs confirmatory: a study can be either; do not present exploration as confirmation.

## 2. Variables and controls

| Element | Decide |
|---|---|
| Independent variable(s) | Levels, and why these levels |
| Dependent variable | Exact measure, unit, instrument, time point |
| Controls | Negative control (no treatment / placebo / sham), positive control (known effect, proves the setup can detect one) |
| Held constant | Temperature, operator, batch, software version, time of day |
| Nuisance factors | Block on them (batch, day, site, operator) or randomise over them |
| Confounders | Anything correlated with treatment and outcome; design them out |

- **Unit of randomisation = unit of analysis**: 3 mice per cage with cage-level treatment means
  n = cages, not mice (pseudoreplication). Technical replicates are not independent samples.
- Use a **within-subject** (crossover, paired) design when carryover is impossible; it needs far
  fewer units.

## 3. Randomisation and blinding

- Generate the allocation by computer (seeded, saved), not by hand or alternation. Use block
  randomisation to keep groups balanced; stratify on 1-2 strong prognostic factors.
- **Conceal** the allocation until each unit is enrolled (sealed list held by someone else).
- Randomise **order** of runs and measurements too (instrument drift, fatigue, learning).
- Blind whoever can influence the outcome: participant, experimenter, outcome assessor,
  analyst (code groups as A/B until the analysis is locked). If blinding is impossible, use an
  objective outcome and a blinded assessor; say so in the report.

## 4. Sample size and power

Inputs: test, alpha (usually 0.05 two-sided), power (0.80 minimum, 0.90 for important trials),
SESOI, variability (from pilot or literature, take the pessimistic value), expected attrition.

Benchmarks (two-group t-test, alpha 0.05 two-sided, power 0.80): d = 0.8 needs 26 per group,
d = 0.5 needs 64, d = 0.2 needs 394. Small effects are expensive; most "medium" effects reported
in the literature are inflated by publication bias, so do not plug them in as-is.

```python
from statsmodels.stats.power import TTestIndPower, NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize
n = TTestIndPower().solve_power(effect_size=0.5, alpha=0.05, power=0.8)  # ~63.8 -> 64 per group
h = proportion_effectsize(0.30, 0.25)                                   # 30% vs 25%
n_prop = NormalIndPower().solve_power(effect_size=h, alpha=0.05, power=0.8)
```
- R: `pwr::pwr.t.test(d = 0.5, power = 0.8)`; GUI: G*Power (free). Complex designs
  (mixed models, clusters): simulate the experiment 1,000+ times and count significant results.
- Cluster designs: multiply n by the design effect 1 + (m - 1) x ICC.
- Inflate for dropout: n / (1 - attrition).
- When n is fixed by budget, report the **minimum detectable effect** instead, and say whether
  that is worth running.
- Equivalence or "no difference" claims need an equivalence test (TOST) with margins, and usually
  more units than a superiority test.

## 5. Design of experiments (engineering, process, formulation)

Many factors, costly runs: vary factors together, not one at a time (OFAT misses interactions
and wastes runs).

| Stage | Design | Runs (k factors) | Gives |
|---|---|---|---|
| Screening (5-15 factors) | Fractional factorial 2^(k-p), resolution IV+, or Plackett-Burman | 8-32 | Which factors matter |
| Characterisation (2-5) | Full factorial 2^k plus centre points | 2^k + 3-5 | Main effects and interactions, curvature check |
| Optimisation (2-4) | Response surface: central composite or Box-Behnken | 13-30 | Quadratic model, optimum |
| Robustness | Taguchi / noise factors in outer array | varies | Settings insensitive to noise |
| Mixtures (ingredients sum to 100%) | Simplex mixture designs | varies | Composition effects |

- Code factor levels -1/+1; randomise run order; replicate centre points to estimate pure error.
- Resolution III confounds main effects with 2-factor interactions: use only for screening.
- Confirm the predicted optimum with new runs before adopting it.
- Tools: `pyDOE` (Python, BSD), R `FrF2` and `rsm`; JMP, Minitab, Design-Expert (paid).
  Method reference: NIST/SEMATECH e-Handbook, chapter 5.

## 6. Measurement validity and calibration

- Validity: does the instrument measure the construct (questionnaire validated in this language
  and population? sensor measures the right quantity?). Reliability: test-retest, inter-rater
  (ICC, Cohen's kappa).
- Calibrate instruments against traceable standards before and after the campaign; record
  uncertainty per GUM (JCGM 100). Measurement error larger than the SESOI makes the study futile.
- Run a measurement system analysis (gauge R&R) for engineering measurements.

## 7. Pilot run

Small pilot to test logistics, timing, instructions, data capture and measurement variance.
Do not use pilot effect sizes to set power (too noisy); use them for variance and feasibility.
Pilot data are not part of the main analysis.

## 8. Analysis plan before the data

Write and date: primary outcome, test or model (with covariates fixed in advance), handling of
missing data and outliers (rule, not judgement), exclusion criteria, multiplicity correction,
stopping rule (no peeking without a sequential design such as group-sequential or alpha spending),
subgroups (few, pre-specified, with rationale).

**Pre-register** confirmatory studies: OSF Registries (templates, embargo up to 4 years) or
AsPredicted (9 questions, private until you publish). Clinical trials must register on
ClinicalTrials.gov or a WHO ICTRP primary registry (e.g. EU CTR/CTIS, ISRCTN) at or before
first enrolment (ICMJE requirement; ICTRP itself is a search portal, not a registry).
Deviations: allowed, but reported with reasons. Consider a Registered Report if a journal offers it.

## 9. Data management and lab notebook

- Notebook (paper bound or electronic, eLabFTW is FOSS): date, protocol version, deviations, raw
  observations, who did what. Never overwrite raw data; keep read-only raw files and scripted
  processing.
- File naming, metadata, README, units; version control for code.
- Data management plan (DMP OPIDoR in France, often required by ANR and Horizon Europe); FAIR
  principles; deposit in a repository (Recherche Data Gouv, Zenodo) at publication.
- Notebook entries help prove invention date for patents: see `intellectual-property-france`.

## 10. Ethics and regulation (France / EU; information, not legal advice)

| Situation | Rule |
|---|---|
| Research on humans aimed at developing biological or medical knowledge (RIPH, loi Jardé, Code de la santé publique L1121-1) | Category 1 interventional: CPP opinion + ANSM authorisation. Category 2 minimal risk: CPP opinion, ANSM informed. Category 3 non-interventional: CPP opinion, information and non-opposition. Drug trials go through the EU Clinical Trials Regulation 536/2014 (CTIS) |
| Personal health data | GDPR + loi Informatique et Libertés: comply with a CNIL reference methodology (MR-001 research with consent, MR-003 without consent, both updated May 2026; MR-004 research not involving the human person) or request CNIL authorisation; register in the controller's records. Verify current |
| Other human studies (surveys, usability, psychology outside RIPH) | No CPP, but GDPR applies; seek an institutional ethics committee (CER) opinion, often required by journals; informed consent |
| Animals (Directive 2010/63/EU, Code rural R214-87 and following) | Project authorisation from the research ministry after a favourable ethics committee (CEEA) opinion, filed online (ESR-Projets; establishments registered in APAFiS; verify current); apply the 3Rs (Replace, Reduce, Refine); a power analysis justifies numbers (Reduce) |
| Hazards (chemicals, lasers, biohazards, mains) | Institution's safety rules and risk assessment before the first run |

Get the categorisation confirmed by the sponsor or a CPP early; wrong category is a common delay.
Use `gdpr-compliance` for the data protection details.

## 11. Report

Use the EQUATOR guideline for the design: CONSORT 2025 (randomised trials), SPIRIT 2025 (trial
protocols), ARRIVE 2.0 (animal research), STROBE (observational), STARD (diagnostic accuracy).
Report all outcomes in the plan, including null results; give effect sizes with CIs, deviations
from pre-registration, and share data and code.

Traps:

| Trap | Fix |
|---|---|
| No positive control, null result uninterpretable | Include a known-effect condition |
| Pseudoreplication | Analyse at the level of randomisation |
| Underpowered "no effect" | Power for SESOI; report CI and minimum detectable effect |
| Peeking and stopping when p < 0.05 | Fixed n or a planned sequential design |
| Garden of forking paths | Pre-registered analysis; label exploratory results |
| Order and drift effects | Randomise run order; block by day or batch |
| One-factor-at-a-time tuning | Factorial design |
| Changing the outcome after seeing data | Primary outcome fixed and registered |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- [ ] Falsifiable prediction with a SESOI and a stated refuting result.
- [ ] One primary outcome; controls (negative and positive) and nuisance factors handled.
- [ ] Randomisation method, allocation concealment and blinding written down.
- [ ] Sample size justified by a power calculation or simulation, with inputs and attrition.
- [ ] Measurements validated or calibrated, error smaller than the SESOI.
- [ ] Analysis plan dated before data; pre-registered if confirmatory.
- [ ] Ethics and regulatory category identified with the approval needed before starting.
- [ ] Data management and notebook set up; reporting guideline chosen.
