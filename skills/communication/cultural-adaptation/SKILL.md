---
name: cultural-adaptation
description: Adapting content, products and communication to another culture beyond translation — transcreation, names, honorifics, address, phone, date and price formats, calendars, holidays and weekends, colors, numbers, images and gestures, humor and idioms, directness and high- or low-context styles (Hall, Meyer, Hofstede with caution), email and meeting norms by country, market-specific advertising, RTL and CJK content, and in-market review. Use when launching an app, website, campaign or product in a new country or market (Japan, Middle East, China) and asking what to change besides translation, preparing meetings or negotiation across cultures, choosing a variant such as es-MX or pt-BR, or checking content for cultural pitfalls. Mots-clés FR — adaptation culturelle, transcréation, localisation marketing, communication interculturelle, codes culturels, marché étranger, négociation internationale, variantes linguistiques, formules de politesse étrangères, relecture locale
license: MIT
---

# Cultural Adaptation

Translation changes the words; adaptation changes whatever would fail in the target market.
Language process and QA: `translation-localization`. FR/EN pair: `fr-en-translation`. French
and English regional variants: `french-language-variants`, `english-language-variants`. Code-level
locale handling: `software-internationalization`. Email craft: `email-writing`.

## Rule zero: tendencies, not stereotypes

Every cultural claim below is a **population tendency**, not a prediction about a person.
Industry, generation, company, region and personal history often matter more than nationality.
Use frameworks to form hypotheses, then observe and ask. Never invent a cultural fact: if unsure,
flag it for in-market review instead of guessing.

## Workflow

1. **Define the target as a locale + audience**, not a language: `es-MX` consumers vs `es-ES`
   B2B buyers are different jobs. Record country, language variant (see
   [references/language-variants-world.md](references/language-variants-world.md)), register, channel, legal regime.
2. **Audit the source for culture-bound items** with the checklist below; tag each one.
3. **Pick a strategy per item**:

   | Strategy | Use for | Output |
   |---|---|---|
   | Translate | UI, docs, legal, support | Faithful text, locale formats |
   | Adapt | Examples, units, prices, images, references | Local equivalents, same function |
   | Transcreate | Slogans, ads, names, humor, emotional copy | New copy, same intent and effect |
   | Create locally | Campaigns tied to local events, SEO content | Native-written brief-driven content |
   | Leave unchanged | Brand names, trademarks, legal identifiers | Unless a name check fails (step 4) |

4. **Check names and claims**: brand or product name meaning and pronunciation in the target
   language, trademark availability, domain and social handles, claims that are illegal there.
5. **In-market native review** by someone living in the target market (not only a native
   speaker who left 20 years ago). Give them the brief, not just the text.
6. **Test with real users** for high-stakes launches (5-8 local users catch most comprehension
   and tone failures).

## Transcreation brief and delivery

Brief: objective, audience, key message, desired emotion, mandatory elements (brand name,
legal lines, character limits), freedoms, references to avoid, budget for options.
Deliver **2-3 options**, each with a **back-translation** and a one-line rationale, so the
client who cannot read the language can choose. Bill transcreation by hour or project, not per word.

## Culture-bound items checklist

- **Names and address**: name order (family name first in CN, JP, KR, HU, VN); honorifics and
  titles (Herr Dr. Müller in DE; surname + job title in CN, KR; Sr./Sra. + first name common in
  BR); single-name people; multiple surnames (ES, LatAm); patronymics (IS). Forms: one "full name"
  field plus optional "what should we call you"; never require two parts or Latin letters.
- **Formality**: T-V distinction (tu/vous, du/Sie, tú/usted, ты/вы); Japanese and Korean
  speech levels. Default to the formal form for first B2B contact unless the market norm is
  informal (Nordics, much of tech). Spanish: `vosotros` only in Spain; LatAm uses `ustedes`.
- **Formats**: dates (DMY, MDY in US, YMD in CN, JP, KR, HU, SE), numbers (1,234.5 vs
  1 234,5 vs 1'234.5 in CH vs 1,23,456 in IN), addresses (JP and CN largest unit first;
  no postcode in some countries), phones (E.164 for storage), paper (A4 vs US Letter), units
  (US customary; UK mixes miles and metric), temperature, clothing and shoe sizes.
