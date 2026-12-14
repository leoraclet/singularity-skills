# Data Visualization: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/) — SC 1.4.1 Use of Color, 1.4.11 Non-text Contrast (3:1), 1.1.1 text alternatives.
- [W3C WAI: Complex images tutorial](https://www.w3.org/WAI/tutorials/images/complex/) — alt text plus long description for charts.
- [matplotlib docs](https://matplotlib.org/stable/) — style sheets, colormaps guide, rcParams (`pdf.fonttype`).
- [Vega-Lite docs](https://vega.github.io/vega-lite/docs/) — grammar used by Altair.
- [Observable Plot docs](https://observablehq.com/plot/) — concise web charts on D3.
- [ggplot2 docs](https://ggplot2.tidyverse.org/) — grammar of graphics in R.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Python static | [matplotlib](https://github.com/matplotlib/matplotlib), [seaborn](https://github.com/mwaskom/seaborn) | PSF-style / BSD-3; publication figures |
| Python declarative | [Altair](https://github.com/vega/altair) | BSD-3; Vega-Lite specs, interactive selections |
| Python/JS interactive | [Plotly](https://github.com/plotly/plotly.py) | MIT; WebGL for large scatter |
| Web | [Observable Plot](https://github.com/observablehq/plot), [D3](https://github.com/d3/d3), [Apache ECharts](https://github.com/apache/echarts) | ISC / ISC / Apache-2.0 |
| R | [ggplot2](https://github.com/tidyverse/ggplot2) | MIT |
| Large data rendering | [Datashader](https://datashader.org/) | BSD-3; rasterizes millions of points |
| Palettes | [ColorBrewer](https://colorbrewer2.org/) | Sequential/diverging/qualitative, CVD-safe flags |
| CVD simulation | [Color Oracle](https://colororacle.org/), [Coblis](https://www.color-blindness.com/coblis-color-blindness-simulator/) | Free; whole-screen or image simulation |
| Ops dashboards | [Grafana](https://github.com/grafana/grafana) | AGPL-3.0 |
| BI | [Apache Superset](https://github.com/apache/superset), [Metabase](https://github.com/metabase/metabase) | Apache-2.0 / AGPL-3.0 (enterprise dir commercial) |
| BI as code | [Evidence](https://github.com/evidence-dev/evidence) | MIT; SQL + Markdown reports |
| BI (paid) | Tableau, Power BI (paid) | Industry standard in enterprises |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Grafana dashboards, queries, alerts | [mcp-grafana](https://github.com/grafana/mcp-grafana) | Official (Grafana Labs), Apache-2.0; scope the service-account token to read-only unless editing |

No mature official MCP server for matplotlib, Plotly, Vega or Superset as of Nov 2026: generate plotting code and run it, then inspect the rendered image.

## Learning (books, courses, guides)
- Claus O. Wilke, [*Fundamentals of Data Visualization*](https://clauswilke.com/dataviz/) (free online) — chart choice, color, proportions, uncertainty.
- Kieran Healy, [*Data Visualization: A Practical Introduction*](https://socviz.co/) (free online) — ggplot2 with principles.
- Tamara Munzner, *Visualization Analysis and Design* (CRC, 2014) — encoding effectiveness, task abstraction.
- Edward Tufte, *The Visual Display of Quantitative Information* (2nd ed., 2001) — data-ink, small multiples.
- Rougier et al., ["Ten Simple Rules for Better Figures"](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833) (PLOS Comp Bio, 2014).

## Quick references and cheat sheets
- [Financial Times Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) — chart type by relationship.
- [matplotlib: choosing colormaps](https://matplotlib.org/stable/users/explain/colors/colormaps.html) — perceptual uniformity, sequential vs diverging.
- [Okabe and Ito, Color Universal Design](https://jfly.uni-koeln.de/color/) — the 8-color CVD-safe palette.

## Communities / where experts answer
- [Data Visualization Society](https://www.datavisualizationsociety.org/) — Slack and Nightingale journal.
- [r/dataisbeautiful](https://www.reddit.com/r/dataisbeautiful/) and [Stack Overflow \[matplotlib\]](https://stackoverflow.com/questions/tagged/matplotlib) — critique and library questions.
