# Measurement plan and tracking spec template

Copy into a shared sheet; one row per KPI, then one row per event. Version it (date, owner).

## 1. KPI rows

| Business question | KPI | Definition (formula, filters) | Source of truth | Granularity | Owner | Target | Review |
|---|---|---|---|---|---|---|---|
| Are we acquiring profitable customers? | Blended CAC | (ad spend + agency + marketing salaries) / new paying customers, month, EUR excl. VAT | Finance + CRM | Month, channel | Head of marketing | ≤ €X | Monthly |
| Is the site converting? | Checkout conversion rate | `purchase` / sessions with `begin_checkout`, consented traffic only | GA4 (estimate) vs backend orders | Week, device | E-commerce lead | +x% | Weekly |
| Are customers coming back? | 90-day repeat rate | customers with ≥ 2 orders within 90 days of first order / first-order cohort | Backend | Monthly cohort | CRM lead | ≥ x% | Monthly |

## 2. Event rows (tracking spec)

| Event name | Trigger | Parameters (type) | Conversion? | Consent category | Tool(s) | Tested on (date) |
|---|---|---|---|---|---|---|
| `form_submit` | Successful server response, not button click | `form_id` (str), `lead_type` (str) | Secondary | analytics | GA4, Matomo | |
| `trial_start` | Account created | `plan` (str) | Primary | analytics, ads | GA4, Google Ads, Meta CAPI | |
| `purchase` | Order confirmed server-side | `transaction_id` (str), `value` (num), `currency` (EUR), `items` (array) | Primary | analytics, ads | GA4, Ads, CAPI (dedup `event_id`) | |

## 3. Conventions (fill once)

- Time zone, currency, VAT included or not, refunds handling, test orders exclusion.
- Attribution for each report (last click, data-driven, platform) written next to the number.
- UTM vocabulary: link to the sheet; allowed `utm_medium` values.
- Consent: CMP name, categories, consent mode type (basic or advanced), current consent rate.
- PII rule: no email, phone or name in URLs, event parameters or user IDs sent to third parties.

## 4. QA checklist per release

- [ ] Each event fires once per real action (refresh, back button, double click tested).
- [ ] Consent refused: no analytics or ad cookies set, no non-exempt hits sent.
- [ ] `purchase` totals match backend for 10 test orders; deduplication works.
- [ ] Debug views (GTM preview, GA4 DebugView, Meta Test Events) checked; screenshot stored.
