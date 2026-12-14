---
name: evidence-synthesis-consensus
description: Establishing what the body of science actually says on a question, and how sure it is. Hierarchy of evidence, where consensus lives (Cochrane and Campbell reviews, umbrella reviews, guidelines from academies, IPCC, WHO, EFSA, ANSES, HAS), reading a meta-analysis (heterogeneity I2, publication bias, funnel plots, small-study effects), GRADE certainty, telling consensus from active controversy, frontier and fringe, when to trust a new contrarian study, rapid reviews when no synthesis exists, and wording uncertainty. Use when asked what the science says, is there a scientific consensus, do studies agree, is X proven, how strong is the evidence, a meta-analysis to interpret, or a quick evidence review. Mots-clés FR — consensus scientifique, que dit la science, état des connaissances, méta-analyse, revue systématique, niveau de preuve, niveau d'évidence, GRADE, hétérogénéité, biais de publication, revue rapide, controverse scientifique, c'est prouvé, études contradictoires
license: MIT
---

# Evidence synthesis and consensus

Goal: answer "what does the science say?" with the **best available synthesis**, its **certainty**,
and an **honest label** for the state of agreement. Single-claim checks of a post or article:
`scientific-fact-checking`. Appraising one paper in depth: `paper-appraisal`. General search
craft and source evaluation: `deep-research`. Statistics behind effect sizes:
`data-analysis-statistics`.

## 1. Frame the question first

- Write it as PICO (Population, Intervention/exposure, Comparison, Outcome) for health and
  interventions, or PECO / PEO for exposures and observational questions. Add setting and time frame.
- Name the **outcome that matters** (mortality, not a biomarker; real-world performance, not a
  bench proxy). Many "conflicting" findings are different outcomes or populations.
- Decide what kind of question it is: effect (does X cause Y), prevalence, mechanism, prediction,
  or attitude. The best design differs per type (below).

## 2. Find the highest existing synthesis (search in this order)

| Rank | Source | Where |
|---|---|---|
| 1 | Guideline or position statement from an authoritative body built on a systematic review | WHO, HAS, NICE, EFSA, ANSES, Santé publique France, IPCC (climate), national academies (NASEM, Académie des sciences, Académie nationale de médecine), professional societies |
| 2 | Recent Cochrane (health) or Campbell (social policy, education, crime) systematic review | Cochrane Library, Campbell Systematic Reviews |
| 3 | Umbrella review / overview of reviews | PubMed filter "systematic review", Epistemonikos |
| 4 | Other systematic review with meta-analysis (check PROSPERO registration) | PubMed, Epistemonikos, OpenAlex |
| 5 | Large pre-registered trials or multi-cohort studies | ClinicalTrials.gov, EU CTIS, journal sites |
| 6 | Single studies, preprints, expert opinion | leads only |

- **Check age**: a review older than ~5 years, or one predating a large new trial, may be
  outdated. Search for studies published after its search date.
- **Check quality** of a review before trusting it: AMSTAR 2 (critical domains: protocol registered,
  comprehensive search, excluded studies listed with reasons, risk-of-bias assessed and used in
  interpretation, appropriate meta-analysis methods, publication bias assessed). Many published meta-analyses are redundant or low quality
  (Ioannidis, Milbank Q 2016).
- **Guidelines differ by country** because of values and costs, not evidence. Compare their evidence
  sections, not only their recommendations.
- For French users, cite the French body (HAS, ANSES, Santé publique France, INSERM expertises
  collectives) alongside WHO/EFSA, and note where they disagree.

## 3. Hierarchy of evidence, and its limits

Default order for **causal effect** questions: systematic review of RCTs > RCT > cohort > case-control
> cross-sectional > case series / case report > mechanistic or animal study > expert opinion.

Limits to state, not ignore:
- The pyramid ranks **designs**, not studies. A well-done large cohort can beat a small, biased RCT.
- RCTs are infeasible or unethical for harms (smoking, pollution): the evidence is observational
  plus mechanism plus dose-response. Use Bradford Hill considerations, not "no RCT = no proof".
