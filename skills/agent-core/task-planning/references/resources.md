# Task Planning and Autonomous Execution: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) — explore, plan, code, commit; plan mode; checklists for long tasks.
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) — progress files, feature lists, incremental work across sessions.
- [Claude Code: common workflows](https://code.claude.com/docs/en/common-workflows) — plan mode, resuming sessions, worktrees.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Plan and notes on disk | `PLAN.md` / `NOTES.md` in the repo | Free; survives compaction and handoff |
| Task tracking with dependencies | [GitHub Issues / sub-issues](https://docs.github.com/en/issues) | Free tier; link plan steps to PRs |
| Checkpoint at green states | [git](https://git-scm.com/doc) | GPL-2.0; commit or stash per verified step |
| Agent issue tracker | [Beads](https://github.com/gastownhall/beads) | MIT; dependency-aware task graph for coding agents |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Issues, sub-issues, linked PRs | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--toolsets issues,projects`; remote or stdio |
| Dependency-aware task graph | [beads-mcp](https://github.com/gastownhall/beads) | Community, MIT; Python package in the beads repo; `bd` CLI via shell is usually enough |

## Learning (books, courses, guides)
- [Shape Up (Basecamp)](https://basecamp.com/shapeup) — free book: fixed appetite, scoping, tackling unknowns first.
- *The Mikado Method*, Ellnestam & Brolund — dependency graphs for large changes, revert on failure.
- *The Checklist Manifesto*, Atul Gawande — checklists that catch skipped steps.
- [Martin Fowler bliki](https://martinfowler.com/bliki/) — short essays on incremental delivery, refactoring, and branch-by-abstraction.
- [Software Engineering at Google (free online)](https://abseil.io/resources/swe-book) — small changes, code review, testing at scale.
- [ReAct (Yao et al., 2022)](https://arxiv.org/abs/2210.03629) — reason-act loop behind agentic execution.
