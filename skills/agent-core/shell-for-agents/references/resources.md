# Shell for Agents: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

Exact command forms per task (search, git/gh, processes, containers, package managers) are in
[commands.md](commands.md); this file lists docs, tools, and learning material only.

## Official docs and standards
- [GNU Bash manual](https://www.gnu.org/software/bash/manual/) — authoritative reference for expansion, redirection, set options, traps.
- [POSIX Shell Command Language](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) — portable sh behavior (dash, busybox, macOS sh).
- [GNU Coreutils manual](https://www.gnu.org/software/coreutils/manual/) — exact flags for timeout, head, sort, xargs-adjacent tools.
- [jq manual](https://jqlang.org/manual/) — filters, `--arg`, `-e` exit status.
- [GitHub CLI manual](https://cli.github.com/manual/) — `--json`/`--jq` projections, non-interactive use.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Lint scripts | [ShellCheck](https://www.shellcheck.net/) | GPL-3.0; catches quoting and exit-code bugs |
| Format scripts | [shfmt](https://github.com/mvdan/sh) | BSD-3-Clause; consistent formatting |
| Test scripts | [Bats-core](https://github.com/bats-core/bats-core) | MIT; unit tests for shell |
| Benchmark commands | [hyperfine](https://github.com/sharkdp/hyperfine) | MIT/Apache-2.0; warmups and statistics |
| Explain a command | [explainshell](https://explainshell.com/) | GPL-3.0; maps each flag to its man page |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None needed; use the built-in shell tool. Avoid generic shell-exec MCP servers: they duplicate the shell with less visible permissions.

## Learning (books, courses, guides)
- [MIT Missing Semester](https://missing.csail.mit.edu/) — shell, scripting, data wrangling, job control.
- [Greg's Wiki BashFAQ](https://mywiki.wooledge.org/BashFAQ) and [BashPitfalls](https://mywiki.wooledge.org/BashPitfalls) — the canonical answers to quoting, loops, and error handling.
- [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html) — when to stop using shell, structure, quoting rules.
- [The Art of Command Line](https://github.com/jlevy/the-art-of-command-line) — dense one-page tour of everyday CLI fluency (stable, low activity).
- [Data Science at the Command Line](https://dsatcl.jeroenjanssens.com/) — free book on filtering and transforming data in pipelines.
- [BashFAQ/105: why set -e is unreliable](https://mywiki.wooledge.org/BashFAQ/105) — contexts where errexit is ignored.
- [sudoers manual](https://www.sudo.ws/docs/man/sudoers.man/) — `env_reset`: why exported variables do not reach sudo commands.

## Quick references and cheat sheets
- [tldr pages](https://tldr.sh/) — example-first summaries of common commands.
- [Bash Hackers Wiki (archived mirror)](https://bash-hackers.gabe565.com/) — deep reference on parameter expansion and builtins.

## Communities / where experts answer
- [Unix & Linux Stack Exchange](https://unix.stackexchange.com/) — portability and shell semantics.
- [#bash on Libera.Chat](https://libera.chat/) — home of the wooledge wiki maintainers.
