---
name: english-language-variants
description: Choosing and applying an English variant (en-US, en-GB, en-CA, en-AU, en-NZ, en-IE, en-IN, en-ZA, en-SG, international English) - spelling (-ize or -ise, Oxford spelling, -our, -re, doubled l), vocabulary (lift, elevator, CV, résumé), grammar (collective nouns, gotten), punctuation (quotation marks, Oxford comma, Mr or Mr.), dates, units, lakh and crore, business and legal terms (Ltd, LLC, solicitor, attorney, VAT, sales tax), plain English for global readers and spellchecker or Vale setup. Use when writing, converting or reviewing English for a specific country, choosing US or UK English, making a document consistent in one variant, or writing for non-native readers. Mots-clés FR — anglais américain, anglais britannique, anglais US ou UK, orthographe américaine, orthographe britannique, variante d'anglais, anglais international, anglais simplifié, format de date anglais, anglais canadien, anglais australien
license: MIT
---

# English Language Variants

Pick one variant per document and apply it to spelling, vocabulary, punctuation, dates, numbers
and legal terms. Mixed variants look careless and can change meaning (01/02/2026, "billion" in
old British texts, "table a motion").

Scope: English variants. FR↔EN translation: `fr-en-translation`; translation process:
`translation-localization`; French variants: `french-language-variants`; cultural adaptation
beyond language: `cultural-adaptation`; locale formats in code (CLDR, `Intl`):
`software-internationalization`; editing passes: `technical-editing`.

Long tables (spelling pairs, vocabulary, business and legal terms per country): open
[references/vocabulary.md](references/vocabulary.md) when converting or reviewing a text.

## 1. Choose the variant

| Reader or context | Variant | Authority to follow |
|---|---|---|
| US customers, US company, US law | en-US | Merriam-Webster; Chicago Manual of Style (books, 18th ed.) or AP Stylebook (news, PR) |
| UK, or EU institutions | en-GB | Oxford or Cambridge dictionaries; GOV.UK style guide (public sector); EU Interinstitutional Style Guide / English Style Guide (EU) |
| Academic or publisher "Oxford spelling" | en-GB-oxendict (-ize with British -our) | Oxford dictionaries, New Hart's Rules |
| Canada | en-CA | Canadian Oxford Dictionary; Canada.ca Content Style Guide and Writing Tips Plus (federal) |
| Australia | en-AU | Australian Government Style Manual; Macquarie or Australian Oxford dictionary |
| New Zealand, Ireland | en-NZ, en-IE | British base; local terms and te reo Māori words (NZ) |
| India, South Africa, Singapore | en-IN, en-ZA, en-SG | British spelling base; local number formats and terms |
| Global, non-native readers | International English | One base spelling (state which) + plain-English rules (section 6) |

Unstated target: follow the variant already in the source or the client's existing documents;
otherwise en-US for US/global tech products, en-GB for UK, EU and most Commonwealth readers.
State the choice. In code, docs and UI strings, set the locale tag explicitly (`en-US`,
`en-GB`), never bare `en` when formats matter.

## 2. Spelling rules

| Pattern | US | UK | CA | AU/NZ/IE/IN/ZA |
|---|---|---|---|---|
| -ize / -ise (organize) | -ize | -ise usual; -ize in Oxford spelling | -ize | -ise |
| -yse / -yze (analyse) | -yze | -yse | -yze | -yse |
| -our / -or (colour) | -or | -our | -our | -our (AU "Labor Party" is a proper name) |
| -re / -er (centre) | -er (theater; "Center" in names) | -re | -re | -re |
| Doubled l (travelled, cancelled) | single l | double l | double l | double l |
| -ence / -ense (licence noun) | license | licence (noun), license (verb) | as UK | as UK |
| -ogue (catalogue) | catalog (dialog in UI) | catalogue | catalogue | catalogue |
| ae/oe (paediatric, oestrogen) | e | ae/oe | ae/oe or e (check dictionary) | ae/oe |
| Program(me) | program | programme (computer program) | program | program (AU), programme (NZ, IE) |

- Keep proper names as written: "World Health Organization", "Pearl Harbor", "Australian
  Labor Party", "Lincoln Center", product names.