- **Prices**: set local price points (€9.99, ¥980), never display raw conversions; `$` is
  ambiguous (US, CA, AU, MX...), write US$ or the ISO code; EU consumer prices include VAT,
  US shelf prices exclude sales tax; price endings with 8 are popular in China.
- **Calendar**: week start (Monday in most of Europe, Sunday in US, JP; Saturday in parts of the
  Middle East); weekends (Fri-Sat in Saudi Arabia and several Gulf states, Sat-Sun in UAE public
  sector since 2022, verify current); Ramadan and Eid move about 11 days earlier each year;
  Lunar New Year, Golden Week (JP), August slowdown (FR, IT), Diwali; fiscal years (Apr-Mar in
  JP, IN; Jul-Jun in AU); non-Gregorian calendars (Thai Buddhist year, Japanese eras, Hijri, Persian).
- **Colors and numbers**: red means up/gain in Chinese, Taiwanese and Korean market UIs (green
  means down), the reverse of Western dashboards; white is a traditional mourning color in East
  Asia; 4 is avoided in CN, JP, KR (sounds like "death"), 8 is lucky in CN, 13 in the West, 17 in IT.
- **Images and gestures**: thumbs-up, OK sign, and pointing are rude in some markets; show the
  left hand or shoe soles carefully in Middle East and South Asia; alcohol, pork, dogs, dress,
  mixed-gender scenes in conservative markets; local faces, homes, cars driving on the correct side.
- **Maps and borders**: disputed territories (Kashmir, Taiwan, Crimea, Western Sahara, South China
  Sea) can be **illegal** to show "wrong" in India or China; avoid maps or use per-market versions.
  Never use flags for language selectors (Spanish is not Spain, English is not the UK).
- **Humor, idioms, references**: sports metaphors (home run, touchdown), pop culture, puns and
  wordplay do not survive; replace with a local equivalent or drop.
- **Examples and data**: sample names, addresses, phone numbers, currencies, holidays, tax terms
  in examples should be local or neutral.

## Communication style frameworks (use with caution)

| Framework | Useful idea | Caution |
|---|---|---|
| E. T. Hall, *Beyond Culture* (1976) | High-context (meaning in relationship and situation) vs low-context (meaning in explicit words) | A spectrum, not two boxes |
| Erin Meyer, *The Culture Map* (2014) | Eight scales (communicating, evaluating, persuading, leading, deciding, trusting, disagreeing, scheduling); positions are **relative** to the other party | Based on managers' perceptions; a French manager is "direct" to a Japanese colleague and "indirect" to a Dutch one |
| Hofstede's dimensions | Vocabulary for power distance, individualism, uncertainty avoidance | Country averages from 1960s-70s IBM staff; applying them to individuals is the ecological fallacy (McSweeney 2002 critique); nation is not culture |
| GLOBE study (House et al., 2004) | Separates practices ("as is") from values ("should be") | Survey of middle managers only |

Practical rules from these ideas:
- Writing to a low-context reader: explicit ask, deadline, owner; no reading between lines.
- Writing to a high-context reader: invest in relationship and context first; read silence,
  "it would be difficult" or "we will study it" as a probable no; confirm decisions in writing
  politely.
- Negative feedback: in direct-feedback cultures (NL, DE, IL, much of FR) bluntness is respect;
  in indirect ones (JP, TH, ID, much of the UK and US with "downgraders") wrap it, deliver privately.
- Decisions: consensual (JP, SE) takes longer before the decision and is fast after; top-down
  (CN, many LatAm firms) needs the real decision maker in the room.
- Scheduling: linear (DE, CH, Nordics, JP) treat deadlines and start times as fixed; flexible
  cultures treat them as targets; state which one your project needs.

## Email, messaging and meetings

- Channel: email dominates B2B in Europe and US; WeChat in China, LINE in Japan, KakaoTalk in
  Korea, WhatsApp across LatAm, India, Africa, southern Europe. Ask which the counterpart prefers.
