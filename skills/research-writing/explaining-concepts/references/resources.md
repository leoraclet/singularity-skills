# Explaining Concepts: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Inline Mermaid diagrams | [Mermaid Chart MCP](https://docs.mermaidchart.com/ai/mcp-server) | Official (Mermaid Chart), remote; validate and render Mermaid; account required |
| Render Mermaid locally | [mcp-mermaid](https://github.com/hustcc/mcp-mermaid) | Community, MIT; local render to SVG/PNG; stdio |
| Whiteboard sketches | [Excalidraw MCP](https://github.com/excalidraw/excalidraw-mcp) | Official (Excalidraw), no SPDX license in repo; hosted at mcp.excalidraw.com or local stdio |

## Learning (books, courses, guides)
- [Diátaxis: Explanation](https://diataxis.fr/explanation/) — what separates explanation from tutorial and reference
- *Made to Stick* (Chip and Dan Heath) — concrete, unexpected, story-based explanations that are remembered
- *Surfaces and Essences* (Hofstadter and Sander) — how analogy works and fails; structural vs surface mapping
- *Multimedia Learning* (Richard Mayer) — when and how pictures next to words help understanding
- [The Learning Scientists: concrete examples and dual coding](https://www.learningscientists.org/downloadable-materials) — evidence summaries on examples and visuals
- [Feynman technique (Farnam Street)](https://fs.blog/feynman-technique/) — the explain-simply self-check
- [Gentner 1983, Structure-mapping: A theoretical framework for analogy (Cognitive Science)](https://doi.org/10.1207/s15516709cog0702_3) — why analogies must match relations, not surface features
- [Mayer, *Multimedia Learning*, 3rd ed. (Cambridge, 2020)](https://doi.org/10.1017/9781316941355) — concrete example, signaling and contiguity behind the diagram rules
- [Bret Victor, Explorable Explanations](https://worrydream.com/ExplorableExplanations/) — reader-driven interactive explanations

## Exemplary explanations to model
- [3Blue1Brown](https://www.3blue1brown.com/) — concrete-to-formal math explanations with visuals
- [Better Explained](https://betterexplained.com/) — intuition first, then formula
- [Distill (archive)](https://distill.pub/) — interactive ML explanations; on hiatus since 2021, articles still exemplary
- [Ciechanowski's articles](https://ciechanow.ski/) — interactive mechanism explanations (engines, GPS, cameras)
- [Simple English Wikipedia](https://simple.wikipedia.org/) — plain-language baselines for non-expert readers

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Small inline diagrams | [Mermaid](https://mermaid.js.org/) | MIT; renders in GitHub/GitLab Markdown |
| Hand-drawn style sketches | [Excalidraw](https://excalidraw.com/) | MIT; quick whiteboard diagrams |
| ASCII diagrams | [asciiflow](https://asciiflow.com/) | Free; diagrams for plain-text replies |
| Plain-words check | [Hemingway Editor](https://hemingwayapp.com/) | Free web version; flags long sentences |

## Communities / where experts answer
- [r/explainlikeimfive](https://www.reddit.com/r/explainlikeimfive/) — see which layperson explanations work and which mislead
- [Physics Stack Exchange](https://physics.stackexchange.com/) / [Mathematics Stack Exchange](https://math.stackexchange.com/) — high-quality conceptual answers to model
