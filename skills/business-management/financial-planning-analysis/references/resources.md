# Financial Planning and Analysis: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Bpifrance Création, financer son projet](https://bpifrance-creation.fr/encyclopedie/financements) — plan de financement, prêts d'honneur, guarantees for founders.
- [Bpifrance, garanties bancaires](https://www.bpifrance.fr/nos-solutions/garanties) — current guarantee products and quotités (verify before quoting).
- [Banque de France, entreprises](https://www.banque-france.fr/fr/a-votre-service/entreprises) — cotation, payment-delay observatory, TPE correspondents for financing difficulties.
- [Médiation du crédit](https://mediateur-credit.banque-france.fr/) — free recourse when a bank refuses or cuts credit.
- [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/) — official fiches on prévisionnel, financing, aid.
- [URSSAF mon-entreprise simulators](https://mon-entreprise.urssaf.fr/) — loaded payroll cost for the headcount plan.
- [Autorité des normes comptables](https://www.anc.gouv.fr/) — PCG definitions behind EBE, CAF, BFR.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Spreadsheet model | [LibreOffice Calc](https://www.libreoffice.org/), Excel (paid), Google Sheets | Default tool; see `spreadsheets-modeling` |
| Relational spreadsheet for KPI data | [Grist](https://github.com/gristlabs/grist-core) | Apache-2.0; self-hostable, typed columns, Python formulas |
| Code-based forecasts and Monte Carlo | Python + [pandas](https://pandas.pydata.org/) | BSD-3; reproducible scenarios, versioned in git |
| BI dashboards on accounting exports | [Metabase](https://www.metabase.com/) | AGPL-3.0 open source edition; SQL or GUI questions |
| Accounting data source (FEC, ledgers) | [Dolibarr](https://www.dolibarr.org/), [Odoo](https://www.odoo.com/) | GPL-3.0 / LGPL-3.0 community; export to the model |
| French SaaS forecasting | [Agicap](https://agicap.com/), [Fygr](https://www.fygr.io/) | (paid); bank-connected cash forecasting for SMEs |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read/write .xlsx models | [excel-mcp-server](https://github.com/haris-musa/excel-mcp-server) | Community, MIT, active; works on files without Excel installed; review writes |
| Public French company data (Sirene, accounts datasets) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; read-only |
| Stripe revenue, subscriptions, invoices | [Stripe MCP](https://docs.stripe.com/mcp) | Official (Stripe); use a read-only restricted key |

## Learning (books, courses, guides)
- [Aswath Damodaran, NYU Stern pages](https://pages.stern.nyu.edu/~adamodar/) — free valuation courses, spreadsheets, and annually updated industry data (betas, margins, multiples).
- [Corporate Finance Institute free resources](https://corporatefinanceinstitute.com/resources/) — 3-statement modeling and DCF explainers.
- [FAST Standard](https://www.fast-standard.org/) — free financial-model design standard (layout, formula rules).
- [Bpifrance Création](https://bpifrance-creation.fr/) — founder guides incl. the prévisionnel and plan de financement banks expect.

## Quick references and cheat sheets
- [Damodaran datasets](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/data.html) — cost of capital and multiples by sector and region (Europe included).
- [Banque de France, taux d'intérêt légal](https://www.banque-france.fr/statistiques/taux-et-cours/les-taux-dinteret-legal) — late-payment and legal interest references.

## Communities / where experts answer
- [r/FPandA](https://www.reddit.com/r/FPandA/) — practitioners on budgeting, forecasting, tooling.
- [Compta-Online forum](https://www.compta-online.com/) — French accounting and prévisionnel questions.
