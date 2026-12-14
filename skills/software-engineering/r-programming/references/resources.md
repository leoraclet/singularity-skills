# R Programming: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CRAN](https://cran.r-project.org/) — R downloads, current release, package repository and Task Views.
- [R manuals](https://cran.r-project.org/manuals.html) — R Language Definition, Writing R Extensions (package rules).
- [CRAN Repository Policy](https://cran.r-project.org/web/packages/policies.html) — what submissions must satisfy.
- [CRAN Task Views](https://cran.r-project.org/web/views/) — curated packages per field.
- [Bioconductor](https://www.bioconductor.org/) — genomics packages, release schedule, BiocCheck guidelines.
- [Quarto docs](https://quarto.org/docs/guide/) — reports, websites, books, parameters.
- [Shiny docs](https://shiny.posit.co/r/getstarted/) — reactivity, modules, deployment.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| IDE | [RStudio Desktop](https://posit.co/download/rstudio-desktop/) / [Positron](https://positron.posit.co/) | AGPL-3.0 / Elastic License 2.0 (free); Positron multi-language, VS Code-based |
| Install/switch R versions | [rig](https://github.com/r-lib/rig) | MIT; also sets up Rtools and user library |
| Project library + lockfile | [renv](https://rstudio.github.io/renv/) | MIT; `renv.lock` per project |
| Fast package install | [pak](https://pak.r-lib.org/) | GPL-3.0; system requirements detection on Linux |
| Binary packages for Linux/CI, dated snapshots | [Posit Public Package Manager](https://packagemanager.posit.co/) | Free; reproducible CRAN snapshots |
| Package dev | [devtools](https://devtools.r-lib.org/) + [usethis](https://usethis.r-lib.org/) | MIT |
| Tests | [testthat](https://testthat.r-lib.org/) | MIT; edition 3, snapshot tests |
| Docs | [roxygen2](https://roxygen2.r-lib.org/) + [pkgdown](https://pkgdown.r-lib.org/) | MIT |
| Format / lint | [Air](https://posit-dev.github.io/air/) / [lintr](https://lintr.r-lib.org/) | MIT; Air is a fast Rust formatter, styler the older alternative |
| Pipelines | [targets](https://docs.ropensci.org/targets/) | MIT; caches steps, reruns only outdated ones |
| CI | [r-lib/actions](https://github.com/r-lib/actions) | MIT; GitHub Actions for R CMD check, pkgdown, coverage |
| R in the browser | [webR](https://docs.r-wasm.org/webr/latest/) | MIT; Shinylive, Quarto live code |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Let an agent run code in a live R session | [mcptools](https://github.com/posit-dev/mcptools) | Official (Posit), MIT; R as MCP server and client; session access is code execution, scope it |
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |

No mature MCP server as of Nov 2026 for renv, R CMD check or Quarto; run them via shell (`Rscript -e`, `quarto render`).

## Learning (books, courses, guides)
- [R for Data Science, 2e](https://r4ds.hadley.nz/) — tidyverse workflow (free online).
- [Advanced R](https://adv-r.hadley.nz/) — language internals, environments, OOP systems.
- [R Packages, 2e](https://r-pkgs.org/) — package development end to end.
- [Mastering Shiny](https://mastering-shiny.org/) — reactivity, modules, testing.
- [Tidy Modeling with R](https://www.tmwr.org/) — tidymodels workflow.
- [Big Book of R](https://www.bigbookofr.com/) — index of free R books by field.

## Quick references and cheat sheets
- [Posit cheatsheets](https://rstudio.github.io/cheatsheets/) — dplyr, ggplot2, Shiny, Quarto, reticulate, more.
- [data.table intro vignette](https://rdatatable.gitlab.io/data.table/articles/datatable-intro.html) — `[i, j, by]` syntax.

## Communities / where experts answer
- [Posit Community](https://forum.posit.co/) — tidyverse, Shiny, Quarto questions.
- [rOpenSci](https://ropensci.org/) — peer-reviewed packages, dev guide, forum.
- [Stack Overflow `r` tag](https://stackoverflow.com/questions/tagged/r) — specific questions (post a reprex).
