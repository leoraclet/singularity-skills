# Shell Scripting: ecosystem

Tools to call from scripts and tools that replace scripts. Default to what the target machines
already have (POSIX utilities, GNU coreutils, curl); add a dependency only when the script's
users will have it installed, and check with `command -v` at the top of the script.

## Contents
- [Core modern CLI tools](#core-modern-cli-tools)
- [Structured data](#structured-data)
- [Interactive prompts and UI](#interactive-prompts-and-ui)
- [Task runners](#task-runners)
- [Argument parsing](#argument-parsing)
- [Networking and HTTP](#networking-and-http)
- [Parallelism, watching, environment](#parallelism-watching-environment)
- [Testing and quality](#testing-and-quality)
- [Scripting alternatives](#scripting-alternatives)

## Core modern CLI tools

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Search file contents | [ripgrep](https://github.com/BurntSushi/ripgrep) (`rg`) | `grep -rn`, `git grep` | MIT/Unlicense; respects .gitignore. Exit 1 = no match. Not on stock systems: fall back to grep in portable scripts |
| Find files | `find` (POSIX) | [fd](https://github.com/sharkdp/fd) | fd MIT/Apache-2.0, binary is `fdfind` on Debian/Ubuntu; use `find -print0` in portable scripts |
| Text transforms | `sed`, `awk` | `perl -pi -e`, [sd](https://github.com/chmln/sd) | awk is POSIX and covers most column work; perl for portable in-place edits |
| Benchmark commands | [hyperfine](https://github.com/sharkdp/hyperfine) | `time` | MIT/Apache-2.0 |

## Structured data

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| JSON | [jq](https://github.com/jqlang/jq) | [jaq](https://github.com/01mf02/jaq), [gojq](https://github.com/itchyny/gojq) | MIT; `--arg`/`--argjson` for safe input, `-e` for exit status, `-r` for raw strings |
| YAML / TOML / XML | [yq (mikefarah)](https://github.com/mikefarah/yq) | python-yq (kislyuk, jq wrapper) | MIT; two different `yq` tools exist with different syntax: check `yq --version` |
| CSV / TSV | [Miller](https://github.com/johnkerl/miller) (`mlr`) | [qsv](https://github.com/dathere/qsv), `awk -F,` | BSD-2-Clause; awk breaks on quoted commas |
| SQL over files | [DuckDB CLI](https://duckdb.org/) | sqlite3 | MIT; query CSV/Parquet/JSON directly |

More than a few lines of jq logic means the script should be Python.

## Interactive prompts and UI

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Fuzzy picker | [fzf](https://github.com/junegunn/fzf) | [skim](https://github.com/skim-rs/skim) | MIT; read from stdin, output selection on stdout |
| Styled prompts, spinners, confirm | [gum](https://github.com/charmbracelet/gum) | `read -rp`, `select`, whiptail/dialog | MIT; always provide a non-interactive path (flags, env, `[[ -t 0 ]]` check) for CI |

Never prompt when stdin is not a terminal; fail with a message naming the flag to pass instead.

## Task runners

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Project command menu | [just](https://github.com/casey/just) | [Task](https://github.com/go-task/task) (YAML), `make` | just CC0; no file-timestamp semantics, recipes run in sh/bash, `set shell := ["bash", "-euo", "pipefail", "-c"]` |
| Build with file dependencies | GNU `make` | Task (with `sources`/`generates`) | Every recipe line is a new shell: use `.ONESHELL:` or `&&`; mark `.PHONY` targets; tabs required |
| Polyglot tool versions + tasks | [mise](https://github.com/jdx/mise) | asdf | MIT; pins tool versions per directory and runs tasks |

Follow the repo's existing runner; do not add one for two commands.

## Argument parsing

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Short flags | `getopts` builtin | | POSIX, no dependency |
| Long flags | `while (($#)); case $1 in` loop | GNU `getopt` (util-linux only, not macOS) | Hand-rolled loop is portable and readable |
| Many subcommands | [bashly](https://github.com/bashly-framework/bashly) | [argbash](https://github.com/matejak/argbash) | bashly MIT, generates a single bash script from YAML. Past this size, prefer Python (Typer/Click) or Go (cobra) |

## Networking and HTTP

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP requests | [curl](https://curl.se/) `-fsSL --retry 3` | wget, [xh](https://github.com/ducaale/xh), HTTPie | curl MIT-style; `-f` fails on HTTP errors, `--data-urlencode`, `-w '%{http_code}'` |
| Download and verify | `curl -fsSLo f URL && sha256sum -c` | `gpg --verify`, [minisign](https://github.com/jedisct1/minisign), cosign | Never pipe a download into a shell |
| Remote commands | `ssh -o BatchMode=yes` | Ansible (`infrastructure-as-code`) | Quote remote args with `printf '%q'`; past a few hosts use Ansible |

## Parallelism, watching, environment

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Parallel jobs | `xargs -0 -P "$(nproc)" -n1` | [GNU parallel](https://www.gnu.org/software/parallel/), `wait -n` loop (bash 4.3+) | parallel GPL-3.0, better output grouping and retries |
| Rerun on file change | [watchexec](https://github.com/watchexec/watchexec) | [entr](https://github.com/eradman/entr), inotifywait | Apache-2.0 / ISC |
| Per-directory env | [direnv](https://github.com/direnv/direnv) | mise env | MIT; keep secrets out of committed `.envrc` |
| Locking (one instance) | `flock` (util-linux) | `mkdir` lock dir (portable) | `exec 9>"$lock"; flock -n 9 \|\| die "already running"` |

## Testing and quality

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Unit / CLI tests | [bats-core](https://github.com/bats-core/bats-core) + bats-assert/support | [ShellSpec](https://github.com/shellspec/shellspec), shunit2 | MIT; ShellSpec for POSIX sh targets and mocking |
| Coverage | [kcov](https://github.com/SimonKagstrom/kcov) | ShellSpec `--kcov` | GPL-2.0; Linux only in practice |
| Lint / format | ShellCheck / shfmt | | See resources.md |
| Test across shells/OS | CI matrix (ubuntu + macos), `dash` for sh | Docker images (alpine for busybox) | `ci-cd-pipelines`, `containers-kubernetes` |

## Scripting alternatives

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Script outgrew bash | Python + uv inline script metadata (`uv run --script`) | Go single binary | `python-engineering`, `go-engineering`; PEP 723 lets one file declare its deps |
| JS/TS team glue | [zx](https://github.com/google/zx) | Bun Shell, Deno | Apache-2.0; auto-escapes interpolated values |
| Structured-data shell | [Nushell](https://github.com/nushell/nushell) | [Oils / YSH](https://github.com/oils-for-unix/oils), PowerShell | MIT; pipelines of typed tables. Oils runs most bash with stricter modes |
| Interactive shell (not scripts) | zsh / [fish](https://github.com/fish-shell/fish-shell) | | fish syntax is not POSIX; keep scripts in bash/sh with a shebang |
| Windows automation | PowerShell 7 (`pwsh`) | Python | MIT; object pipeline, cross-platform |
