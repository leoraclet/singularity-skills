---
name: translation-localization
description: Professional translation and localization process for any language pair - brief, source analysis, terminology and glossaries, translation memory, CAT tools (OmegaT, Trados, memoQ, Phrase, Weblate, Crowdin), machine and LLM translation with post-editing (ISO 18587), quality per ISO 17100 and MQM, LQA, back-translation, XLIFF, PO, TMX and TBX files, DTP and text expansion, GDPR when sending text to MT, sworn or certified translation and apostille, quotes and per-word pricing. Use when translating or localizing a document, website, app strings or contract, post-editing machine translation, building a glossary, reviewing a translation, choosing a CAT or MT tool, or ordering a certified translation. Mots-clés FR — traduction, traduire un document, localisation, traducteur assermenté, traduction certifiée, post-édition, traduction automatique, mémoire de traduction, glossaire, outil de TAO, relecture de traduction, devis de traduction, tarif au mot, apostille.
license: MIT
---

# Translation and Localization

Translate **meaning, function and effect for a defined reader**, never words. Every job starts
with a brief and ends with a second pair of eyes; everything between is controlled by
terminology and a translation memory.

Scope: process for any pair. FR↔EN specifics (false friends, typography): `fr-en-translation`.
Regional French: `french-language-variants`; English variants: `english-language-variants`.
Marketing transcreation and non-verbal adaptation: `cultural-adaptation`. Engineering i18n
(string externalization, ICU, plurals, RTL code): `software-internationalization`. Replying to
users in their language: `multilingual-interaction`.

## 1. Agent rules when translating (always)

1. **Ask or infer the brief** before a long or high-stakes job (section 2). For a short text,
   state the assumptions you used (target locale, register) in one line after the output.
2. **Keep intact**: placeholders (`{name}`, `%s`, `%1$d`, `{{count}}`), HTML/XML tags and
   attributes, Markdown syntax, code, URLs, file paths, commands, variables, keys, numbers'
   values. Translate only human-readable text and `alt`/`title` text. Count placeholders and
   tags in source and target: they must match.
3. **Do not translate** unless asked: personal names, brand and product names, trademarks,
   company legal forms used as identifiers, registration numbers (SIRET, VAT, IBAN), law and
   article references, addresses (keep postal format of the destination country), quoted
   titles of works with an official translation (use that one, else keep and gloss).
4. **Flag, don't guess**: ambiguity in the source (who is "they", which meaning of a polysemous
   term), source errors, missing context for UI strings. Pick the safer reading, translate,
   and list the flag in a translator's note, never inside the target text.
5. **Preserve legal and numeric content exactly**: amounts, dates, deadlines, negations,
   quantifiers ("at least", "up to"), modal force (shall/must/may, doit/peut). Re-check them
   one by one after translating.
6. **One term, one translation** across the document (and with the client glossary). Same
   source segment, same target, unless context differs.
7. **Convert locale conventions** (dates, numbers, units, currency formats, quotation marks,
   typography) to the target locale; do not convert the values of currency or units unless
   the brief says so.
8. **Length**: UI and DTP have limits. Respect stated character limits; flag where impossible.
9. **Mark MT/LLM output** as such when delivering to a client who did not order post-editing;
   never present raw machine output as professional human translation.

## 2. The brief (ISO 17100 calls it the project specification)

| Item | Why it changes the output |
|---|---|
| Purpose and use (publish, understand, legal filing, court, print, UI) | Gist vs publishable vs certified |
| Audience and target locale (fr-FR, fr-CA, en-US, en-GB...) | Spelling, terms, formats |
| Register and voice (tu/vous, formal/casual, brand voice) | Tone, pronouns |
| Reference material: glossary, TM, style guide, previous versions | Consistency |
| Do-not-translate list | Brands, product names, UI labels kept in English |
| Format and tools (DOCX, InDesign IDML, XLIFF, PO, JSON) | Workflow and DTP |
| Limits: length, deadline, budget, confidentiality | MT allowed or not |
| Quality level: raw MT, light PE, full PE, human + revision, + review | Cost and risk |

