---
name: french-language-variants
description: Regional French in France, Belgium, Switzerland, Luxembourg, Québec and Africa - vocabulary (septante, nonante, huitante, dîner, souper, courriel, magasiner, GSM, natel), fr-FR, fr-BE, fr-CH, fr-CA formats, regional typography (Québec and Swiss spacing), language laws for businesses (loi Toubon, Québec Charter of the French language and Bill 96), 1990 spelling rectifications, écriture inclusive status, regional politeness and international French. Use when writing or reviewing French for a specific country, localizing fr-FR to fr-CA, fr-BE or fr-CH, checking a product, contract, label or ad for French-language legal obligations, or deciding on inclusive writing. Mots-clés FR — français de Belgique, français de Suisse, français québécois, belgicismes, helvétismes, québécismes, loi Toubon, loi 96, OQLF, francisation, écriture inclusive, point médian, rectifications orthographiques 1990, typographie québécoise, français international
license: MIT
---

# French Language Variants

French has one grammar and one spelling standard, but vocabulary, formats, typography, law and
politeness differ by country. A text that is perfect fr-FR can read as foreign, or be
non-compliant, in Montréal or Lausanne.

Scope: regional French. FR↔EN translation and false friends: `fr-en-translation`. Translation
process, glossaries, MT post-editing: `translation-localization`. Non-linguistic adaptation
(images, humor, forms of address across cultures): `cultural-adaptation`. Code-level locale
handling (CLDR, ICU, `Intl`): `software-internationalization`. English variants:
`english-language-variants`. Legal content here is information, not legal advice; for a
compliance decision with fines at stake (Québec, Toubon), consult a lawyer in that jurisdiction.

Full regional vocabulary tables (everyday, admin, education, business, tech terms): open
[references/vocabulary.md](references/vocabulary.md) when adapting or reviewing a text for a
specific country.

## 1. Choose the locale first

| Situation | Locale | Why |
|---|---|---|
| Consumers or employees in Québec | **fr-CA**, reviewed by a Québec speaker | Law (Charter) + strong reaction to France-isms; vocabulary and tu/vous norms differ |
| Federal Canada outside Québec (Acadia, Ontario) | fr-CA | Same terminology bank (Termium Plus, GDT) |
| Belgium, Switzerland, Luxembourg consumers | fr-BE / fr-CH / fr-LU, or fr-FR with local fixes | Readers accept France French; fix numbers 70/90, currency, institutions, admin terms |
| West/Central Africa, Maghreb (business, NGO, government) | Standard French close to fr-FR, formal register | Written norm follows France; local terms only for in-market marketing |
| Multi-market document, one version only | "International French" (section 7) | Avoid regionalisms of every side |
| Legal text, contract, label | The locale of the governing law or point of sale | Legal terms differ (SRL vs SARL, TPS/TVQ vs TVA) |

Unstated target: default fr-FR and say so; ask when the reader is in Québec or the text is legal.

## 2. High-frequency differences (scan before delivering)

| Concept | fr-FR | fr-BE | fr-CH | fr-CA (Québec) |
|---|---|---|---|---|
| 70 / 80 / 90 | soixante-dix / quatre-vingts / quatre-vingt-dix | septante / quatre-vingts / nonante | septante / huitante (VD, VS, FR) or quatre-vingts / nonante | as fr-FR |
| Morning / noon / evening meal | petit-déjeuner / déjeuner / dîner | déjeuner / dîner / souper | déjeuner / dîner / souper | déjeuner / dîner / souper |
| Mobile phone | portable | GSM | natel (dated), portable | cellulaire, cell |
| Email | e-mail, mail, courriel (official) | mail, courriel | e-mail, courriel | courriel |
| Weekend | week-end | week-end | week-end | fin de semaine |
| Shopping | faire les courses / du shopping | faire les courses | faire les commissions | magasiner, faire l'épicerie |
| Parking | parking | parking | parking | stationnement |
| Mayor | maire | bourgmestre | syndic (VD), maire, président de commune | maire |
| Sales tax | TVA | TVA | TVA (MWST/IVA) | TPS + TVQ (or TVH) |
| Secondary-school leaving exam | baccalauréat | CESS | maturité | DES; then cégep (DEC) |

"Meeting at dîner" is the classic scheduling bug: in BE, CH and QC it means **lunch**. Write the
time ("à 12 h 30") in any cross-border invitation.

## 3. Formats per locale (CLDR via Python babel 2.17)

| | fr-FR | fr-BE | fr-CH | fr-LU | fr-CA |
|---|---|---|---|---|---|
| 1234567,891 | 1 234 567,891 (U+202F) | same as FR | same as FR | 1.234.567,891 | 1 234 567,891 (U+00A0) |
| Currency | 1 234,50 € | 1 234,50 € | 1 234,50 CHF | 1.234,50 € | 1 234,50 $ |
| Short date | 04/03/2026 | 4/03/26 | 04.03.26 | 04/03/2026 | 2026-03-04 |
| Time | 14:05 | 14:05 | 14:05 | 14:05 | 14 h 05 |
| Percent | 25 % | 25 % | 25% | 25 % | 25 % |

