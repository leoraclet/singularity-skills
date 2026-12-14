---
name: shell-scripting
description: Writing maintainable, safe Bash and POSIX sh scripts — when to use shell versus Python, strict mode and its set -e caveats, quoting, arrays, test brackets, traps and cleanup, mktemp, getopts argument parsing, safe filename handling with find -print0 and xargs -0, portability across POSIX sh, bash, zsh and macOS, ShellCheck, shfmt, bats-core tests, and security traps such as eval, injection, and curl piped to bash. Use when writing, reviewing, refactoring, or testing a .sh or .bash script, a CLI wrapper, install script, CI step, cron job, Makefile or justfile recipe, or debugging quoting, word splitting, or exit-status bugs in shell code. Mots-clés FR — script shell, script Bash, scripting, ligne de commande, tâche cron, script d'installation, guillemets, gestion des arguments, portabilité, débogage de script, ShellCheck, sécurité des scripts, automatisation
license: MIT
---

# Shell Scripting

Follow the repo's existing shell dialect, style, and tooling first. This skill is about
**authoring** scripts; for running commands as an agent (pagers, hangs, output limits) see
`shell-for-agents`.

## Shell or something else?

Use shell for glue: running programs in sequence, wiring pipes, setting up environments, short
CI and install steps. Switch to Python (`python-engineering`) or Go (`go-engineering`) when the
script needs any of: more than ~100 lines (Google Shell Style Guide), data structures beyond flat arrays, JSON/YAML logic
beyond one `jq`/`yq` call, floating-point math, real error recovery, Windows support, or unit
tests of internal logic. Windows-native automation: PowerShell 7 (`pwsh`) with
`Set-StrictMode -Version Latest`, `$ErrorActionPreference = 'Stop'`, PSScriptAnalyzer, Pester.

## Default skeleton (bash)

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
shopt -s inherit_errexit nullglob   # bash 4.4+; drop on macOS /bin/bash 3.2

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"; readonly SCRIPT_DIR
log() { printf '%s %s\n' "$(date +%H:%M:%S)" "$*" >&2; }   # messages to stderr, data to stdout
die() { log "error: $*"; exit 1; }

