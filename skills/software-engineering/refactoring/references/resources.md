# Refactoring: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Refactoring catalog](https://refactoring.com/catalog/) (Martin Fowler) — canonical names and mechanics of each move.
- [Language Server Protocol](https://microsoft.github.io/language-server-protocol/) — the rename/extract code actions editors expose.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Structural search and rewrite | [ast-grep](https://ast-grep.github.io/) | MIT; syntax-aware find/replace across many languages |
| Large-scale codemods | [Comby](https://comby.dev/) | Apache-2.0; language-light rewrites; few recent releases, prefer ast-grep |
| JS/TS codemods | [jscodeshift](https://github.com/facebook/jscodeshift) | MIT |
| Python codemods | [LibCST](https://libcst.readthedocs.io/) | MIT; preserves formatting |
| Java/JVM automated refactoring | [OpenRewrite](https://docs.openrewrite.org/) | Apache-2.0 (core recipes); also for migrations |
| IDE refactorings | JetBrains IDEs / VS Code | JetBrains paid (Community editions free); safest renames/extracts |
| Find dead code | [vulture](https://github.com/jendrikseipp/vulture) (Python), [knip](https://knip.dev/) (JS/TS) | MIT / ISC |
| Approval/characterization tests | [ApprovalTests](https://approvaltests.com/) | Apache-2.0; pin current output before changing code |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Structural code search | [ast-grep-mcp](https://github.com/ast-grep/ast-grep-mcp) | Official (ast-grep), MIT; experimental; search and rule testing only, apply rewrites with the `ast-grep` CLI; stdio |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); LSP-backed, cross-file rename/move via the language server, 40+ languages; stdio |

No mature MCP server as of Nov 2026 for jscodeshift, LibCST or OpenRewrite; run them via CLI and review the diff.

## Learning (books, courses, guides)
- *Refactoring*, 2nd ed. (Martin Fowler) — the standard reference for moves and smells.
- *Working Effectively with Legacy Code* (Michael Feathers) — seams and characterization tests.
- *A Philosophy of Software Design* (John Ousterhout) — deep modules and the case against shallow layers.
- [Refactoring Guru](https://refactoring.guru/refactoring) — free illustrated smells and moves.
- [Martin Fowler: Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) — expand, migrate, contract for interface changes.
- [Martin Fowler: Branch by Abstraction](https://martinfowler.com/bliki/BranchByAbstraction.html) — large replacements on trunk without long-lived branches.
- [Martin Fowler: Strangler Fig](https://martinfowler.com/bliki/StranglerFigApplication.html) — incremental replacement of a legacy system.
- [Martin Fowler: Preparatory Refactoring](https://martinfowler.com/articles/preparatory-refactoring-example.html) — make the change easy, then make the easy change.
- *Tidy First?* (Kent Beck) — small structural tidyings, kept in separate commits from behavior changes.

## Quick references and cheat sheets
- [Code smells (Refactoring Guru)](https://refactoring.guru/refactoring/smells) — smell → move lookup.

## Communities / where experts answer
- [Software Engineering Stack Exchange](https://softwareengineering.stackexchange.com/) — design and refactoring trade-offs.
