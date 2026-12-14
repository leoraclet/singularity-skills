# Accounting, Tax, and Cash (France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [impots.gouv.fr, espace professionnel](https://www.impots.gouv.fr/professionnel) — TVA, IS, CFE, returns and payments; the secure messaging for questions.
- [Calendrier fiscal (pros)](https://www.impots.gouv.fr/professionnel/calendrier-fiscal) — every filing and payment deadline by month.
- [TVA (impots.gouv.fr)](https://www.impots.gouv.fr/professionnel/tva) — regimes, rates, franchise, intra-EU rules.
- [BOFiP-Impôts](https://bofip.impots.gouv.fr/) — official tax doctrine; enforceable against the administration.
- [Facturation électronique (impots.gouv.fr)](https://www.impots.gouv.fr/professionnel/je-passe-la-facturation-electronique) — reform calendar, mandatory mentions, approved platforms.
- [Plateformes agréées list](https://www.impots.gouv.fr/facturation-electronique-et-plateformes-agreees) — check a provider is approved before choosing it.
- [Autorité des normes comptables (ANC)](https://www.anc.gouv.fr/) — the plan comptable général (règlement ANC 2014-03, consolidated).
- [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/) — plain-language fiches on invoices, payment terms, accounts filing.
- [Légifrance](https://www.legifrance.gouv.fr/) — Code général des impôts, Code de commerce (L441-10 payment terms, penalties).
- [economie.gouv.fr/entreprises](https://www.economie.gouv.fr/entreprises) — ministry guides (payment delays, e-invoicing, aids).
- [Infogreffe](https://www.infogreffe.fr/) — file annual accounts, request confidentiality, read other companies' accounts.
- [URSSAF](https://www.urssaf.fr/) — social contributions calendar and rates for employers and self-employed.
- [Facturation électronique, entreprendre.service-public F31808](https://entreprendre.service-public.gouv.fr/vosdroits/F31808) — reform calendar by size and the four new invoice mentions.
- [Franchise en base de TVA, F21746](https://entreprendre.service-public.gouv.fr/vosdroits/F21746) — current base and tolerance thresholds by activity.
- [Impôt sur les sociétés, F23575](https://entreprendre.service-public.gouv.fr/vosdroits/F23575) — IS rates, reduced-rate conditions, payment.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Small-business accounting + invoicing (self-hosted) | [Dolibarr](https://www.dolibarr.org/) | GPL-3.0; French PCG and FEC export modules |
| ERP / accounting suite | [Odoo](https://www.odoo.com/) | Community LGPL-3.0; French localization, FEC; Enterprise (paid) |
| Associations / micro bookkeeping | [Paheko](https://paheko.cloud/) | AGPL-3.0; French, simple double entry |
| Personal / very small books | [GnuCash](https://www.gnucash.org/) | GPL; double entry, not French-certified |
| French SaaS accounting with bank feeds | [Pennylane](https://www.pennylane.com/), [Tiime](https://www.tiime.fr/), [Indy](https://www.indy.fr/) | (paid / free tiers); common with expert-comptables |
| Find an expert-comptable | [Ordre des experts-comptables](https://www.experts-comptables.fr/) | Official directory; check the lettre de mission |
| Public sector invoicing | [Chorus Pro](https://portail.chorus-pro.gouv.fr/) | Free; mandatory for invoices to public bodies |
| Check a customer (SIREN, filings) | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free official lookup; VAT number, accounts, Kbis data |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Public company and tax open data (Sirene, BOFiP datasets) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; public hosted endpoint `https://mcp.data.gouv.fr/mcp`, no auth, read-only; searches datasets and APIs, queries tabular files |
| Qonto bank transactions and receipts | [Qonto MCP](https://mcp.qonto.com) | Official (Qonto), hosted, OAuth; read and write, so limit scopes; paid account. The old local `qonto/qonto-mcp-server` is unmaintained |
| Stripe payments, invoices, payouts | [Stripe MCP](https://docs.stripe.com/mcp) | Official (Stripe); remote, OAuth or restricted API key; use a read-only restricted key unless writes are intended |

No official MCP server as of Nov 2026 for Pennylane, Dolibarr, Odoo or Chorus Pro; community Pennylane servers are tiny. Use their REST APIs.

## Learning (books, courses, guides)
- [Compta-Facile](https://www.compta-facile.com/) — free explanations of PCG entries and year-end operations.
- [Le Coin des Entrepreneurs](https://www.lecoindesentrepreneurs.fr/) — practical guides on VAT, IS, micro-entreprise (private site; verify figures).
- [Mon-entreprise (URSSAF)](https://mon-entreprise.urssaf.fr/) — simulators showing how contributions and taxes are computed.
- [Bpifrance Création, synthèse loi de finances 2026](https://bpifrance-creation.fr/encyclopedie/syntheses-legislatives-reglementaires/loi-finances/synthese-loi-finances-2026) — business measures of the 2026 finance law (e-invoicing penalties, micro thresholds, JEII).

## Quick references and cheat sheets
- [Simulateurs impots.gouv.fr](https://www.impots.gouv.fr/simulateurs) — official tax simulators.
- [Banque de France](https://www.banque-france.fr/fr) — legal interest rate (taux d'intérêt légal) for late-payment penalties; payment delay observatory.

## Communities / where experts answer
- [Compta-Online forum](https://www.compta-online.com/) — accountants and students answer French accounting/tax questions.
- [Médiateur des entreprises](https://www.economie.gouv.fr/mediateur-des-entreprises) — free, confidential mediation for B2B payment disputes.

## Adversarial review sources (2026-11-30)
- [impots.gouv.fr, taux réduit d'IS: critère du CA revu](https://www.impots.gouv.fr/actualite/taux-reduit-dimpot-sur-les-societes-le-critere-du-chiffre-daffaires-revu-pour-les) — CE 13 March 2025 n° 481538, group turnover; 75% held by individuals or qualifying companies (art. 219 I-b CGI).
