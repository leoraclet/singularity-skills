# Codebase Migration: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ast-grep docs](https://ast-grep.github.io/) — structural search/rewrite and `scan` lint rules across many languages.
- [OpenRewrite docs](https://docs.openrewrite.org/) — Java/Kotlin recipes (Spring Boot, JUnit, Java version upgrades).
- [jscodeshift](https://github.com/facebook/jscodeshift) — JS/TS codemod runner.
- [ts-morph](https://ts-morph.com/) — type-aware TypeScript refactoring API.
- [LibCST](https://libcst.readthedocs.io/) — Python codemods that preserve formatting.
- [Rector](https://getrector.com/) — PHP upgrades and refactoring.
- [go fix](https://pkg.go.dev/cmd/fix) and [gofmt -r](https://pkg.go.dev/cmd/gofmt) — Go rewrites.
- [Go 1.26 release notes: go fix](https://go.dev/doc/go1.26) — `go fix` rebuilt on the analysis framework with modernizers and `//go:fix inline` for API migrations.
- [cargo fix](https://doc.rust-lang.org/cargo/commands/cargo-fix.html) — Rust edition and lint migrations.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Count call sites | [ripgrep](https://github.com/BurntSushi/ripgrep) | MIT/Unlicense; `rg -c` per file |
| Structural rewrite | [ast-grep](https://github.com/ast-grep/ast-grep) | MIT |
| JVM large upgrades | [OpenRewrite](https://github.com/openrewrite/rewrite) | Apache-2.0 core; some recipes under Moderne licenses |
| Python idiom upgrades | [pyupgrade](https://github.com/asottile/pyupgrade), [Ruff](https://docs.astral.sh/ruff/) `--fix` | MIT |
| Django upgrades | [django-upgrade](https://github.com/adamchainz/django-upgrade) | MIT |
| Next.js / React codemods | [@next/codemod](https://nextjs.org/docs/app/guides/upgrading/codemods), [React codemod](https://github.com/reactjs/react-codemod) | MIT; vendor-maintained |
| Angular upgrades | [ng update / Update Guide](https://angular.dev/update-guide) | MIT; step-by-step per version |
| Ratchet: ban old API | [Semgrep](https://semgrep.dev/docs/), ESLint [no-restricted-imports](https://eslint.org/docs/latest/rules/no-restricted-imports), Ruff [banned-api](https://docs.astral.sh/ruff/rules/banned-api/) | LGPL-2.1 / MIT; set to error with a shrinking baseline |
| Multi-repo batch changes | [Sourcegraph Batch Changes](https://sourcegraph.com/docs/batch-changes) | (paid); PRs across many repos |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Structural (AST) search | [ast-grep-mcp](https://github.com/ast-grep/ast-grep-mcp) | Official (ast-grep), MIT; needs the `ast-grep` CLI; stdio |
| Symbol definitions, references, renames via LSP | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); drives language servers; stdio |
| Semgrep rule scans | [Semgrep MCP](https://semgrep.dev/docs/mcp) | Official (Semgrep), LGPL-2.1; built into the `semgrep` binary (`semgrep mcp`); old `semgrep/mcp` repo is archived |
| Cross-repo code search | [Sourcegraph MCP](https://sourcegraph.com/docs/api/mcp) | Official (Sourcegraph), remote; (paid) |
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; still check the version it returns |

No mature MCP server for OpenRewrite or language codemods; run them via their CLI or build plugin.

## Learning (books, courses, guides)
- [Strangler Fig Application (Martin Fowler)](https://martinfowler.com/bliki/StranglerFigApplication.html) — replacing a system slice by slice.
- [Branch by Abstraction (Martin Fowler)](https://martinfowler.com/bliki/BranchByAbstraction.html) — swapping an implementation in place.
- [Parallel Change (Danilo Sato)](https://martinfowler.com/bliki/ParallelChange.html) — expand, migrate, contract.
- [Software Engineering at Google, ch. 22 Large-Scale Changes](https://abseil.io/resources/swe-book/html/ch22.html) — sharding, testing, and landing LSCs.
- [Scientist (GitHub)](https://github.com/github/scientist) — MIT; run old and new code paths side by side and report mismatches before switching.
- *Working Effectively with Legacy Code*, Michael Feathers — seams and characterization tests before changing old code.
- [Hyrum's Law](https://www.hyrumslaw.com/) — why observable behavior is part of the contract.
