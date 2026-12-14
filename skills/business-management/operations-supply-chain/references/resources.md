# Operations and Supply Chain: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [douane.gouv.fr, professionnels](https://www.douane.gouv.fr/professionnels) — EORI, import/export formalities, customs representatives, origin.
- [EORI number (EU)](https://taxation-customs.ec.europa.eu/customs-4/customs-procedures-import-and-export/customs-procedures/economic-operators-registration-and-identification-number-eori_en) — rules and EU-wide validation tool.
- [EU TARIC database](https://ec.europa.eu/taxation_customs/dds2/taric/taric_consultation.jsp) — duty rates and measures by HS code and origin.
- [Access2Markets](https://trade.ec.europa.eu/access-to-markets/en/home) — EU duties, rules of origin and trade agreements, incl. the low-value consignment duty notice.
- [EU customs reform](https://taxation-customs.ec.europa.eu/customs/eu-customs-reform_en) — low-value parcel duty, Customs Data Hub timeline.
- [ICC Incoterms rules](https://iccwbo.org/business-solutions/incoterms-rules/) — official source of Incoterms 2020 (text is paid).
- [ISO 9001 (ISO)](https://www.iso.org/standard/62085.html) — 9001:2015 page and revision status (paid standard).
- [LRQA, ISO 9001:2026 transition timeline](https://www.lrqa.com/en-in/resources/iso-90012026-transition-timeline/) — publication 16 Sept 2026 and certification-body transition dates.
- [COFRAC](https://www.cofrac.fr/) — French accreditation body; verify a certification body is accredited.
- [IAF CertSearch](https://www.iafcertsearch.org/) — check a supplier's management-system certificate is real and valid.
- [EU dual-use export controls](https://policy.trade.ec.europa.eu/help-exporters-and-importers/exporting-dual-use-items_en) — Regulation 2021/821 and control list.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Parts, stock, BOMs, purchase orders (makers, small manufacturers) | [InvenTree](https://github.com/inventree/InvenTree) | MIT, active; supplier part pricing, stock locations, build orders |
| ERP: purchasing, stock, manufacturing, quality | [ERPNext](https://github.com/frappe/erpnext) | GPL-3.0, active |
| ERP with French localization | [Odoo](https://www.odoo.com/), [Dolibarr](https://www.dolibarr.org/) | LGPL-3.0 community / GPL-3.0 |
| Component availability and lifecycle | [Octopart](https://octopart.com/), distributor APIs (Mouser, DigiKey) | Free search; BOM risk tools from SiliconExpert or Z2Data (paid) |
| Safety stock / EOQ sheets | Spreadsheet (`spreadsheets-modeling`) or Python | Keep formulas visible and inputs separate |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Public EU/French datasets (trade statistics, company registry) | [data.gouv.fr MCP](https://github.com/datagouv/datagouv-mcp) | Official (data.gouv.fr), MIT; read-only |

No mature official MCP server for InvenTree, ERPNext, customs or distributor APIs as of Nov 2026; use their REST APIs.

## Learning (books, courses, guides)
- [MIT OCW, Supply Chain Planning (ESD.273J)](https://ocw.mit.edu/courses/esd-273j-logistics-and-supply-chain-management-fall-2009/) — free lectures on inventory and logistics models.
- [ASQ Quality Resources](https://asq.org/quality-resources) (bot-blocks scripts) — 8D, root cause, FMEA, control plans explainers.
- [AFNOR, ISO 9001](https://www.afnor.org/) — French standards body, guides and training (paid).
- [Bpifrance Création, importer / exporter](https://bpifrance-creation.fr/) — founder guides on international trade basics.

## Quick references and cheat sheets
- [Team France Export, Incoterms](https://www.teamfrance-export.fr/) — French export support and Incoterm explainers.
- [Z-table for service levels](https://en.wikipedia.org/wiki/Standard_normal_table) — z values for safety-stock service targets.

## Communities / where experts answer
- [r/supplychain](https://www.reddit.com/r/supplychain/) — procurement, planning and logistics practitioners.
- [EEVblog forum, manufacturing](https://www.eevblog.com/forum/) — component sourcing and shortages for electronics makers.
