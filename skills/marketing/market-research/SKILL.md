---
name: market-research
description: Market research — turning a business question into the right method and running it, from desk research and French public data (INSEE, data.gouv, Xerfi) to customer interviews (Mom Test), surveys (sample size, bias, question wording, LimeSurvey, Tally), market sizing (TAM, SAM, SOM top-down vs bottom-up), competitor analysis, segmentation, personas and jobs-to-be-done, pricing research (Van Westendorp, Gabor-Granger, conjoint), and concept or message testing, within the ICC/ESOMAR code and GDPR. Use when someone needs to know if a market exists or how big it is, writes a survey or questionnaire, plans interviews, compares competitors, builds personas, asks how many respondents are enough, or tests a concept, slogan or price before launch. Mots-clés FR — étude de marché, enquête, questionnaire, sondage, taille de marché, TAM SAM SOM, analyse concurrentielle, benchmark concurrents, personas, segmentation, entretiens clients, panel, échantillon, test de concept, INSEE
license: MIT
---

# Market Research

Start from the **decision**, not the method. Write: "We will decide X; we need to know Y; Y
changes the decision if it is above/below Z." No decision attached → no study.

Related: business model and kill criteria `business-strategy-planning`; continuous product
discovery `product-management`; analysis and statistics `data-analysis-statistics`; charts
`data-visualization`; turning findings into price `pricing-strategy`, into positioning
`brand-strategy-identity`; consent and processing records `gdpr-compliance`.

## 1. Question → method

| Question | Method (cheapest first) | Output |
|---|---|---|
| Does the market exist, how big, who plays? | Desk research, public data, filings | Sizing with sources, player map |
| Is the problem real and painful? Why do people buy? | 10-15 problem interviews per segment | Problem statements in their words, triggers, current workarounds |
| How common is X? How many prefer A? | Survey (quantitative) after interviews | Proportions with margin of error |
| Which segments differ, and how? | Interviews → survey with behavioural questions → clustering or rule-based split | 2-5 actionable segments |
| What will they pay? | Price interviews, Van Westendorp, Gabor-Granger, conjoint, real offers | Price range, demand curve, attribute trade-offs |
| Which concept or message wins? | Monadic concept test, ad/landing-page split tests | Winner with effect size |
| Where are competitors weak? | Review mining, mystery shopping, win/loss interviews | Gap list tied to segments |

Rules: qualitative before quantitative (you cannot write good closed answers before you know
the real answers). Behaviour beats stated intent: past purchases, sign-ups, pre-orders and paid
pilots outrank "would you buy?" answers, which overstate demand.

## 2. Desk research (France first)

- **INSEE**: population and households (recensement), company counts by NAF code and size
  (Sirene, Esane), household spending (Budget de famille), local statistics by commune.
- **data.gouv.fr** and **annuaire-entreprises.data.gouv.fr**: open datasets, company records
  and filed accounts (where not confidential). **Eurostat** for EU comparisons.
- **Industry federations, Banque de France, Bpifrance Le Lab, CCI**: sector notes and barometers.
- **Xerfi, Statista, Euromonitor** (paid): sector studies; Xerfi is often free on-site in
  public and university libraries (BnF, municipal libraries, check yours).
- **Competitors**: websites, pricing pages, job ads (strategy signals), ad libraries, app store
  and Google reviews, filed accounts on the Annuaire des entreprises.
Record every number with source, date, scope (France or EU, B2B or B2C) and definition. Mixed
definitions across sources are the usual sizing error.

## 3. Market sizing (TAM, SAM, SOM)

- **TAM**: everyone who could have the problem × annual spend. **SAM**: the part your offer and
  channels can serve (geography, segment, language, regulation). **SOM**: what you can
  realistically win in 3-5 years given capacity and channels.
- **Bottom-up** (primary): `reachable customers × price × purchase frequency`, customers counted
  from Sirene by NAF code and headcount, or INSEE households. **Top-down** (cross-check):
  published market total × your share of it. Do both; if they differ by more than ~3×, find
  the wrong assumption before showing either.
- "1% of a €10 bn market" is not a plan; investors and banks read it as no analysis.

## 4. Customer interviews (Mom Test)

1. Recruit people who match the segment and had the problem recently (not friends, not fans).
2. Ask about the past and specifics: "Tell me about the last time…", "What did you do then?",
   "What did it cost you?", "What have you tried?" Never pitch; never ask "would you use…?".
3. Dig into emotion and money: compliments and hypotheticals are noise; commitments (time,
   reputation, money, an intro) are signal.
4. 30-45 min, one interviewer plus one note-taker, recorded only with consent.
5. Stop when new interviews stop adding themes (saturation often around 12 per homogeneous
   group, Guest et al. 2006). Synthesize: quote → theme → frequency → implication.

## 5. Surveys

**Sample size** for a proportion: `n = z² × p(1−p) / e²`. At 95% confidence (z = 1.96),
p = 0.5: ±5% → 385, ±10% → 97 (large population). Each subgroup you want to compare needs its
own n (≈100 minimum for a rough read). Online panel and social samples are not random: report
"indicative", not a margin of error, unless you control sampling.