- Canadian spelling is mixed (colour + organize + tire + cheque); there is no single rule:
  follow the Canadian Oxford Dictionary.
- Code identifiers and APIs are US spelling (`color`, `initialize`, `License` file names) even
  in en-GB prose: never "fix" them.

## 3. Grammar and usage

| Point | US | UK/Commonwealth |
|---|---|---|
| Collective nouns | singular: "the team is" | singular or plural: "the team are" common |
| Past participle of get | gotten (acquired), got (possess) | got |
| Present perfect with just/already | "I just ate" acceptable | "I've just eaten" preferred |
| Prepositions | on the weekend, different than/from, Monday through Friday, write me | at the weekend, different from/to, Monday to Friday, write to me |
| Shall | rare, legal only | first-person offers ("Shall I...?") |
| Mandative subjunctive | "insist that he be" | "insist that he should be" also common |
| Dates in speech | March fourth | the fourth of March |
| Billion | 10^9 | 10^9 (long scale 10^12 only in pre-1974 UK texts) |

## 4. Punctuation and abbreviations

| Point | US | UK | AU (Style Manual) | CA |
|---|---|---|---|---|
| Primary quotation marks | "double" | 'single' in publishing (double also common) | 'single' | "double" |
| Comma/period with closing quote | inside always | inside only if part of the quote | as UK | as US |
| Serial (Oxford) comma | yes (Chicago, MLA; AP: no) | mostly no, use for clarity | not by default, use for clarity | per house style |
| Mr, Dr, Mrs, St | Mr., Dr. | Mr, Dr (no point on contractions) | Mr, Dr | Mr., Dr. (usual) |
| e.g., i.e. | e.g., i.e., with comma | eg, ie or e.g. per house style (GOV.UK: "for example") | eg, ie | e.g., i.e. |
| Dashes | em dash closed—like this | spaced en dash – like this | spaced en dash | either, consistent |

Apostrophes in plurals ("1990s", "KPIs") take no apostrophe in all variants.

## 5. Dates, times, numbers, units, money

| | en-US | en-GB | en-CA | en-AU | en-IN | en-ZA |
|---|---|---|---|---|---|---|
| Short date (CLDR) | 3/4/26 (M/D) | 04/03/2026 (D/M) | 2026-03-04 | 4/3/26 | 04/03/26 | 2026/03/04 |
| Long date | March 4, 2026 | 4 March 2026 | March 4, 2026 | 4 March 2026 | 4 March 2026 | 04 March 2026 |
| Time | 2:05 PM | 14:05 | 2:05 p.m. | 2:05 pm | 2:05 pm | 14:05 |
| 1234567.89 | 1,234,567.89 | 1,234,567.89 | 1,234,567.89 | 1,234,567.89 | 12,34,567.89 | 1 234 567,89 (CLDR); dot common in business |
| Week starts | Sunday | Monday | Sunday | Monday | Sunday | Sunday |
| Units | US customary (ft, lb, °F, gal US) | metric + miles, mph, pints, stones | metric officially; feet/lb in daily speech | metric | metric | metric |

- **Numeric dates are ambiguous across variants: write the month in words, or ISO 8601
  (2026-03-04) in tables, filenames and data.** Never 03/04 for an international reader.
- India: 1 lakh = 100,000 (1,00,000), 1 crore = 10,000,000 (1,00,00,000). Write "₹2.5 crore
  (₹25 million)" for global readers.
- Currency: "$" is ambiguous (USD, CAD, AUD, NZD, SGD): use "US$", "A$", or ISO codes.
  US gallon 3.785 L vs imperial gallon 4.546 L; US ton 907 kg vs tonne 1,000 kg.
- Fiscal and tax years differ (US federal government 1 Oct; UK personal tax 6 April; AU 1 July;
  NZ tax year 1 April; India and Canadian federal government 1 April): name the dates, not
  "FY26".
- Generate formats with a CLDR library (Babel, ICU, `Intl`), not by hand.

## 6. International (global) English

For readers whose first language is not English, and for text that will be machine-translated:

