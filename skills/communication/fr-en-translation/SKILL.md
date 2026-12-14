---
name: fr-en-translation
description: French to English and English to French translation in depth - false friends (actuellement, éventuellement, librairie, sensible, formation), structural shifts from French nominal style to English verbal style, register (tu, vous, you), typography conversion (non-breaking spaces, guillemets, decimal comma, capitalization, ordinals), dates, times, units and currency, French-only institutions (SIRET, Kbis, URSSAF, CDI, baccalauréat), legal cautions, termbases (FranceTerme, OQLF GDT, IATE, Termium) and official French terms for anglicisms. Use when translating, post-editing or reviewing any text between French and English, checking a translation for false friends or typography, or rendering French admin or legal terms in English. Mots-clés FR — traduire en anglais, traduire en français, traduction français-anglais, faux amis, anglicismes, typographie française, espace insécable, guillemets, version, thème, terminologie, équivalent anglais, relire une traduction.
license: MIT
---

# French ↔ English Translation

Process (brief, glossary, revision, MT post-editing, certified translation): follow
`translation-localization`. This skill covers what is specific to the FR↔EN pair. Regional
French (fr-CA, fr-BE, fr-CH): `french-language-variants`; US vs UK English:
`english-language-variants`. Greetings and closings in emails: `email-writing`.

Big tables (false friends, institutions, anglicisms): open
[references/false-friends-terminology.md](references/false-friends-terminology.md) when
translating or reviewing, and scan its false-friends table on every final check.

## 1. Before translating

1. Fix the target locale: en-US or en-GB (spelling, date order, "Ltd" vs "Inc."), fr-FR or
   fr-CA (vocabulary, typography). Default when unstated: fr-FR; for English ask, else en-GB
   for EU/institutional readers and en-US for US tech/business, and say which.
2. Decide the strategy for French-only realities (section 5) once, record it in the glossary.
3. Note the register (section 3) and keep it constant.

## 2. Structural shifts

| French tendency | English rendering | Example |
|---|---|---|
| Nominal style (nouns of action) | Verbs | "la mise en place d'un suivi" → "setting up monitoring" / "to monitor" |
| "On" | We / you / passive / people, by context | "on constate que" → "we see that" or "X shows that" |
| Long sentences linked by relatives and participles | Split into 2-3 sentences | Keep logical order; English prefers subject-verb early |
| Abstract → concrete order | Concrete first | "au niveau de" → usually delete or "in", "for" |
| Heavy connectors (en effet, par ailleurs, ainsi, or) | Lighter or none | "en effet" ≠ "in effect"; often "indeed", "because", or omit |
| Present tense for near future/past narrative | Tense by meaning | "Il naît en 1802" → "He was born in 1802" |
| Passé composé | Simple past or present perfect | Finished time reference → simple past |
| Impersonal "il convient de", "il est à noter que" | Direct verb or delete | "il convient de vérifier" → "check" |

English → French goes the other way: avoid calques of English verb-preposition structures
("adresser un problème" is wrong; use "traiter, résoudre"), keep French nominal style only
where natural, add articles ("Users must..." → "Les utilisateurs doivent..."), and never copy
English title case or "-ing" constructions.

Modal force in contracts and specs: shall → "doit" (obligation, present indicative is
normal in French legal drafting: "le prestataire livre" = obligation); may → "peut"; should →
"devrait" (weaker; flag if the source means a requirement); "s'engage à" → "undertakes to".

## 3. Register

- "you" has no tu/vous distinction: pick vous for customers, administrations, unknown adults,
  B2B; tu only for brands that chose it (gaming, some startups), children, close peers. Check
  the brand style guide; never mix within a text.