- Swiss practice in prices and banking often uses a **decimal point** and apostrophe grouping
  ("CHF 1'234.50"), inherited from German-speaking Switzerland; CLDR fr-CH differs. Match the
  client's existing documents.
- Québec: "14 h 05" in running text (OQLF), ISO 8601 "2026-03-04" is standard in forms; dollars
  after the amount with a space ("25,99 $"). Use 24-hour time in French even in Canada.
- Africa: CFA francs "F CFA" (XOF in UEMOA, XAF in CEMAC), no decimals in practice.
- Write long dates as "4 mars 2026" everywhere; never the numeric form for an international
  reader (04/03 is 3 April to an American).
- Generate formats with the library, not by hand: `python3 -c "from babel.numbers import
  format_currency as f; print(f(1234.5,'CHF',locale='fr_CH'))"`. Details: `software-internationalization`.

## 4. Typography by region

| Rule | France (Imprimerie nationale) | Québec (OQLF) | Switzerland | Belgium |
|---|---|---|---|---|
| Before `: ` | non-breaking space | non-breaking space | non-breaking or fine space | as France |
| Before `; ! ?` | fine non-breaking space (or non-breaking space) | **no space** (fine space only in careful typesetting) | fine space or none | as France |
| Guillemets | « text » with non-breaking spaces | « text » with non-breaking spaces | « text », often fine spaces | as France |
| Time | 14 h 05 (formal), 14:05 (digital) | 14 h 05 | 14 h 05 / 14.05 | 14 h 05 |

- Use U+202F (narrow no-break space) for the fine space, U+00A0 otherwise; never a plain space
  (the sign wraps to the next line). In HTML, `&nbsp;` or `&#8239;`.
- Québec and Belgium capitalize like France (days, months, nationality adjectives lowercase).
- The Swiss federal administration and many Swiss newsrooms drop non-breaking spaces in
  electronic text; follow the client's guide (cantonal charters exist, e.g. Vaud).
- Conversion to and from English typography: `fr-en-translation`.

## 5. Legal obligations to use French

**France: loi n° 94-665 du 4 août 1994 (loi Toubon).** French is mandatory (translations may be
added, equally legible and intelligible) for: designation, offer, presentation, instructions,
warranty, invoices and receipts of goods and services; written, spoken and audiovisual
**advertising**; signs and notices to the public; documents an employee needs for the job,
the règlement intérieur, and written employment contracts performed in France (Code du travail
L1221-3, L1321-6); collective agreements. Registered trademarks are exempt as marks, but any
descriptive slogan or tagline in English needs a French translation. Enforcement: DGCCRF
(consumer side), labour inspectorate; ARPP checks ads. Fines are contraventions per item
(check current). The annual "Rapport au Parlement sur la langue française" (culture.gouv.fr)
reports enforcement; bills to strengthen the law were pending in 2026 (check current).
Product labelling details: `product-compliance-eu`; contracts: `contracts-france`; HR
documents: `employment-hr-france`.

**Québec: Charter of the French language (CQLR c. C-11), amended by Bill 96 (S.Q. 2022, c. 14).**
Applies to any enterprise doing business in Québec, wherever its head office. Key obligations
(verify current on oqlf.gouv.qc.ca, regulations and fines change):
- Contracts of adhesion, invoices, receipts, commercial documents: French version first; another
  language only after the party has received the French one and expressly asked for it.
- Employment: offers, contracts, communications and training to staff in French; requiring
  another language for a job must be justified.
- Websites, catalogues, brochures, software and product inscriptions: in French (another
  language may be added, not more prominently).
- **Since 1 June 2025**: francisation (registration with the OQLF, certificate) applies from
  **25 employees** (was 50); a francisation committee from 100. Recognized trademarks in another
  language are allowed on products and signs only if **registered** with no French version on
  the register; generic and descriptive words on products must be in French; storefront signs
  visible from outside with a non-French trademark need French **markedly predominant**.
  Transitional sell-through for some products until 1 June 2027 (check conditions).
- Fines per offence, doubled then tripled for repeat offences; OQLF complaints are public-driven.

**Belgium**: language of employment documents is regulated by region (French Community decree of
30 June 1982 for the French-speaking region; Dutch in Flanders; bilingual Brussels); breach can
void the document (check current). **Switzerland**: language follows the canton (FR, GE, JU, NE,
VD French; VS, FR, BE bilingual); federal texts in the official languages; product information
for consumers at least in the official language(s) of the place of sale (check current).

## 6. Spelling 1990 and écriture inclusive

**Rectifications orthographiques de 1990** (ognon, nénufar, évènement, chaine, il parait,
millefeuille, "vingt-et-un"): both old and new forms are correct everywhere; French schools
reference them, Belgium and Québec teach them. Rule: pick one per document (client choice,
default traditional for legal/official texts in France), set the spellchecker accordingly
(Grammalecte and LanguageTool have a 1990-reform option), never mix.

