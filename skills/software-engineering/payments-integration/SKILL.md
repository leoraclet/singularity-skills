---
name: payments-integration
description: Integrating online and in-person payments safely — choosing a PSP (Stripe, Adyen, Mollie, PayPal, SumUp, Payplug, Wero), hosted checkout vs embedded elements vs raw API, PSD2 strong customer authentication and 3-D Secure, webhook signature checks and idempotency, refunds, disputes and chargebacks, subscriptions and dunning, PCI DSS v4 scope reduction, SEPA Direct Debit mandates, payouts and reconciliation, test cards, and French e-invoicing links. Use when adding a payment flow to an app or site, choosing a payment provider, handling payment webhooks, building subscriptions or recurring billing, reducing PCI scope, debugging failed payments or customers charged twice, or reconciling payouts with accounting. Mots-clés FR — paiement en ligne, prestataire de paiement, PSP, passerelle de paiement, intégrer Stripe, 3D Secure, authentification forte, webhook, remboursement, rétrofacturation, abonnement, prélèvement SEPA, rapprochement bancaire, double débit, client débité deux fois
license: MIT
---

# Payments Integration

Fees, scheme rules, regulatory dates and provider features change: verify current on the PSP's
docs and pricing page before quoting them. Not legal or tax advice.

## 1. Choose the integration level first

| Level | What you build | PCI scope (merchant) | Pick when |
|---|---|---|---|
| **Hosted checkout / payment link** (Stripe Checkout, Adyen Pay by Link / Hosted Checkout, Mollie hosted page, PayPal) | Redirect + webhook | SAQ A | Default. Fastest, SCA, wallets, local methods and tax handled for you |
| **Embedded fields** (Stripe Payment Element, Adyen Drop-in/Components, Mollie Components) | Card fields in PSP iframes on your page | SAQ A (iframes only), but your page scripts are in scope of the script-attack criterion | Need on-page UX control |
| **Direct API with your own card form** | Your JS or server sees the PAN | SAQ A-EP or SAQ D | Almost never. Only with a real compliance team |
| **Terminal / Tap to Pay** (SumUp, Stripe Terminal, Adyen) | SDK + reader or phone | Terminal SAQ (often P2PE) | In-person sales |

Never let raw card numbers touch your servers, logs or analytics. Tokens and PSP IDs only.

## 2. Choose the PSP

| Need | Good first choice | Notes |
|---|---|---|
| Developer-first, SaaS, subscriptions, global | Stripe | Best docs and test tooling; Billing, Tax, Radar, Connect for marketplaces |
| Mid/large merchant, many countries, omnichannel | Adyen | Usually needs volume; interchange++ pricing; strong risk tooling |
| EU SMB, simple pricing, local methods (iDEAL, Bancontact, SEPA) | Mollie | Popular in FR/BE/NL; hosted pages and plugins for common shops |
| Buyer trust, PayPal wallet share | PayPal (Braintree for cards) | Add as a method, rarely as the only PSP |
| French SMB on a French bank/PSP | Payplug, Systempay/PayZen (Lyra), Monetico | CB network routing, French support |
| Shops, markets, events (in person) | SumUp, Stripe Terminal, Lydia Pro | Compare per-transaction fee and payout delay |
| Instant account-to-account (EU) | Wero (via your PSP or bank) | France e-commerce rollout runs through PSPs in late 2026 (verify current) |
| SEPA Direct Debit only | GoCardless, Stripe, Mollie | Mandate management built in |
| Marketplace paying out sellers | Stripe Connect, Adyen for Platforms, Mangopay, Lemonway | Seller KYC and fund segregation are the PSP's licence, not yours |

Checklist: supported methods in your markets (in France, **Cartes Bancaires** co-badged cards
dominate: ask whether the PSP supports CB routing, which usually costs less), pricing model
(blended vs interchange++), payout delay and reserves, dispute fee, onboarding and KYC time,
data portability (can you export card tokens to another PSP?), and SLA/support.

## 3. Strong customer authentication (PSD2 SCA, 3-D Secure 2)

- EU/EEA customer-initiated card payments need SCA unless an exemption applies. Let the PSP
  drive 3DS2: use its Payment Intents / sessions and handle the `requires_action` state; do not
  build 3DS yourself.