1. One base spelling, stated (en-US or en-GB); keep it.
2. Sentences under 20-25 words; one idea each; active voice; subject-verb-object.
3. One term per concept; no synonyms for variety. Define acronyms at first use.
4. No idioms, phrasal verbs where a single verb exists ("set up" → "configure", "find out" →
   "discover"), sports metaphors, humor, or cultural references.
5. Keep "that" and articles even where optional; avoid "-ing" ambiguity ("Testing documents"
   = documents for testing, or the act of testing?).
6. Unambiguous dates, times with time zone (UTC offset), metric units with conversion only if
   needed, ISO currency codes.
7. For regulated technical documentation (aerospace, defence, industry), use ASD-STE100
   Simplified Technical English: controlled dictionary and writing rules (max 20 words per
   procedural sentence). Enforce with Vale or a commercial checker.

## 7. Business, legal and admin terms

Equivalents are approximate: legal concepts differ by jurisdiction, so translate the concept
and keep the original term when it matters (contracts, filings). Full table:
[references/vocabulary.md](references/vocabulary.md).

- Company suffixes: US Inc., Corp., LLC; UK Ltd, plc, LLP; CA Inc., Ltd., Ltée; AU Pty Ltd,
  Ltd; IN Pvt Ltd; ZA (Pty) Ltd; SG Pte Ltd. Never "convert" a legal name.
- Lawyers: US attorney, lawyer; England and Wales solicitor and barrister; Scotland solicitor
  and advocate; Canada lawyer (barrister and solicitor).
- Tax: VAT (UK, IE, ZA, EU), GST (CA, AU, NZ, IN, SG), US state sales tax added at checkout:
  prices shown tax-inclusive in UK, EU, AU, NZ; tax-exclusive in US and usually CA.
- Privacy: GDPR/UK GDPR vocabulary (controller, processor, data subject, lawful basis) vs
  US state laws such as CCPA/CPRA (business, service provider, consumer, "sale" and "sharing",
  opt-out). Do not mix the vocabularies in one notice (`gdpr-compliance`).

## 8. Tooling and consistency

- Set the document and spellchecker language to the exact variant (LibreOffice, Word,
  Google Docs, VS Code `cSpell.language: "en-GB"`). LanguageTool supports en-US, en-GB, en-CA,
  en-AU, en-NZ, en-ZA.
- Vale: write a `Vale.Spelling` or `substitution` rule for your variant (e.g. `-ize` to `-ise`),
  start from the Microsoft or Google style packages (US-based) and override.
- Conversion pass order: spelling (search the patterns in section 2), vocabulary, punctuation
  and quotes, dates and numbers, units, legal terms; then a read-through for meaning changes
  (pants, fanny, rubber, table, quite, public school).
- Hyphenation and capitalization in titles: US title case (Chicago, AP) vs UK sentence case
  common (GOV.UK, many UK publishers). Follow the house style.

## Traps

| Trap | Fix |
|---|---|
| "-ise" mechanically replaced in "advertise", "exercise", "surprise", "compromise" | These are -ise in all variants; review replacements |
| Converting "program" to "programme" in software contexts | UK: computer program, but TV/event programme |
| "license"/"licence", "practice"/"practise" mixed in UK text | UK: noun -ce, verb -se |
| US date order in a UK/EU contract | Month in words or ISO 8601 |
| "Quite good" read by a Briton (meaning: fairly) or an American (meaning: very) | Say what you mean ("good", "acceptable") |
| "Table the item" (UK: discuss now; US: postpone) | "Discuss now" / "postpone" |
| Lakh/crore figures in a global report | Convert, keep the original in brackets |
| Spellchecker set to "English" (usually en-US) on a UK document | Set en-GB explicitly |
| Renaming "Inc." to "Ltd" or "attorney" to "solicitor" in a legal context | Keep originals; gloss if needed |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- One variant is chosen, stated, and set in the spellchecker and locale tags.
- Spelling, vocabulary, quotation marks, abbreviations and serial comma follow that variant or
  the named house style; proper names and code identifiers kept as written.
- Dates use words or ISO 8601; currencies and units are unambiguous; Indian number formats
  converted for non-Indian readers.
- Legal names, legal terms and privacy vocabulary match the governing jurisdiction.
- A search for the section 2 patterns finds no unintended mixed forms.
