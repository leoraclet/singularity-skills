# Paid Advertising: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Google Ads Help: consent mode overview](https://support.google.com/google-ads/answer/13802165) and [developer guide](https://developers.google.com/tag-platform/security/guides/consent) — v2 parameters, basic vs advanced.
- [Google Ads Help: Target CPA](https://support.google.com/google-ads/answer/6268632) — Smart Bidding data needs and learning.
- [Google Ads Help: daily budget and overdelivery](https://support.google.com/google-ads/answer/2375418) — 2× daily, 30.4× monthly cap.
- [Google Ads policies](https://support.google.com/adspolicy/answer/6008942) — restricted content (alcohol, health, financial services, gambling).
- [Meta Business Help: learning phase](https://www.facebook.com/business/help/112167992830700) and [Conversions API](https://www.facebook.com/business/help/2041148702652965).
- [Microsoft Advertising Help](https://help.ads.microsoft.com/) — UET consent mode, Google import.
- [LinkedIn Marketing Solutions](https://business.linkedin.com/marketing-solutions) and [TikTok Ads Help](https://ads.tiktok.com/help/).
- [EU Regulation 2024/900 (TTPA)](https://eur-lex.europa.eu/eli/reg/2024/900/oj) — political advertising transparency.
- [Légifrance](https://www.legifrance.gouv.fr/) — CSP L3323-2 (loi Evin), Code de la consommation L121-1 and L222-16-1, loi Sapin 93-122.
- [ARPP](https://www.arpp.org/), [ANSM](https://ansm.sante.fr/) (medicine ads), [AMF](https://www.amf-france.org/) (financial ads, blacklists), [ANJ](https://anj.fr/) (gambling).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Competitor ads | [Google Ads Transparency Center](https://adstransparency.google.com/), [Meta Ad Library](https://www.facebook.com/ads/library/) | Free |
| Geo experiments | [GeoLift](https://github.com/facebookincubator/GeoLift-Legacy) | MIT, R; Meta synthetic-control geo tests (repo renamed "Legacy": verify current) |
| MMM / geo-level incrementality | [Meridian](https://github.com/google/meridian) | Apache-2.0; Google Bayesian MMM |
| Bulk editing | Google Ads Editor, Microsoft Advertising Editor | Free desktop apps; offline edits, bulk negatives |
| Tag debugging | Google Tag Assistant, Meta Pixel Helper | Free |
| Server-side tagging | Server-side GTM | Free software; hosting costs (paid) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Google Ads reporting | [google-ads-mcp](https://github.com/googleads/google-ads-mcp) | Official (Google), Apache-2.0; GAQL queries; treat any write as a spend decision |
| GA4 reports | [google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp) | Official (Google), Apache-2.0; read-only |

No official Meta, LinkedIn or TikTok Ads MCP server verified as of Dec 2026; use their Marketing APIs read-only.

## Learning (books, courses, guides)
- [Google Skillshop](https://skillshop.withgoogle.com/) — free Google Ads certifications.
- [Meta Blueprint](https://www.facebook.com/business/learn) — free Meta ads training.
- *How Brands Grow* (Byron Sharp, Ehrenberg-Bass) — reach, mental availability, why broad beats narrow.
- *The Long and the Short of It* (Binet and Field, IPA) — brand vs activation budget split.

## Quick references
- Test budget ≈ target CPA × 50 per ad set (Meta) or per campaign-month (Google).
- Meta learning ≈ 50 optimisation events per ad set per 7 days; Google tROAS ≥ 15 conversions/30 days.
- Quality score = expected CTR + ad relevance + landing page experience.
- Bid ladder: clicks → conversions → tCPA → value / tROAS.

## Communities / where experts answer
- [r/PPC](https://www.reddit.com/r/PPC/) — practitioner troubleshooting.
- [PPC Land](https://www.ppc.land/) — platform and policy change news.
