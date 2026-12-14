---
name: data-visualization
description: Making charts and dashboards that answer a question truthfully and readably — choosing the chart type from the question, perceptual rules, colorblind-safe palettes, direct labels, small multiples, paper figures, interactive vs static, accessibility, and spotting misleading charts; libraries (matplotlib, seaborn, Plotly, Altair, D3, ggplot2) and BI tools (Grafana, Superset, Metabase). Use when plotting data, picking a chart type or colors, building a dashboard or report figure, preparing figures for a paper or slide, reviewing a chart for honesty or clarity, or choosing a plotting library or BI tool. Also for replacing bad chart patterns (dual-axis, pie, 3D) with clearer alternatives. Mots-clés FR — visualisation de données, graphique, diagramme, tableau de bord, dashboard, courbe, histogramme, palette de couleurs, daltonisme, figure pour publication, matplotlib, choix du type de graphique, graphique trompeur, double axe, deux axes, alternative à un graphique, présenter deux métriques
license: MIT
---

# Data Visualization

A chart exists to answer one question. Write the question as the chart's title-to-be before
choosing anything else. Statistical validity of what you plot is in `data-analysis-statistics`;
diagrams (architecture, flows) are in `technical-diagrams`; hand-made vector graphics in
`svg-vector-graphics`.

## 1. Question to chart type

| Question | Default chart | Avoid |
|---|---|---|
| Compare amounts across categories | Horizontal bar, sorted by value | Pie with more than 3 slices, 3D bars |
| Change over time | Line (time on x); bars if few discrete periods | Area stacks with more than 4 series |
| Part of a whole | Stacked bar (100%) or a single bar of parts; pie only for 2-3 parts | Donut of 8 slices |
| Distribution | Histogram, box/violin + points, ECDF | Bar of the mean alone ("dynamite plot") |
| Relationship of two numbers | Scatter (+ trend with uncertainty); hexbin/2D density above ~10k points | Dual-axis line |
| Ranking / before-after | Dot plot, slope chart, dumbbell | Grouped bars with many groups |
| Many series or groups | Small multiples with shared axes | Spaghetti line chart of 12 colors |
| Geographic | Choropleth only for rates per area; proportional symbols for counts | Raw counts on a choropleth (maps population) |
| Single KPI | Big number + comparison (vs target, vs last period) + sparkline | Gauge |

- Encoding accuracy, best to worst: position on a common scale, length, angle/slope, area,
  color saturation/hue. Put the comparison that matters on position.
- Uncertainty is data: show intervals, bands, or raw points whenever n is small.

## 2. Axes and scales (honesty rules)

- Bar and area charts start at zero (length encodes value). Line and dot charts may zoom to
  the data range, labeled clearly.
- Same axis range across small multiples unless independent scales are the point; then say so.
- Log scale for multiplicative data or ranges over ~2 orders of magnitude; label ticks in real
  units (1, 10, 100), not exponents, and say "log scale".
- No dual y-axes: two scales let you manufacture any correlation. Use two aligned panels or index
  both series to 100.
- Per-capita or rate, not raw count, when units differ in size. Inflation-adjust money over years.
- Aspect ratio: bank lines to roughly 45 degrees average slope; extreme stretch exaggerates.
- Bin width changes the histogram story: try several, report the one used.

## 3. Color

- Type by data: **sequential** (ordered, one hue light to dark: viridis, cividis, ColorBrewer
  Blues), **diverging** (meaningful midpoint like 0 or target: RdBu, PuOr; center the midpoint
  exactly), **categorical** (unordered, at most ~6-8 hues: Okabe-Ito, Tableau 10, ColorBrewer Set2).
- Never rainbow/jet for continuous data: perceptually non-uniform, creates false boundaries,
  fails for colorblind readers.
- ~8% of men have color vision deficiency (mostly red-green). Use a CVD-safe palette, and add
  a second channel (direct label, marker shape, line dash) so color is never the only cue
  (WCAG 2.x SC 1.4.1).
- Graphical elements needed to read the chart need 3:1 contrast against the background
  (WCAG SC 1.4.11); text 4.5:1.
- Highlight by graying out: the story series in a saturated color, the rest light gray.
- Keep a category's color identical across every chart in a report or dashboard.
- Check with a simulator (Coblis, Color Oracle, `daltonize`, the Chrome DevTools rendering
  emulation) and in grayscale.

## 4. Labeling and annotation