- Greetings and closings follow the target norm, not a translated one (German "Sehr geehrte Frau
  Dr. Schmidt", Japanese formal email opening and seasonal greetings in letters).
- First names: fast in US, AU, Nordics, NL; slower in DE, FR, JP, KR, much of LatAm. Mirror the
  other side; when unsure, start formal and accept the switch they offer.
- Meetings: send agenda and materials in advance (helps non-native speakers); speak slowly,
  avoid idioms, summarize decisions in writing; interpreters need breaks and pre-reads.
- Gifts and hospitality: follow local etiquette but also anti-bribery law (Sapin II in France,
  FCPA in US, UK Bribery Act); log gifts per company policy.
- Business cards (JP, KR, CN): give and receive with both hands, read before putting away.

## Legal and regulatory content differences (verify current, per market)

Information, not legal advice; consult a lawyer in the target market before launch.
- Language laws: France loi Toubon, Québec Charter of the French language (Bill 96), see
  `french-language-variants`; local-language labeling for products in many EU states.
- Advertising: comparative ads allowed under conditions in the EU (Directive 2006/114/EC);
  France restricts alcohol ads (loi Évin) and regulates influencer marketing (2023 law);
  EU health claims only from the authorized list (Regulation 1924/2006).
- Prices and discounts: EU Omnibus rule requires showing the lowest price of the prior 30 days
  for a price reduction; VAT-inclusive consumer prices.
- Privacy: GDPR (EU), UK GDPR, CCPA/CPRA (California), LGPD (Brazil), PIPL (China, with data
  localization rules); cookie banners differ. See `gdpr-compliance`.
- Data transfer decision rule: personal data leaving the EU/EEA goes only to a country on the
  Commission's adequacy list (e.g. UK, Japan, Korea, Switzerland, Brazil since Jan 2026, US DPF-certified firms), or
  under SCCs plus a transfer impact assessment; data collected in China needs a PIPL transfer
  route (CAC security assessment, standard contract or certification) before it leaves.
- Maps: China requires maps published or shown there to pass official map review (Map
  Management Regulations, in force 1 Jan 2016); India makes publishing a map of India that
  does not match Survey of India maps an offence (Criminal Law Amendment Act 1961, s. 2(2)).
  Rule: no political map in marketing; where one is needed, a per-market map from a reviewed
  local provider, signed off by local counsel.
- Site legal notices: mentions légales (FR), Impressum (DE, Digitale-Dienste-Gesetz
  DDG since 2024); accessibility duties under the European Accessibility Act since June 2025.
- Product rules and conformity: `product-compliance-eu`.

## RTL and CJK at content level

- RTL (Arabic, Hebrew, Persian, Urdu): layout mirrors, so sequences and timelines read right to
  left; "before/after" images and arrows must flip; numbers and Latin brand names stay LTR;
  do not mirror logos, clocks, media play buttons. Engineering: `software-internationalization`.
- CJK: no italics (use bold or a different weight); length limits and pricing counted in
  characters, not words; line-break rules forbid some punctuation at line start; full-width
  punctuation; vertical text in some print; foreign names written in katakana (JP).
- Simplified vs Traditional Chinese is a **market** choice too (mainland vs Taiwan vs Hong Kong
  vocabulary differs); never machine-convert one to the other for publication.

## Traps

| Trap | Consequence | Fix |
|---|---|---|
| Translating a slogan literally | Meaningless or comic copy | Transcreation brief, options with back-translation |
| One Spanish, one Portuguese, one Arabic for all | Feels foreign, wrong pronoun forms | Pick the variant per market, see reference table |
| Language chosen from IP country | Wrong language in CH, BE, CA, IN | Let the user choose; remember it |
| Flags as language icons | Political and inaccurate | Language names in their own language (Deutsch, 日本語) |
| Stereotype as instruction ("Germans are rude") | Damaged relationship, bias | Relative tendencies, observe, ask |
| Reviewer is a non-resident native | Dated slang, missed current norms | In-market reviewer with the brief |
| Copying home-market legal claims | Fines, takedowns | Local legal review per market |
| Converted prices like €9.37 | Looks untrustworthy | Local price points |

Legal content differs by market (advertising, consumer law, privacy and data transfer, map and border depictions, language laws): have in-market counsel or the official regulator source confirm it (`product-compliance-eu`, `gdpr-compliance`, `french-language-variants`).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Target locale(s), audience and legal regime are written down, and the language variant is
  chosen with a reason.
- Every culture-bound item from the checklist is tagged translate / adapt / transcreate /
  create / keep, and handled.
- Names, address forms, formats, prices, calendar and images match the target market.
- Market-specific legal claims and notices are checked or flagged for a local professional.
- An in-market native reviewer has approved the content against the brief, and any claim about
  a culture is phrased as a tendency, not a rule.
