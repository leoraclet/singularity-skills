# Writing Specs: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) / [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) — MUST/SHOULD/MAY keywords for requirement strength.
- [ISO/IEC/IEEE 29148](https://www.iso.org/standard/72089.html) — requirements engineering standard; characteristics of good requirements (paid).
- [Gherkin reference (Cucumber)](https://cucumber.io/docs/gherkin/reference/) — Given/When/Then syntax for acceptance criteria.
- [EARS (Easy Approach to Requirements Syntax)](https://alistairmavin.com/ears/) — sentence templates for unambiguous requirements.
- [BCP 14](https://www.rfc-editor.org/info/bcp14) — the combined RFC 2119 + RFC 8174 boilerplate to cite.
- [RFC 3552: Writing Security Considerations](https://www.rfc-editor.org/rfc/rfc3552) — threat model and what a security section must cover.
- [RFC 6973: Privacy Considerations](https://www.rfc-editor.org/rfc/rfc6973) — privacy threats and questions for protocol specs.
- [RFC 9413: Maintaining Robust Protocols](https://www.rfc-editor.org/rfc/rfc9413) — why to specify strict handling of invalid input instead of "be liberal in what you accept".

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Executable acceptance criteria | [Cucumber](https://cucumber.io/) / [pytest-bdd](https://github.com/pytest-dev/pytest-bdd) | MIT; turn Given/When/Then into tests |
| Specs as Markdown in the repo | Markdown + PR review | Free; keeps spec and code changes in one PR |
| Diagrams in specs | [Mermaid](https://mermaid.js.org/) | MIT; flows and state machines |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Specs as issues and PRs | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`, `--toolsets issues,pull_requests`; remote or local |
| Specs in Confluence, tickets in Jira | [Atlassian Rovo MCP](https://support.atlassian.com/atlassian-rovo-mcp-server/docs/getting-started-with-the-atlassian-remote-mcp-server/) | Official (Atlassian), remote, OAuth ([repo](https://github.com/atlassian/atlassian-mcp-server), Apache-2.0) |
| Specs in Linear | [Linear MCP](https://linear.app/docs/mcp) | Official (Linear), remote, OAuth |
| Specs in Notion | [Notion MCP](https://developers.notion.com/docs/mcp) | Official (Notion), remote, OAuth ([local server](https://github.com/makenotion/notion-mcp-server), MIT) |

## Learning (books, courses, guides)
- *User Story Mapping* (Jeff Patton) — scoping by user journey and slicing releases.
- *Specification by Example* (Gojko Adzic) — concrete examples as acceptance criteria.
- *Shape Up* ([free online](https://basecamp.com/shapeup)) — appetite, boundaries, no-gos (non-goals), rabbit holes.
- [Google design docs (Industrial Empathy)](https://www.industrialempathy.com/posts/design-docs-at-google/) — goals/non-goals structure used in practice.
- [Atlassian: product requirements](https://www.atlassian.com/agile/product-management/requirements) — lightweight PRD template.

## Quick references and cheat sheets
- [EARS patterns](https://alistairmavin.com/ears/) — five templates (ubiquitous, event, state, optional, unwanted).

## Communities / where experts answer
- [Product Management Stack Exchange](https://pm.stackexchange.com/) — scoping and requirements questions.