## 3. Workflow (ISO 17100-style)

1. **Analysis**: word count and TM match analysis (100 %, fuzzy 75-99 %, new), repetitions,
   file preparation (extract text to XLIFF; check OCR quality on scans).
2. **Terminology extraction**: list key terms (product terms, legal terms, recurring noun
   phrases), research them (termbases: IATE, Termium, FranceTerme, OQLF GDT), get client
   approval for disputed ones, store in a glossary/termbase (TBX or CSV).
3. **Translation** in a CAT tool, with TM and glossary live; QA checks on.
4. **Self-check** by the translator: completeness, numbers, terms, tags.
5. **Revision** (mandatory in ISO 17100): a second qualified linguist compares source and
   target (bilingual "4-eyes" check). Without it, a delivery is not ISO 17100.
6. **Review** (optional, monolingual, domain expert) for fitness for purpose; **proofreading**
   of the final layout after DTP.
7. **Final verification and delivery**; update TM and glossary with the validated version.

**Back-translation** (independent translator renders the target back, then compare) only for
high-risk content: clinical trial patient material, questionnaires, safety labels, legal
clauses where meaning shift is costly. It checks meaning, not quality of style.

## 4. Machine translation and LLMs

| Quality level | Use for | Process |
|---|---|---|
| Raw MT | Gisting, internal understanding, triage | No PE; label it |
| Light post-editing | Internal docs, knowledge base, short shelf life | Fix meaning, omissions, terms; ignore style |
| Full post-editing (ISO 18587) | Publishable content | Result indistinguishable from human translation |
| Human translation + revision | Marketing, legal, medical, safety, literary, UI | MT at most as suggestion |

- LLM prompting for translation: give the brief, glossary, do-not-translate list, 1-2 example
  segments from the TM, and ask for output only. Translate in chunks with overlap context; then
  run a separate check pass (terms, numbers, tags, omissions) rather than trusting one pass.
- MT and LLM failure modes: dropped sentences or negations, hallucinated additions, inconsistent
  terms across chunks, wrong register (tu/vous), literal idioms, false friends, gender
  agreement guesses, units silently converted, placeholders translated or reordered.
- Never use MT/LLM alone for: certified/sworn translation, contracts to be signed, medical
  instructions, safety warnings, regulatory labeling, without a qualified human revising.

## 5. Confidentiality and GDPR

- Pasting text into a free MT or chatbot may let the provider store and train on it. Check
  the terms; prefer paid tiers with no-retention and a data processing agreement (DPA), or a
  self-hosted engine for sensitive content.
- Personal data in the text (names, health, HR files) = GDPR processing; the MT provider is a
  processor: DPA required, check transfers outside the EU (`gdpr-compliance`).
- Under NDA, client documents go only to tools the client authorized; tell vendors in the PO.

## 6. CAT tools and file formats

| Need | Default | Alternatives |
|---|---|---|
| Free desktop CAT, any document | OmegaT (GPL-3.0) | Trados Studio, memoQ (paid, industry standard for agencies) |
| Cloud TMS, teams | Phrase, memoQ TMS (paid) | Weblate (FOSS) |
| Software strings, continuous localization | Weblate (GPL-3.0, self-host) | Crowdin, Lokalise (paid); details in `software-internationalization` |
| File conversion and QA scripting | Okapi Framework, Translate Toolkit | |

| Format | Holds | Note |
|---|---|---|
| XLIFF 1.2 / 2.x | Bilingual segments for exchange | Tools differ in 2.x support; test a round trip |
| PO (gettext) | Software strings with context, plurals | `msgctxt` for context; keep `#,` flags |
| TMX | Translation memory exchange | Export TM at the end of every job |
| TBX | Termbases | CSV is fine for small glossaries |
| IDML, DOCX, HTML, JSON, YAML | Source documents | Pre-flight: hidden text, tracked changes, embedded images with text |

## 7. Layout, length and DTP

- Text expansion: EN→FR/DE/ES typically +15-30 % for running text, much more for short UI
  labels (up to +100 % or more for 1-word strings); CJK often shorter in characters. Plan
  layout space; check truncation in the final render.
