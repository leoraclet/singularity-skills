# Customer Retention and Loyalty: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [DGCCRF: résiliation des contrats, changements pour les professionnels](https://www.economie.gouv.fr/dgccrf/resiliation-des-contrats-quels-changements-pour-les-professionnels) — L215-1-1 function and confirmation.
- [economie.gouv.fr: droit de rétractation et fonction de rétractation](https://www.economie.gouv.fr/particuliers/mes-droits-conso/bien-consommer/vente-distance-tout-savoir-sur-le-droit-de) — withdrawal button since 19 June 2026.
- [EUR-Lex: Directive (EU) 2023/2673](https://eur-lex.europa.eu/eli/dir/2023/2673/oj) — withdrawal function (new art. 11a of Directive 2011/83).
- [European Commission: Digital Fairness Act](https://commission.europa.eu/law/law-topic/consumer-protection-law/review-eu-consumer-law_en) — proposal of Nov 2026 (subscriptions, dark patterns).
- [CNIL: parrainage](https://www.cnil.fr/fr/cnil-direct/question/quelles-sont-les-regles-suivre-en-matiere-de-parrainage) — one-off message to the referred person.
- [ISO 10004](https://www.iso.org/standard/71582.html) (customer satisfaction monitoring) and [ISO 10002](https://www.iso.org/standard/71580.html) (complaints handling).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Product analytics, cohorts | [PostHog](https://posthog.com/) | MIT core; EU cloud; free tier |
| BI cohorts | [Metabase](https://www.metabase.com/) | AGPL-3.0; SQL cohort tables |
| Subscription metrics | [ChartMogul](https://chartmogul.com/) | (paid, free tier under a revenue cap) MRR, churn, cohorts |
| Surveys (NPS, CSAT) | [Formbricks](https://formbricks.com/), [LimeSurvey](https://www.limesurvey.org/) | AGPL-3.0 / GPL-2.0; self-host |
| Support desk | [Chatwoot](https://www.chatwoot.com/), [Zammad](https://zammad.org/) | MIT / AGPL-3.0 |
| Community forum | [Discourse](https://www.discourse.org/) | GPL-2.0; self-host or hosted (paid) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Product analytics queries | [PostHog MCP](https://posthog.com/docs/model-context-protocol) | Official (PostHog); API key; read insights and cohorts |
| Billing and churn data | [Stripe MCP](https://docs.stripe.com/mcp) | Official (Stripe); use restricted read-only keys |

## Learning (books, courses, guides)
- *The Loyalty Effect* (Frederick Reichheld) and *The Ultimate Question 2.0* — origin of retention economics and NPS.
- *How Brands Grow* (Byron Sharp, Ehrenberg-Bass) — double jeopardy, limits of loyalty programmes.
- *Customer Success* (Mehta, Steinman, Murphy) — CS playbooks and health scores.
- [Lenny's Newsletter: what is good retention](https://www.lennysnewsletter.com/p/what-is-good-retention-issue-29) — practitioner cohort benchmarks by product type.

## Quick references
- Lifetime ≈ 1 / periodic churn; NRR includes expansion, GRR does not.
- NPS = %9-10 minus %0-6; always with sample size and reasons.
- Cancellation online: visible function, confirmation, acknowledgement on a durable medium.

## Communities / where experts answer
- [Customer Success Collective](https://www.customersuccesscollective.com/) — CS practitioners.
- [r/CustomerSuccess](https://www.reddit.com/r/CustomerSuccess/) — playbooks and tools.
