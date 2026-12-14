# Concise Communication: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Federal Plain Language Guidelines (digital.gov)](https://digital.gov/guides/plain-language) — short sentences, active voice, reader-first structure.
- [Google developer documentation style guide](https://developers.google.com/style) — tone, lists, tables, code formatting.
- [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/welcome/) — "bigger ideas, fewer words"; crisp UI and technical prose.
- [Google engineering practices: code review](https://google.github.io/eng-practices/review/) — how to write review comments that are actionable and ranked.
- [Google eng-practices: writing review comments](https://google.github.io/eng-practices/review/reviewer/comments.html) — label severity (Nit, Optional, FYI); explain why.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Prose linting (wordiness, hedges, style rules) | [Vale](https://vale.sh/) | MIT; configurable rules, CI-friendly |
| Weasel words / passive voice | [write-good](https://github.com/btford/write-good) | MIT; quick CLI check; stable, low activity |
| Readability check | [Hemingway Editor](https://hemingwayapp.com/) | Free web version; desktop (paid) |
| Review comment labels | [Conventional Comments](https://conventionalcomments.org/) | Free spec; marks blocking vs optional |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None needed; use built-in tools. No mature Vale MCP server as of Nov 2026; run `vale` via shell.

## Learning (books, courses, guides)
- [HBR: How to write email with military precision (BLUF)](https://hbr.org/2016/11/how-to-write-email-with-military-precision) — answer first, then support.
- *On Writing Well*, William Zinsser — cutting clutter without losing content.
- *The Pyramid Principle*, Barbara Minto — conclusion first, grouped support.
- [Orwell, Politics and the English Language](https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/) — six rules against filler and stale idioms.
- *Writing for Busy Readers*, Rogers & Lasky-Fink — research-backed rules for messages people act on.