- Exemptions the acquirer may request (issuer can always refuse): low value (≤ €30, with
  cumulative caps), transaction risk analysis (thresholds by acquirer fraud rate), trusted
  beneficiaries, recurring fixed amount after the first SCA. Merchant-initiated transactions
  (MIT: subscription renewals, off-session charges) are out of scope **if** the first payment
  set up the mandate with SCA: save the card with `setup_future_usage`/equivalent at that time.
- Liability shifts to the issuer for fraud chargebacks on successfully authenticated 3DS
  payments; exemptions keep liability on you.
- PSD3/PSR (provisional agreement Nov 2025: payee-name checks, impersonation-fraud refunds) is
  not yet applicable (compromise texts April 2026; application expected around 2028, about
  18-27 months after Official Journal publication): check EUR-Lex before designing around it. Verification of Payee
  for SEPA credit transfers has applied since 9 Oct 2025.

## 4. Webhooks: the source of truth

The browser redirect is not proof of payment. Fulfil only on a verified webhook (or a
server-side retrieve of the payment object).

1. **Verify the signature** on the raw request body (before any JSON parsing or middleware that
   re-serialises it) with the endpoint secret and the SDK helper; enforce the timestamp
   tolerance (Stripe default 300 s) against replays. Reject unsigned calls.
2. **Respond 2xx fast** (under a few seconds): persist the event, then process asynchronously.
   PSPs retry failed deliveries for hours to days (Stripe: up to 3 days in live mode).
3. **Idempotent handling**: store processed event IDs with a unique constraint and apply the
   side effect in the same transaction; duplicates and out-of-order delivery are normal.
4. **Do not trust event payload state blindly** for money moves: re-fetch the object if order
   matters (e.g. `charge.refunded` arriving before `payment_intent.succeeded`).
5. **Outgoing calls carry idempotency keys** (Stripe `Idempotency-Key`, Adyen
   `Idempotency-Key`) derived from your order/attempt ID, so client retries never double-charge.
6. Subscribe only to the events you handle; alert on webhook failure rate; run a nightly
   reconciliation job that catches missed events.

Patterns for idempotent consumers and outbox: `distributed-systems`.

## 5. Order and payment state

Model orders and payments separately: `order: pending → paid → fulfilled → (refunded | partially_refunded)`;
payment attempts are many-to-one. Store PSP IDs (payment intent, charge, customer, refund,
dispute, payout), amounts in **integer minor units** with currency, and never floats.
Reserve stock at checkout with a timeout; release on `expired`/`failed` events.

## 6. Refunds, disputes, chargebacks

- Refund through the PSP API against the original payment (partial allowed); never pay back by
  a separate transfer, which breaks dispute evidence and reconciliation. Fees are often not
  returned.
- Disputes: the cardholder's bank debits you plus a dispute fee. Respond with evidence inside
  the PSP deadline (often 7-21 days): order, delivery proof with tracking and signature, 3DS
  result, IP/device, customer communication, terms accepted, prior undisputed orders (Visa
  Compelling Evidence 3.0).
- Keep dispute and fraud ratios well below scheme monitoring thresholds (Visa VAMP,
  Mastercard ECM; thresholds change, check current); above them come fines or termination.
- Cut friendly fraud: clear statement descriptor, easy refunds, delivery confirmation emails.
- Fraud tooling: PSP risk engine (Radar, Adyen RevenueProtect), 3DS on risky orders, velocity
  limits, AVS/CVC checks where available. E-commerce fraud patterns: `e-commerce-store`.

## 7. Subscriptions and dunning

- Use the PSP's billing engine (Stripe Billing, Mollie Subscriptions, Chargebee) or an
  open-source one (Lago, Kill Bill) instead of cron + charge. Handle proration, trials, plan
  changes, taxes, invoice finalisation and `invoice.payment_failed`.
- Dunning: smart retries over 1-3 weeks, card account updater, emails with a hosted
  update-payment link (off-session SCA may need the customer back on-session), then
  downgrade or cancel. Track involuntary churn separately.