Question design checklist:
- One idea per question; no leading or loaded wording; neutral, balanced scales (5 or 7 points
  with a labelled midpoint); include "don't know / not applicable".
- Ask behaviour ("In the last 3 months, how many times…") before attitudes.
- Randomize answer order for lists; put sensitive and demographic questions at the end.
- Screen out non-targets early; add one attention check; target < 10 min (completion drops fast).
- Pilot with 5-10 people, read open answers, fix ambiguity before launch.

Biases to name in the report: selection (who answered), non-response, social desirability,
acquiescence (agreeing by default), order effects, survivorship (only current customers).

Tools: LimeSurvey (open source, self-host or EU cloud), Formbricks (open source), Tally
(EU-based, free tier), Google Forms (avoid for personal data unless the DPA and transfers are
covered). Panels (paid): Dynata, Cint, Bilendi (French). Check processor terms (`gdpr-compliance`).

## 6. Competitor analysis

Matrix per competitor: target segment, core promise, price and packaging, channels, proof
(customers, reviews), weaknesses from 1-3 star reviews, recent moves (job ads, funding). Include
the real alternative: spreadsheets, an intern, doing nothing. Output: 2-3 gaps you can own,
each tied to a segment and evidence. Do not copy competitor text or assets; use public data
only and never misrepresent yourself to obtain confidential information.

## 7. Segmentation, personas, jobs-to-be-done

- Segment on **needs and behaviour** first (job, trigger, frequency, budget owner),
  demographics or firmographics second. A segment is usable only if it is identifiable,
  reachable through a channel, large enough and responds differently.
- **JTBD statement**: "When [situation], I want to [motivation], so I can [outcome]." Capture
  push (current pain), pull (new solution), anxieties and habits (forces of progress).
- **Personas**: one page each, built from interview evidence (quotes, counts), not invented
  stock photos. Max 3 primary. Mark each claim as observed or assumed.

## 8. Pricing research

| Method | When | Notes |
|---|---|---|
| Price interviews | Early, B2B, few customers | Ask about current spend and budget owner, then present real price options |
| Van Westendorp (4 questions: too cheap, cheap/bargain, getting expensive, too expensive) | New category, need an acceptable range | Gives a range, not demand; ≥ 100-200 respondents per segment for stable curves (practitioner rule) |
| Gabor-Granger (buy at price X? descending ladder) | Known product, need a demand curve and revenue-maximizing price | Overstates purchase intent; use relative, not absolute |
| Conjoint (choice-based) | Trade-offs between features, tiers and price | Needs design expertise and ~300+ respondents (practitioner rule); Sawtooth, Conjointly (paid) |
| Real offers (pre-orders, landing page with price, paid pilot) | Always, as final check | Highest validity |
Decision rules and packaging: `pricing-strategy`.

## 9. Concept and message testing

- **Monadic** (each respondent sees one concept) for realistic scores; **sequential monadic**
  for cheaper comparisons (randomize order). Measure: comprehension, relevance, uniqueness,
  believability, purchase intent (top-2-box), then open "what is this about?" playback.
- In-market tests beat surveys: ads with identical targeting and budget per message, or landing
  page variants; judge on conversion, not CTR alone (`digital-marketing`).
- Pre-register the success threshold before seeing results.

## 10. Ethics and law (information, not legal advice)

- **ICC/ESOMAR International Code** (revised 2025): research must be distinguished from selling
  (no sales pitch or "sugging" under the guise of research), respect participants, be
  transparent about who is asking, protect children (parental consent), and keep the researcher
  accountable for AI and automated tools. Quality standard ISO 20252 (2026 edition).
- **GDPR**: answers linked to a person (email, ID, free-text with names, recordings) are personal
  data. Information notice before the survey, purpose and retention stated, minimization,
  pseudonymize for analysis, delete recordings after synthesis. Legal basis: usually consent or
  legitimate interest; sensitive data (health, political opinion, religion) needs explicit
  consent and often a DPIA. Contacting customers for research is not a licence to reuse their
  answers for marketing.
- **Political opinion polls** published in France fall under loi 77-808 (Commission des
  sondages): out of scope here, get specialist advice.
- Incentives: state them upfront; keep them proportional; no prize draws without rules.

## Traps

| Trap | Fix |
|---|---|
| Survey before any interview | 10+ interviews first, then close the questions |
| "Would you buy this?" treated as demand | Ask past behaviour; test with real offers |
| Friends, followers or a LinkedIn poll as sample | Recruit the segment; label convenience samples |
| Margin of error quoted for a non-random panel | Say "indicative" |
| TAM from one analyst headline | Bottom-up count with INSEE/Sirene, cross-checked |
| Personas from imagination | Evidence per claim, mark assumptions |
| Collecting emails "for the study" then marketing to them | Separate consent, or don't |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The decision, the question and the threshold that would change the decision are written down.
- Every market number has source, date, scope and definition; bottom-up and top-down sizing
  reconcile within ~3× or the gap is explained.
- Interviews reached saturation per segment; findings link quotes to themes and counts.
- Survey piloted; sample size and its limits (random or indicative) stated; biases named.
- Participants saw an information notice; personal data minimized with a deletion date.
- The report ends with the recommended decision and what would change it.
