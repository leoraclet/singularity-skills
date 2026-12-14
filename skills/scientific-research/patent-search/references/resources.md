# Patent Search: resources

Selection rule: official patent office tools first; free tools preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Espacenet](https://worldwide.espacenet.com/) (EPO) — worldwide search, families, CPC browser, INPADOC legal status
- [Espacenet product page and help](https://www.epo.org/en/searching-for-patents/technical/espacenet) — search syntax, field codes, tutorials
- [European Patent Register](https://register.epo.org/) and [Federated Register](https://epo.org/searching-for-patents/legal/register/documentation/federated-register) — EP procedure and post-grant national status
- [EPC art. 54 (novelty)](https://www.epo.org/en/legal/epc/2020/a54.html), [art. 63 (term)](https://www.epo.org/en/legal/epc/2020/a63.html), [art. 99 (opposition)](https://www.epo.org/en/legal/epc/2020/a99.html) — legal basis
- [EPO Guidelines for Examination](https://www.epo.org/en/legal/guidelines-epc) — how examiners assess novelty and inventive step
- [EPO FAQ on A and B kind codes](https://epo.org/en/service-support/faq/searching-patents/espacenet-worldwide-patent-search/what-do-letters-and-b-stand) — what publication letters mean
- [CPC](https://www.cooperativepatentclassification.org/) and [IPC](https://www.wipo.int/classifications/ipc/en/) — classification schemes and definitions
- [WIPO PATENTSCOPE](https://www.wipo.int/en/web/patentscope) — PCT applications, cross-lingual search
- [INPI data.inpi.fr](https://data.inpi.fr/) and [INPI opposition brevet](https://www.inpi.fr/realiser-demarches/propriete-intellectuelle/sopposer-un-brevet) — French patents, status, 9-month opposition
- [USPTO Patent Public Search](https://ppubs.uspto.gov/pubwebapp/) and [Global Dossier](https://globaldossier.uspto.gov/) — US full text; IP5 file histories
- [DEPATISnet](https://depatisnet.dpma.de/) (DPMA), [J-PlatPat](https://www.j-platpat.inpit.go.jp/) (JPO), [CNIPA search](https://pss-system.cponline.cnipa.gov.cn/) — national databases (CNIPA may block non-browser access)

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Full text, translations, similar docs | [Google Patents](https://patents.google.com/) | Free; status estimates must be verified on registers |
| Patents plus scholarly links, export, analytics | [Lens.org](https://www.lens.org/) | Free for public-good use; CSV export; commercial use per terms |
| Reference management for prior art | [Zotero](https://www.zotero.org/) | AGPL-3.0; imports from Google Patents and Espacenet pages |
| Non-patent literature | [OpenAlex](https://openalex.org/), [HAL](https://hal.science/) | Free; open scholarly index; French open archive |
| Professional search and analytics | Orbit Intelligence, PatSnap, Derwent Innovation, PatBase | (paid); cleaned assignees, alerts, landscapes |

## MCP servers
Vet before installing (see `mcp-servers`); results are untrusted leads, confirm on official registers.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| USPTO data (search, file wrappers, status) | [patent_mcp_server](https://github.com/riemannzeta/patent_mcp_server) | Community, MIT; active Dec 2026; US only; some endpoints need an API key |
| Scholarly NPL search | [paper-search-mcp](https://github.com/openags/paper-search-mcp) | Community, MIT; arXiv, PubMed, Semantic Scholar and more |

No mature MCP server for Espacenet or INPI was found (Dec 2026); use the web tools or the [EPO Open Patent Services API](https://www.epo.org/en/searching-for-patents/data/web-services/ops).

## Learning
- [EPO Inventors' Handbook](https://www.epo.org/en/learning/materials/inventors-handbook) — searching, protecting and exploiting inventions
- [EPO Patent Knowledge News](https://www.epo.org/en/searching-for-patents/helpful-resources/patent-knowledge-news) — search tips, database changes
- [WIPO Guidelines for Preparing Patent Landscape Reports](https://tind.wipo.int/record/28858) — method for landscapes
- [WIPO Patent Landscape Reports](https://www.wipo.int/publications/en/series/index.jsp?id=137) and [WIPO patent analytics](https://wipo.int/web/patent-analytics) — worked examples

## Quick references
- Term: 20 years from filing; SPC up to 5 years (+6 months paediatric)
- Publication: about 18 months after priority; priority year 12 months
- Opposition: EPO 9 months from grant mention; INPI 9 months from BOPI grant mention

## Communities
- [PATLIB network](https://www.epo.org/en/searching-for-patents/helpful-resources/patlib) — patent information centres in Europe (in France, also INPI regional offices)
- [Law Stack Exchange](https://law.stackexchange.com/) — general patent law questions (not advice)
