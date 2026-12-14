---
name: git-advanced
description: Efficient power use of git — fast work in large repos and monorepos (partial clone, sparse checkout, maintenance), worktrees for parallel work, history surgery (fixup/autosquash, splitting commits, filter-repo), rerere, bisect automation, investigating history, Git LFS, submodules vs subtrees, and commit signing. Use when a repo is slow or huge, working on several branches at once, cleaning up history before a PR, removing a file or secret from history, finding when a bug or line appeared, or managing large files or nested repos. Mots-clés FR — Git avancé, réécriture d'historique, rebase interactif, git bisect, dépôt volumineux, worktree, sous-modules, supprimer un secret de l'historique, fichiers volumineux, retrouver un commit, nettoyer l'historique, signature de commits
license: MIT
---

# Advanced Git

Safety rules (never rewrite shared history, check for uncommitted work first) are in
`git-workflow`; they apply to everything here.

## Large repos: clone and stay fast

```bash
git clone --filter=blob:none URL          # partial clone: full history, blobs fetched on demand (best default for developers)
git backfill --sparse                     # Git 2.49+ (experimental): fetch the skipped blobs in path-grouped batches
git clone --filter=tree:0 URL             # treeless: CI that needs commit history only; poor for dev (log/blame fetch trees one by one)
git clone --depth 1 URL                   # shallow: CI/one-off reads only (breaks log/blame/bisect depth)
git sparse-checkout set --cone dir1 dir2  # check out only some directories (monorepos)
git maintenance start                     # background prefetch, commit-graph, gc (also: scalar register)
git config core.fsmonitor true            # built-in filesystem monitor: fast `git status` (macOS/Windows)
git config core.untrackedCache true
```

`git status` slow → check untracked file count (`.gitignore` build outputs), fsmonitor,
untrackedCache. `git fetch` slow → partial clone, `fetch.writeCommitGraph`, fewer refs.

## Parallel work: worktrees, not stash juggling

```bash
git worktree add ../app-hotfix -b hotfix/123 origin/main   # second checkout, shared object store
git worktree list ; git worktree remove ../app-hotfix
```

One branch can be checked out in only one worktree. Ideal for reviewing a PR or running a
long test suite on one branch while editing another; also for parallel agents (one worktree each).

## History surgery (local or own branch only)

```bash
git commit --fixup=<sha>                          # mark a fix for an earlier commit
GIT_SEQUENCE_EDITOR=true git rebase -i --autosquash origin/main   # fold fixups in, no editor
git config --global rebase.autoSquash true ; git config --global rebase.updateRefs true  # keep stacked branches in sync
git reset --soft HEAD~3 && git commit             # squash last 3 commits into one
git rebase --onto main old-base feature           # move a branch to a new base
git commit --amend --no-edit                      # add staged changes to the last commit
git restore --source=<sha> -- path                # bring one file back from any commit
```

Split a commit: `git rebase -i <sha>^` → mark `edit` → `git reset HEAD^` → stage and commit
in pieces → `git rebase --continue`. Agents without an editor: pass the todo list via
`GIT_SEQUENCE_EDITOR="sed -i 's/^pick <sha>/edit <sha>/'"`.

Newer Git also ships `git history reword|fixup|split|drop <commit>` (experimental): rewrites
without touching the working tree, but refuses merges and any conflict; fall back to `rebase -i`.

**Remove a file or secret from all history** (GitHub's current procedure):
1. **Rotate the secret first**: it is already compromised; forks, clones and caches keep it.
2. In a fresh clone, with filter-repo >= 2.47: `git filter-repo --sensitive-data-removal
   --invert-paths --path secrets.env` (one `--path` per old name/location), or
   `--replace-text ../patterns.txt` for strings. Never `filter-branch` (slow, error-prone).
3. Verify it is gone (`git log --all -- secrets.env`; `git grep -e TOKEN $(git rev-list --all)`),
   then `git push --force --mirror origin`; `refs/pull/*` rejections are expected on GitHub.
4. Ask the host's support to purge PR refs, cached views and server-side objects; contact fork owners.
5. Collaborators re-clone or **rebase** (never merge) old-history branches, or the data comes back.
   Rewritten commits lose their signatures and every later SHA changes.

`git rerere` (`git config rerere.enabled true`) records conflict resolutions and replays them
on repeated rebases of long-lived branches.

## Investigating history

```bash
git log -S'func_name' --oneline           # commits that added/removed the string (pickaxe)
git log -G'regex' --oneline               # commits whose diff matches a regex
git log -L :func_name:src/file.py         # evolution of one function
git log --follow -- path                  # history across renames
git blame -w -C -C -L 40,60 file          # ignore whitespace, detect moved/copied lines
git config blame.ignoreRevsFile .git-blame-ignore-revs   # skip formatting-only commits
git bisect start BAD GOOD && git bisect run ./test.sh    # exit 0 good, 125 skip, other 1-127 bad, ≥128 aborts
git range-diff main@{1} main HEAD          # compare two versions of a rebased branch
git log --oneline main..feature           # commits on feature not on main
git log --remerge-diff -1 <merge>         # what the merge author changed while resolving conflicts
```

## Large files and nested repos

- **Git LFS** for large binaries (media, models, datasets): `git lfs track "*.psd"` and commit
  `.gitattributes` *before* adding the files. Converting existing history: `git lfs migrate
  import --include="*.psd"` (rewrites history). Keep binaries out of plain git; every version
  stays in history forever.
- **Submodules** pin another repo at a commit: `git clone --recurse-submodules`; `git submodule
  update --init --recursive`; easy to forget updates. **Subtree** copies the code in (simpler for
  consumers, harder to push back). Often a package manager dependency is better than either.

## Identity and signing

Sign commits/tags (`git config commit.gpgsign true`; SSH signing: `gpg.format ssh` +
`user.signingkey ~/.ssh/id_ed25519.pub`; set `gpg.ssh.allowedSignersFile` or local
`git log --show-signature` cannot verify) where the repo requires verified commits. Per-directory
identities via `includeIf "gitdir:~/work/"` in `~/.gitconfig`.

## Useful defaults

```bash
git config --global pull.rebase true ; git config --global fetch.prune true
git config --global push.autoSetupRemote true ; git config --global diff.algorithm histogram
git config --global merge.conflictStyle zdiff3 ; git config --global rerere.enabled true
```

Read [references/git-tooling.md](references/git-tooling.md) when setting up a machine or repo
for daily git work: full power config, aliases, hook managers (pre-commit, prek, lefthook), gh
CLI workflows, lazygit/tig/gitui, delta/difftastic, git in VS Code and Zed, `.gitattributes`
for KiCad/FreeCAD/LFS, and SSH signing end to end.

## Git 3.0 changes to plan for

Announced in `git help BreakingChanges` (no release date fixed): new repos default to SHA-256,
reftable refs and `main`; `safe.bareRepository` becomes `explicit` (embedded bare repos refused);
`git whatchanged` is removed (use `git log --raw`). Pass `--object-format`/`-b` explicitly in
scripts that create repos, and check the host supports SHA-256 before pushing such a repo.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`git status` is clean, `git log --oneline` shows the intended history, a backup ref or
`git reflog` entry exists for anything rewritten, and no shared branch was force-pushed
without the owners' agreement.