- France consumer rules: online cancellation in "three clicks" for contracts concluded online
  (in force since June 2023), loi Chatel renewal reminders for tacitly renewed contracts, and
  the new withdrawal function for online contracts (from 19 June 2026). Details:
  `e-commerce-store`, `citizen-rights-france`.

## 8. SEPA Direct Debit

- Collect a mandate (debtor name, IBAN, your creditor identifier ICS, unique mandate
  reference, date, signature or online acceptance) and keep it for the scheme's evidence period.
- Pre-notify amount and date (default 14 calendar days before; shorter if the mandate terms say
  so). SDD Core: payer can claim a **no-questions refund for 8 weeks**, and up to **13 months**
  if unauthorised; B2B scheme has no 8-week right but needs payer-bank registration.
- Payment success is confirmed days later; ship digital goods early only if you accept the risk.
  Handle R-transactions (returns, rejects) as failed payments. A mandate lapses after 36 months
  without collection.

## 9. PCI DSS v4.0.1 scope reduction

- Aim for **SAQ A**: all card capture in PSP-hosted pages or iframes. Since the January 2025
  SAQ A revision, the merchant must also confirm its site is not susceptible to script attacks
  that could affect payment, so in practice: script inventory and CSP on pages that embed or
  redirect to payment, Subresource Integrity or tight script-src, change detection on those
  pages, no third-party tag managers injecting arbitrary JS on checkout.
- SAQ A-EP / SAQ D if your page's scripts handle card data; then 6.4.3 and 11.6.1 apply in full.
- Fill the SAQ yearly (your acquirer/PSP asks), keep the PSP's AOC, run ASV scans if required.

## 10. Payouts and reconciliation

- Payouts are net of fees, refunds, disputes and reserves. Reconcile at **balance transaction**
  level: each payout = sum of its balance transactions; map each to an order and an invoice.
- Book gross sales, PSP fees (expense, with VAT treatment per PSP invoice), refunds and
  disputes separately; never book the net payout as revenue.
- Multi-currency: record settlement currency and FX rate the PSP used.
- Export PSP reports monthly into accounting; investigate any payout that does not tie out.

## 11. French invoicing and tax links

- A payment receipt is not an invoice. Issue compliant invoices (mandatory mentions, sequential
  numbering, TVA) and plan for e-invoicing and B2C e-reporting (issuing obligations from Sept
  2026 / Sept 2027 by company size) through a plateforme agréée: `accounting-tax-france`.
- Distance-selling TVA (OSS) and price display: `e-commerce-store`.

## 12. Testing

- Use test mode keys and the PSP's documented test cards: success, decline, insufficient
  funds, 3DS challenge required, 3DS failure, dispute-triggering cards, SEPA failure IBANs.
- Forward webhooks locally with the PSP CLI (`stripe listen --forward-to ...`) and replay
  events (`stripe trigger`, `stripe events resend`).
- Test: double-click on pay, closed tab after payment (webhook-only fulfilment), duplicate and
  out-of-order webhooks, refund after partial fulfilment, failed renewal, expired card,
  currency rounding, and a payout reconciliation run.
- Keep live and test keys in separate secrets; restricted API keys with least privilege.

## Traps

| Trap | Fix |
|---|---|
| Fulfilling on the success redirect | Fulfil on verified webhook |
| JSON-parsing middleware breaks signature check | Verify on raw bytes |
| Amounts as floats, or wrong minor units (JPY has 0 decimals) | Integer minor units per currency |
| No idempotency key on create-payment retries | Key per order attempt |
| Saving cards without SCA setup, renewals declined | Set up future usage on first payment |
| Analytics/chat scripts on checkout | Strip third-party JS from payment pages |
| Treating net payout as revenue | Reconcile balance transactions |
| Secret key in frontend or mobile app | Publishable key only client-side |

Related: `api-design` (webhook design for your own API), `authentication-authorization`,
`web-app-security-testing`, `gdpr-compliance` (payment data retention, processors).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The integration uses hosted checkout or PSP iframes (SAQ A path documented), fulfilment runs
only on signature-verified, idempotently processed webhooks, every create call carries an
idempotency key, SCA and saved-card renewals pass with test cards, refunds and disputes are
handled through the PSP, a payout reconciles to balance transactions and orders, and invoices
meet the French rules where applicable.
