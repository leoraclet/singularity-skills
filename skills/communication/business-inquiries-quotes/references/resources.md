# Business Inquiries and Quotes: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Devis obligatoire : activités concernées (entreprendre.service-public.gouv.fr)](https://entreprendre.service-public.gouv.fr/vosdroits/F31144) — sectors, thresholds, mandatory mentions, fines.
- [Acompte, avance, arrhes, avoir (service-public.gouv.fr)](https://www.service-public.gouv.fr/particuliers/vosdroits/F31187) — default arrhes rule and cancellation consequences.
- [Droit de rétractation (service-public.gouv.fr)](https://www.service-public.gouv.fr/particuliers/vosdroits/F10485) — 14-day withdrawal, exceptions.
- [DGCCRF (economie.gouv.fr)](https://www.economie.gouv.fr/dgccrf) — fiches pratiques "Devis", "Acompte, arrhes, avoir", "Démarchage à domicile / hors établissement", "Petits professionnels : 14 jours" (site blocks bots; open in a browser).
- [Légifrance](https://www.legifrance.gouv.fr/) — Code civil art. 1113 (offer and acceptance), 1792 (décennale); Code de la consommation L214-1, L221-3, L221-10, L221-18, L221-28; Code de commerce L441-10; Code des assurances L243-2; loi 96-603 art. 22-2.
- [ICC Incoterms 2020](https://iccwbo.org/business-solutions/incoterms-rules/incoterms-2020/) — the 11 rules; official text is sold by ICC.
- [Facturation électronique (economie.gouv.fr)](https://www.economie.gouv.fr/tout-savoir-sur-la-facturation-electronique-pour-les-entreprises) — reception from 1 Sep 2026, issuance calendar.
- [Facturation électronique (impots.gouv.fr)](https://www.impots.gouv.fr/actualite/facturation-electronique) — DGFiP calendar: reception all and issuance large/ETI from 1 Sep 2026, SMEs/micro 1 Sep 2027; list of accredited platforms.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Verify a French company (SIREN, status, directors) | [Annuaire des entreprises](https://annuaire-entreprises.data.gouv.fr/) | Free, official |
| Verify an EU VAT number | [VIES](https://ec.europa.eu/taxation_customs/vies/) | Free, official |
| Find RGE-certified artisans, renovation aid | [France Rénov'](https://france-renov.gouv.fr/) | Free, official directory and advisers |
| Quote comparison table | [LibreOffice Calc](https://www.libreoffice.org/) | MPL-2.0; or any spreadsheet (`spreadsheets-modeling`) |
| Devis, PO, invoices (ERP/CRM) | [Dolibarr](https://www.dolibarr.org/) | GPL-3.0; French-made, proposals, orders, supplier orders |
| Devis, PO, purchasing (ERP) | [Odoo Community](https://www.odoo.com/) | LGPL-3.0 community edition; Enterprise (paid) |
| Quotes and invoices (SaaS or self-host) | [Invoice Ninja](https://invoiceninja.com/) | Source-available (Elastic License); free tier |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature official MCP server for quoting or purchasing as of Nov 2026; for reading and drafting the emails themselves see `email-tools-automation`, and never let an agent send an acceptance or PO without human confirmation.

## Learning (books, courses, guides)
- *Getting to Yes* (Fisher, Ury) — interest-based negotiation, BATNA.
- [Program on Negotiation, Harvard](https://www.pon.harvard.edu/) — free articles on buyer-supplier negotiation.
- [INC: les devis](https://www.inc-conso.fr/content/les-devis) — consumer-side explanation of devis rules.
- [Agence Qualité Construction](https://qualiteconstruction.com/) — building defects, réception, insurance guides.

## Quick references
- [Que Choisir: lettre type devis obligatoire (dépannage)](https://www.quechoisir.org/lettre-type-depannage-a-domicile-devis-obligatoire-n1139/) — consumer letter model.
- [CAPEB](https://www.capeb.fr/) — artisans' federation; devis and invoice memo sheets for the trade side.

## Communities / where experts answer
- [CAPEB](https://www.capeb.fr/) and local Chambres de métiers et de l'artisanat — trade-side questions on devis practice.
- [r/procurement](https://www.reddit.com/r/procurement/) — RFQ, sourcing and negotiation practice (403 to bots).
