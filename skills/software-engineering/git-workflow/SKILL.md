---
name: git-workflow
description: Clean, safe version control practice — atomic commits, good messages, branching, rebasing vs merging, resolving conflicts, recovering lost work, and avoiding destructive operations. Use when committing, preparing a PR, resolving merge conflicts, rewriting history, or recovering from a git mistake. Mots-clés FR — flux de travail Git, commit, message de commit, résolution de conflits, conflit de fusion, rebase, merge, récupérer du travail perdu, annuler un commit, pull request, historique Git, branche, push forcé
license: MIT
---

# Git Workflow

## Commits

- **Atomic**: one logical change per commit, building and passing tests. Separate refactors,
  formatting, and behavior changes.
- Stage deliberately (`git add -p` or explicit paths), never blindly `git add -A`. Check
  `git status` and `git diff --staged` before committing. Look for secrets, build outputs,
  `.env`, large binaries, and unrelated edits.
- Message: imperative subject ≤ 50-72 chars ("Fix race in session cleanup"), blank line, body
  explaining **why** and any non-obvious consequences. Follow the repo's convention
  (Conventional Commits, ticket prefixes) if `git log` shows one.
- Trailers go last, one per line: `Co-authored-by: Name <email>`, `Signed-off-by:` via
  `git commit -s` when the project requires the DCO (check CONTRIBUTING), `Fixes: #123`.

## Branches and PRs

- Branch from the up-to-date default branch; never commit directly to `main`/`master` unless
  that's the repo's workflow.
- Keep PRs small and single-purpose; description says what, why, how verified, and risks.
- Update with `git fetch && git rebase origin/main` (private branch) or merge (shared branch),
  per repo convention.

## Conflicts

1. `git status` to list conflicted files; understand **both** sides' intent before editing:
   `git log --merge -p -- file` shows the commits from each side touching it. Set
   `merge.conflictStyle zdiff3` to see the common base in the markers; re-create markers after a
   bad edit with `git checkout --conflict=zdiff3 -- file`.
2. Resolve to preserve both intents. Don't just pick "ours".
3. Build and test after resolving; conflicts that merge textually can still break semantically.

## Safety rules

- **Never** force-push to shared branches; on your own branch use `--force-with-lease
  --force-if-includes` (lease alone is defeated by a background fetch that moved the
  remote-tracking ref).
- Before `reset --hard`, `clean -fd`, `checkout -- .`, `branch -D`, `rebase`, or `filter-repo`:
  check `git status`/`git stash list` for uncommitted work and confirm it's disposable.
- Don't rewrite published history. Don't amend commits others have pulled.
- Don't skip hooks (`--no-verify`) to get past a failure; fix the failure.
- A committed secret is compromised: **rotate it** first, then purge history.

## Recovery

| Lost | Recover with |
|---|---|
| Commit after bad reset/rebase | `git reflog` → `git branch rescue <sha>`; right after, `ORIG_HEAD` holds the old tip |
| Uncommitted edits after `reset --hard` | Not in reflog. Only content that was staged survives: `git fsck --lost-found` → `.git/lost-found/other/` |
| Dropped stash | `git fsck --lost-found` (dangling commits) |
| Bad merge (local) | `git merge --abort` / `git rebase --abort` |
| Bad pushed commit | `git revert <sha>` (don't rewrite shared history) |
| Find the breaking commit | `git bisect start; git bisect bad; git bisect good <sha>; git bisect run <test>` |

Large repos, worktrees, history surgery, LFS: `git-advanced`. Branching model, merge strategy,
versioning scheme: `branching-and-versioning`. Daily tooling (config defaults, hooks, gh, lazygit,
delta, editor git panels): `git-advanced` references/git-tooling.md.

## Useful inspection

`git log --oneline --graph -20` · `git blame -w -C <file>` (ignore whitespace, detect moves) ·
`git log -S'symbol' --oneline` (when a string appeared/disappeared) · `git diff A...B` (changes
on B since branching).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each commit is one logical change with a message that says why, the branch is rebased or merged
cleanly onto its target, tests pass on the final commit, and nothing was force-pushed to a
shared branch.
