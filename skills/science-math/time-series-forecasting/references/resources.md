# Time Series Forecasting: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [statsforecast](https://github.com/Nixtla/statsforecast) — fast ETS, ARIMA, Theta, MSTL, intermittent models, conformal intervals.
- [mlforecast](https://nixtlaverse.nixtla.io/mlforecast) — lag features and global GBM models.
- [hierarchicalforecast](https://nixtlaverse.nixtla.io/hierarchicalforecast) — bottom-up, top-down, MinT reconciliation.
- [sktime](https://www.sktime.net/) — unified API, forecasting pipelines, backtesting splitters.
- [Darts](https://unit8co.github.io/darts/) — classical, ML, deep models behind one API, backtest helper.
- [Chronos](https://github.com/amazon-science/chronos-forecasting) and [TimesFM](https://github.com/google-research/timesfm) — foundation model code and model cards.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Statistical models at scale | [statsforecast](https://github.com/Nixtla/statsforecast) | Apache-2.0 |
| GBM with lags | [mlforecast](https://github.com/Nixtla/mlforecast) | Apache-2.0 |
| Deep models (N-HiTS, TFT, PatchTST) | [neuralforecast](https://github.com/Nixtla/neuralforecast) | Apache-2.0 |
| Reconciliation | [hierarchicalforecast](https://github.com/Nixtla/hierarchicalforecast) | Apache-2.0 |
| General framework | [sktime](https://github.com/sktime/sktime), [Darts](https://github.com/unit8co/darts) | BSD-3 / Apache-2.0 |
| Zero-shot foundation models | [Chronos](https://github.com/amazon-science/chronos-forecasting), [TimesFM](https://github.com/google-research/timesfm) | Apache-2.0; check model weights licence |
| Business daily data with holidays | [Prophet](https://github.com/facebook/prophet) | MIT; compare against baselines |
| R ecosystem | [fable](https://fable.tidyverts.org/) | GPL-3; tidy forecasting in R |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature forecasting-specific MCP server as of Nov 2026; run Python via shell or a notebook
through [jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server) (Datalayer, BSD-3-Clause).

## Learning (books, courses, guides)
- Hyndman and Athanasopoulos, [*Forecasting: Principles and Practice* (3rd ed.)](https://otexts.com/fpp3/) — free; the reference text.
- [*Forecasting: Principles and Practice, the Pythonic Way*](https://otexts.com/fpppy/) — free; same book with Nixtla tools.
- Hyndman and Koehler (2006), "Another look at measures of forecast accuracy" — origin of MASE.
- Makridakis et al., M4 and M5 competition papers (International Journal of Forecasting) — what wins in practice.

## Quick references
- [GIFT-Eval leaderboard](https://huggingface.co/spaces/Salesforce/GIFT-Eval) — foundation model benchmark (beware data overlap).
- [FPP3 evaluation chapter](https://otexts.com/fpp3/accuracy.html) — metrics and cross-validation.

## Communities / where experts answer
- [Cross Validated](https://stats.stackexchange.com/questions/tagged/forecasting) — forecasting tag.
- [International Institute of Forecasters](https://forecasters.org/) — practitioners and research.
- [Nixtla community](https://github.com/Nixtla/statsforecast/discussions) — tool questions.
