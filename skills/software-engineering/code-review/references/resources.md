# Code Review: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Google Engineering Practices: code review](https://google.github.io/eng-practices/review/) — the standard of review, what to look for, how to write comments.
- [OWASP Code Review Guide](https://owasp.org/www-project-code-review-guide/) — security-focused review method.
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — per-topic secure coding checks (injection, authz, deserialization).
- [CWE Top 25](https://cwe.mitre.org/top25/) — the weakness classes most worth hunting.
- [Conventional Comments](https://conventionalcomments.org/) — labeling findings (issue, suggestion, nit) so severity is clear.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Pattern-based bug and security rules | [Semgrep](https://semgrep.dev/docs/) | LGPL-2.1 CLI (Community Edition); write repo-specific rules for recurring findings |
| Semantic code queries | [CodeQL](https://codeql.github.com/docs/) | Free for open source and research; paid (GitHub Advanced Security) for private repos |
| Structural search in a diff's codebase | [ast-grep](https://ast-grep.github.io/) | MIT; find all callers/patterns by AST |
| Fast text search for callers | [ripgrep](https://github.com/BurntSushi/ripgrep) | MIT/Unlicense |
| Readable diffs | [delta](https://github.com/dandavison/delta), [difftastic](https://difftastic.wilfred.me.uk/) | MIT; syntax-aware diffs for large changes |
| Secret detection | [gitleaks](https://github.com/gitleaks/gitleaks) | MIT |
| PR review from the terminal | [GitHub CLI](https://cli.github.com/manual/) | MIT; `gh pr diff`, `gh pr checkout`, `gh pr review` |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| PR diffs, review comments, CodeQL alerts | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`; `code_security` toolset reads code scanning alerts |
| Semgrep rule scans | [Semgrep MCP](https://semgrep.dev/docs/mcp) | Official (Semgrep), LGPL-2.1; built into the `semgrep` binary (`semgrep mcp`); old `semgrep/mcp` repo is archived |
| Structural (AST) search | [ast-grep-mcp](https://github.com/ast-grep/ast-grep-mcp) | Official (ast-grep), MIT; needs the `ast-grep` CLI; stdio |
| Symbol definitions, references, renames via LSP | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); drives language servers; stdio |

## Learning (books, courses, guides)
- [Code Review Developer Guide: what to look for](https://google.github.io/eng-practices/review/reviewer/looking-for.html) — checklist from design to comments.
- [Navigating a CL in review](https://google.github.io/eng-practices/review/reviewer/navigate.html) and [Speed of code reviews](https://google.github.io/eng-practices/review/reviewer/speed.html) — design comments first; one business day maximum to respond.
- [Expectations, outcomes, and challenges of modern code review (Bacchelli and Bird, ICSE 2013)](https://www.microsoft.com/en-us/research/publication/expectations-outcomes-and-challenges-of-modern-code-review/) — evidence that reviews mostly find maintainability issues; why to target bugs deliberately.
- *Looks Good To Me*, Adrienne Braganza (Manning, 2025) — team review process and comment etiquette.

## Quick references and cheat sheets
- [OWASP Secure Code Review Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html) — compact security review checklist.
