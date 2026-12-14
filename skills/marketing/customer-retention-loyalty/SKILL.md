---
name: customer-retention-loyalty
description: Customer retention and loyalty — retention economics, LTV, cohort curves, churn analysis and cancellation reasons, onboarding to first value, customer success playbooks and health scores, NPS, CSAT and CES surveys with their limits, voice-of-customer loops, loyalty cards and points, referral programmes (parrainage) and legal limits, win-back campaigns, community building, subscription cancellation rules (France résiliation en trois clics, EU withdrawal button) and customer service quality. Use when customers or subscribers keep cancelling or do not come back, churn is rising, designing onboarding, launching a loyalty or referral programme, running an NPS survey, building a cancellation flow, or trying to win back lapsed customers. Mots-clés FR — fidélisation client, rétention, churn, taux d'attrition, désabonnement, programme de fidélité, carte de fidélité, parrainage, NPS, satisfaction client, customer success, onboarding client, résiliation en trois clics, relance clients inactifs
license: MIT
---

# Customer Retention and Loyalty

Retention is fixed upstream: the right customers, a fast first value, then habits. Loyalty
points and discounts cannot save a product that does not deliver. Measure by cohort first,
then act on the biggest leak.

Related: pricing, LTV/CAC and unit economics `business-strategy-planning`; product discovery,
activation metrics and experiments `product-management`; email sequences and deliverability
`email-tools-automation`, `email-writing`; online shop flows `e-commerce-store`; charts
`data-visualization`; personal data `gdpr-compliance`; local loyalty cards `local-marketing`;
contests and promotion law `marketing-law-france`. Legal points are information, not legal
advice; check the current text.

## 1. Retention economics (why and how much)

- LTV ≈ average margin per period × expected lifetime; for subscriptions, lifetime ≈ 1 /
  churn rate per period (5% monthly churn → ~20 months). Halving churn roughly doubles LTV.
- The often-quoted "5% more retention = 25-95% more profit" (Reichheld, Bain) is context
  specific; compute your own with margin and churn.
- Growth math: at a given acquisition rate, the customer base plateaus at new customers per
  period / churn rate. If acquisition is flat, churn sets the ceiling.
- Ehrenberg-Bass caution: in most consumer categories loyalty follows "double jeopardy"
  (big brands have more buyers who are also slightly more loyal); growth comes mainly from
  more buyers, so do not cut acquisition to fund a loyalty programme.

## 2. Measure: cohorts first

1. Define the active event (purchase, login with core action, paid renewal) and the period
   (week for apps, month for SaaS, quarter or year for retail).
2. Build cohort tables: rows = signup or first-purchase month, columns = periods since start,
   cells = share still active (logo retention) and revenue retained (NRR = revenue from the
   cohort now / at start, including expansion; GRR excludes expansion).
3. Read the curve: steep early drop → onboarding or wrong customers; curve flattens → you have
   a retained core (good); never flattens → product-market fit problem, not a marketing one.
4. Compare cohorts by acquisition channel, plan, segment; one bad channel often explains
   most churn.
5. Separate voluntary churn (decision) from involuntary churn (failed payment: fix with card
   updater, retries, dunning emails; often a large share of SaaS churn).

Benchmarks vary widely by sector and price point; use published benchmarks only as orientation
(sources in references) and compare mainly against your own previous cohorts.

## 3. Churn analysis and reasons

- Exit survey at cancellation: one required multiple-choice reason (too expensive, missing
  feature, not using it, switched to competitor, temporary need, service problem, other) +
  optional free text. Must not block or slow the cancellation (section 9).
- Interview 5-10 recent churners per quarter (15 min, no selling); tag reasons; compare with
  behaviour data (usage dropped weeks before? never activated?).
- Leading indicators: usage frequency decline, key feature never adopted, support tickets
  unresolved, champion left the client company, payment failures, low survey score.
- Priority = (share of churn with that reason) × (fixability). Fix the top one, then re-measure
  the cohort.

## 4. Onboarding to first value

