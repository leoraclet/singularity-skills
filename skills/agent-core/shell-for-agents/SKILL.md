---
name: shell-for-agents
description: Running shell commands as an agent without hangs, floods, or misread results — non-interactive environment and flags, bounded output, exit-code traps, background jobs and readiness waits, missing-tool fallbacks, and the fastest command for each common task. Use when executing shell commands, running builds, tests, servers, git, gh, docker, kubectl, or package managers, when a command hangs or prints too much, or when writing shell scripts. Mots-clés FR — ligne de commande, terminal, commande bloquée, script shell, script bash, exécuter une commande, sortie trop volumineuse, code de retour, tâche en arrière-plan, conteneur docker, installation de paquets.
license: MIT
---

# Shell for Agents

The two most expensive agent failures: **a command that waits for input forever**, and **output
that floods the context**. Prevent both by default.

## 1. Never block on a human

Set once per shell session:

```bash
export PAGER=cat GIT_PAGER=cat GH_PAGER=cat MANPAGER=cat SYSTEMD_PAGER= AWS_PAGER= \
       GIT_EDITOR=true EDITOR=true VISUAL=true GIT_TERMINAL_PROMPT=0 GH_PROMPT_DISABLED=1 \
       CI=1 NO_COLOR=1 PYTHONUNBUFFERED=1 DEBIAN_FRONTEND=noninteractive
```

- Close stdin for anything that might prompt: `cmd </dev/null`; `ssh -o BatchMode=yes -o
  ConnectTimeout=5`; `sudo -n`; `apt-get -yq`; `npx --yes`; `terraform -input=false`.
  `sudo` resets the environment, so the exports above don't reach it: `sudo -n env
  DEBIAN_FRONTEND=noninteractive apt-get …`.
- Never run TUIs/editors/pagers/watchers: `vim`, `less`, `top`, `htop`, `watch`, `git add -p`,
  `git rebase -i`, `docker run -it`, `kubectl exec -it`, `npm run dev` in the foreground, test
  runners in watch mode. Use batch forms: `top -bn1 | head -20`, `systemctl status x --no-pager -l`,
  `journalctl --no-pager -n 100`, `vitest run`, `jest --ci`.
- Bound anything that can hang: `timeout -k 5 300 cmd` (exit **124** = timed out, not a test failure).

## 2. Bound the output

- Project server-side before filtering locally: `gh … --json f1,f2 --jq …`, `kubectl -o jsonpath=…`,
  `docker inspect -f '{{…}}'`, `git status --porcelain`, `--quiet`/`-q`, `--stat`.
- Long output → file, then read the tail and grep the first error:
  `cmd > "$SCRATCH/build.log" 2>&1; echo "exit=$?"; tail -40 "$SCRATCH/build.log"`.
- Inspect shape first: `wc -l`, `head -c 2000`, `jq 'keys'`/`jq length`.
- Search with `rg` (fallback `git grep -n`, then `grep -rn`); cap wide lines with
  `--max-columns 200 --max-columns-preview`.

## 3. Read exit codes correctly

| Code | Meaning |
|---|---|
| `rg`/`grep` 1 | No match (not an error; add `\|\| true` in `&&` chains when empty is fine) |
| 124 | `timeout` expired |
| 137 / 143 | Killed by SIGKILL (often OOM) / SIGTERM |
| 141 | SIGPIPE: `cmd \| head` under `pipefail`. Usually harmless |
| `curl` 0 on HTTP 500 | Use `curl -fsS` so HTTP errors fail |
| `jq -e` 1 | Result was null/false: usable as a test |

Always print `exit=$?` (or check it) for commands whose output you'll summarize.

## 4. Background work

- Start detached: `nohup cmd > log 2>&1 </dev/null &` (or the harness's background feature).
  A background job still attached to the tool's stdout can hang the call.
- Wait for readiness, never fixed sleeps:
  `timeout 60 bash -c 'until curl -fsS localhost:8080/health >/dev/null; do sleep 1; done'`;
  `docker compose up -d --wait --wait-timeout 120`; `kubectl wait --for=condition=Ready pod/x --timeout=60s`;
  `gh run watch ID --exit-status`.
- Kill by PID from `pgrep -af name`; `pkill -f pattern` can match your own shell.

## 5. Missing tools

Check with `command -v tool`. Fallbacks: no `jq` → `gh --jq` or `python3 -c 'import json,sys;…'`;
`fd` is `fdfind` on Debian/Ubuntu; no `rg` → `git grep`/`grep -rn`; sysstat tools
(`iostat`, `mpstat`) often absent → `vmstat`, `/proc/pressure/*`. Two different `yq` tools
exist (check `yq --version`; mikefarah v4 syntax is the common one).

## 6. Scripts you write

`set -euo pipefail`; quote every variable; quoted heredocs (`<<'EOF'`) when content must not
expand; `find -print0 | xargs -0`; `jq --arg` instead of string interpolation; run `shellcheck`
(and `bash -n`) before executing. BSD/macOS `sed -i` needs `''`; `perl -pi -e` is portable.
`set -e` is silently off inside functions called from `if`/`&&`/`||` and doesn't see failures
in `$(…)` assigned with `local x=$(…)`: check critical steps explicitly (`cmd || exit 1`).
Past ~100 lines, or once you need data structures, write it in Python instead.

Per-task command reference (search, edit, data, git/gh, processes, network, build/test,
package managers, containers): [references/commands.md](references/commands.md). Open it when
you need the exact form of a command.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

No command waited on input or ran unbounded; every summarized result was read with its exit
code; background jobs were waited on by readiness check and cleaned up by PID.
