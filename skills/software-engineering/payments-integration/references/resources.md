# Payments Integration: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [PCI SSC document library](https://www.pcisecuritystandards.org/document_library/) — PCI DSS v4.0.1, SAQ A (Jan 2025 revision) and its eligibility criteria.
- [PCI SSC FAQ on SAQ A eligibility](https://blog.pcisecuritystandards.org/faq-clarifies-new-saq-a-eligibility-criteria-for-e-commerce-merchants) — what the script-attack criterion means for e-commerce merchants.
- [EBA Single Rulebook Q&A](https://www.eba.europa.eu/single-rule-book-qa) — official answers on PSD2 SCA and exemptions.
- [Commission Delegated Regulation (EU) 2018/389 (RTS on SCA)](https://eur-lex.europa.eu/eli/reg_del/2018/389/oj) — SCA exemptions text.
- [European Payments Council, SEPA Direct Debit](https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit) — Core and B2B rulebooks, mandate rules.
- [Banque de France, paiements](https://www.banque-france.fr/fr) — Banque de France; search OSMP (observatoire de la sécurité des moyens de paiement) for French fraud statistics.
- [Stripe webhooks](https://docs.stripe.com/webhooks) — signatures, retries, best practices; [idempotent requests](https://docs.stripe.com/api/idempotent_requests).
- [Stripe testing](https://docs.stripe.com/testing) — test cards for 3DS, declines, disputes, SEPA.
- [Adyen docs](https://docs.adyen.com/) — Drop-in, webhooks with HMAC, test cards.
- [Mollie docs](https://docs.mollie.com/) — payments, mandates, subscriptions, webhooks.
- [Wero for merchants](https://wero-wallet.eu/merchants) — European account-to-account wallet; integration through PSPs.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Local webhook forwarding and event replay | [Stripe CLI](https://github.com/stripe/stripe-cli) | Apache-2.0; `listen`, `trigger`, `events resend` |
| Generic webhook inspection and replay | [Hookdeck CLI](https://github.com/hookdeck/hookdeck-cli) | Apache-2.0; local tunnel for any PSP |
| Open-source usage and subscription billing | [Lago](https://github.com/getlago/lago) | AGPL-3.0; metering, invoices, plugs into Stripe/Adyen/GoCardless |
| Open-source billing platform (JVM) | [Kill Bill](https://killbill.io/) | Apache-2.0; subscriptions, dunning, many gateways |
| SEPA Direct Debit specialist | [GoCardless](https://gocardless.com/) | (paid); mandates, Instant Bank Pay |
| Subscription management SaaS | [Chargebee](https://www.chargebee.com/) | (paid) |
| CSP and script monitoring on checkout | [Report URI](https://report-uri.com/) | (paid, free tier); CSP reports, script inventory |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Stripe objects, docs search, test data | [Stripe MCP](https://docs.stripe.com/mcp) | Official (Stripe); remote OAuth or restricted key; use test-mode, read-only keys by default |
| PayPal orders, invoices, disputes | [PayPal MCP](https://developer.paypal.com/tools/mcp-server/) | Official (PayPal); sandbox first; write tools move money |

No official MCP server confirmed for Adyen, Mollie or SumUp as of Nov 2026: use their REST APIs.

## Learning (books, courses, guides)
- [Stripe guide to SCA](https://stripe.com/guides/strong-customer-authentication) — exemptions, liability shift, MIT.
- [Scott Helme on SAQ A changes](https://scotthelme.co.uk/pci-dss-faq-saq-wtf-bbq/) — practical reading of the 2025 revision.

## Quick references and cheat sheets
- [Stripe test card numbers](https://docs.stripe.com/testing#cards) — copy-paste list by scenario.
- [Adyen test card numbers](https://docs.adyen.com/development-resources/test-cards-and-credentials/test-card-numbers/) — per brand and 3DS flow.

## Communities / where experts answer
- [Stripe developer Discord](https://stripe.com/go/developer-chat) — Stripe engineers answer integration questions.
- [r/stripe](https://www.reddit.com/r/stripe/) — merchant experiences with disputes and holds (anecdotal).