- Text in images, charts, screenshots, videos (subtitles) is extra work: ask for source files.
- After DTP, a linguist checks the final PDF: line breaks, hyphenation, non-breaking spaces,
  fonts with all diacritics, hidden or overset text.

## 8. Certified and sworn translation (France)

- In France the official term is **traducteur expert judiciaire** (commonly "traducteur
  assermenté"): registered on the list of a cour d'appel or the Cour de cassation. Find one
  via the service-public.gouv.fr finder or the court's published list; check the list date.
- The sworn translator signs, stamps and attaches the translation to the source (or a copy).
  French administrations generally require it for foreign civil-status acts, diplomas, court
  documents. Foreign authorities may require their own sworn translators: ask the receiving
  authority first.
- **Apostille / légalisation** authenticates the signature on a public act, not the
  translation. Since the 2024 reform (décret 2024-1200) the notariat issues apostilles (from
  1 May 2025) and legalisations (from 1 September 2025) for French public acts; verify
  current procedure on service-public.gouv.fr. Order matters: ask whether the receiving
  country wants the apostille on the original, on the translation, or both.
- Information, not legal advice; for court or immigration filings confirm requirements with
  the receiving authority or a lawyer.

## 9. Quotes and pricing

- Unit: per source word (EU norm), per target line or page (sworn translation often per page),
  per hour (revision, PE, DTP), plus a minimum fee for small jobs. Rush (under ~24-48 h) and
  weekend surcharges are common.
- TM discounts on fuzzy/100 % matches ("grille de remise"): agree on the grid in writing.
- Rates vary by pair, domain and country: consult the SFT practices and rates survey and current
  agency quotes; do not invent a market rate (verify current).
- Throughput guide for planning: a professional translates roughly 2,000-3,000 words/day of
  general text, revision ~1,000 words/hour, full PE faster than translation only when MT is
  good for that domain and pair. Treat as planning estimates.
- Quote contents: scope and files, word count method, quality level, deadline, price, rights
  of use, confidentiality, revision rounds.

## 10. Quality evaluation (LQA)

- Use MQM-Core dimensions: terminology, accuracy, linguistic conventions, style, locale
  conventions, audience appropriateness, design and markup. Severities and the usual penalty
  weights (MQM scoring example): neutral 0, minor 1, major 5, critical 25; score per 1,000 words against an agreed
  pass threshold. A single critical error (safety, legal meaning, offensive content) fails.
- Sample: whole text if short or high-risk; otherwise a random 1,000-2,000-word sample per file.
- Report each error with segment, category, severity, correction. Disputes: arbitrate with
  the glossary and brief, not taste.
- Automatic metrics (COMET, BLEU) compare systems; they do not certify a single delivery.

## Traps

| Trap | Fix |
|---|---|
| Translating with no locale or audience | Brief first, or state assumptions |
| Placeholder translated or deleted (`{count}` → `{compte}`) | Tag/placeholder QA check in CAT tool |
| Term varies across chapters (MT chunks) | Glossary in prompt; terminology QA pass |
| Negation or number lost | Numbers and negation checklist pass |
| Concatenated UI strings | Ask dev for full sentences (`software-internationalization`) |
| "Certified" interpreted differently by destination | Ask receiving authority what it accepts |
| Confidential text in free MT | Paid tier with DPA or self-hosted |
| Final PDF never checked after DTP | Linguistic proofreading of layout |
| Literal translation of slogans | Transcreation (`cultural-adaptation`) |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- A brief (or stated assumptions) defines purpose, audience, locale, register, quality level.
- Every segment is translated; no source text left, nothing added or omitted.
- Placeholders, tags, code, numbers, dates, amounts and negations match the source one by one.
- Glossary terms and do-not-translate items are applied consistently.
- Locale conventions (dates, numbers, quotes, typography) follow the target locale.
- A second linguist (or, for agent work, a separate check pass) revised against the source;
  ambiguities are listed in a translator's note.
- For certified work: translator, apostille/legalisation and format match the receiving
  authority's written requirements.
