---
name: go-to-market-sales
description: Getting and growing customers — ideal customer profile, positioning and messaging, choosing channels (outbound, inbound content, SEO, partnerships, marketplaces, paid ads), B2B sales process and pipeline stages, discovery calls, proposals and negotiation, CRM hygiene, retention and churn, growth metrics and experiments, and French commercial rules (CGV, prospecting consent, consumer protections). Use when launching a product, planning marketing or sales, building a sales process or pipeline, improving conversion or retention, or setting growth targets. Mots-clés FR — stratégie commerciale, prospection, vente, démarcher des clients, trouver des clients, marketing, fidélisation, taux de conversion, entonnoir de vente, devis, négociation, référencement SEO, cible client
license: MIT
---

# Go-to-Market and Sales

## 1. Ideal customer profile and positioning

- ICP: firmographics (sector, size, region) or demographics, the trigger that makes them buy now,
  the buyer and the user, budget owner. Narrow beats broad at the start.
- Positioning: for [ICP] who [problem], [product] is a [category] that [key benefit], unlike
  [alternative] because [proof]. Test messages on real prospects; keep what gets replies.

## 2. Channels: test few, measure, double down

| Channel | Fits |
|---|---|
| Founder-led outbound (email, LinkedIn, phone) | B2B early stage; learn objections fast |
| Content + SEO (`seo-optimization`) | Searchable problems; compounding, slow |
| Partnerships / resellers / integrators | Buyers already trust someone |
| Marketplaces / app stores | Demand already concentrated there |
| Paid ads | Known unit economics; stop if CAC > target |
| Events, trade shows (salons) | Industry B2B in France often still runs on them |

Run each test with a budget, a hypothesis, and a success metric; cut losers within weeks.

## 3. B2B sales process

Stages with exit criteria: lead → qualified (need, budget, authority, timing, e.g. BANT/MEDDIC)
→ discovery done → proposal sent → negotiation → won/lost (with reason). **Discovery**: ask about
current process, cost of the problem, decision process, and success criteria; talk less than 30%.
Proposals restate their problem in their words, the outcome, price options (3 tiers), next step
with a date. Negotiate on scope and terms before price; never discount without a trade.

## 4. CRM

One CRM (HubSpot free, Pipedrive, or open-source like Twenty/EspoCRM) with every contact,
deal, next step, and date. A deal without a next step is dead. Weekly pipeline review.

## 5. Retention and expansion

Onboarding to first value fast; track activation, usage, churn by cohort; talk to churned
customers; NPS is weaker than actual retention. Net revenue retention > 100% means growth
from existing customers.

## 6. Metrics

Funnel conversion per stage, sales cycle length, win rate, CAC by channel, payback, churn, NRR,
pipeline coverage (pipeline ≈ 3× target). Experiments: one change, control group or before/after
with enough volume (`data-analysis-statistics`).

## 7. French and EU commercial rules (verify)

- B2B: CGV (general terms of sale) communicated on request, with payment terms and penalties
  (`accounting-tax-france`, `contracts-france`).
- Prospecting: B2C email/SMS needs prior consent; B2B email allowed if related to the
  recipient's job with an opt-out; GDPR applies (`gdpr-compliance`).
- Phone canvassing of consumers (since 11 Aug 2026, loi du 30 juin 2025 and décret 2026-662,
  verify on economie.gouv.fr/dgccrf): **prior, provable consent** required (Bloctel ended);
  consent valid 1 year max; calls about an ongoing contract excepted; energy-renovation canvassing banned outright;
  weekdays 10:00-13:00 and 14:00-20:00 only, max 4 calls per consumer per 30 days; keep consent
  proof. B2B calls are outside this regime.
- Email tracking pixels (CNIL recommendation, 14 April 2026, and FAQ): open-rate measurement
  and profiling need prior consent (B2C and B2B); no answer to the consent request counts as
  refusal (pixels stay off); deliverability-only pixels (last-open date) on requested emails
  are exempt; CNIL recommends a withdrawal link in each email footer (`email-marketing`).
- Consumers: price display rules, 14-day withdrawal for distance sales, legal guarantees
  (`citizen-rights-france`); no misleading claims (DGCCRF).

Selling to French public buyers through tenders (BOAMP, MAPA, mémoire technique): see `public-procurement-france`.
Selling physical products in the EU/France (CE, responsible person, marketplaces, EPR): see `product-compliance-eu`.

Answering inquiries and sending quotations, and cold prospecting messages with French B2B rules: see `business-inquiries-quotes` and `cold-outreach-networking`.
Sending infrastructure for outbound and newsletters (deliverability, one-click unsubscribe, mail merge): `email-tools-automation`.

Entering a foreign market (transcreation, local pricing, market-specific advertising rules): see `cultural-adaptation`.

Selling online to consumers (shop platform, checkout, French e-commerce law): see `e-commerce-store`.
Campaign execution (messaging, social, paid ads, newsletters, analytics consent, French advertising law): see `digital-marketing`; deciding what to build: `product-management`; deal tactics and concessions: `negotiation`.

Account-based marketing, MQL/SQL definitions, lead scoring and pipeline metrics: `b2b-marketing-abm`; pricing tiers and discount governance: `pricing-strategy`.
Paid acquisition setup, bidding and incrementality: `paid-advertising`; CAC, LTV, payback and cohort measurement: `marketing-analytics`.
Trade shows, lead capture and 48 h follow-up: `events-trade-shows`; churn, onboarding and customer success: `customer-retention-loyalty`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

ICP and positioning are written and tested on prospects, 2-3 channels have measured results,
the sales process has stages with exit criteria in a CRM, and retention is tracked by cohort.
