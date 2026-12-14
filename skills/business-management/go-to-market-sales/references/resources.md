# Go-to-Market and Sales: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CNIL: prospection commerciale](https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique-sms-mms-et-automate-dappel) — consent rules for email, SMS, automated calls (B2C vs B2B).
- [CNIL: cookies et traceurs](https://www.cnil.fr/fr/cookies-et-autres-traceurs) — consent for ad and analytics tags on landing pages.
- [Bloctel](https://www.bloctel.gouv.fr/) — former phone opt-out list; consumer calls need prior opt-in consent since 11 Aug 2026 (check current status).
- [DGCCRF (economie.gouv.fr)](https://www.economie.gouv.fr/dgccrf) — price display, misleading practices, distance-selling rules.
- [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/) — CGV, mandatory mentions, consumer obligations.
- [ARPP](https://www.arpp.org/) — French advertising self-regulation rules (influencer, environmental claims).
- [Légifrance](https://www.legifrance.gouv.fr/) — Code de la consommation, Code de commerce L441-1 (CGV).
- [DGCCRF, règles du démarchage téléphonique](https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/les-regles-du-demarchage-telephonique-simposant-aux-entreprises) — opt-in regime since 11 Aug 2026 (décret 2026-662: consent valid 1 year max), hours and frequency (décret 2022-1313).
- [CNIL, pixels de suivi dans les courriels](https://www.cnil.fr/fr/recommandation-pixel-suivi-courriels) — when email tracking needs consent; the PDF (section on consent) says the recipient's inactivity must be read as a refusal, and recommends a withdrawal link in each email footer. [FAQ (July 2026)](https://www.cnil.fr/fr/faq-recommandation-pixels-courriers-electroniques): deliverability exemption limited to the last-open date.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| CRM (open source) | [Twenty](https://twenty.com/) | AGPL-3.0; self-host or cloud |
| CRM (open source) | [EspoCRM](https://www.espocrm.com/) | AGPL-3.0; self-host |
| CRM (SaaS) | [HubSpot](https://www.hubspot.com/), [Pipedrive](https://www.pipedrive.com/) | HubSpot free tier; Pipedrive (paid) |
| Email marketing | [Brevo](https://www.brevo.com/) | Free tier; French, EU-hosted |
| Marketing automation (open source) | [Mautic](https://mautic.org/) | GPL-3.0 |
| Product analytics / experiments | [PostHog](https://posthog.com/) | MIT core; EU cloud free tier |
| A/B testing | [GrowthBook](https://www.growthbook.io/) | MIT core; free self-host |
| Web analytics (CNIL-friendly) | [Matomo](https://matomo.org/) | GPL-3.0; can be consent-exempt if configured per CNIL |
| SEO data | [Google Search Console](https://search.google.com/search-console/about) | Free; actual search queries and clicks |
| Meeting booking | [Calendly](https://calendly.com/) | Free tier |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| CRM contacts, deals, pipeline | [HubSpot MCP](https://developers.hubspot.com/mcp) | Official (HubSpot); remote, OAuth; CRM read/write, scope it to what the task needs |
| Product analytics, flags, experiments | [PostHog MCP](https://posthog.com/docs/model-context-protocol) | Official (PostHog), MIT; remote (US or EU cloud), API key; insights, feature flags, experiments |
| Email campaigns and contacts | [Brevo MCP](https://developers.brevo.com/docs/mcp-protocol) | Official (Brevo); remote, API key; contacts, lists, campaigns |
| Billing, subscriptions, customers | [Stripe MCP](https://docs.stripe.com/mcp) | Official (Stripe); remote, OAuth or restricted API key; use a read-only restricted key unless writes are intended |

No official MCP server as of Nov 2026 for Matomo, Twenty or Search Console; use their HTTP APIs.

## Learning (books, courses, guides)
- *Obviously Awesome* (April Dunford) — positioning method.
- *Traction* (Weinberg, Mares) — the channel-testing framework.
- *The Mom Test* (Rob Fitzpatrick) — discovery questions that avoid false positives.
- *SPIN Selling* (Neil Rackham) — B2B discovery and complex sales.
- [Lenny's Newsletter](https://www.lennysnewsletter.com/) — growth, retention, and pricing benchmarks (partly paid).
- [SaaStr](https://www.saastr.com/) — B2B SaaS sales metrics and benchmarks.
- [First Round Review](https://review.firstround.com/) — practitioner essays on founder-led sales, pricing and go-to-market.

## Communities / where experts answer
- [Indie Hackers](https://www.indiehackers.com/) — distribution tactics with real numbers.
- [Maddyness](https://www.maddyness.com/) — French startup ecosystem and events.