- EN → FR UI: impersonal infinitive for buttons and instructions ("Enregistrer", "Cliquez
  sur..." in vous form), not "Enregistre".
- FR → EN: French formality (letter formulas, "je vous prie de bien vouloir") becomes plain
  polite English ("please"); do not translate formulas literally (see `email-writing`).

## 4. Typography and formats (convert every time)

| Item | French (fr-FR) | English |
|---|---|---|
| Space before `; ! ?` | narrow no-break space (U+202F) or no-break space | none |
| Space before `:` | no-break space (U+00A0) | none |
| Quotation marks | « texte » with no-break spaces inside; nested “ ” | "text" (US), 'text' or "text" (UK) |
| Decimal / thousands | 3,5 ; 12 500 (narrow no-break space) | 3.5 ; 12,500 |
| Currency | 12,50 € ; 1 200 € | €12.50 ; €1,200 |
| Percent | 20 % (no-break space) | 20% |
| Units | 5 km, 20 °C (space) | 5 km, 20 °C (space; "20°C" common but SI wants space) |
| Time | 14 h 30, 14h30 | 2:30 pm (US/UK), 14:30 |
| Date | lundi 30 novembre 2026 ; 30/11/2026 | Monday, 30 November 2026 (UK); Monday, November 30, 2026 (US); 11/30/2026 (US) |
| Ordinals | 1er, 1re, 2e, 3e (not 2ème, 2nd) ; XXIe siècle | 1st, 2nd, 3rd ; 21st century |
| Capitals | days, months, languages, nationality adjectives lowercase: lundi, mars, le français, un produit français ; nationality nouns capitalized: les Français | Monday, March, French (all capitalized) |
| Titles and headings | sentence case (first word + proper nouns) | Title Case (US) or sentence case (UK, many style guides) |
| Accented capitals | keep accents on capitals: État, À partir de | n/a |
| Abbreviations | M. (Monsieur), Mme, Dr, n° | Mr / Mr., Mrs, Dr, No. |
| Lists | lowercase items ending with ; or , and a final . | style-guide dependent |

- Ambiguous numeric dates (03/04/2026): in translation spell the month out or use ISO 8601
  (2026-04-03). Never leave a DD/MM date for a US reader.
- Do not convert units or currency amounts unless the brief says so; if converting, keep the
  original in parentheses.
- Phone numbers: French format "01 23 45 67 89"; international "+33 1 23 45 67 89".
- Authority for French typography: *Lexique des règles typographiques en usage à
  l'Imprimerie nationale* (cite, do not reproduce); Québec: OQLF Banque de dépannage
  linguistique (spacing differs, see `french-language-variants`).

## 5. French realities with no English equivalent

Default strategy, decided by audience and purpose:

| Strategy | When | Example |
|---|---|---|
| Keep + gloss at first use | Legal, admin, identity, official documents | "Kbis extract (official company registration certificate)" |
| Functional equivalent | General readers, marketing, CVs | "baccalauréat" → "French high-school diploma (baccalauréat)" |
| Keep as is | Proper names of bodies after first gloss | URSSAF, CAF, Pôle emploi / France Travail |
| Never "translate" into a foreign system's term as if identical | Legal texts | SAS ≠ "LLC"; notaire ≠ "notary public" |

Keep identifiers verbatim (SIREN, SIRET, numéro fiscal, n° de sécurité sociale). Full list of
institutions and documents with suggested renderings: references file.

## 6. Legal and administrative cautions

- Legal concepts belong to a legal system: translate the concept with a gloss, keep the French
  term in italics or parentheses at first use ("*tribunal judiciaire* (first-instance civil
  court)"). Name laws as "French Civil Code (Code civil), Article 1103".
- Article numbers keep their format: "article L. 1234-5 du Code du travail" → "Article L1234-5
  of the French Labour Code".
- A translation of a contract is not the contract: add a clause on which language prevails,
  or state "courtesy translation, the French version prevails". France's loi Toubon requires
  French in many contexts (`french-language-variants`).
- Official uses (courts, préfecture, foreign authorities) usually need a sworn translator
  (`translation-localization`). Information, not legal advice.

## 7. Terminology research order

1. Client glossary and previous translations.
2. Official termbases: FranceTerme (official French terms in France), OQLF Grand dictionnaire
   terminologique (in Vitrine linguistique; Québec-leaning, check fr-FR use), IATE (EU, with
   reliability marks), Termium Plus (Canada).
3. Primary texts in the target language from the same domain (official sites, standards,
   manufacturer docs in that language) to confirm actual usage.
4. Linguee / DeepL / Reverso examples last: bilingual corpora include poor translations;
   check the source of each example and prefer .gouv.fr, europa.eu and well-edited sites.

Anglicisms: official replacements (courriel, logiciel, mot-dièse, infonuagique in Québec)
are mandatory in French public administration texts and wise in formal writing; in French
tech speech many English terms are normal ("framework", "build", "commit", "startup"). Match
the audience and the client's existing usage; table in the references file.

## 8. Final check (every FR↔EN job)

- [ ] Scan the false-friends table against the target (actually, eventually, library, sensible,
      formation, assist, control, realize, location, achieve, global, pretend, deception)
- [ ] Numbers, decimals and thousands separators converted; amounts unchanged
- [ ] Dates unambiguous for the target reader; times in the target format
- [ ] French: no-break spaces before `; : ! ?` and inside « »; accented capitals; 1er/2e
- [ ] English: no space before punctuation; straight or curly quotes consistent
- [ ] Capitalization: French lowercase days/months/languages; English capitalized
- [ ] Register constant (tu/vous); English modals match obligation strength
- [ ] French-only institutions kept and glossed consistently; identifiers untouched
- [ ] No calques ("adresser un problème", "supporter" for "support", "éligible à" overuse)

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Target locale and register are stated and applied throughout.
- No false friend from the references table remains with the wrong meaning.
- Typography, numbers, dates, ordinals and capitalization follow the target-language rules
  in section 4.
- Every French-only institution or document is handled with one consistent strategy and
  identifiers are verbatim.
- Legal and administrative passages keep their legal force (shall/doit) and cite articles in
  the target format, with the prevailing-language note where relevant.
- Terms were checked in at least one official termbase when not in the client glossary.
