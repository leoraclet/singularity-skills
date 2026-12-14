---
name: b2b-marketing-abm
description: B2B marketing and account-based marketing (ABM) — buying committees, ideal customer profile and target account lists, ABM tiers (1-to-1, 1-to-few, 1-to-many), intent data, content for each buying stage, LinkedIn for B2B (company page, founder posts, ads), webinars, sales and marketing alignment (SLA, MQL and SQL definitions, lead scoring), CRM hygiene (HubSpot, Pipedrive, Salesforce, Twenty, SuiteCRM), and pipeline metrics, with French and EU rules for prospect data. Use when a B2B company wants more qualified leads or meetings, picks target accounts, sets up lead scoring or MQL definitions, argues with sales about lead quality, plans LinkedIn ads or a webinar, cleans up a messy CRM, or reports marketing-sourced pipeline. Mots-clés FR — marketing B2B, ABM, marketing des comptes stratégiques, comptes cibles, génération de leads, lead scoring, MQL, SQL, alignement marketing ventes, smarketing, CRM, webinar, LinkedIn Ads, pipeline commercial, persona acheteur
license: MIT
---

# B2B Marketing and ABM

B2B deals are bought by a group, over months, mostly before talking to sales. Order: ICP →
account list → buying committee map → content and channels per stage → shared definitions with
sales → CRM data you can trust → pipeline metrics. Measure pipeline and revenue, not leads.

Related: ICP basics, sales process and discovery `go-to-market-sales`; cold emails and LinkedIn
messages plus French B2B prospecting law `cold-outreach-networking`; campaigns, ads basics,
analytics consent `digital-marketing`; brand building for future buyers `brand-strategy-identity`;
research `market-research`; pricing and discounts `pricing-strategy`; consent and retention
`gdpr-compliance`; sending infrastructure `email-tools-automation`; decks `presentations-slides`.

## 1. Buying committee

- Typical complex B2B purchase involves several stakeholders (Gartner cites 6-10; verify
  current). Map per target account: economic buyer (budget), champion (feels the pain), users,
  technical evaluator (IT, security), procurement and legal, blocker.
- Each role has a different question: ROI and risk (economic buyer), ease of use (users),
  security and integration (IT), terms (procurement). Produce one asset per role, not one deck
  for all.
- Only ~5% of a market is in-market in a given quarter (95:5 rule, B2B Institute 2021): reach
  the other 95% with brand and memorable assets so you are on the shortlist when they move.

## 2. ICP and account selection

1. Analyse your best 20 customers (fast close, high retention, expansion, good margin) and your
   worst. Extract firmographics (NAF code, headcount, revenue, region), technographics (tools
   used), and **triggers** (funding, hiring for a role, new regulation, leadership change,
   expansion).
2. Write the ICP as filters plus disqualifiers. Build the total addressable account list from
   Sirene/Annuaire des entreprises, LinkedIn Sales Navigator (paid) or data providers.
3. Score accounts: fit (ICP match, 0-3) × timing (trigger or intent, 0-3) × access
   (existing relationship, 0-3). Sales and marketing agree on the list and freeze it per quarter.

## 3. ABM tiers

| Tier | Accounts (practitioner ranges, verify for your team size) | What it means |
|---|---|---|
| 1:1 (strategic) | 5-25 | Account plan per company, custom research, custom content and events, exec involvement |
| 1:few (lite) | 25-200 in clusters by industry or problem | Content per cluster, personalised ads and sequences |
| 1:many (programmatic) | Hundreds to thousands | ICP-targeted ads, industry pages, scaled sequences |
Start with 1:few; a small team cannot run more than ~10 true 1:1 accounts. Each tier has a
named sales owner and agreed plays.

## 4. Intent data (use with care)

- **First-party**: pricing page visits, repeated visits from a known account, demo starts,
  webinar attendance, product sign-ups. Most reliable.
- **Second/third-party**: review sites (G2, Capterra) and topic-consumption networks (Bombora)
  (paid). Treat as a weak signal that raises priority, never as proof of buying.
- Reverse-IP identification and visitor-tracking scripts in the EU need cookie/tracker consent
  where they read or write on the device (`digital-marketing` section 6). Enrichment tools that
  scrape LinkedIn or buy personal contact data are risky: CNIL fined Kaspr €240,000 (Dec 2024)
  for collecting LinkedIn contact details, and fined data brokers in 2025; the company that uses
  the data must prove lawful collection. Ask vendors for the source, legal basis and
  information given to people.

## 5. Content per stage

| Stage | Buyer question | Assets |
|---|---|---|
| Problem awareness | "Is this a problem worth solving?" | Data reports, benchmarks, opinionated posts, podcasts |
| Solution exploration | "What are the approaches?" | Guides, comparison of approaches, webinars, calculators |
| Requirements and shortlist | "Who can do it, for us?" | Case studies by industry, demos, security docs, integrations, pricing page |
| Validation and selection | "Is it safe to choose them?" | ROI model, references, trial or pilot plan, procurement pack (DPA, security questionnaire, insurance) |
| Expansion | "What else?" | Customer success stories, roadmap sessions, user community |
A security and GDPR pack (DPA, subprocessors, hosting location, certifications) often unblocks
French and EU deals faster than any campaign.

## 6. LinkedIn for B2B

- Organic: personal profiles of founders and experts outperform the company page. 2-3 posts a
  week, expertise and opinions, documents/carousels, comments on target accounts' posts.
