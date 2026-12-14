# Digital Marketing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CNIL: solutions pour la mesure d'audience](https://www.cnil.fr/fr/cookies-solutions-pour-les-outils-de-mesure-daudience) — consent exemption conditions and self-assessment tool.
- [CNIL: prospection commerciale par courrier électronique](https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique-sms-mms-et-automate-dappel) — B2C opt-in, B2B rules, soft opt-in.
- [CNIL: cookies et traceurs](https://www.cnil.fr/fr/cookies-et-autres-traceurs) — banner rules (refuse as easy as accept).
- [ARPP](https://www.arpp.org/) — French advertising recommendations, influencer certificate, TV prior review.
- [DGCCRF (economie.gouv.fr)](https://www.economie.gouv.fr/dgccrf) — influencer rules, price reductions, misleading practices.
- [Légifrance](https://www.legifrance.gouv.fr/) — loi 2023-451 (influencers), Code de la santé publique L3323-2 (loi Evin), loi 94-665 (Toubon).
- [Google Ads Transparency Center](https://adstransparency.google.com/) and [Meta Ad Library](https://www.facebook.com/ads/library/) — competitors' live ads.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Web analytics (cookieless) | [Plausible](https://plausible.io/) | AGPL-3.0; EU-hosted cloud (paid) or self-host |
| Web analytics (cookieless) | [Umami](https://umami.is/) | MIT; self-host or cloud free tier |
| Web analytics (full) | [Matomo](https://matomo.org/) | GPL-3.0; CNIL exemption configuration guide |
| Web analytics (Google) | [GA4](https://marketingplatform.google.com/about/analytics/) | Free; needs consent in France |
| Newsletter (self-host) | [listmonk](https://listmonk.app/) | AGPL-3.0; single binary + PostgreSQL |
| Newsletter and automation | [Brevo](https://www.brevo.com/) | French, free tier |
| UTM building | [GA campaign URL builder](https://ga-dev-tools.google/campaign-url-builder/) | Free; keep a shared vocabulary sheet anyway |
| Visuals | [Penpot](https://penpot.app/), [Canva](https://www.canva.com/) | Penpot MPL-2.0; Canva free tier |
| Video editing | `media-processing`, `obs-studio` skills | FFmpeg, OBS, Kdenlive |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| GA4 reports | [google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp) | Official (Google), Apache-2.0; read-only Admin and Data APIs |
| Google Ads reporting | [google-ads-mcp](https://github.com/googleads/google-ads-mcp) | Official (Google), Apache-2.0; GAQL queries; treat any write as a spend decision |
| Email campaigns and contacts | [Brevo MCP](https://developers.brevo.com/docs/mcp-protocol) | Official (Brevo); API key |

No official MCP server as of Nov 2026 for Plausible, Matomo or Meta Ads verified here; use their HTTP APIs.

## Learning (books, courses, guides)
- *Obviously Awesome* (April Dunford) — positioning.
- *Building a StoryBrand* (Donald Miller) — customer-as-hero messaging.
- *Everybody Writes* (Ann Handley) — content writing.
- [Google Skillshop](https://skillshop.withgoogle.com/) — free Google Ads and GA4 training.
- [Meta Blueprint](https://www.facebook.com/business/learn) — free Meta ads training.

## Quick references
- PAS: problem, agitate, solution. AIDA: attention, interest, desire, action. BAB: before, after, bridge.
- UTM: lowercase, `source` / `medium` / `campaign` mandatory, never on internal links.
- Test budget per ad set ≈ target CPA × 30-50.

## Communities / where experts answer
- [Indie Hackers](https://www.indiehackers.com/) — marketing experiments with real numbers.
- [Maddyness](https://www.maddyness.com/) — French startup marketing news and events.
