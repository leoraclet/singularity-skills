# Pricing Strategy: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Légifrance: Code de la consommation](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006069565/) — L112-1 (price display), L112-1-1 (30-day reduction reference), L121-1 (unfair practices), L215-1-1 (three-click cancellation), R212-1 / R212-4 (unilateral price change).
- [Légifrance: Code de commerce](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000005634379/) — L441-1, L441-3, L441-10 (payment terms), L442-1, L442-5, L442-6.
- [DGCCRF (economie.gouv.fr)](https://www.economie.gouv.fr/dgccrf) — price display, promotions, sales periods, payment terms fact sheets.
- [Directive (EU) 2019/2161 (Omnibus)](https://eur-lex.europa.eu/eli/dir/2019/2161/oj) — reduction reference price, personalised pricing information.
- [Directive 2005/29/EC (unfair commercial practices)](https://eur-lex.europa.eu/eli/dir/2005/29/oj) — Annex I blacklist (false scarcity, bait offers).
- [Digital Fairness Act proposal (European Parliament legislative train)](https://www.europarl.europa.eu/legislative-train/package-consumer-protection/file-digital-fairness-act) — status of the Nov 2026 proposal.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Van Westendorp, Gabor-Granger | Spreadsheet (`spreadsheets-modeling`) or LimeSurvey | Free; curves are simple cumulative counts |
| Conjoint | [Conjointly](https://conjointly.com/), [Sawtooth](https://sawtoothsoftware.com/) | (paid) |
| Subscription billing | [Kill Bill](https://killbill.io/), [Lago](https://www.getlago.com/) | Apache-2.0 / AGPL-3.0; self-host usage billing |
| Subscription billing (hosted) | [Stripe Billing](https://stripe.com/billing) | (paid) per-transaction fees |
| Pricing page experiments | `product-management` skill | Experiment design |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read prices, products, subscriptions | [Stripe MCP](https://docs.stripe.com/mcp) | Official (Stripe); use restricted read-only keys; any write changes live billing |

## Learning (books, courses, guides)
- *Monetizing Innovation* (Ramanujam & Tacke) — design product around price, WTP interviews.
- *The Strategy and Tactics of Pricing* (Nagle & Müller) — value-based pricing, economic value.
- *Confessions of the Pricing Man* (Hermann Simon) — pricing practice.
- Marn & Rosiello (1992), "Managing Price, Gaining Profit", Harvard Business Review — price waterfall.

## Quick references
- Floor = cost; reference = alternative; ceiling = value.
- Reduction reference = lowest price in previous 30 days.
- B2B payment: ≤ 60 days from invoice or 45 days end of month; €40 recovery indemnity.

## Communities / where experts answer
- [Professional Pricing Society](https://pricingsociety.com/) — pricing practitioners, certification.
