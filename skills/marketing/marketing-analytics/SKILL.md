---
name: marketing-analytics
description: Measuring marketing so decisions are right — measurement plan and KPI tree, choosing GA4, Matomo or Plausible (and the CNIL consent exemption conditions), UTM governance, event tracking with Google Tag Manager and server-side tagging, consent impact and modelled data, attribution models and their limits, incrementality and lift tests, marketing mix modelling (Meridian, Robyn), CAC, LTV, payback and cohort retention, dashboards (Looker Studio, Metabase) and data quality checks. Use when setting up web analytics or tracking, numbers differ between GA4, ad platforms and the CRM, deciding which channel really works, building a marketing dashboard or KPI report, computing CAC or LTV, planning a geo test or MMM, or checking whether analytics needs a cookie banner. Mots-clés FR — mesure d'audience, analytics, Google Analytics, GA4, Matomo, tableau de bord marketing, KPI, attribution, UTM, CAC, coût d'acquisition client, LTV, cohortes, retour sur investissement par canal, reporting
license: MIT
---

# Marketing Analytics

Order of work: business questions → KPI tree → measurement plan → tracking implementation and
QA → reporting → causal tests for the big decisions. Dashboards without decisions attached are
the most common waste; attribution reports mistaken for causality are the most common error.

Related: statistics and test inference `data-analysis-statistics`; chart design
`data-visualization`; ad platforms and their tracking `paid-advertising`; A/B tests on site
`conversion-optimization`; email metrics `email-marketing`; consent, DPIA and transfers
`gdpr-compliance`; SQL and pipelines `databases-sql`, `data-engineering`; product metrics
`product-management`.

## 1. KPI tree and measurement plan

1. Start from one **North Star business outcome** (revenue, qualified pipeline, active paying
   users). Break it into a tree: outcome = traffic × conversion rate × value, or new customers
   × LTV − CAC. Each leaf has one owner and one lever.
2. Measurement plan (one sheet, versioned): business question → KPI → definition (formula,
   filters, time zone, currency, attribution) → data source → event or field → owner → review
   cadence. Template in [references/measurement-plan.md](references/measurement-plan.md); open
   it when writing a plan or tracking spec.
3. Limit to 5-8 KPIs on the executive view; everything else is diagnostic.
4. Define **conversions in the backend** (orders, signed deals, activated accounts) as the
   truth; web analytics and ad platforms are estimates to reconcile against it.

## 2. Choosing the analytics tool (France)

| Need | Choose | Consent |
|---|---|---|
| Simple audience stats, minimal banner | Plausible, Matomo (exempt configuration), Umami | Exempt only within CNIL conditions below |
| Funnels, ad audiences, Google Ads integration, BigQuery export | GA4 | Consent required; consent mode v2 |
| Product analytics (events per user, retention) | PostHog, Matomo, Amplitude (paid) | Usually consent (user-level tracking) |
| Full data ownership | Self-hosted Matomo or Plausible CE | Same rules; hosting does not exempt by itself |

**CNIL exemption conditions** (audience measurement, page dated July 2025; verify current):
strictly audience measurement for the publisher only; anonymous statistical output only; no
cross-referencing with other processing and no non-anonymous data to third parties; no
cross-site or cross-app tracking; users informed (privacy notice) and able to object;
recommended cookie life ≤ 13 months not auto-extended, data kept ≤ 25 months. Heatmaps,
session recordings, A/B testing tied to individuals, ad audiences and user IDs fall outside the
exemption. Matomo publishes a CNIL exemption configuration guide; the site owner remains
responsible (CNIL self-assessment tool).

GA4 traps: event-level retention defaults to **2 months**: set 14 months (standard property)
on day one; use the free BigQuery export (daily export limits apply: verify current) for raw
history; mark internal and developer traffic; set currency and time zone; register custom
dimensions before you need them. US transfers rely on the EU-US Data Privacy Framework (upheld
by the EU General Court Sept 2025, appeal pending: verify current).

## 3. Tracking implementation

- **UTM governance**: one shared vocabulary sheet; lowercase, hyphens; `utm_source`,
  `utm_medium`, `utm_campaign` required, `utm_content`/`utm_term` optional; mediums mapped to
  GA4 default channel groups (cpc, email, social, paid_social, referral, display); never on
  internal links; Google Ads auto-tagging instead of manual UTMs. Audit monthly for "(not set)"
  and unassigned traffic.
- **Event naming**: `object_action` snake_case (e.g. `form_submit`, `trial_start`), with a
  small set of parameters (`form_id`, `plan`, `value`, `currency`). GA4 recommended events for
  e-commerce (`view_item`, `add_to_cart`, `begin_checkout`, `purchase` with `transaction_id`).
- **GTM**: data layer pushed by the site (not scraped from the DOM); one container per site;
  workspaces and version notes; consent checks on every tag (CMP integration).
- **Server-side tagging** (sGTM, Meta CAPI, Matomo/Plausible proxied): better data control,
  first-party domain, fewer ad-blocker losses, PII stripping. It does **not** remove consent
  requirements and must not be used to bypass refusals.
- QA before release: GTM preview, GA4 DebugView, network tab; test with consent refused,
  accepted, and partially accepted; test purchase deduplication by `transaction_id`.

