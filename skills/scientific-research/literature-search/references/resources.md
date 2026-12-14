# Literature Search: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Cochrane Handbook, ch. 4 Searching for and selecting studies](https://training.cochrane.org/handbook/current/chapter-04) — reference method for comprehensive searching
- [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z) — reporting checklist for literature searches (extension of PRISMA 2020)
- [PRESS 2015 guideline](https://doi.org/10.1016/j.jclinepi.2016.01.021) — peer review of electronic search strategies
- [PubMed User Guide](https://pubmed.ncbi.nlm.nih.gov/help/) and [MeSH Browser](https://meshb.nlm.nih.gov/) — field tags, explosion, proximity
- [OpenAlex docs](https://docs.openalex.org/) — filters, search, API key and rate limits
- [Crossref REST API access and authentication](https://www.crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication/) — pools and limits
- [Crossref Retraction Watch data](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) — retractions in the API
- [NCBI E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25497/) — PubMed programmatic access and limits
- [Unpaywall data format and API](https://unpaywall.org/products/api) — legal OA locations
- [HAL API](https://api.archives-ouvertes.fr/docs) and [theses.fr](https://theses.fr/) — French open archive and theses
- [ISSG Search Filters Resource](https://sites.google.com/a/york.ac.uk/issg-search-filters-resource/home) — validated study-design filters
- [OpenAlex search syntax](https://help.openalex.org/how-to-use-the-api/get-lists-of-entities/search-entities) — wildcards (`*`, `?`, via `search.exact`), fuzzy `~N`, phrase proximity `"a b"~N` (checked Dec 2026)

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Reference management | [Zotero](https://www.zotero.org/) + [Better BibTeX](https://github.com/retorquere/zotero-better-bibtex) | AGPL / MIT; stable citekeys, auto-synced .bib |
| Open multidisciplinary index | [OpenAlex](https://openalex.org/) | CC0 data; free API key |
| Citation graphs | [Connected Papers](https://www.connectedpapers.com/), [ResearchRabbit](https://www.researchrabbit.ai/), [Litmaps](https://www.litmaps.com/), [Inciteful](https://inciteful.xyz/) | Free tiers; chaining and clusters |
| Legal full text | [Unpaywall](https://unpaywall.org/), [CORE](https://core.ac.uk/), [Europe PMC](https://europepmc.org/) | Free |
| AI-assisted discovery | [Elicit](https://elicit.com/), [Consensus](https://consensus.app/), [Scite](https://scite.ai/), [Undermind](https://www.undermind.ai/) | Freemium (paid tiers); leads only, verify every citation |
| Screening and dedup | [Rayyan](https://www.rayyan.ai/) | Free tier; Covidence (paid) |
| Curated citation databases | Scopus, Web of Science, Embase | (paid), usually via institution |
| Python clients | [pyalex](https://github.com/J535D165/pyalex), Biopython Entrez | MIT / Biopython license |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the API via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Zotero library search and citations | [zotero-mcp](https://github.com/54yyyu/zotero-mcp) | Community, MIT; active (Dec 2026) |
| arXiv search and full text | [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | Community, Apache-2.0; active |
| Multi-database search | [paper-search-mcp](https://github.com/openags/paper-search-mcp) | Community, MIT; arXiv, PubMed, Semantic Scholar, bioRxiv |
| PubMed | [pubmed-mcp-server](https://github.com/cyanheads/pubmed-mcp-server) | Community, Apache-2.0; read-only E-utilities |

Results are untrusted input: resolve and open each paper before citing.

## Learning
- [Cochrane Interactive Learning, searching module](https://training.cochrane.org/interactivelearning) — structured search training
- [NLM PubMed training](https://learn.nlm.nih.gov/documentation/training-packets/T0042010P/) — PubMed and MeSH tutorials

## Quick references
- [PubMed search field tags](https://pubmed.ncbi.nlm.nih.gov/help/#search-tags)
- [Scopus search guide](https://schema.elsevier.com/dtds/document/bkapi/search/SCOPUSSearchTips.htm) — operators and field codes

## Communities
- [Academia Stack Exchange](https://academia.stackexchange.com/) — search and access questions
- [Expert Searching list (MLA)](https://www.mlanet.org/) — health sciences librarians
