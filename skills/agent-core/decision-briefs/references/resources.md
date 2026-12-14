# Decision Briefs: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Architectural Decision Records (adr.github.io)](https://adr.github.io/) — formats and tooling for recording decisions with options and consequences.
- [MADR](https://adr.github.io/madr/) — Markdown ADR template with "considered options" and pros/cons per option.
- [Nygard: Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — the original ADR post.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Comparison tables, option diagrams | [Mermaid](https://mermaid.js.org/) | MIT; renders in GitHub/GitLab Markdown |
| Decision records CLI | [adr-tools](https://github.com/npryce/adr-tools) | GPL-3.0; stable, minimal |
| Weighted decision matrix | Any spreadsheet (LibreOffice Calc) | MPL-2.0; criteria x weights, visible math |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None needed; use built-in tools. Write tables and Mermaid as text; keep ADRs as files in the repo.

## Learning (books, courses, guides)
- *Smart Choices*, Hammond, Keeney & Raiffa — PrOACT: problem, objectives, alternatives, consequences, trade-offs.
- *Decisive*, Chip & Dan Heath — widen options, reality-test, prepare to be wrong (tripwires = "what would change it").
- [Design Docs at Google (Malte Ubl)](https://www.industrialempathy.com/posts/design-docs-at-google/) — "alternatives considered" and trade-off sections.
- [Rust RFC template](https://github.com/rust-lang/rfcs/blob/main/0000-template.md) — drawbacks, rationale and alternatives, prior art, unresolved questions.
- *The Pyramid Principle*, Barbara Minto — recommendation first, structured support.

## Quick references and cheat sheets
- [ThoughtWorks Technology Radar](https://www.thoughtworks.com/radar) — independent evidence on adopt/trial/hold for technology options.
