# Deep Research: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Google Search operators help](https://support.google.com/websearch/answer/2466433) — site:, quotes, and minus operators for targeted search
- [Google Scholar](https://scholar.google.com/) — papers, citations, and "cited by" chains to find primaries
- [Semantic Scholar](https://www.semanticscholar.org/) — free AI-assisted paper search with citation graphs and API
- [PubMed](https://pubmed.ncbi.nlm.nih.gov/) — biomedical literature, the primary index for health claims
- [arXiv](https://arxiv.org/) — preprints (not peer reviewed; check for published versions)
- [Crossref Search](https://search.crossref.org/) — resolve and verify DOIs, titles, and authors of citations
- [Retraction Watch Database](https://retractiondatabase.org/) — check whether a cited paper was retracted
- [GRADE Working Group](https://www.gradeworkinggroup.org/) — rating certainty of a body of evidence (high, moderate, low, very low)
- [Internet Archive Wayback Machine](https://web.archive.org/) — recover dead or changed pages; cite archived snapshots

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Reference management and citation output | [Zotero](https://www.zotero.org/) | AGPL-3.0; captures metadata from pages, exports any citation style |
| Finding open-access full text | [Unpaywall](https://unpaywall.org/) | Free; legal OA copies of paywalled papers |
| Citation network exploration | [Connected Papers](https://www.connectedpapers.com/) | Free tier; find related and prior work fast |
| Systematic reviews screening | [Rayyan](https://www.rayyan.ai/) | Free tier; dual-screen abstracts for literature reviews |
| Code/tool currency checks | [GitHub](https://github.com/) releases and issues, [deps.dev](https://deps.dev/) | Free; last release, advisories, dependents |
| Fact-checks of public claims | [Google Fact Check Explorer](https://toolbox.google.com/factcheck/explorer) | Free; existing fact-checks by reputable outlets |
| Image provenance | [TinEye](https://tineye.com/) | Free tier; reverse image search for origin and date |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Library search, citations, annotations | [Zotero MCP](https://github.com/54yyyu/zotero-mcp) | Community, MIT; search, read, cite, annotate a local or web library; stdio |
| arXiv search and full text | [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | Community, Apache-2.0; search, download, read papers; stdio |
| Multi-database paper search | [paper-search-mcp](https://github.com/openags/paper-search-mcp) | Community, MIT; arXiv, PubMed, Semantic Scholar, bioRxiv and more in one server |
| Biomedical literature | [pubmed-mcp-server](https://github.com/cyanheads/pubmed-mcp-server) | Community, Apache-2.0; NCBI E-utilities search, abstracts, citations; read-only |
| Web search | [Brave Search MCP](https://github.com/brave/brave-search-mcp-server) | Official (Brave), MIT; web and news search; API key (free tier); results are untrusted input |
| Semantic web search | [Exa MCP](https://github.com/exa-labs/exa-mcp-server) | Official (Exa), MIT; semantic web and code search; remote or stdio; API key (paid, free credits) |

Treat every result as a lead: open and read the primary source before citing.

## Learning (books, courses, guides)
- [PRISMA 2020 statement](https://www.prisma-statement.org/) — reporting standard for systematic reviews and literature searches
- [Cochrane Handbook](https://training.cochrane.org/handbook) — gold standard on evidence synthesis, bias, and conflicting results
- [SIFT method (Mike Caulfield)](https://hapgood.us/2019/06/19/sift-the-four-moves/) — fast source evaluation: stop, investigate, find better coverage, trace claims
- *Superforecasting* (Tetlock and Gardner) — calibrated confidence language and updating on evidence
- [CRAAP test (CSU Chico)](https://library.csuchico.edu/sites/default/files/craap-test.pdf) — checklist for currency, relevance, authority, accuracy, purpose

## Communities / where experts answer
- [Skeptics Stack Exchange](https://skeptics.stackexchange.com/) — evidence-based checks of notable claims
- [Academia Stack Exchange](https://academia.stackexchange.com/) — research method and literature search questions
