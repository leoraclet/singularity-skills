# Solution Exploration: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Design Council: The Double Diamond](https://www.designcouncil.org.uk/resources/the-double-diamond/) — diverge then converge, for both problem and solution.
- [Extreme Programming: spike solutions](http://www.extremeprogramming.org/rules/spike.html) — throwaway code to retire one unknown.
- [ADRs (adr.github.io)](https://adr.github.io/) — recording the chosen path and rejected options.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Quick sketches / wireframes | [Excalidraw](https://excalidraw.com/) | MIT; hand-drawn look signals "throwaway" |
| Diagrams as text (paths, flows) | [Mermaid](https://mermaid.js.org/) | MIT; diffable, renders in Markdown |
| Editable diagrams | [draw.io / diagrams.net](https://www.drawio.com/) | Apache-2.0; offline desktop app |
| UI mockups | [Penpot](https://penpot.app/) | MPL-2.0; open-source Figma alternative |
| UI mockups (industry standard) | [Figma](https://www.figma.com/) | Proprietary; free tier, (paid) teams |
| API option samples | [OpenAPI](https://spec.openapis.org/) | Apache-2.0 spec; sample schema per option |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Editable diagrams | [drawio-mcp](https://github.com/jgraph/drawio-mcp) | Official (jgraph), Apache-2.0; opens diagrams in draw.io |
| Hand-drawn sketches | [excalidraw-mcp](https://github.com/excalidraw/excalidraw-mcp) | Official (Excalidraw); no license file in repo |
| Read and write Figma designs | [Figma MCP server](https://developers.figma.com/docs/figma-mcp-server/) | Official (Figma); remote or desktop; limited on free plans, (paid) seat for full use |

## Learning (books, courses, guides)
- [Shape Up (Basecamp)](https://basecamp.com/shapeup) — free book: appetite, breadboards, fat-marker sketches, rabbit holes.
- *Sprint*, Jake Knapp — sketch competing solutions, prototype, test in five days.
- [Wardley Maps (Simon Wardley)](https://learnwardleymapping.com/) — build vs buy vs commodity by evolution stage.
- *The Art of Doing Science and Engineering*, Richard Hamming — attacking problems from several angles.
- [Shape Up: Set Boundaries](https://basecamp.com/shapeup/1.2-chapter-03) — appetite as a fixed time budget that shapes the solution.

## Quick references and cheat sheets
- [ThoughtWorks Technology Radar](https://www.thoughtworks.com/radar) — independent take on proven vs experimental options.
