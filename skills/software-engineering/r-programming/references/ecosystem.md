# R Programming: ecosystem

Packages by domain. Core tooling (renv, pak, rig, devtools, usethis, testthat, roxygen2,
Air, lintr, targets, Quarto) is in [resources.md](resources.md), not repeated here. Before
adding a package check the CRAN Task View for the field, recent releases, and reverse
dependencies; prefer actively maintained r-lib, tidyverse, rOpenSci or Bioconductor packages.

## Contents
- [Data import and storage](#data-import-and-storage)
- [Data manipulation](#data-manipulation)
- [Statistics and modeling](#statistics-and-modeling)
- [Machine learning](#machine-learning)
- [Visualization](#visualization)
- [Tables and reporting](#tables-and-reporting)
- [Time series and dates](#time-series-and-dates)
- [Spatial](#spatial)
- [Bioinformatics and health](#bioinformatics-and-health)
- [Text and web](#text-and-web)
- [Apps, APIs, and deployment](#apps-apis-and-deployment)
- [Performance and interop](#performance-and-interop)

## Data import and storage

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| CSV | [readr](https://readr.tidyverse.org/) | data.table `fread`, vroom | MIT; set `col_types` explicitly |
| Excel read / write | [readxl](https://readxl.tidyverse.org/) / [writexl](https://docs.ropensci.org/writexl/) | openxlsx2 (formatting) | MIT / BSD-2-Clause |
| SPSS, Stata, SAS | [haven](https://haven.tidyverse.org/) | | MIT; keeps value labels |
| Parquet, Arrow, larger than RAM | [arrow](https://arrow.apache.org/docs/r/) | nanoparquet (light) | Apache-2.0; dplyr verbs, lazy |
| Embedded analytic SQL | [duckdb](https://r.duckdb.org/) + duckplyr | | MIT; fast on Parquet/CSV, dplyr-compatible |
| Databases | [DBI](https://dbi.r-dbi.org/) + RPostgres / RSQLite / odbc | dbplyr (dplyr to SQL) | LGPL/MIT; parameterized queries via `dbBind` |
| JSON / APIs | [jsonlite](https://github.com/jeroen/jsonlite) + [httr2](https://httr2.r-lib.org/) | | MIT; httr2 retries, rate limits, OAuth |

## Data manipulation

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Verbs: filter, mutate, join, summarise | [dplyr](https://dplyr.tidyverse.org/) | base R | MIT |
| Reshape wide/long, nest | [tidyr](https://tidyr.tidyverse.org/) | | MIT |
| Speed on large in-memory data | [data.table](https://rdatatable.gitlab.io/data.table/) | dtplyr, collapse | MPL-2.0; modifies by reference (`:=`) |
| Functional iteration | [purrr](https://purrr.tidyverse.org/) | base `lapply`/`vapply` | MIT; `map_*` typed outputs |
| Strings, factors | [stringr](https://stringr.tidyverse.org/), [forcats](https://forcats.tidyverse.org/) | stringi | MIT |
| Data cleaning helpers | [janitor](https://github.com/sfirke/janitor) | | MIT; `clean_names()`, `tabyl()` |
| Validation | [pointblank](https://rstudio.github.io/pointblank/) | validate | MIT |

## Statistics and modeling

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Linear/GLM | base `lm`/`glm` + [broom](https://broom.tidymodels.org/) | | Tidy coefficient tables |
| Mixed models | [lme4](https://github.com/lme4/lme4) | glmmTMB, nlme | GPL; random effects |
| Bayesian | [brms](https://paulbuerkner.com/brms/) | rstanarm, cmdstanr | GPL-2; Stan backend |
| Marginal effects, contrasts | [marginaleffects](https://marginaleffects.com/) | emmeans | GPL-3 |
| Survival | [survival](https://github.com/therneau/survival) | | LGPL; Cox, Kaplan-Meier |
| Surveys (weights, design) | [survey](https://r-survey.r-forge.r-project.org/survey/) | srvyr (tidy) | GPL |
| Econometrics, fixed effects | [fixest](https://lrberge.github.io/fixest/) | plm, AER | GPL-3; fast high-dimensional FE |
| Model checks | [performance](https://easystats.github.io/performance/) (easystats) | DHARMa | GPL-3 |

Method choice: `data-analysis-statistics`.

## Machine learning

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Unified modeling workflow | [tidymodels](https://www.tidymodels.org/) | mlr3, caret (maintenance mode) | MIT; recipes, resampling, tuning |
| Gradient boosting | [xgboost](https://github.com/dmlc/xgboost) / lightgbm | | Apache-2.0 / MIT |
| Random forest | [ranger](https://github.com/imbs-hl/ranger) | | GPL-3 |
| Deep learning | [torch](https://torch.mlverse.org/) | keras3 (via Python) | MIT; no Python needed |
| Production ML | Python stack | vetiver (deploy R models) | See `ml-engineering` |

## Visualization

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Static plots | [ggplot2](https://ggplot2.tidyverse.org/) | base graphics, lattice | MIT; 4.x is S7-based |
| Combine plots | [patchwork](https://patchwork.data-imaginist.com/) | cowplot | MIT |
| Labels without overlap | [ggrepel](https://github.com/slowkow/ggrepel) | | GPL-3 |
| Interactive | [plotly](https://plotly-r.com/) / [ggiraph](https://davidgohel.github.io/ggiraph/) | echarts4r, highcharter (paid license) | MIT / GPL-3 |
| Publication themes, scales | [scales](https://scales.r-lib.org/), viridisLite | ggthemes | MIT |

Chart design: `data-visualization`.

## Tables and reporting

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Display tables (HTML/PDF/Word) | [gt](https://gt.rstudio.com/) | tinytable, flextable (Word) | MIT |
| Summary / regression tables | [gtsummary](https://www.danieldsjoberg.com/gtsummary/) | modelsummary | MIT / GPL-3 |
| Word / PowerPoint output | [officer](https://davidgohel.github.io/officer/) + flextable | Quarto `docx` | MIT |
| Interactive tables | [reactable](https://glin.github.io/reactable/) | DT | MIT / GPL-3 |

## Time series and dates

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Dates and times | [lubridate](https://lubridate.tidyverse.org/) | clock (strict) | MIT |
| Forecasting | [fable](https://fable.tidyverts.org/) + tsibble | forecast (classic) | GPL-3; *Forecasting: Principles and Practice* |

## Spatial

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Vector data | [sf](https://r-spatial.github.io/sf/) | | GPL-2/MIT; simple features, GDAL/GEOS |
| Rasters | [terra](https://rspatial.github.io/terra/) | stars | GPL-3; replaces raster |
| Maps | [tmap](https://r-tmap.github.io/tmap/) / [leaflet](https://rstudio.github.io/leaflet/) | ggplot2 `geom_sf` | GPL-3 / GPL-3 |

## Bioinformatics and health

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Install Bioconductor packages | [BiocManager](https://bioconductor.org/install/) | | Matches Bioc release to R version |
| RNA-seq differential expression | [DESeq2](https://bioconductor.org/packages/DESeq2/) | edgeR, limma | LGPL |
| Single-cell | [Seurat](https://satijalab.org/seurat/) | SingleCellExperiment + scran | MIT |
| Clinical trials / pharma reporting | [pharmaverse](https://pharmaverse.org/) (admiral) | | Apache-2.0; CDISC ADaM |

## Text and web

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Text mining | [tidytext](https://juliasilge.github.io/tidytext/) | quanteda | MIT / GPL-3 |
| Scraping (respect robots/terms) | [rvest](https://rvest.tidyverse.org/) + polite | chromote (JS pages) | MIT |
| LLM calls from R | [ellmer](https://ellmer.tidyverse.org/) | | MIT; tool calling, structured output; see `llm-application-development` |

## Apps, APIs, and deployment

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Web apps | [Shiny](https://shiny.posit.co/) + bslib | | GPL-3 |
| App framework | [golem](https://thinkr-open.github.io/golem/) / [rhino](https://appsilon.github.io/rhino/) | | MIT / LGPL-3 |
| Shiny testing | [shinytest2](https://rstudio.github.io/shinytest2/) | | MIT |
| HTTP API from R | [plumber2](https://plumber2.posit.co/) / plumber | | MIT |
| Containers | [rocker images](https://rocker-project.org/) | | GPL-2; pinned R versions |

## Performance and interop

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| C++ speed-ups | [Rcpp](https://www.rcpp.org/) / cpp11 | | GPL-2 / MIT |
| Rust in packages | [extendr](https://extendr.github.io/) | savvy | MIT |
| Python from R | [reticulate](https://rstudio.github.io/reticulate/) | | Apache-2.0; `py_require()` declares Python deps |
| Parallel / async | [mirai](https://mirai.r-lib.org/) + purrr `in_parallel()` | future/furrr | MIT |
| Profiling / benchmarks | [profvis](https://profvis.r-lib.org/), [bench](https://bench.r-lib.org/) | | MIT |
