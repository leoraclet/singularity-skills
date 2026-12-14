# Technical Reports: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ANSI/NISO Z39.18 Scientific and Technical Reports](https://www.niso.org/publications/z39.18-2005-r2010) — standard structure and elements of technical reports
- [JCGM GUM: uncertainty in measurement](https://www.bipm.org/en/committees/jc/jcgm/publications) — how to evaluate and state uncertainty
- [NIST/SEMATECH e-Handbook of Statistical Methods](https://www.itl.nist.gov/div898/handbook/) — free reference for analysis of test data
- [NIST SP 811: SI usage](https://www.nist.gov/pml/special-publication-811) — units, symbols, and significant figures style
- [ISO/IEC 17025](https://www.iso.org/ISO-IEC-17025-testing-and-calibration-laboratories.html) — required content of accredited test reports (paid)
- [EQUATOR Network](https://www.equator-network.org/) — reporting guidelines (CONSORT, STROBE, etc.) for research reports
- [Google SRE: Postmortem culture](https://sre.google/sre-book/postmortem-culture/) — blameless investigation reports

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Reproducible analysis + report in one source | [Quarto](https://quarto.org/) / [Jupyter](https://jupyter.org/) | MIT / BSD; numbers regenerate from data |
| Figures from raw data | [matplotlib](https://matplotlib.org/) / [ggplot2](https://ggplot2.tidyverse.org/) | PSF-style / MIT |
| Statistics with intervals | [SciPy](https://scipy.org/) / [R](https://www.r-project.org/) | BSD / GPL |
| Typeset reports | [LaTeX](https://www.latex-project.org/) / [Typst](https://typst.app/) | LPPL / Apache-2.0 |
| Data and scripts archival | [Zenodo](https://zenodo.org/) / Git tags | Free; DOI for raw data in appendices |
| Root cause analysis | 5 Whys, fishbone, [8D (ASQ)](https://asq.org/quality-resources/eight-disciplines-8d) | Methods; use the organization's format |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Rerun analysis notebooks | [Jupyter MCP Server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; runs cells in a live kernel; local stdio or hosted |
| Convert report formats | [mcp-pandoc](https://github.com/vivekVells/mcp-pandoc) | Community, MIT; Markdown, DOCX, HTML, PDF via pandoc; early development, plain `pandoc` CLI is often simpler |
| Citations from a Zotero library | [Zotero MCP](https://github.com/54yyyu/zotero-mcp) | Community, MIT; search, read, cite, annotate a local or web library; stdio |

Quarto, LaTeX and Typst: run their CLIs to build.

## Learning (books, courses, guides)
- *The Craft of Scientific Writing* (Michael Alley) — conclusion-first engineering writing
- *The Visual Display of Quantitative Information* (Edward Tufte) — honest figures
- [Purdue OWL: Technical reports](https://owl.purdue.edu/owl/subject_specific_writing/professional_technical_writing/) — free guides for report sections
- [Google Technical Writing courses](https://developers.google.com/tech-writing) — free clarity training

## Communities / where experts answer
- [Cross Validated (Stats Stack Exchange)](https://stats.stackexchange.com/) — uncertainty and analysis questions for results sections
- [ASQ](https://asq.org/) — quality and investigation methods (8D, RCA)
