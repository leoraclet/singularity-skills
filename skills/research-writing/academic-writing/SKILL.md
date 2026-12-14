---
name: academic-writing
description: Writing and publishing research papers and theses — IMRaD structure, abstracts and introductions (CARS move model), methods and results that can be reproduced, figures and tables, citations and reference management (Zotero, Better BibTeX, CSL), choosing a venue (journals vs conferences, rankings, predatory-journal checks), submission, cover letters, responding to peer review, preprints and open access (arXiv, bioRxiv, HAL, Zenodo, rights retention, French and Horizon Europe mandates), authorship and CRediT, AI-use disclosure, research ethics and code and data availability, and doctoral theses in France. Use when drafting, revising or submitting a paper, writing an abstract or rebuttal, picking a journal or conference, depositing a preprint, or writing a PhD thesis. Mots-clés FR — article scientifique, rédaction scientifique, publication, revue, soumission, relecture par les pairs, réponse aux reviewers, résumé, état de l'art, prépublication, HAL, thèse, doctorat, bibliographie, Zotero
license: MIT
---

# Academic Writing and Publishing

Typesetting: `latex` (most venues, arXiv) or `typst`. Literature search and source evaluation:
`deep-research`. Plots: `data-visualization`. Non-academic engineering reports:
`technical-reports`. Statistics: `data-analysis-statistics`. Funding: `grant-proposals`.

## 1. Before writing

1. **One-sentence contribution**: "We show X, which enables Y, using Z." If you cannot write it,
   the paper is not ready. List 2-4 contributions; each must be backed by a result.
2. **Pick the venue first** (section 5): it fixes length, format, audience and style.
3. Outline as figures: sketch the 4-6 key figures/tables; the paper is the story connecting them.
4. Write in this order: figures and results → methods → introduction → discussion →
   conclusion → abstract → title. Polish the abstract and introduction most: most readers stop there.

## 2. Structure (IMRaD and variants)

| Section | Job | Common failure |
|---|---|---|
| Title | Searchable claim or topic, 10-15 words | Cute, vague, no keywords |
| Abstract | Context, gap, approach, key quantitative result, implication; 150-250 words | No numbers; "results are discussed" |
| Introduction | CARS (below), ending with contributions list and paper roadmap | Long history lesson |
| Related work | Grouped by approach, contrasted with yours | Annotated bibliography |
| Methods | Enough detail to reproduce: materials, parameters, data, code, statistics plan | "Standard methods were used" |
| Results | Findings in order of importance, with uncertainty; no interpretation creep | Methods mixed in, no error bars |
| Discussion | Meaning, comparison with prior work, **limitations**, threats to validity | Repeats results; hides limitations |
| Conclusion | Claims recap and what comes next; no new results | New claims |

CS/engineering conference papers often merge into Introduction, Background, Approach,
Evaluation, Related work, Conclusion. Follow the venue's template and norms over IMRaD.

**CARS model** (Swales) for introductions:
1. Establish the territory: why the area matters (2-4 sentences, cited).
2. Establish a niche: the specific gap, limitation or contradiction in prior work.
3. Occupy the niche: what you do, your contributions (bulleted), how the paper is organised.

Writing rules: one paragraph = one point, topic sentence first; past tense for what you did,
present for what is true; active voice is fine ("we measured"); define symbols and acronyms at
first use; same term for the same thing throughout; quantify ("3.2× faster", not "much faster").

## 3. Figures and tables

- Each figure answers one question; the caption states the takeaway and is self-contained
  (what is shown, conditions, n, what error bars mean).
- Vector formats (PDF/SVG) for plots; readable at print size (fonts at least ~8 pt after
  scaling); colour-blind safe palette; no 3D bars, no dual axes unless unavoidable.
- Tables for exact values; best result bolded only if it is significant; units in headers.
- Generate every figure from a script in the repository (see `data-visualization`); never
  hand-edit a plot.
- Images (microscopy, gels, blots): no selective enhancement; journals screen for manipulation.

## 4. Citations and reference management

- **Zotero** (free, AGPL) with the browser connector to capture metadata and PDFs; **Better
  BibTeX** plugin for stable citation keys and auto-exported `.bib` for LaTeX/Typst; Word and
  LibreOffice plugins for CSL styles. JabRef if you prefer a BibTeX-native tool.
- Cite the primary source you read, not a review that cites it; check every DOI resolves;
  check for retractions (Retraction Watch database is integrated in Zotero).
- Never cite an AI-generated reference without opening it: fabricated citations are a
  misconduct finding. Cite preprints as preprints; update to the published version.
- Self-citation only where relevant; reviewers notice citation padding.

## 5. Choosing a venue

1. Where do the papers you cite most appear? Shortlist 3-5 venues by scope fit.
2. Journals: check scope, impact indicators (field-normalised; SJR, JCR) only as one signal,
   time to first decision, APC (article processing charge), open-access options, acceptance
   rate. Conferences (CS, EE): CORE ranking, acceptance rate, proceedings indexing,
   whether a journal extension is allowed.
3. **Predatory check** (Think. Check. Submit.): spam invitations, guaranteed fast acceptance,
   fees revealed late, editorial board unverifiable, not in DOAJ (for OA journals) or the
   claimed indexes, fake impact factors. Verify indexing on the index's own site.