## 4. Consent impact and modelling

- In France, consent rates vary widely by site and banner design; expect 30-60% of traffic
  missing from consented tools (no reliable official figure: measure your own via the CMP).
- Report the consent rate next to every analytics KPI; compare trends, not absolute counts.
- GA4 behavioural modelling (advanced consent mode only) needs ≥ 1,000 events/day with
  `analytics_storage` denied for ≥ 7 days and ≥ 1,000 daily users with it granted on ≥ 7 of the
  last 28 days (Google help, verify current). Label modelled data as estimates.
- Backend data (orders, CRM) needs no tracking consent for its own purpose: use it for
  totals and blended metrics.

## 5. Attribution: what it can and cannot say

| Model | Use | Limit |
|---|---|---|
| Last click (non-direct) | Simple channel reporting | Over-credits search and retargeting |
| Data-driven (GA4, Google Ads default) | Within-Google comparison | Black box; only sees tracked, consented touchpoints |
| Platform-reported (Meta, LinkedIn) | Optimisation inside the platform | Each platform claims the same sale; view-through inflates |
| Self-reported ("How did you hear about us?") | Dark social, podcasts, word of mouth | Recall bias; good complement |

GA4 and Google Ads removed first-click, linear, time-decay and position-based models in 2023.
Attribution is correlational: decide budget shifts with incrementality evidence (section 6).

## 6. Incrementality and MMM

- **Lift tests**: platform conversion lift (Meta, Google) for a single channel.
- **Geo tests**: assign comparable regions to test and control, change spend 4-6+ weeks, analyse
  with synthetic control (Meta GeoLift, Google Meridian geo model). Pre-register the metric,
  regions and duration; check a pre-period fit.
- **Holdouts**: suppress email, retargeting or brand search for a random or regional share.
- **MMM** (marketing mix modelling): weekly spend per channel + sales + controls (seasonality,
  price, promotions) over ≥ 2 years, or ≥ 1 year with geo-level data. Tools: Google Meridian
  (Python, Bayesian, Apache-2.0), Meta Robyn (R, MIT), PyMC-Marketing (Apache-2.0). Calibrate
  with lift and geo test results; report credible intervals, not single ROI values.
- Use MMM for annual and quarterly budget allocation; tests for specific decisions; attribution
  for daily optimisation.

## 7. Unit economics

| Metric | Definition | Check |
|---|---|---|
| CAC (blended) | All sales and marketing cost / new customers in period | Include salaries, tools, agency fees |
| CAC (paid, by channel) | Channel spend / incremental new customers | Use test-based incrementality |
| LTV | Average gross margin per customer per period × expected lifetime (or sum of cohort margins) | Gross margin, not revenue; cap at 3-5 years |
| Payback | CAC / monthly gross margin per customer | Months; compare with cash runway |
| Cohort retention | % of a signup or first-order cohort still active or ordering after N periods | Plot as a triangle; read curves, not averages |

Practitioner benchmarks (not standards): SaaS LTV/CAC ≥ 3 and payback < 12-18 months; e-commerce
first-order profitability depends on repeat rate, so model repeat purchases per cohort.

## 8. Dashboards and reporting

- Looker Studio (free, GA4/Ads connectors, BigQuery) for marketing teams on Google stack;
  Metabase (AGPL, self-hostable) or Apache Superset on a warehouse for multi-source data.
- One page per audience: executive (KPI tree, vs target, trend, consent rate), channel owners
  (spend, CPA, incremental results), analysts (diagnostics). Every chart answers a question
  written in its title; follow `data-visualization`.
- Weekly or monthly cadence with notes: what changed, why, what we will do.

## 9. Data quality checks (run monthly and after each release)

- Backend vs GA4 vs ad platforms: orders and revenue within an agreed tolerance (e.g. GA4
  within 10-20% of backend after consent); investigate breaks, not just gaps.
- Duplicate `transaction_id`, zero or negative values, wrong currency.
- Self-referrals and payment-gateway referrals (add to unwanted referrals).
- Share of "(not set)", "Unassigned" and direct traffic; sudden spikes in bots.
- Tag firing before consent (browser test with refusal); PII in URLs or events (emails in query
  strings are a breach risk).

## Traps

| Trap | Fix |
|---|---|
| GA4 retention left at 2 months | Set 14 months and export to BigQuery |
| "Exempt" Matomo with heatmaps or user IDs | Separate consented tool or configuration for those features |
| Summing platform-reported conversions | Reconcile with backend; use blended CAC |
| Budget moved on last-click reports | Confirm with lift, geo test or MMM |
| UTM chaos (Facebook, fb, facebook.com) | Vocabulary sheet + monthly audit |
| LTV on revenue over 10 years | Gross margin, cohort-based, capped horizon |
| Dashboard without owner or decision | Delete or attach a decision and owner |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- A written KPI tree and measurement plan exist, with backend-defined conversions.
- The analytics tool's consent status is documented; tags respect refusal (tested).
- GA4 (if used) retention is 14 months, internal traffic filtered, key events marked.
- UTM vocabulary is shared and audited; channel groups have little unassigned traffic.
- CAC, LTV (margin-based) and payback are computed per cohort and channel.
- The largest channel has an incrementality result or a scheduled test.
- Monthly data quality checks have an owner.