- Ads: Matched Audiences (upload company list or contacts; audience minimums apply, verify
  current), Thought Leader Ads (boost an employee's post), Document Ads, Lead Gen Forms
  (prefilled forms convert well but lead quality must be checked). Expect high CPCs; judge on
  pipeline per euro, not CPL.
- Retarget engaged accounts by company, not by individual, where possible.
- Message and InMail outreach rules and etiquette: `cold-outreach-networking`.

## 7. Webinars and events

- One sharp topic, a guest from a target account or an expert, 30-45 min plus Q&A.
- Promote 2-3 weeks ahead; send reminders 1 day and 1 hour before; send replay to everyone.
- Track attendance by account, questions asked and follow-up meetings, not registrations.
  Live attendance is commonly 35-50% of registrants (practitioner benchmark, verify).
- Tools: BigBlueButton or Jitsi (open source), Livestorm (French, paid), Zoom Webinars (paid).
- Field events and roundtables (10-20 targeted guests) suit 1:1 and 1:few tiers.

## 8. Sales and marketing alignment

- **Shared definitions in writing**:
  - Lead: a known person. **MQL**: fits ICP and showed meaningful engagement (score threshold).
  - **SAL**: sales accepted, contact attempted within the SLA. **SQL**: qualified in discovery
    (need, authority, timing; BANT or MEDDICC from `go-to-market-sales`). **Opportunity**:
    deal in the pipeline with amount and close date.
- **SLA**: marketing delivers N MQLs (or N target-account engagements) per month; sales follows
  up hot leads (demo request) within 1 business hour and MQLs within 1-2 business days, with
  ≥ N touches before rejecting; every rejection has a reason code.
- **Lead scoring** = fit score (firmographics, role) + engagement score (pricing page, demo
  request high; newsletter open low or none, since opens need consent and are unreliable).
  Decay engagement points over time (e.g. halve after 30 days). Recalibrate quarterly against
  closed-won deals; if MQL→SQL conversion is below ~20-30%, tighten the threshold.
- **Account-level view**: in ABM, score and report accounts, not single leads.
- Weekly 30-min pipeline meeting, monthly win/loss review, shared dashboard.

## 9. CRM hygiene

| Rule | Why |
|---|---|
| One CRM, one record per company and person; dedupe weekly (domain, SIREN) | Reporting is wrong otherwise |
| Required fields at stage change (amount, close date, next step, source) | Pipeline is usable |
| Stage exit criteria written (see `go-to-market-sales`) | Stages mean the same for everyone |
| Lost reason picklist, mandatory | Win/loss learning |
| Source and campaign stored at first touch and at opportunity creation | Attribution |
| Consent status, objection (opt-out) and data source per contact | GDPR proof |
| Retention: delete or anonymize prospect data 3 years after collection or last contact from the prospect (CNIL référentiel gestion commerciale; verify) | GDPR minimization |
Tools: HubSpot (free tier, paid hubs), Pipedrive (paid, simple sales pipeline), Salesforce
(paid, enterprise), Twenty (open source, self-host), SuiteCRM (AGPL-3.0, self-host). Choose for
the next 2 years; migrations cost months. Map required fields before importing anything.

## 10. Pipeline metrics

| Metric | Formula / note |
|---|---|
| Marketing-sourced and influenced pipeline | Amount of opportunities with marketing first touch / any marketing touch |
| Pipeline coverage | Open pipeline for the period / quota; 3-4× common target (depends on win rate) |
| Stage conversion and win rate | By segment, source, tier |
| Sales cycle length | Created → closed-won, median |
| Pipeline velocity | (# opportunities × win rate × average deal size) / cycle length in days |
| CAC and payback | `business-strategy-planning` |
| Target account engagement | % of tier accounts with ≥ 2 engaged contacts in 90 days |
Attribution: no model is true; use first touch for sourcing, self-reported "how did you hear
about us?" for dark social, and compare cohorts rather than arguing about credit.

## 11. French and EU rules (information, not legal advice)

B2B email prospecting to a professional address is allowed without prior consent if the
message relates to the person's job, with information and an easy opt-out; B2C needs consent;
phone canvassing of consumers changed in Aug 2026. Details and current rules:
`cold-outreach-networking` and `go-to-market-sales` section 7. Bought lists: check the source
and legal basis before use; you remain responsible.

## Traps

| Trap | Fix |
|---|---|
| Counting leads, not pipeline | Report pipeline and revenue by source and tier |
| MQL definition owned by marketing only | Written, co-signed, reviewed quarterly |
| 200 "1:1" accounts | ≤ 10-25 per 1:1 team; rest in 1:few or 1:many |
| Intent data treated as a buying signal | Raises priority only; confirm with first-party signals |
| Scraped LinkedIn contacts in sequences | Lawful source and information, or don't |
| Content for the champion only | One asset per committee role |
| CRM without required fields | Required fields at stage change, weekly dedupe |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- ICP with disqualifiers and a scored, frozen target account list per tier, each with a sales owner.
- Buying committee mapped for tier 1-2 accounts with at least one asset per role.
- MQL, SAL, SQL and opportunity definitions and the SLA written and agreed by sales.
- Lead scoring recalibrated on closed-won data; rejection reasons tracked.
- CRM: required fields, dedupe, lost reasons, consent and source fields, retention rule in place.
- Monthly report shows pipeline, coverage, velocity and tier engagement, not lead counts alone.