**Écriture inclusive**, status (check current):

| Jurisdiction | Status |
|---|---|
| France, administration | Circulaire du Premier ministre 21 Nov 2017: no point médian in official acts; feminized job titles required. Upheld: Conseil d'État 28 Feb 2019 (n° 417128) |
| France, schools | Circulaire 5 May 2021 bars the point médian in teaching; upheld Conseil d'État 20 Dec 2024 (n° 474812) |
| France, local authorities | Not banned by law: Paris plaques upheld (TA Paris 14 Mar 2023, CAA Paris 11 Apr 2025); TA Grenoble 2023 annulled university statutes written with it (clarity of norms) |
| France, legislation | Senate adopted a ban bill (30 Oct 2023), never enacted; new Senate bill n° 282 (Jan 2026) on official usage pending (check current) |
| Belgium (FWB) | Decree 14 Oct 2021: feminized titles and non-discriminatory writing; abbreviated point-médian forms only where space is short |
| Switzerland (federal) | Federal Chancellery directive of 1 Nov 2021: no point médian, slash, abbreviated doublets or neologisms (iel) in federal French texts; epicene terms and doublets instead |
| Québec | OQLF: "rédaction épicène" (doublets, epicene and collective nouns); avoids truncated forms in running text |

Default for any client text: **epicene writing without point médian**: complete doublets
("les candidates et les candidats"), epicene nouns ("le personnel", "les personnes",
"la direction"), feminized titles (la directrice, l'autrice or l'auteure). Reasons: legal
safety in France, readability, and screen readers that spell out "étudiant·e·s". Use the
point médian only if the client's style guide requires it, consistently, and never in legal,
contractual or official texts in France.

## 7. Register, politeness and international French

- **Tu/vous**: Québec uses *tu* faster (colleagues, many brands, service); France, Belgium,
  Switzerland keep *vous* longer in business; Africa and Maghreb business French is formal
  (titles, "Monsieur le Directeur", long closings). Mirror the reader.
- Québec: "Bienvenue" answers "merci"; English loanwords common in speech are avoided in
  writing (OQLF terms: courriel, clavardage, infonuagique, mot-clic). France accepts more
  anglicisms in tech writing. Belgium: "s'il vous plaît" also means "here you are".
- **International French** for multi-market text: France spelling and grammar; numbers 70/90
  as soixante-dix/quatre-vingt-dix (understood everywhere); avoid meal words (state times),
  "week-end"/"fin de semaine" (write "samedi et dimanche"), country-specific institutions
  (name the concept: "taxe sur la valeur ajoutée", "diplôme de fin d'études secondaires"),
  currency without symbol ambiguity ("EUR", "CAD", "CHF"), ISO dates in tables, no slang.
  Not acceptable for Québec consumer-facing legal or packaging text: localize.

## 8. Workflow: adapting fr-FR to another variant

1. Get the target locale, audience, and the client's style guide or termbase.
2. Pass 1, terms: scan with [references/vocabulary.md](references/vocabulary.md); check doubtful
   words in the GDT/Vitrine linguistique (Québec), BDLP (Belgium, Switzerland, Africa),
   Termdat (Swiss federal), Termium Plus (Canada federal).
3. Pass 2, formats: numbers, currency, dates, times, phone and address formats, legal entity
   names, taxes.
4. Pass 3, typography for the region (section 4).
5. Pass 4, legal: run the section 5 checklist if the text is a label, ad, contract, website or
   HR document.
6. Native review by someone living in the market for anything public-facing.

## Traps

| Trap | Fix |
|---|---|
| "dîner" to a Belgian, Swiss or Québec reader for an evening meal | "souper", or state the time |
| France spacing before ! ? in Québec text | Remove (OQLF) |
| "septante" in a France text, or "soixante-dix" in a Belgian product | Match the locale |
| English slogan on a French ad or pack in France or Québec | Add the French equivalent, equal prominence (FR) or French predominant (QC) |
| English "Terms of service" link only, for Québec users | French version first; English on request |
| Point médian in a contract or official act | Doublets or epicene wording |
| "$" alone on a page read in France and Canada | "CAD", "USD" or "dollars canadiens" |
| Québec words in France ("magasiner", "char"), or "gosses" (vulgar in QC) for kids | Neutral "enfants"; check the vocabulary file |
| Mixing 1990 and traditional spellings | One norm, spellchecker set to it |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The target locale is stated (or the default declared) and all vocabulary, numbers 70/80/90,
  meal words and institutions match it.
- Numbers, currency, dates and times match the locale table, generated by a library where code
  is involved; typography follows the region's rules.
- For labels, ads, contracts, websites or HR documents, the loi Toubon or Québec Charter
  checklist was applied and dated figures marked "check current", with a lawyer named for
  compliance decisions.
- One spelling norm (1990 or traditional) and one inclusive-writing policy are applied
  consistently, with no point médian in legal or official French texts.
- A native reviewer from the market approved public-facing text.
