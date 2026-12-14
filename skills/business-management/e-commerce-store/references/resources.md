# E-commerce Store (France / EU): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Droit de rétractation (service-public F10485)](https://www.service-public.gouv.fr/particuliers/vosdroits/F10485) — 14-day rules, exceptions, refunds.
- [Garantie légale de conformité (service-public F11094)](https://www.service-public.gouv.fr/particuliers/vosdroits/F11094) — duration, presumption, remedies.
- [DGCCRF, annonces de réduction de prix](https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/annonces-de-reduction-de-prix-ce-que-vous-devez-savoir) — 30-day reference price rule.
- [Médiation de la consommation (CECMC)](https://www.economie.gouv.fr/mediation-conso/vous-etes-un-professionnel/choisir-un-mediateur-de-la-consommation/mediateurs) — approved mediators list and obligations.
- [Guichet unique OSS (impots.gouv.fr)](https://www.impots.gouv.fr/professionnel/je-minscris-au-service-du-guichet-unique-de-tva) — EU distance-selling VAT registration and returns.
- [EU VAT One Stop Shop portal](https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en) — OSS, IOSS, deemed supplier rules.
- [EU €3 duty on low-value parcels](https://taxation-customs.ec.europa.eu/news/guidance-and-legal-text-temporary-flat-fee-low-value-imports-which-will-apply-until-1-july-2028-2026-06-08_en) — guidance and legal text, July 2026 to July 2028.
- [Directive (EU) 2023/2673](https://eur-lex.europa.eu/eli/dir/2023/2673/oj) — withdrawal function for online contracts.
- [Digital Services Act](https://eur-lex.europa.eu/eli/reg/2022/2065/oj) — art. 30 trader traceability on marketplaces.
- [Code de la consommation (Légifrance)](https://www.legifrance.gouv.fr/codes/id/LEGITEXT000006069565/) — L111-1, L221-5 and following, L112-1-1.
- [CNIL, cookies et traceurs](https://www.cnil.fr/fr/cookies-et-autres-traceurs) — consent rules and exempt audience tools.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Self-hosted shop, French ecosystem | [PrestaShop](https://www.prestashop-project.org/) | OSL-3.0; 9.x current |
| WordPress shop | [WooCommerce](https://woocommerce.com/) | GPL; many FR shipping and payment plugins |
| Developer framework (PHP/Symfony) | [Sylius](https://sylius.com/) | MIT |
| Headless commerce (Node) | [Medusa](https://github.com/medusajs/medusa) | MIT |
| Headless commerce (Python/GraphQL) | [Saleor](https://github.com/saleor/saleor) | BSD-3 |
| Hosted shop | [Shopify](https://www.shopify.com/fr) | (paid) |
| Product information management | [Akeneo PIM CE](https://github.com/akeneo/pim-community-dev) | OSL-3.0 |
| Multi-carrier shipping labels | [Boxtal](https://www.boxtal.com/), [Sendcloud](https://www.sendcloud.com/fr/) | (paid, pay per label) |
| Marketplace feeds | [Lengow](https://www.lengow.com/fr/) | (paid) |
| Check a company / mediator | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free official lookup |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Shopify Admin API, docs and storefront | [Shopify AI Toolkit (Dev MCP)](https://shopify.dev/docs/apps/build/devmcp) | Official (Shopify); docs and schema search; store access needs an app token, scope it |
| Stripe payments and invoices | [Stripe MCP](https://docs.stripe.com/mcp) | Official (Stripe); restricted read-only key by default |

No official MCP server confirmed for PrestaShop, WooCommerce or French carriers as of Nov 2026: use their REST APIs.

## Learning (books, courses, guides)
- [Bpifrance Création, vendre en ligne](https://bpifrance-creation.fr/) — guides on starting and running an e-shop (search "e-commerce").
- [Baymard Institute checkout research](https://baymard.com/research/checkout-usability) — evidence-based checkout UX (summaries free, full reports paid).

## Quick references and cheat sheets
- [Commerce en ligne, règles (entreprendre F23455)](https://entreprendre.service-public.gouv.fr/vosdroits/F23455) — one-page checklist of e-commerce obligations; the model withdrawal form is the annex to art. R221-1 Code de la consommation.
- [SignalConso](https://signal.conso.gouv.fr/) — what consumers report; check complaints about your shop.

## Communities / where experts answer
- [PrestaShop forum (FR)](https://forum.prestashop.com/forum/7-forum-francophone/) — merchants and integrators.
- [r/ecommerce](https://www.reddit.com/r/ecommerce/) — operator experiences (verify legal claims for France).
