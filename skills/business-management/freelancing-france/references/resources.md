# Freelancing in France: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [URSSAF, auto-entrepreneur portal](https://www.autoentrepreneur.urssaf.fr/) — registration, monthly/quarterly declarations, ACRE request, attestation de vigilance (slow or bot-blocked; open in a browser).
- [URSSAF](https://www.urssaf.fr/) — rates for independents, TNS and assimilé salarié contributions.
- [Cotisations du micro-entrepreneur, F36232](https://entreprendre.service-public.gouv.fr/vosdroits/F36232) — current rates by activity, CFP, versement libératoire.
- [ACRE reduced to 25%, actualité A18795](https://entreprendre.service-public.gouv.fr/actualites/A18795) — décret 2026-69, effective dates.
- [economie.gouv.fr, cotisations micro-entreprise](https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprises-quel-est-le-montant-de-vos-cotisations-sociales) — rate table 2025-2026 (403 to bots).
- [impots.gouv.fr, espace professionnel](https://www.impots.gouv.fr/professionnel) — CFE notice, VAT, micro-BNC/BIC.
- [Légifrance](https://www.legifrance.gouv.fr/) — Code du travail L8221-6 (presumption of non-salariat), L8222-1 (vigilance), L1254-1 ff. (portage salarial); CPI L131-3 (assignment formalities).
- [Médiateur des entreprises](https://www.economie.gouv.fr/mediateur-des-entreprises) — free mediation for unpaid invoices and abusive client terms.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Simulate net income by status | [mon-entreprise (URSSAF)](https://mon-entreprise.urssaf.fr/) | Official, free, open source; micro vs EURL vs SASU vs portage comparator |
| Quotes and invoices (self-hosted) | [InvoicePlane](https://github.com/InvoicePlane/InvoicePlane) | Open source (MIT-style), active; simple quotes, invoices, payments |
| Accounting + invoicing (self-hosted) | [Dolibarr](https://www.dolibarr.org/) | GPL-3.0; French invoicing rules, FEC export |
| Accounting app for independents | [Indy](https://www.indy.fr/) | (free tier / paid); bank sync, micro and BNC declarations |
| Marketplaces | [Malt](https://www.malt.fr/), [Crème de la Crème](https://www.cremedelacreme.io/), [Comet](https://www.comet.co/), [Upwork](https://www.upwork.com/) | Fees change; read the current fee page before pricing (Malt and Upwork 403 to bots) |
| IT freelance job board and TJM data | [Free-Work](https://www.free-work.com/) | Free; mission ads with day rates |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Company lookup (client SIREN, filings) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; hosted, read-only |

No official MCP server as of Nov 2026 for URSSAF, Malt or the invoicing tools above.

## Learning (books, courses, guides)
- [Portail Auto-Entrepreneur](https://www.portail-autoentrepreneur.fr/) — practical guides (private site; check figures against URSSAF).
- [Bpifrance Création](https://bpifrance-creation.fr/) — status comparisons, portage salarial fiches, aids for creators.

## Quick references and cheat sheets
- Micro 2026 (verify): BNC 25.6%, BIC services 21.2%, sales 12.3%, CIPAV 23.2%; CFP 0.2% BNC; versement libératoire 2.2% BNC / 1.7% BIC services / 1% sales; services ceiling €83,600.
- Vigilance: contracts from €5,000 HT need an attestation de vigilance at signature and every 6 months.

## Communities / where experts answer
- [FIF PL](https://www.fifpl.fr/) — training funding for liberal professions (not a forum, but where to ask about training rights).
- [r/vosfinances](https://www.reddit.com/r/vosfinances/) — French personal finance and independent status threads (verify advice).

## Adversarial review sources (2026-11-30)
- [Légifrance, Code de commerce (art. L441-1)](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000005634379) — CGV must be communicated to any professional buyer on request (no publication duty).
