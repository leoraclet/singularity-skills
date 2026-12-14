# Software Architecture: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ISO/IEC 25010](https://iso25000.com/index.php/en/iso-25000-standards/iso-25010) — quality-attribute vocabulary for ranking requirements (2023 edition: nine characteristics, adds safety; usability renamed interaction capability).
- [arc42](https://arc42.org/) — free template for architecture documentation.
- [C4 model](https://c4model.com/) — context/container/component diagrams for data flow and boundaries.
- [C4 notation checklist](https://c4model.com/diagrams/notation) — titles, legends, element types, labeled one-way relationships.
- [ADR GitHub organization](https://adr.github.io/) — ADR formats (Nygard, MADR) and tooling.
- [SEI: Quality attribute scenarios (ATAM report)](https://www.sei.cmu.edu/library/atam-method-for-architecture-evaluation/) — six-part scenarios, utility trees, trade-off and sensitivity points.
- [Google design docs (Industrial Empathy)](https://www.industrialempathy.com/posts/design-docs-at-google/) — goals/non-goals, alternatives, cross-cutting concerns, when a design doc is worth it.
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/) — reliability, cost, and operations review questions (vendor-flavored but broadly applicable).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Diagrams as code (C4) | [Structurizr](https://structurizr.com/) | Structurizr Lite free; DSL for C4 models |
| Diagrams in Markdown | [Mermaid](https://mermaid.js.org/) | MIT; renders on GitHub/GitLab |
| Diagrams as code | [PlantUML](https://plantuml.com/) / [D2](https://d2lang.com/) | GPL / MPL-2.0 |
| Freeform diagrams | [draw.io / diagrams.net](https://www.drawio.com/) | Apache-2.0; free |
| ADR files | [MADR](https://adr.github.io/madr/) / [adr-tools](https://github.com/npryce/adr-tools) | MIT / GPL-3.0; adr-tools stable, low activity |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Create and open draw.io diagrams | [drawio-mcp](https://github.com/jgraph/drawio-mcp) | Official (JGraph), Apache-2.0; accepts XML, CSV, Mermaid; hosted `mcp.draw.io` or local npm |
| Render Mermaid to image/SVG | [mcp-mermaid](https://github.com/hustcc/mcp-mermaid) | Community, MIT; stdio; prefer Mermaid text committed in the repo |

No mature MCP server as of Nov 2026 for Structurizr or PlantUML; write the DSL as text and render with their CLIs.

## Learning (books, courses, guides)
- *Designing Data-Intensive Applications* (Martin Kleppmann) — data flow, consistency, replication trade-offs.
- *Fundamentals of Software Architecture* (Richards and Ford) — styles and quality-attribute trade-offs.
- *Software Architecture in Practice*, 4th ed. (Bass, Clements, Kazman) — quality-attribute scenarios and ATAM evaluation.
- *A Philosophy of Software Design* (John Ousterhout) — deep modules and information hiding.
- [Release It!](https://pragprog.com/titles/mnee2/release-it-second-edition/) (Michael Nygard) — stability patterns: timeouts, circuit breakers, bulkheads.
- [Google SRE books](https://sre.google/books/) — free; SLOs and failure handling.
- [Martin Fowler: architecture](https://martinfowler.com/architecture/) — monolith-first, microservice trade-offs.

## Quick references and cheat sheets
- [System Design Primer](https://github.com/donnemartin/system-design-primer) — back-of-envelope numbers and component trade-offs.
- [Michael Nygard: Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — the original ADR format.

## Communities / where experts answer
- [Software Engineering Stack Exchange](https://softwareengineering.stackexchange.com/) — design trade-off questions.
