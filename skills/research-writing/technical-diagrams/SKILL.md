---
name: technical-diagrams
description: Choosing and producing clear technical diagrams and figures for documents — picking the right diagram type (block, sequence, state, flow, architecture, timing, schematic excerpt, chart), diagrams as code (Mermaid, PlantUML, D2, Graphviz, WaveDrom), layout and labeling rules, honest charts, captions, and accessibility. Use when a document needs a diagram, figure, or chart, when converting an explanation into a visual, drawing architecture, sequence, state-machine, or timing diagrams, or reviewing figures for clarity. Mots-clés FR — schéma, diagramme, schéma synoptique, diagramme de séquence, diagramme d'architecture, organigramme, machine à états, chronogramme, figure, légende, graphique, schéma technique, Mermaid.
license: MIT
---

# Technical Diagrams and Figures

A diagram earns its place when it shows structure, flow, or change over time faster than text.
If a list or table says the same thing, use the list or table.

## 1. Pick the type for the question

| Reader's question | Diagram | Tool (text-based, versionable) |
|---|---|---|
| What are the parts and how do they connect? | Block / architecture (C4 context → container → component) | Mermaid `flowchart`, D2, Structurizr, PlantUML |
| Who calls whom, in what order? | Sequence diagram | Mermaid `sequenceDiagram`, PlantUML |
| What states and transitions exist? | State machine | Mermaid `stateDiagram-v2`, Graphviz |
| What steps and decisions? | Flowchart | Mermaid, D2 |
| How do signals relate in time? | Timing diagram | WaveDrom |
| How is data structured? | ER / class diagram | Mermaid `erDiagram`, PlantUML |
| How does a value change or compare? | Chart (line, bar, scatter) | matplotlib, Vega-Lite, plotting libraries |
| Where is it physically? | Annotated photo, CAD view, board render | Image + callouts |

Drawing tools (Excalidraw, draw.io/diagrams.net) are fine; export SVG and keep the source file next to it.
Hand-drawn vector figures and PDF+LaTeX labels: `inkscape`; SVG markup, optimization, and
conversion: `svg-vector-graphics`; animated math or algorithm figures: `manim`.

## 2. Layout rules

- One message per diagram; state it in the caption as a sentence.
- Flow direction consistent (left→right or top→bottom); minimize crossing lines.
- About 7-12 elements per view; split into levels (overview, then zoom) instead of one huge chart.
- Label every box and arrow (arrow labels say what flows: "HTTP JSON", "SPI 10 MHz", "events").
- Same shape and color mean the same thing across all figures; include a legend when encoding meaning.
- Names in the diagram match names in the text and code exactly.

**Architecture diagrams (C4 notation checklist)**: title stating type and scope ("Container
diagram: Payments system"); a key for every shape, color, line style, and arrowhead; each
element shows name, type (Person, Software System, Container, Component), technology for
containers/components, and a one-line responsibility; every arrow one-way with a specific
label matching its direction ("Sends order events to [Kafka]", never just "Uses");
container-to-container arrows name the protocol. Most readers need only Context and Container
levels; draw Component only where it informs a decision, and skip Code level (generate it).
Use the C4 supplementary views when needed: deployment (what runs where), dynamic (one
scenario's runtime order), system landscape (all systems of an organization).

## 3. Charts honestly (`data-analysis-statistics`)

Axes labeled with units; bar charts start at zero; no 3D or dual axes without strong reason;
show uncertainty (error bars, bands); direct labels instead of legends where possible;
colorblind-safe palettes (avoid red/green only); limits/criteria drawn as reference lines.

## 4. Accessibility and production

- Alt text (short, about 1-2 sentences) says what the figure shows and its point, not
  "diagram of"; complex diagrams (architecture, flowcharts, charts) also get a long
  description: the same content as a nested list, a table of the data, or a step list
  placed next to the figure or linked from it.
- Don't encode meaning only by color; pair color with shape, line style, or a label, and
  check the figure in grayscale.
- Vector formats (SVG/PDF) for line art; readable at the size it's displayed (text ≥ body
  size); works in dark mode or with a background set.
- Diagrams as code render in many doc tools (GitHub and GitLab render Mermaid in Markdown;
  MkDocs/Sphinx/Docusaurus plugins); keep sources in the repo so diagrams update with the system.

For charts of data (not diagrams), see `data-visualization`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each figure answers one stated question with the right type, every element and arrow is
labeled with names matching the text, charts are honest with units, and each has a caption and alt text.