4. Check the journal's open-access policy against your funder's mandate (section 7) before
   submitting, not after acceptance.

## 6. Submission and peer review

- Follow the author guide exactly (length, anonymisation for double-blind, reference style,
  data availability statement, CRediT roles, competing interests, ORCID for all authors).
- Cover letter: what the paper shows, why it fits this venue, confirmation of originality and
  no parallel submission, suggested and excluded reviewers with reasons.
- **Authorship**: agreed before writing (ICMJE-style criteria in life sciences; CRediT to describe
  roles). AI tools cannot be authors (COPE); disclose AI use per the venue's policy.
- **Responding to reviews**:
  1. Wait a day; then split comments into numbered items, classify (fix, clarify, disagree).
  2. Response letter: quote each comment, reply politely, say exactly what changed and where
     (page/line or highlighted revision). Do the work rather than argue where feasible.
  3. Disagree with evidence, respectfully; give the editor a reason to side with you.
  4. Major revision: aim to resubmit within the deadline; ask for an extension early if needed.
  5. Rejection: revise using the reviews, then submit elsewhere promptly; do not resubmit
     unchanged.

## 7. Preprints and open access

- **Preprints**: arXiv (physics, maths, CS, EE, quant-bio; endorsement needed for new
  submitters, TeX source preferred), bioRxiv/medRxiv (life and health sciences; medRxiv
  screens for risk), HAL (French national open archive; linked to your institution and ORCID;
  also deposits to arXiv), Zenodo or Software Heritage for code and datasets with DOIs/IDs.
  Check the venue's preprint policy (almost all allow it; some medical journals restrict).
- **France**: the Code de la recherche (L533-4, loi République numérique 2016) lets authors of
  work at least half publicly funded deposit the accepted manuscript after at most 6 months
  (STM) or 12 months (SHS), whatever the publisher contract. ANR requires open access to
  funded publications with deposit in HAL and a **rights retention** statement (CC BY on the
  accepted manuscript) at submission; verify the current wording on anr.fr. National policy:
  Stratégie de science ouverte 2026-2033 (MESRE), with a first action plan 2026-2029.
- **Horizon Europe**: immediate open access to peer-reviewed publications in a trusted
  repository, CC BY (or equivalent), data FAIR "as open as possible, as closed as necessary".
  Hybrid-journal APCs are not eligible costs.
- Check publisher self-archiving rules in Open Policy Finder (formerly Sherpa Romeo).

## 8. Ethics and reproducibility

- Approvals (ethics committee, CNIL/GDPR for personal data, animal welfare) stated in Methods
  with reference numbers. Follow the field's reporting guideline (EQUATOR: CONSORT, PRISMA,
  STROBE, ARRIVE, etc.).
- Pre-register confirmatory studies where the field expects it; report all conditions tested,
  not only the winning ones; distinguish exploratory from confirmatory analyses.
- **Code and data availability**: public repository, tagged release with a DOI (Zenodo) or
  Software Heritage ID; licence (code MIT/Apache/GPL; data CC BY/CC0); README with exact
  environment (lock file or container) and one command reproducing each figure. See
  `git-workflow`, `python-engineering`.
- Plagiarism and text recycling: run the institution's similarity check; reuse of your own
  published text must be cited.

## 9. Theses in France

- Framework: arrêté of 25 May 2016 on doctoral training (amended, verify current) plus your
  **école doctorale** rules, which govern format, language, length, reviewers and deadlines:
  read them first. Doctorate typically 3 years full-time; an annual comité de suivi individuel.
- Thesis can be written in English in many EDs with a substantial French summary (Code de
  l'éducation language rules apply; check the ED). "Thèse sur articles" allowed by some EDs.
- Process: manuscript to two rapporteurs (HDR or equivalent) who report before the defence;
  jury composition rules (external members, gender balance); electronic deposit before the
  defence (STAR, then theses.fr); serment d'intégrité scientifique taken after the defence.
- Plan backwards from the defence date: rapporteurs need about 6-8 weeks; the ED needs the
  file weeks before. Reuse your papers as chapters with a common introduction and conclusion.

## Traps

| Trap | Fix |
|---|---|
| Abstract without the main number | State the key quantitative result |
| Introduction buries the contribution | Contributions bullet list by end of page 2 |
| Overclaiming ("solves", "first ever") | Claim what results support; cite neighbours |
| Signing away rights, breaking funder OA rules | Rights retention statement at submission; check policy first |
| Hand-made figures, unversioned data | Scripted figures, tagged repository with DOI |
| Arguing with reviewers instead of revising | Change the text; reply point by point |
| Citing unread or AI-suggested references | Open and verify every reference |
| Predatory invitation accepted | Think. Check. Submit. and index verification |

Building the literature search behind the related-work section: `literature-search`; reproducing a method you build on: `paper-implementation`.
- Before claiming "the literature shows", check the state of agreement and certainty with `evidence-synthesis-consensus`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The contribution fits in one sentence and every claim maps to a result; the abstract states the
gap, method and key numbers; figures are scripted, captioned and readable; every reference was
opened and resolves; the venue was checked for scope, legitimacy and open-access compatibility
with the funder; authorship, CRediT, AI-use, ethics and data/code availability statements are
complete; review responses address every comment with locations of changes; the accepted
manuscript is deposited (HAL/arXiv) as the mandate requires.
