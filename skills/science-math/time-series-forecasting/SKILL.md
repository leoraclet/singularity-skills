---
name: time-series-forecasting
description: Forecasting and analysing time series honestly — decomposition, stationarity, baselines (seasonal naive), ETS and ARIMA, Prophet caveats, gradient boosting with lag features, deep and foundation models (Chronos, TimesFM), rolling-origin backtesting, MASE and quantile loss, prediction intervals, hierarchical reconciliation, anomaly detection, statsforecast and darts. Use when forecasting sales, demand, energy load, traffic, prices or sensor values, evaluating a forecast, choosing a forecasting model, building lag features, or detecting anomalies in a time series. Also for electricity consumption, hourly or daily load and next-week predictions. Mots-clés FR — prévision, séries temporelles, série chronologique, prévision des ventes, prévision de la demande, saisonnalité, ARIMA, lissage exponentiel, backtesting, validation croisée temporelle, intervalle de prévision, détection d'anomalies, tendance, prévoir, prédire, consommation électrique, données horaires, semaine prochaine
license: MIT
---

# Time Series Forecasting

General ML pipeline hygiene is in `ml-engineering`; statistical inference in
`data-analysis-statistics`; plots in `data-visualization`.

## Workflow

1. **Frame the decision**: what is forecast (unit, aggregation level), horizon, frequency,
   how often re-forecast, and which loss matters (stock-outs cost more than overstock? then
   forecast a quantile, not the mean). Done when horizon `h`, frequency, and metric are written.
2. **Inspect the data**: plot every series (or a sample + aggregates); regular timestamps,
   timezone/DST, missing periods, zeros vs missing, outliers, level shifts, calendar effects
   (holidays, Ramadan, school holidays, Black Friday), and data known only later (revisions).
3. **Baselines first**: naive (last value), seasonal naive (same period last cycle), mean,
   drift. Every model is reported relative to the best baseline.
4. **Backtest with rolling origin** (expanding or sliding window): several cutoffs, each
   forecasting the full horizon `h`, refit or update per cutoff. Never random K-fold.
5. **Candidate models** in order of cost: ETS/ARIMA/Theta (statsforecast `AutoETS`,
   `AutoARIMA`, `AutoTheta`, `MSTL` for multiple seasonalities), then gradient boosting with
   lag features (mlforecast, LightGBM), then deep/foundation models if data justify it.
6. **Pick by backtest metric**, check residuals (no autocorrelation left: ACF, Ljung-Box) and
   interval coverage, then refit on all data and forecast.
7. **Monitor** in production: track error vs baseline over time, retrain trigger, alert on
   drift.

## Model choice

| Situation | Start with |
|---|---|
| Few series, clear trend/seasonality | ETS, ARIMA, Theta (statsforecast) |
| Multiple seasonalities (hourly load: daily + weekly) | MSTL, TBATS, or GBM with calendar features |
| Many related series (thousands of SKUs) + covariates | Global LightGBM via mlforecast; N-HiTS/TFT via neuralforecast or darts |
| Intermittent demand (many zeros) | Croston, SBA, TSB, ADIDA; evaluate with scaled errors, not MAPE |
| Little history, need a quick strong baseline | Zero-shot foundation model (Chronos-2, TimesFM, Moirai, TiRex) against seasonal naive |
| Need explanation of drivers | Regression with ARIMA errors, GBM with SHAP; not a black-box deep model |

Deep and foundation models: use when many series, rich covariates, and the backtest shows a
real gain over ETS/GBM. Skip them for one short series, for strict explainability, or when
inference cost/latency matters. Foundation model benchmarks (e.g. GIFT-Eval) may overlap with
public data you test on; trust only your own rolling-origin backtest.

Prophet: convenient for daily business data with holidays, but often beaten by seasonal naive
and ETS in published comparisons; never ship it without the baseline comparison.

## Features for ML models

- Lags at seasonal periods (t-1, t-7, t-364 for daily), rolling means/std **computed only on
  data available at forecast time** (shift before rolling), calendar features, holidays
  (`holidays` package; France has regional differences, e.g. Alsace-Moselle).
- Direct vs recursive multi-step: recursive reuses predictions (error accumulates); direct
  trains per horizon. mlforecast handles both.
- Covariates: only use future values you will actually know at forecast time (planned
  promotions yes; future weather only as a forecast, with its error).
- Target transforms: log1p or Box-Cox for multiplicative effects; differencing for GBM trend
  (trees cannot extrapolate beyond the training range).

## Stationarity and decomposition

STL/MSTL to see trend, seasonality, remainder. ARIMA needs stationarity: difference until
ADF rejects and KPSS does not (use both; they test opposite nulls). Seasonal differencing for
seasonal unit roots. Auto-ARIMA does this, but check what it chose.

## Metrics

| Metric | Use | Trap |
|---|---|---|
| MASE (scaled by in-sample seasonal naive MAE) | Default point metric across series | Below 1 = beats seasonal naive in-sample |
| RMSE / MAE | Single series, same units | Not comparable across scales |
| MAPE | Business familiarity only | Infinite at zeros, penalizes over-forecast asymmetrically |
| sMAPE | Competitions (M4) | Still unstable near zero; state which definition |
| WAPE (sum abs error / sum actuals) | Retail aggregate accuracy | Dominated by big series |
| Pinball / quantile loss, CRPS, WQL | Probabilistic forecasts | Report coverage too |
| Interval coverage and width | 80/95 % intervals | Nominal 95 % must cover about 95 % in backtest |

## Prediction intervals

Model-based intervals (ETS, ARIMA) assume the model is right and are usually too narrow.
Prefer empirical: conformal prediction on backtest residuals per horizon step, or quantile
regression (GBM quantile objective). Intervals widen with horizon; if they do not, check.

## Hierarchical and grouped forecasts

Products to categories to total, stores to regions: forecast all levels, then reconcile
(bottom-up, top-down, MinT) with hierarchicalforecast so the numbers add up; MinT usually
improves accuracy at all levels. Report accuracy per level.

## Anomaly detection

Model the expected value (STL remainder, forecast residuals) and flag residuals beyond a
robust threshold (median ± k·MAD, k about 3-5), or use forecast prediction intervals.
Distinguish point anomalies, level shifts, and missing data. Label a sample and measure
precision/recall before alerting anyone; tune k to the alert budget.

## Traps

| Trap | Fix |
|---|---|
| Random train/test split | Time-ordered split, rolling origin |
| Feature leakage (rolling stats including current/future, target encoding over all time) | Shift features; build features inside each backtest fold |
| Model tuned on the test period | Separate validation cutoffs from final test cutoffs |
| Reporting R² of fitted values | Report out-of-sample backtest metric vs baseline |
| Forecasting stock-outs as zero demand | Treat censored sales as missing or model them |
| Timezone/DST duplicate or missing hours | Store UTC, convert for calendar features |
| One cutoff backtest | At least 3-5 cutoffs covering different seasons |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Horizon, frequency and metric are stated; a seasonal naive baseline is reported; the chosen
model beats it in a rolling-origin backtest with several cutoffs and no feature leakage;
residuals and interval coverage were checked; hierarchical outputs are coherent if
applicable; and a monitoring and retrain rule exists for production forecasts.