- For prevalence the best design is a representative survey; for diagnosis, a cross-sectional
  accuracy study; for mechanism, lab work. Do not demand RCTs for these.
- Animal and in vitro results translate to humans poorly; label them "preliminary".
- Physical sciences, climate and ecology rely on models, observations and multiple independent
  lines of evidence; assessment reports (IPCC) are the synthesis there.

## 4. Read a meta-analysis (checklist)

1. **Question and inclusion**: same PICO as yours? Pooled studies comparable (designs, doses, populations)?
2. **Effect and CI**: report the pooled estimate with 95% CI and absolute effect (risk difference,
   number needed to treat), not only a relative risk.
3. **Heterogeneity**: I² is the share of variability due to real differences, not chance.
   Cochrane Handbook rough guide (ch. 10, v6.5): 0-40% might not be important, 30-60% moderate,
   50-90% substantial, 75-100% considerable; the overlap is intentional. Also read tau² and the
   **prediction interval** (where the effect in a new setting is likely to fall). High I² means
   "the average may not apply to your case": look for subgroups explaining it, pre-specified only.
4. **Model**: random-effects when studies differ; with few studies (< 5) its CI is unreliable.
5. **Publication bias / small-study effects**: funnel plot asymmetry, Egger's test. Tests need
   at least 10 studies (Handbook ch. 13); fewer = cannot assess, say so. Small studies with big
   effects plus large studies near zero = suspect. Asymmetry has other causes (heterogeneity, chance).
6. **Risk of bias of included studies** (RoB 2 for RCTs, ROBINS-I v2 for non-randomised): does the
   effect survive a sensitivity analysis restricted to low-risk studies?
7. **Conflicts of interest and funding** of the review and its studies.
8. **Retractions** among included studies (Retraction Watch database, Crossref).

## 5. Rate certainty with GRADE

Start: RCT evidence = high, observational = low (Core GRADE, BMJ 2025, keeps this logic).
Rate **down** for: risk of bias, inconsistency, indirectness, imprecision, publication bias.
Rate **up** (observational only, if no reason to rate down): large effect, dose-response,
plausible confounding that would reduce the effect.

| Certainty | Meaning | Words for the user |
|---|---|---|
| High | Further research very unlikely to change the estimate | "X reduces Y" |
| Moderate | Probably close to the true effect | "X probably reduces Y" |
| Low | True effect may be substantially different | "X may reduce Y" |
| Very low | Very uncertain | "We are very uncertain whether X affects Y" |

These phrasings follow Cochrane / GRADE plain-language guidance. Use them consistently.

## 6. Label the state of agreement honestly

| Label | Signs | How to describe |
|---|---|---|
| Consensus | Convergent syntheses; major bodies agree; dissent is rare and not supported by new data | "The scientific consensus is..." with the body and year |
| Consensus with open details | Core agreed, magnitude or mechanism debated | Separate the settled core from the debated part |
| Active controversy | High-quality syntheses or bodies disagree; ongoing trials | "Experts disagree because..." and give both lines of evidence |
| Frontier | Few studies, new field, preprints | "Early evidence suggests... not yet established" |
| Fringe | Claim contradicts strong evidence; proponents outside peer review or with interests | "Not supported by evidence" and say why; do not present as one side of a debate |

- **Quantitative consensus studies** exist for some topics: climate change caused by humans
  97% of abstracts taking a position (Cook et al. 2013), over 99% (Lynas et al., Environ Res Lett 2021).
  Cite them with their method (abstract coding), not as a vote.
- **Consensus is not a headcount** of scientists or papers. It is convergence of independent lines
  of evidence, expressed by bodies with a transparent process. Petitions of "1,000 scientists"
  are not consensus evidence.
