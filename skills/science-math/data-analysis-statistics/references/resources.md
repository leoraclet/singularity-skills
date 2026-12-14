# Data Analysis and Statistics: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [NIST/SEMATECH e-Handbook of Statistical Methods](https://www.itl.nist.gov/div898/handbook/) — authoritative, free reference for EDA, tests, and assumptions checks.
- [SciPy stats](https://docs.scipy.org/doc/scipy/reference/stats.html) — Welch t-test (`equal_var=False`), Mann-Whitney, Fisher exact, `bootstrap`, `false_discovery_control`.
- [statsmodels](https://www.statsmodels.org/) — regression with diagnostics, multiple-testing correction, power analysis, GLMs (Poisson/NB).
- [pandas](https://pandas.pydata.org/docs/) and [Polars](https://docs.pola.rs/) — data cleaning and aggregation; Polars for larger-than-pandas data.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Dataframes | pandas / Polars | BSD-3 / MIT |
| SQL on files (CSV, Parquet) | [DuckDB](https://duckdb.org/) | MIT; fast local analytics without a server |
| Statistical tests with effect sizes | [Pingouin](https://www.pingouin-stats.org/) | GPL-3; returns CI and effect size alongside p-values |
| Models and inference | statsmodels | BSD-3 |
| Statistics language | [R](https://www.r-project.org/) + tidyverse | GPL; broadest set of statistical methods |
| Plots | [seaborn](https://seaborn.pydata.org/) / matplotlib | BSD; distributions and relationships in a few lines |
| A/B sample size | [Evan Miller's calculators](https://www.evanmiller.org/ab-testing/) | Free; sample size, sequential tests, SRM chi-square |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| SQL on local files, DuckDB or MotherDuck | [mcp-server-motherduck](https://github.com/motherduckdb/mcp-server-motherduck) | Official (MotherDuck), MIT; local DuckDB or MotherDuck; use `--read-only`; stdio |
| pandas / statsmodels in a notebook | [jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; edits and runs cells in a live Jupyter kernel; stdio or HTTP |
| Live R session (tidyverse, models) | [mcptools](https://github.com/posit-dev/mcptools) | Official (Posit), MIT; exposes a running R session to the agent; stdio |

## Learning (books, courses, guides)
- [Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments (site)](https://experimentguide.com/) — the A/B testing reference: SRM, guardrails, Twyman's law, variance, pitfalls.
- [Deng et al., CUPED (Microsoft, WSDM 2013)](https://www.exp-platform.com/Documents/2013-02-CUPED-ImprovingSensitivityOfControlledExperiments.pdf) — variance reduction with pre-experiment data.
- [OpenIntro Statistics](https://www.openintro.org/) — free introductory textbook; inference and regression fundamentals.
- [R for Data Science (2e)](https://r4ds.hadley.nz/) — free; tidy data, EDA, visualization workflow.
- [Statistical Rethinking, McElreath](https://xcelab.net/rm/) — Bayesian modeling and causal thinking; free lecture videos.
- [Causal Inference: What If, Hernán and Robins](https://www.hsph.harvard.edu/miguel-hernan/whatifbook/) — free; causal claims from observational data.
- [Causal Inference: The Mixtape, Cunningham](https://mixtape.scunning.com/) — free; diff-in-diff, IV, regression discontinuity.
- Kohavi, Tang, Xu, *Trustworthy Online Controlled Experiments* (Cambridge, 2020) — the A/B testing reference (SRM, peeking, metrics).

## Communities / where experts answer
- [Cross Validated](https://stats.stackexchange.com/) — statistics questions; test choice and interpretation.
- [Data Science Stack Exchange](https://datascience.stackexchange.com/) — applied analysis and tooling.
