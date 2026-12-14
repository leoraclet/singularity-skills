# Product Compliance (EU / France): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Blue Guide on EU product rules (2022)](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52022XC0629(04)) — the reference on roles, conformity assessment, DoC, CE marking.
- [Commission: CE marking](https://single-market-economy.ec.europa.eu/single-market/ce-marking_en) — which acts require CE, steps for manufacturers.
- [Harmonised standards (Commission)](https://single-market-economy.ec.europa.eu/single-market/goods/european-standards/harmonised-standards_en) — OJ citations and summary lists per act, with restrictions.
- [NANDO](https://ec.europa.eu/growth/tools-databases/nando/) — notified bodies by act and module.
- [GPSR 2023/988](https://eur-lex.europa.eu/eli/reg/2023/988/oj) and [Commission GPSR presentation for businesses](https://webgate.ec.europa.eu/safety/consumers/consumers_safety_gate/obligationsForBusinesses/documents/GPSR-Presentation-E-Academy.pdf) — responsible person, distance sales, marketplaces.
- [Market Surveillance Regulation 2019/1020](https://eur-lex.europa.eu/eli/reg/2019/1020/oj) — art. 4 responsible person.
- [LVD](https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/low-voltage-directive-lvd_en), [RED](https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/radio-equipment-directive-red_en) (incl. cybersecurity delegated act and EN 18031), [RoHS](https://environment.ec.europa.eu/topics/waste-and-recycling/rohs-directive_en) — Commission pages with guides and FAQs.
- [Delegated Reg. 2026/339](https://eur-lex.europa.eu/eli/reg_del/2026/339/oj/eng) — repeal of RED cybersecurity act when the CRA applies.
- [Machinery Regulation 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/oj), [Toy Safety Regulation 2025/2509](https://eur-lex.europa.eu/eli/reg/2025/2509/oj), [Batteries Regulation 2023/1542](https://eur-lex.europa.eu/eli/reg/2023/1542/oj) — read the consolidated version for amendments.
- [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) and [CRA reporting](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) — text, FAQs, ENISA single reporting platform.
- [ECHA Candidate List](https://echa.europa.eu/candidate-list-table) and [SCIP database](https://echa.europa.eu/scip) — SVHC list and notification (site blocks scripts).
- [EPREL](https://eprel.ec.europa.eu/) — energy-label product registration.
- [Safety Gate](https://ec.europa.eu/safety-gate/) — EU alerts; businesses report dangerous products here.
- [Entreprendre.service-public.fr: filières REP](https://entreprendre.service-public.fr/vosdroits/F37937) — French EPR streams and producer duties.
- [ADEME: identifiant unique](https://filieres-rep.ademe.fr/en/identifiant-unique) and [public register of producers (data.gouv.fr)](https://www.data.gouv.fr/datasets/6419b09847c2a0503b3fa6a4) — IDU rules and seller checks.
- [DGCCRF](https://www.economie.gouv.fr/dgccrf) (site blocks scripts), [ANFR](https://www.anfr.fr/), [SignalConso](https://www.signal.conso.gouv.fr/) — French market surveillance and consumer reports.
- [Loi Toubon 94-665 (Légifrance)](https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000349929) — French language for instructions and labels (site blocks scripts).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| WEEE EPR (household and pro EEE) | [Ecologic](https://www.ecologic-france.com/), [ecosystem](https://www.ecosystem.eco/) | Eco-organismes; membership gives IDU, Triman/Info-tri guides |
| Battery EPR | [Screlec](https://www.screlec.fr/), [Corepile](https://www.corepile.fr/) | Eco-organismes for batteries |
| Packaging EPR | [Citeo](https://www.citeo.com/) | Main packaging eco-organisme; Info-tri generator |
| Standards purchase | [CEN-CENELEC](https://www.cencenelec.eu/) (via national bodies, e.g. AFNOR), [ETSI](https://www.etsi.org/standards) | EN standards (paid); ETSI radio standards free |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Search EU legislation and case law | [eur-lex-mcp-server](https://github.com/cyanheads/eur-lex-mcp-server) | Community, Apache-2.0; read-only; small project, confirm results on EUR-Lex |

## Learning (books, courses, guides)
- [Blue Guide 2022](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52022XC0629(04)) — read sections on economic operators and conformity assessment first.
- [Commission GPSR presentation](https://webgate.ec.europa.eu/safety/consumers/consumers_safety_gate/obligationsForBusinesses/documents/GPSR-Presentation-E-Academy.pdf) — practical obligations by operator.

## Quick references and cheat sheets
- Act/route table and roles: sections 2-3 of SKILL.md; verify dates on EUR-Lex (site may challenge scripts).
- Harmonised standards summary lists (Commission page above) — check citation and withdrawal dates.

## Communities / where experts answer
- Your notified body or accredited test lab — product classification and route.
- Eco-organisme member services (Ecologic, ecosystem) — French EPR questions.
- [EEVblog forum](https://www.eevblog.com/forum/) — CE marking experiences for small makers.
