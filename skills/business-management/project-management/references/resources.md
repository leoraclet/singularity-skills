# Project Management: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [The Scrum Guide](https://scrumguides.org/scrum-guide.html) — the official, short definition of Scrum (CC BY-SA 4.0).
- [The Kanban Guide](https://kanbanguides.org/) — Kanban practices and flow metrics.
- [PMI, PMBOK Guide and standards](https://www.pmi.org/standards/pmbok) — PMBOK Guide 8th edition (Nov 2025): principles, performance domains and processes (paid; summary free).
- [ISO 21502:2020](https://www.iso.org/standard/74947.html) — project management guidance standard (paid).
- [Agile Manifesto](https://agilemanifesto.org/) — values and principles.
- [GitHub Projects docs](https://docs.github.com/en/issues/planning-and-tracking-with-projects) — fields, views, roadmaps, automation.
- [Code du travail, art. L4532-2](https://code.travail.gouv.fr/code-du-travail/l4532-2) — SPS safety coordination on multi-contractor building and civil-engineering sites (France).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Hybrid PM: Gantt, WBS, agile boards, budgets | [OpenProject](https://github.com/opf/openproject) | GPL-3.0, active; self-host or SaaS |
| Scrum and Kanban | [Taiga](https://github.com/taigaio/taiga-back) | MPL-2.0, active |
| Issues, cycles, roadmaps | [Plane](https://github.com/makeplane/plane) | AGPL-3.0 community edition, active |
| Simple Kanban | [Kanboard](https://github.com/kanboard/kanboard) | MIT, light self-hosted |
| Desktop Gantt with critical path | [GanttProject](https://github.com/bardsoftware/ganttproject) | GPL-3.0 |
| Enterprise tracker | [Jira](https://www.atlassian.com/software/jira) | (paid, free tier up to 10 users) |
| Throughput Monte Carlo forecasts | [Focused Objective tools](https://github.com/FocusedObjective/FocusedObjective.Resources) | Free spreadsheets for agile forecasting; stable, low activity |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| GitHub issues and Projects | [GitHub MCP server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; scope tokens to the repos needed; `gh` CLI often enough |
| Jira and Confluence | [Atlassian MCP server](https://github.com/atlassian/atlassian-mcp-server) | Official (Atlassian), Apache-2.0; remote, OAuth |
| Plane work items | [Plane MCP server](https://github.com/makeplane/plane-mcp-server) | Official (Plane), MIT; young project |

No official MCP server for OpenProject or Taiga as of Nov 2026; use their REST APIs.

## Learning (books, courses, guides)
- Flyvbjerg and Gardner, "How Big Things Get Done" (2023) — reference class forecasting and why projects overrun.
- Vacanti, "Actionable Agile Metrics for Predictability" — cycle time, throughput, Monte Carlo forecasting.
- [Atlassian Agile Coach](https://www.atlassian.com/agile) — free practical guides on Scrum, Kanban, estimation.
- [PM4DEV / Project Management for Development](https://www.pm4dev.com/) — free PM methodology handbooks.

## Quick references and cheat sheets
- [Scrum Guide PDF](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) — 13 pages, the whole framework.
- [OpenProject documentation](https://www.openproject.org/docs/) — Gantt, baselines, agile boards how-to.

## Communities / where experts answer
- [r/projectmanagement](https://www.reddit.com/r/projectmanagement/) — practitioners on tools and methods.
- [Project Management Stack Exchange](https://pm.stackexchange.com/) — Q&A on scheduling, estimation, agile.
