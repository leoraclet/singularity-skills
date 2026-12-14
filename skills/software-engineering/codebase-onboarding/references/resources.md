# Codebase Onboarding: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [AGENTS.md](https://agents.md/) — the convention for agent-facing repo instructions.
- [C4 model](https://c4model.com/) — levels for sketching architecture (context, containers, components).
- [Architecture Decision Records](https://adr.github.io/) — ADR formats; where repos record why decisions were made.
- [GitHub CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) — reading ownership rules (last matching pattern wins).
- [GitHub: generated and vendored files](https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github) — `linguist-generated` markers in `.gitattributes`.
- [arc42](https://arc42.org/) — template for recording architecture notes when docs are missing.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Text search | [ripgrep](https://github.com/BurntSushi/ripgrep) | MIT/Unlicense; respects `.gitignore` |
| Structural search | [ast-grep](https://ast-grep.github.io/) | MIT; find call shapes, not strings |
| File finding | [fd](https://github.com/sharkdp/fd) | MIT/Apache-2.0 |
| Tree overview | [eza](https://github.com/eza-community/eza) `--tree --git-ignore` or `tree -L 2` | EUPL-1.2 / GPL |
| Size and language mix | [scc](https://github.com/boyter/scc), [tokei](https://github.com/XAMPPRocky/tokei) | MIT / MIT-Apache-2.0 |
| Change hotspots and coupling | [code-maat](https://github.com/adamtornhill/code-maat) | GPL-3.0; churn and temporal coupling from git log |
| Symbol navigation | [universal-ctags](https://github.com/universal-ctags/ctags), any LSP server | GPL-2.0; jump to definitions without an IDE |
| Cross-repo code search | [Sourcegraph](https://sourcegraph.com/docs) | (paid) self-hosted or cloud; public code search free |
| Dependency graph (JS) | [dependency-cruiser](https://github.com/sverweij/dependency-cruiser) | MIT; visualize and lint module dependencies |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Symbol definitions, references, renames via LSP | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); drives language servers; stdio |
| Structural (AST) search | [ast-grep-mcp](https://github.com/ast-grep/ast-grep-mcp) | Official (ast-grep), MIT; needs the `ast-grep` CLI; stdio |
| Cross-repo code search | [Sourcegraph MCP](https://sourcegraph.com/docs/api/mcp) | Official (Sourcegraph), remote; (paid) |
| History, log, diffs | [git](https://github.com/modelcontextprotocol/servers/tree/main/src/git) | Reference server (modelcontextprotocol); `git log` in shell is often enough |
| Issue and PR history for context | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; use `--read-only` |

## Learning (books, courses, guides)
- *Your Code as a Crime Scene*, 2nd ed., Adam Tornhill (Pragmatic) — using git history to find hotspots.
- *Working Effectively with Legacy Code*, Michael Feathers — characterization tests and seams in unfamiliar code.
- [The Architecture of Open Source Applications](https://aosabook.org/) — worked architecture tours of real systems.

## Quick references and cheat sheets
- [git log docs](https://git-scm.com/docs/git-log) — `--name-only`, `-S`, `--follow` for history-driven orientation.
