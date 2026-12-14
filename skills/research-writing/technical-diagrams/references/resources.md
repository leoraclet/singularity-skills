# Technical Diagrams and Figures: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [C4 model](https://c4model.com/) — context, container, component, code levels for architecture diagrams
- [C4 model notation guidance](https://c4model.com/diagrams/notation) — titles, keys, element type/technology, labeled one-way relationships
- [UML specification (OMG)](https://www.omg.org/spec/UML/) — formal semantics of sequence, state, and class diagrams
- [W3C WAI: Complex images tutorial](https://www.w3.org/WAI/tutorials/images/complex/) — alt text and long descriptions for diagrams and charts
- [GitHub: creating diagrams in Markdown](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) — Mermaid, GeoJSON, STL rendering on GitHub

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Flow, sequence, state, ER in Markdown | [Mermaid](https://mermaid.js.org/) + [Live Editor](https://mermaid.live/) | MIT; renders on GitHub/GitLab |
| UML-complete diagrams | [PlantUML](https://plantuml.com/) | GPL (also MIT/Apache builds); broadest UML coverage |
| Architecture with good auto-layout | [D2](https://d2lang.com/) | MPL-2.0; readable syntax, themes |
| Graph layout (states, dependencies) | [Graphviz](https://graphviz.org/) | EPL-1.0; dot layout engine |
| C4 models as code | [Structurizr](https://structurizr.com/) | Apache-2.0 (Lite/DSL); one model, many views |
| Timing diagrams | [WaveDrom](https://wavedrom.com/) | MIT |
| Free-form editable diagrams | [draw.io / diagrams.net](https://www.drawio.com/) | Apache-2.0; keep the .drawio or editable SVG in repo |
| Whiteboard sketches | [Excalidraw](https://excalidraw.com/) | MIT |
| Many diagram languages through one API | [Kroki](https://kroki.io/) | MIT; self-hostable renderer for docs pipelines |
| Static charts | [matplotlib](https://matplotlib.org/) | PSF-style; full control for print figures |
| Declarative charts | [Vega-Lite](https://vega.github.io/vega-lite/) | BSD-3; JSON specs, versionable |
| Colorblind-safe palettes | [ColorBrewer](https://colorbrewer2.org/) | Free; sequential, diverging, qualitative |
| Color-vision simulation | [Coblis](https://www.color-blindness.com/coblis-color-blindness-simulator/) | Free; check figures for deuteranopia |
| Docs integration | [mkdocs-mermaid / Material diagrams](https://squidfunk.github.io/mkdocs-material/reference/diagrams/), [sphinxcontrib-mermaid](https://github.com/mgaitan/sphinxcontrib-mermaid) | Open source; render sources at build time |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Editable diagrams from XML or Mermaid | [draw.io MCP](https://github.com/jgraph/drawio-mcp) | Official (JGraph), Apache-2.0; XML, CSV or Mermaid in, editable .drawio out; hosted app server or local tool server |
| Whiteboard sketches | [Excalidraw MCP](https://github.com/excalidraw/excalidraw-mcp) | Official (Excalidraw), no SPDX license in repo; hosted at mcp.excalidraw.com or local stdio |
| Validate and render Mermaid | [Mermaid Chart MCP](https://docs.mermaidchart.com/ai/mcp-server) | Official (Mermaid Chart), remote; validate and render Mermaid; account required |
| Render Mermaid locally | [mcp-mermaid](https://github.com/hustcc/mcp-mermaid) | Community, MIT; local render to SVG/PNG; stdio |

PlantUML, D2, Graphviz and Kroki: run their CLIs; no mature MCP server as of Nov 2026.

## Learning (books, courses, guides)
- *The Visual Display of Quantitative Information* (Edward Tufte) — data-ink, chartjunk, honest graphics
- *Fundamentals of Data Visualization* (Claus Wilke), [free online](https://clauswilke.com/dataviz/) — chart choice and honest encoding
- [Simon Brown, The C4 model](https://c4model.com/) — architecture diagram notation and review checklist
- [Data Viz Project](https://datavizproject.com/) — catalog of chart types by function

## Quick references and cheat sheets
- [Mermaid syntax reference](https://mermaid.js.org/intro/syntax-reference.html) — per-diagram syntax
- [From Data to Viz](https://www.data-to-viz.com/) — decision tree from data shape to chart type