main() {
  tmp="$(mktemp -d)"   # global, not local: the EXIT trap runs after main returns
  trap 'rm -rf -- "$tmp"' EXIT
  trap 'log "failed at line $LINENO: $BASH_COMMAND"' ERR
  # ...
}
main "$@"
```

- One `main "$@"` at the bottom, so a partial download never runs half a script.
- Exit codes: 0 success, 1 failure, 2 usage error. Print usage to stderr on bad args.
- Make the script idempotent where possible (`mkdir -p`, `ln -sfn`, check before create).

## Strict mode is not a safety net

| `set -e` / `-u` / `pipefail` trap | Fix |
|---|---|
| `-e` is ignored inside functions called from `if`, `&&`, `\|\|`, `!` | Check status explicitly: `if ! out="$(f)"; then die ...; fi` |
| `local x="$(cmd)"` hides cmd's failure (status of `local`) | Declare then assign: `local x; x="$(cmd)"` |
| `$(...)` does not inherit `-e` | `shopt -s inherit_errexit` (bash 4.4+) |
| `((i++))` returns 1 when `i` was 0, killing the script | `i=$((i + 1))` |
| `grep` with no match exits 1 | `grep ... \|\| true`, or test with `if grep -q` |
| `cmd \| head` exits 141 (SIGPIPE) under `pipefail` | Accept 141 for that pipe, or avoid early-closing readers |
| `-u` on empty array `"${a[@]}"` errors in bash < 4.4 | `${a[@]+"${a[@]}"}` |
| `-u` on optional env vars | `${VAR:-default}`; required: `${VAR:?VAR must be set}` |

## Quoting, arrays, tests

- Quote every expansion: `"$var"`, `"$@"`, `"$(cmd)"`. Unquoted is only for intentional
  splitting/globbing, with a comment.
- Guard destructive paths: `rm -rf -- "${dir:?}/"*`. End options with `--` before user data.
- `printf '%s\n' "$x"`, not `echo "$x"` (echo mangles `-n`, `-e`, backslashes).
- Build commands as arrays, never as strings: `args=(--out "$f"); [[ -n $v ]] && args+=(-v);
  tool "${args[@]}"`.
- Read lines: `while IFS= read -r line; do ...; done < file`; into an array:
  `mapfile -t lines < <(cmd)` (bash 4+). Pipe into `while` runs in a subshell: variables set
  there are lost; use `< <(cmd)`.
- In bash use `[[ ... ]]` (no word splitting, `==` globs, `=~` regex with the pattern
  unquoted or in a variable); `(( ... ))` for integer math. In POSIX sh only `[ ... ]` with
  quoted operands and `=`.

## Filenames (any byte except NUL and `/`)

- Iterate with globs, never `ls` output: `for f in ./*.log; do` (with `nullglob`, or check
  `[[ -e $f ]]`). The `./` prefix protects names starting with `-`.
- Recursive: `find . -name '*.log' -print0 | xargs -0 -r rm --` or
  `while IFS= read -r -d '' f; do ...; done < <(find . -type f -print0)`.
- `xargs` without `-0` splits on spaces and quotes; `-r` (GNU) skips empty input.

## Argument parsing

Short options: `getopts` (POSIX). Long options: a `while (($#)); do case $1 in ...` loop
with `shift`. Reject unknown flags with exit 2.

```bash
while getopts ':o:vh' opt; do
  case $opt in
    o) out=$OPTARG ;; v) verbose=1 ;; h) usage; exit 0 ;;
    :) die "-$OPTARG needs a value" ;; \?) usage >&2; exit 2 ;;
  esac
done; shift $((OPTIND - 1))
```

## Portability

| Target | Rules |
|---|---|
| `#!/bin/sh` (dash on Debian/Ubuntu, busybox ash, FreeBSD sh) | No arrays, `[[`, `local` is common but not POSIX, no `$'..'`, no `{1..5}`, no `function` keyword. `pipefail` is POSIX.1-2024 but missing in older shells: `(set -o pipefail) 2>/dev/null && set -o pipefail`. Check with `shellcheck -s sh`; run under `dash` |
| macOS `/bin/bash` | Bash 3.2: no `mapfile`, assoc arrays, `${x,,}`, `inherit_errexit`. Require Homebrew bash via `#!/usr/bin/env bash` or stay 3.2-safe |
| zsh (macOS login shell) | Unquoted `$var` does not word-split, arrays are 1-indexed. Do not source bash scripts into zsh; give scripts a bash shebang |
| GNU vs BSD tools | `sed -i ''` vs `sed -i`, `date -d` vs `date -j`, `readlink -f`, `stat` flags differ. Prefer POSIX flags, `perl -pi -e`, or test on both in CI |

## Security traps

| Trap | Fix |
|---|---|
| `eval "$x"`, `bash -c "cmd $x"`, `ssh host "cmd $x"` with outside data | Arrays; pass data as arguments: `sh -c 'cmd "$1"' _ "$x"`; `printf '%q'` for ssh |
| Building JSON/SQL/URLs with string interpolation | `jq -n --arg k "$v"`, parameterized clients, `curl --data-urlencode` |
| `curl ... \| bash` | Download to a file, verify checksum/signature, read it, then run |
| Secrets in argv (visible in `ps`, `/proc`) or under `set -x` | Pass via env/stdin/file with `umask 077`; `set +x` around secrets |
| Predictable temp paths (`/tmp/foo.$$`) | `mktemp` / `mktemp -d` plus `trap ... EXIT` |
| Relying on caller's `PATH`/`IFS`/`cd` in cron, sudo, CI | Set `PATH` explicitly; `cd` with `\|\| exit`; use absolute paths |
| Unvalidated input as option (`rm $user_arg`) | `--` separator, whitelist with `case` or `[[ $x =~ ^[a-z0-9_-]+$ ]]` |

Deeper review of injection: `secure-code-review`.

## Lint, format, test

```bash
shellcheck -x script.sh          # fix, or disable per line with a reason: # shellcheck disable=SC2086 # intentional split
shfmt -i 2 -ci -d .              # -w to rewrite; respects .editorconfig
bash -n script.sh                # syntax only
bats test/                       # bats-core; add bats-support + bats-assert
```

- Test behavior through the CLI: exit status, stdout, stderr, files created. Keep logic in
  functions and `source` the script in bats with a guard:
  `[[ ${BASH_SOURCE[0]} == "$0" ]] && main "$@"`.
- Stub external commands by prepending a temp dir of fake executables to `PATH`.
- Run ShellCheck and bats in CI (`ci-cd-pipelines`); test on every target shell/OS you claim.

Libraries and frameworks by domain (CLI tools, task runners, testing, argument parsing, alternatives): [references/ecosystem.md](references/ecosystem.md).

PowerShell scripts and Windows/WSL2 administration: see `windows-powershell`.

For regex flavors in grep/sed/rg and ReDoS-safe patterns, see `regular-expressions`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`shellcheck` reports nothing (or only justified, commented disables), `shfmt -d` shows no
diff, `bats` tests pass on each target shell/OS, the script exits non-zero on failure with a
message on stderr, temp files are cleaned by a trap, and no outside input reaches `eval`,
`sh -c` strings, or unquoted expansions.
