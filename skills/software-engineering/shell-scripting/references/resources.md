# Shell Scripting: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

Running commands as an agent (pagers, timeouts, output limits) is in `shell-for-agents`; this file is about writing scripts.

## Official docs and standards
- [GNU Bash manual](https://www.gnu.org/software/bash/manual/) — expansions, `set`/`shopt` options, traps, arrays.
- [POSIX Shell Command Language](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) — POSIX.1-2024 sh; the portable baseline.
- [POSIX utilities index](https://pubs.opengroup.org/onlinepubs/9799919799/idx/utilities.html) — portable flags for `find`, `xargs`, `sed`, `getopts`.
- [Bash POSIX mode differences](https://tiswww.case.edu/php/chet/bash/POSIX) — what changes under `--posix`.
- [Zsh manual](https://zsh.sourceforge.io/Doc/) — splitting, arrays, and options that differ from bash.
- [PowerShell docs](https://learn.microsoft.com/en-us/powershell/) — the Windows-native alternative.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Lint | [ShellCheck](https://github.com/koalaman/shellcheck) | GPL-3.0; every SC code has a wiki page explaining the fix |
| Format | [shfmt](https://github.com/mvdan/sh) | BSD-3-Clause; also parses POSIX/bash/mksh |
| Unit tests | [bats-core](https://github.com/bats-core/bats-core) | MIT; with [bats-assert](https://github.com/bats-core/bats-assert) and [bats-support](https://github.com/bats-core/bats-support) |
| Alternative test framework | [ShellSpec](https://github.com/shellspec/shellspec) | MIT; BDD style, POSIX shells, coverage via kcov; slow release cadence |
| Language server | [bash-language-server](https://github.com/bash-lsp/bash-language-server) | MIT; integrates ShellCheck and shfmt |
| PowerShell lint / test | [PSScriptAnalyzer](https://github.com/PowerShell/PSScriptAnalyzer) / [Pester](https://github.com/pester/Pester) | MIT / Apache-2.0 |
| Pre-commit hooks | [pre-commit](https://pre-commit.com/) | MIT; shellcheck-py and shfmt hooks exist |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for ShellCheck, shfmt, or bats; run them via shell. Avoid generic shell-exec MCP servers.

## Learning (books, courses, guides)
- [Greg's Wiki BashGuide](https://mywiki.wooledge.org/BashGuide), [BashFAQ](https://mywiki.wooledge.org/BashFAQ), [BashPitfalls](https://mywiki.wooledge.org/BashPitfalls) — the canonical correctness references.
- [Why set -e is not reliable (BashFAQ/105)](https://mywiki.wooledge.org/BashFAQ/105) — the errexit exceptions in detail.
- [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html) — structure, naming, when to switch languages.
- *Classic Shell Scripting* (Robbins, Beebe) — portable Unix scripting and tools.

## Quick references and cheat sheets
- [ShellCheck wiki](https://www.shellcheck.net/wiki/) — one page per warning code.
- [Bash Hackers Wiki (archived mirror)](https://bash-hackers.gabe565.com/) — parameter expansion and builtins.
- [explainshell](https://explainshell.com/) — maps each flag to its man page.

## Communities / where experts answer
- [Unix & Linux Stack Exchange](https://unix.stackexchange.com/) — portability and semantics.
- [r/bash](https://www.reddit.com/r/bash/) — script reviews.