1. Define the "aha" moment as a measurable action linked to retention (for example "created
   3 invoices in week 1"); check it correlates with retention in your data, not just intuition.
2. Remove steps before it; pre-fill, templates, import tools, a human call for high-value
   accounts.
3. Sequence: welcome (what to do first) → nudges triggered by behaviour (not by calendar
   alone) → check-in at day 7 and day 30 → celebrate first result.
4. Metric: time to first value and share of new customers reaching it within N days.

## 5. Customer success playbooks (B2B)

- Segment: high-touch (named CSM, quarterly business review), mid-touch (pooled team), tech-touch
  (automated emails, in-app guides, webinars).
- Health score: 3-5 inputs (usage of key features, active users vs seats, support sentiment,
  survey score, payment status), weights reviewed against actual churn twice a year; a score
  nobody validated against churn is decoration.
- Playbooks with triggers: low usage → outreach + training; champion left → find new sponsor;
  renewal at 90 days → value review with numbers; expansion signal → hand to sales.
- Track GRR, NRR, logo churn, time to value, renewal forecast accuracy.

## 6. Surveys: NPS, CSAT, CES (with caveats)

| Metric | Question | Use | Caveat |
|---|---|---|---|
| NPS | Likelihood to recommend, 0-10; promoters 9-10 minus detractors 0-6 | Relationship trend, quarterly | Weak predictor of individual churn; volatile with small samples; not comparable across sectors or countries (response styles differ by culture) |
| CSAT | Satisfaction with this interaction, 1-5 | After support or delivery | Measures the moment, not loyalty |
| CES | How easy was it to…, 1-7 | Support and processes | Good for fixing friction |

Rules: always ask "why?" in free text and read it; report sample size and confidence; never
tie staff pay to scores without guarding against gaming ("please give me a 10"). Survey data
is personal data if linked to the customer: inform them.

## 7. Voice-of-customer loop

Collect (surveys, tickets, reviews, sales notes, churn reasons) → tag in one place with a
shared taxonomy → monthly review with product and support → decide → **tell customers what
changed** ("vous l'avez demandé, c'est fait"). Closing the loop with the individual who
complained (within days) turns detractors more reliably than any campaign.

## 8. Loyalty, referral, win-back and community

**Loyalty programmes**
- Simple beats clever: stamp card or points with a reachable first reward (3-5 visits);
  tiers only when there is real spend spread. Recognition and service perks often beat
  discounts.
- Write clear terms: how points are earned, value, expiry, changes, what happens at
  programme end. Changing value retroactively or hiding expiry can be a misleading practice.
- Data: a loyalty account is a processing with a notice; marketing messages via the card
  need consent (or soft opt-in for similar products); profiling for personalised offers
  must be disclosed.

**Referral (parrainage)**
- Reward both sides; pay out after the referred customer's first paid order or after the
  withdrawal period, to limit fraud.
- Legal (France): rewards are allowed promotions if terms are clear and not misleading
  (Code de la consommation L121-1 ff). "Boule de neige" or pyramid schemes, where rewards
  depend mainly on recruiting others who recruit, are banned (L121-15). Regulated sectors
  (credit, insurance, health, pharmacy, alcohol) have extra limits.
- CNIL: the referred person's contact may be used once to send the referrer's suggested
  offer, identifying the referrer; any further messages need that person's own consent.
- A prize draw among referrers is a lottery: rules in `marketing-law-france`.

**Win-back**
- Define lapsed per category (no purchase in 2× the normal purchase interval).
- Sequence: reminder of value or what's new → reason survey → targeted offer (time-limited)
  → stop and suppress. Win-back emails need a valid basis (customer soft opt-in still
  valid, not unsubscribed).
- Measure reactivation rate and the 90-day retention of reactivated customers versus a
  holdout group that got nothing; discounts often only pull forward purchases.

**Community**
- Start where customers already are (LinkedIn group, Discord, Discourse forum, user club
  meetups). Seed with staff answers and customer champions; one clear purpose (help each
  other, product feedback, local events). Moderation rules written and enforced.

## 9. Subscriptions and cancellation (France and EU)

- **Résiliation en trois clics** (Code de la consommation L215-1-1, since 1 June 2023): when a
  consumer contract can be concluded online, it must be cancellable online via an easily
  accessible, permanently visible function, labelled "résilier votre contrat" or equivalent;
  the consumer then confirms; the provider confirms receipt and the end date on a durable
  medium. No mandatory exit survey, retention call or hidden link.
- **Tacit renewal** (loi Chatel, L215-1): inform the consumer in writing 1-3 months before the
  deadline to refuse renewal; otherwise they can cancel at any time after renewal.
- **Withdrawal button** (EU directive 2023/2673, Code de la consommation since 19 June 2026,
  transposed by ordonnance 2026-2): online distance contracts must offer a withdrawal
  function ("renoncer au contrat ici" or equivalent) for the 14-day withdrawal right; it is
  distinct from the cancellation function. Verify current article numbers on Légifrance.
- **Digital Fairness Act** (EU proposal, 11 Nov 2026): would add EU-wide rules on
  subscription traps, free trials and dark patterns; not yet law, watch its progress.
- Retention offers are allowed **after** the cancellation is recorded or as a non-blocking
  option, never as an obstacle.

## 10. Customer service quality

Track: first response time, resolution time, first contact resolution, CSAT per ticket, backlog
age, repeat contacts. Publish service hours and channels; answer complaints in writing with a
deadline; for consumers, give the free consumer mediator's details (médiateur de la
consommation, mandatory for B2C sellers). Free self-service (help centre) for top 20
questions; human escalation always reachable. Tools: Chatwoot or Zammad (open source),
Freshdesk or Zendesk (paid).

## Traps

| Trap | Fix |
|---|---|
| Single churn number for everyone | Cohorts by channel, plan, segment |
| Loyalty discount to all customers | Reward behaviour you want; test vs holdout |
| NPS as the KPI of the year | Use it as a trend plus reasons; act on the text |
| Cancellation behind a phone call | Online cancel function in three clicks |
| Referral pays per recruit of recruit | One level only; rewards tied to purchases |
| Win-back to unsubscribed people | Suppression list respected always |
| Health score never validated | Back-test against churned accounts |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Cohort retention (logo and revenue) is computed per segment and channel, voluntary and
  involuntary churn separated.
- Top churn reason identified from exits, interviews and data, with one fix shipped and the
  next cohort measured.
- Onboarding has a defined first-value action and its completion rate is tracked.
- Any survey reports sample size and acts on the free-text reasons; customers hear back.
- Loyalty or referral terms are written, not misleading, single-level, and CNIL-compliant.
- The cancellation flow passes the three-click test and the withdrawal button exists where
  required.
