# Marketing Analytics: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CNIL: solutions pour la mesure d'audience](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience) — consent exemption conditions (July 2025).
- [GA4: data retention](https://support.google.com/analytics/answer/7667196), [recommended events](https://support.google.com/analytics/answer/9267735), [BigQuery export](https://support.google.com/analytics/answer/9358801), [attribution](https://support.google.com/analytics/answer/10596866).
- [GA4: behavioural modelling for consent mode](https://support.google.com/analytics/answer/11161109) — eligibility thresholds.
- [Server-side tagging (Google)](https://developers.google.com/tag-platform/tag-manager/server-side).
- [Matomo: CNIL exemption configuration](https://matomo.org/faq/how-to/how-do-i-configure-matomo-without-tracking-consent-for-french-visitors-cnil-exemption/).
- [Meridian documentation](https://developers.google.com/meridian) — MMM methodology, priors, calibration.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Web analytics (full) | [Matomo](https://matomo.org/) | GPL-3.0; self-host or cloud (paid); CNIL-exempt mode |
| Web analytics (cookieless) | [Plausible](https://plausible.io/), [Umami](https://umami.is/) | AGPL-3.0 / MIT; self-host or cloud |
| Web analytics (Google) | GA4 | Free; consent required; BigQuery export |
| Product analytics | [PostHog](https://posthog.com/) | MIT core (+ proprietary ee); EU cloud or self-host |
| MMM | [Meridian](https://github.com/google/meridian) | Apache-2.0; Python, Bayesian, geo-level |
| MMM | [Robyn](https://github.com/facebookexperimental/Robyn) | MIT; R (Python port); ridge + Nevergrad |
| MMM | [PyMC-Marketing](https://github.com/pymc-labs/pymc-marketing) | Apache-2.0; Bayesian MMM and CLV models |
| Dashboards | [Looker Studio](https://lookerstudio.google.com/) | Free; Google connectors |
| Dashboards | [Metabase](https://www.metabase.com/), [Apache Superset](https://superset.apache.org/) | AGPL-3.0 / Apache-2.0; self-host on a warehouse |
| UTM builder | [GA campaign URL builder](https://ga-dev-tools.google/campaign-url-builder/) | Free; still keep a vocabulary sheet |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| GA4 reports and admin reads | [google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp) | Official (Google), Apache-2.0; read-only |
| Google Ads data | [google-ads-mcp](https://github.com/googleads/google-ads-mcp) | Official (Google), Apache-2.0 |

No official Matomo or Plausible MCP server verified as of Dec 2026; both have documented HTTP APIs.

## Learning (books, courses, guides)
- [Simo Ahava's blog](https://www.simoahava.com/) — GTM, server-side tagging, GA4 implementation depth.
- [Ehrenberg-Bass Institute](https://marketingscience.info/) — evidence-based marketing laws.
- [IPA Effectiveness](https://www.ipa.co.uk/effectiveness) — Binet and Field, long vs short effects.
- *Trustworthy Online Controlled Experiments* (Kohavi, Tang, Xu) — experiments and metrics.

## Quick references
- Truth = backend; GA4 and platforms = estimates; report consent rate next to KPIs.
- GA4 retention: set 14 months on day one.
- MMM for allocation, experiments for decisions, attribution for daily optimisation.
- LTV on gross margin, per cohort, capped horizon.

## Communities / where experts answer
- [Measure Slack (#measure)](https://www.measure.chat/) — analytics implementation community.
- [r/GoogleAnalytics](https://www.reddit.com/r/GoogleAnalytics/) — GA4 troubleshooting.