- Title states the finding ("Churn doubled after the price change"), subtitle states the
  metric, unit, population, and period. Source and n in a footnote.
- Direct-label lines and bars instead of a legend when there are ≤ ~6 series.
- Axis labels with units; thousands separators; no more decimals than the data supports.
- Annotate the events that explain the shape (launch, outage, policy change).
- Remove chart junk: heavy gridlines, borders, 3D, shadows, redundant tick labels. Light
  gridlines on the value axis only.

## 5. Publication and slide figures

- Make the figure at the final size (e.g. column width ~8.5-9 cm, full width ~17-18 cm; check
  the journal's guide) so fonts are 7-10 pt at print size. Never scale a figure down in the
  document.
- Export vectors (PDF/SVG/EPS) for line art; raster at ≥ 300 dpi (600+ for line art in raster)
  only for images or huge scatterplots (rasterize just that layer: matplotlib `rasterized=True`).
- Embed fonts (matplotlib `pdf.fonttype: 42`) so text stays editable and journals accept it.
- One style file for all figures (matplotlib `.mplstyle`, ggplot2 theme) and a script that
  regenerates every figure from data: no hand-edited plots.
- Slides: one message per chart, larger fonts (≥ 18 pt equivalent), fewer ticks.

## 6. Interactive vs static and dashboards

- Static by default for reports and papers: everyone sees the same thing. Interactive when the
  reader must explore (filtering, drill-down, tooltips with detail) and the medium supports it.
- Interaction must not hide the main message: the default view answers the question.
- Dashboards: a few KPIs top-left with comparison to target, then trends, then breakdowns.
  ≤ ~6-9 panels per view; every panel has an owner question. Consistent time range across panels.
- Show data freshness ("updated 08:00 UTC") and definitions of each metric (link to the
  semantic layer or dbt docs; see `data-engineering`).
- Tool choice:

| Need | Tool |
|---|---|
| Ops/time-series metrics, alerting | Grafana (AGPL-3.0; see `observability-incident-response`) |
| Self-serve BI on a warehouse, SQL users | Apache Superset (Apache-2.0) |
| Self-serve BI for non-SQL users | Metabase (AGPL-3.0 OSS edition, commercial enterprise) |
| Version-controlled reports as code (SQL + Markdown) | Evidence (MIT) |
| Python data apps | Streamlit, Dash, Panel |

## 7. Library choice

| Context | Default |
|---|---|
| Python, papers, full control | matplotlib (+ seaborn for statistical plots) |
| Python, quick declarative and interactive | Altair (Vega-Lite) or Plotly |
| R | ggplot2 (+ patchwork for layouts) |
| Web, standard charts from data | Observable Plot or Vega-Lite |
| Web, custom or novel visuals | D3 (Plot is built on it) |
| Huge data (millions of points) | Datashader, Plotly WebGL traces, deck.gl |

Use what the project already uses (see `tool-selection`). Check API details in the installed
version's docs (`source-driven-development`); matplotlib and Plotly APIs drift.

## 8. Accessibility

- Text alternative for every chart: one-sentence takeaway in alt text plus the data table or a
  download link nearby. Complex SVG: `role="img"` with `aria-labelledby` title/desc. Details in
  `web-accessibility`.
- Interactive charts: keyboard-reachable tooltips and filters, visible focus, no hover-only data.
- Do not rely on color alone; minimum font ~12 px on screen.

## Lies and errors to catch in review

Truncated bar axis · dual axes · cherry-picked time window · cumulative chart hiding a decline
· area/bubble scaled by radius instead of area · pie slices not summing to 100% · raw counts on
a map · unequal bin or time intervals plotted as equal · 3D perspective distortion · smoothed
line hiding sparse data · mean without spread · missing data plotted as zero · inconsistent
category colors across charts.

For maps, CRS and web map libraries, see `gis-geospatial`.
For ggplot2 and R reporting workflow, see `r-programming`.
Charts inside a talk or deck (action titles, storyline, delivery): see `presentations-slides`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The chart answers a written question, with a finding title, units, source, and n.
- The chart type matches the question table; bars start at zero; no dual axes; scales shared
  across panels unless stated.
- Palette type matches the data, passes a CVD simulation and grayscale check, and color is not
  the only cue.
- Figures regenerate from a script at final size with embedded fonts; dashboards show
  freshness and metric definitions; every chart has a text alternative.
