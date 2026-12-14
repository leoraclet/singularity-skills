---
name: technical-reports
description: Writing engineering and technical reports people can act on — test and validation reports, lab reports, analyses, feasibility and trade studies, failure and investigation reports, and executive summaries — with conclusion-first structure, honest results and uncertainty, clear figures and tables, and recommendations tied to evidence. Use when writing or reviewing a test report, analysis, study, investigation, evaluation, benchmark write-up, or any report that informs a decision. Mots-clés FR — rapport technique, rapport d'essai, compte rendu de test, rapport de laboratoire, étude de faisabilité, rapport d'analyse, analyse de défaillance, synthèse pour décideurs, recommandations, résultats, conclusions.
license: MIT
---

# Technical Reports

A report exists to support a decision. The reader should get the answer in 30 seconds, the
evidence in 5 minutes, and full reproducibility from the appendix.

## 1. Structure (conclusion first)

```
Title: specific (what, on what, result) — "Bracket v3 passes 10k-cycle fatigue at 120 N"
Summary (≤ 1/2 page): question, answer, key numbers, recommendation, main risk/limit
1. Purpose and scope: question asked, what is in/out, acceptance criteria
2. Method: setup, samples, equipment (model, calibration), procedure, data processing
3. Results: data against criteria, figures/tables, uncertainty
4. Discussion: interpretation, anomalies, limitations, alternative explanations
5. Conclusions and recommendations: each traced to a result
Appendices: raw data location, scripts, full logs, photos, config/versions
```

Scientific/lab audiences expect IMRaD (Introduction, Methods, Results, and Discussion); keep the
summary-first rule anyway.

## 2. Results honestly

- Every number with units, sample size, and uncertainty or spread (CI, min/max, σ)
  (`data-analysis-statistics`). Significant figures match the measurement.
- Measurement uncertainty per the GUM (JCGM 100): combine Type A (statistical, from repeats)
  and Type B (calibration certificates, resolution, datasheet) components; report the
  expanded uncertainty with its coverage factor, e.g. "12.47 ± 0.06 mm (k = 2, about 95%)".
  Round the uncertainty to 1-2 significant digits and the value to the same decimal place.
- A pass decision near the limit depends on the uncertainty: state the decision rule used
  (e.g. guard band, or simple acceptance) as ISO/IEC 17025 labs must.
- State pass/fail against the **pre-stated** criterion; don't move criteria after seeing data.
- Report negative and inconclusive results and anomalies; say what was not tested.
- Separate observation ("output dropped to 3.1 V at 2 A") from interpretation ("likely current limit").

## 3. Figures and tables

One message per figure, stated in the caption as a sentence ("Efficiency stays above 90% from
0.5 to 3 A"). Labeled axes with units, readable fonts, limits/criteria drawn on the chart,
consistent colors across figures. Tables for exact values; charts for trends
(`technical-diagrams`). Refer to every figure in the text. Typesetting the report: `latex` or `typst`.

## 4. Recommendations

Specific, actionable, owned: "Change R12 to 4.7 kΩ (rev C); retest load step" beats
"consider improving stability". Rank by impact; state cost/risk of each; include "do nothing"
when relevant.

## 5. Failure / investigation reports

Timeline of facts → what happened (symptom, scope) → root cause with evidence (and how it was
confirmed, e.g. reproduced and fixed) → contributing factors → corrective actions (fix) and
preventive actions (stop recurrence) with owners and dates. Blameless: systems and conditions,
not people. 8D or 5-whys formats where the organization uses them.

## Red flags

| Symptom | Fix |
|---|---|
| Summary describes the work, not the result | Rewrite as findings and numbers |
| "Results look good" | State number vs criterion |
| Conclusion with no supporting result | Delete it or add the evidence |
| Method can't be repeated | Add equipment, versions, settings, sample IDs |

Research papers, peer review, preprints and theses: see `academic-writing`; grant applications: `grant-proposals`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The summary alone answers the question with numbers and a recommendation, every conclusion
traces to a result, results have units and uncertainty, and the method is repeatable.
