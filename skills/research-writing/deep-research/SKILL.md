---
name: deep-research
description: Rigorous multi-source research and fact-checking — scoping the question, search strategy, source evaluation, triangulation, handling conflicting evidence, and writing a cited synthesis with calibrated confidence. Use when asked to research a topic, determine which option, tool, database or vendor is best and back it up with sources, evidence and citations, answer a question needing current or authoritative facts, verify a claim, or do a literature review. Mots-clés FR — recherche approfondie, état de l'art, revue de littérature, veille, vérifier une information, vérification des faits, sources fiables, synthèse documentée, comparer des fournisseurs, enquête, bibliographie.
license: MIT
---

# Deep Research

## 1. Scope

- Rewrite the request as **1 main question + 3-7 sub-questions** whose answers together answer
  it. Note the decision the research supports. It tells you what precision matters.
- Set the **time sensitivity** (does it need data from this year/month?), geography, and what
  counts as authoritative for this domain.
- Fix a budget (searches/sources) proportional to the stakes; stop when new sources stop
  changing the answer (saturation).

## 2. Search strategy

- Run searches for independent sub-questions **in parallel**. Vary phrasing: technical terms,
  the vocabulary practitioners use, the names of standards, "X vs Y", "X problems", "X postmortem".
- Go to **primary sources**: official docs/specs/standards, source code and changelogs, papers,
  datasheets, filings, raw data, the original announcement. Use secondary sources to find
  primaries, not as the final citation.
- Look for the **disconfirming** side deliberately: criticisms, failed replications, issue
  trackers, "deprecated", errata.
- For code/tools, the repo itself (README, releases, issues, last commit date) beats blog posts.

## 3. Evaluate each source

| Check | Ask |
|---|---|
| Authority | Who wrote it; are they positioned to know (maintainer, standards body, measured it)? |
| Evidence | Does it show data/method, or only assert? |
| Currency | Date? Still true for the current version? |
| Independence | Is it the vendor's own claim? Do "many sources" all trace back to one? |
| Incentives | Marketing, SEO content farm, affiliate, advocacy? |

Rank: primary measured/specified > reputable secondary with method > expert opinion >
uncited content. LLM-generated summaries and SEO listicles are leads, never evidence.

- **Read laterally** for an unfamiliar site: before reading it deeply, search what *others* say
  about the outlet or author (SIFT: Stop, Investigate the source, Find better coverage, Trace
  claims to the original). Don't judge a site by its own About page.
- **Papers**: check for retraction, expressions of concern, and errata (Retraction Watch
  database / Crossref, the publisher page) and whether it is a preprint not yet peer reviewed.
  One study is a lead; a systematic review or meta-analysis outranks single studies.
- Evidence strength for a health/science claim: say the study type (RCT, cohort, case report,
  model) and sample size; use GRADE-style certainty words (high, moderate, low, very low).

**Formal literature review / systematic review** (user asks for one, or the claim is
high-stakes): fix the question (PICO: population, intervention, comparison, outcome) and
inclusion criteria before searching; search ≥2 databases plus grey literature, recording the
exact query strings; screen titles/abstracts, then full texts, against the criteria; assess
risk of bias per study; report counts at each stage as a PRISMA 2020 flow (identified →
screened → excluded with reasons → included). Follow the Cochrane Handbook for method detail.

## 4. Synthesize

- **Triangulate**: important claims need ≥2 independent sources, or one authoritative primary.
- Conflicting evidence: report it, explain the likely reason (version, definitions, method,
  date), and say which you weight more and why. Don't average it away.
- Separate **what sources say** from **your inference**, and label the inference.
- Calibrate: "established", "likely", "contested", "unknown". Say what would resolve unknowns.

## 5. Report

Answer first (the bottom line), then key findings per sub-question with inline citations
(link + what it supports), then caveats/open questions. Every non-obvious factual claim gets a
citation. Quote exact numbers with units and dates. If you couldn't verify something, say so;
don't fill the gap from memory.

## Pitfalls

Citing a source you didn't open · trusting the search snippet · one source repeated by ten
sites · stale docs for a fast-moving tool · conflating "no evidence found" with "evidence of
absence" · fabricated or misremembered citations (verify every URL/title/author you output) ·
citing a retracted paper · a dead link (cite an archived copy, e.g. Wayback Machine, with its date).

Turning research into a publishable paper: see `academic-writing`.

For finding and applying the established practice use `best-practice-first`; for weak-signal exploration and invention where little prior art exists use `exploratory-innovation` (triage with `approach-triage`).

Finding papers, building Boolean/MeSH queries, legal full text and scholarly APIs: see `literature-search`; judging one paper in depth: `paper-appraisal`.
- What the whole body of science says (consensus, GRADE, meta-analysis reading, rapid reviews): `evidence-synthesis-consensus`; verdict on one viral or media claim: `scientific-fact-checking`.
Ongoing monitoring of a field (alerts, RSS, digests): `technology-watch`; patents as sources: `patent-search`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The bottom line answers the main question, every sub-question has an answer or an explicit
"unknown", each load-bearing claim cites a source you opened (≥2 independent or one primary),
conflicts are explained, and every finding carries a confidence label.