- **False balance**: giving equal space to a fringe position misinforms. Proportion follows evidence.
- Separate **science** (what is) from **policy** (what to do): consensus on facts can coexist with
  legitimate disagreement on values and trade-offs.

## 7. When a new contrarian result appears

Update toward it only in proportion to its weight. Ask:
- Is it one study against a synthesis of many? Then it moves the estimate a little, not to its side.
- Design and size: pre-registered, adequately powered, independent replication?
- Does it explain why earlier evidence was wrong (a bias that affects all prior studies)?
- Plausibility and prior: extraordinary claims need strong evidence; most surprising findings
  shrink or vanish on replication (Open Science Collaboration, Science 2015: 36% of 100 psychology
  replications significant).
- Preprint or press release only? Wait for full methods; check PubPeer comments.
- Who funds or promotes it?
Consensus does change (H. pylori and ulcers, dietary fat guidance), but through accumulating
replicated evidence, not one paper.

## 8. No synthesis exists: run a rapid review

Follow the Cochrane rapid review methods guidance (Garritty et al., BMJ 2024;384:e076335,
24 recommendations). Minimum honest version:
1. Write the PICO, inclusion criteria and outcomes before searching; involve the user to set scope.
2. Search at least 2 databases (PubMed plus Epistemonikos, OpenAlex or Scopus) and trial registries;
   record exact query strings and the date. Limit by date or language only with justification.
3. Screen: dual-screen at least 20% of titles/abstracts, then one reviewer screens the rest with a
   second screening all excluded abstracts; at full text, a second reviewer checks all exclusions.
4. Extract with a fixed form; one extractor plus verification of key data.
5. Risk of bias with a validated tool (RoB 2, ROBINS-I v2); one rater plus verification.
6. Synthesise narratively (SWiM guideline) unless studies are similar enough to pool; rate GRADE
   for the main outcomes.
7. Report shortcuts taken and their likely effect; give a PRISMA-style flow with counts.
A full systematic review (protocol on PROSPERO, dual screening) is the user's own project: point
to `deep-research` and `academic-writing` for that workflow.

## 9. Write the answer for the user

Template:
1. **Bottom line** in one sentence with a GRADE word ("probably", "may") and the state label.
2. **Best source**: body or review, year, what it covered.
3. **Size of effect** in absolute terms ("about 2 fewer cases per 1,000 people over 5 years").
4. **Why not more certain**: the main reasons rated down.
5. **What would change the answer**: ongoing trials, missing populations.
6. **Disagreements** between bodies, and whether they are about evidence or values.

Traps:

| Trap | Fix |
|---|---|
| Citing one striking study as "science says" | Find the synthesis; place the study within it |
| "No evidence of effect" read as "evidence of no effect" | Check CI width; say "not shown" when imprecise |
| Relative risk only ("doubles the risk") | Give baseline and absolute risk |
| Pooled average applied to a subgroup | Check heterogeneity and prediction interval |
| Old review cited as current | Check search date; look for newer large trials |
| Low-quality meta-analysis trusted for being a meta-analysis | AMSTAR 2 critical domains |
| Fringe view presented as half of a debate | Label it fringe with the reason |
| Medical advice to an individual | Give the evidence; refer to a clinician for personal decisions |

Health questions: this is evidence information, not medical advice; for personal treatment, the
user should consult a health professional.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- [ ] Question written as PICO/PECO with the outcome that matters.
- [ ] Highest available synthesis found, dated, and its quality checked (AMSTAR 2 or body's process).
- [ ] Newer studies after the review's search date checked.
- [ ] Effect given with CI and in absolute terms; heterogeneity and publication bias addressed.
- [ ] GRADE certainty stated with the reasons rated down, worded with the matching phrase.
- [ ] State of agreement labelled (consensus, controversy, frontier, fringe) with the evidence for that label.
- [ ] Rapid review, if done, reports its criteria, queries, dates, counts and shortcuts.
- [ ] Every key claim cites a body, review or study with year.
