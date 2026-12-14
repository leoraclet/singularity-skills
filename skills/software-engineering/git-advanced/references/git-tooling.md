# Git tooling: config, hooks, gh, TUIs, diffs, editors, attributes, signing

Checked against Git 2.56 (latest Nov 2026), gh 2.10x, lefthook 2.x. Run `git --version`; a key
newer than your Git is silently ignored, so check `git help config` for each one.

## Contents
- Power config (`~/.gitconfig`)
- Aliases
- Hooks: pre-commit, prek, lefthook
- gh CLI workflows
- Terminal UIs: lazygit, tig, gitui
- Better diffs: delta, difftastic
- Git in VS Code and Zed
- .gitattributes for binaries, EDA and CAD
- SSH commit signing

## Power config

```bash
git config --global init.defaultBranch main
git config --global pull.rebase true          # never create merge commits by pulling
git config --global rebase.autoStash true     # stash dirty tree around rebase, re-apply after
git config --global merge.autoStash true
git config --global rebase.autoSquash true    # fixup!/squash! commits fold in on rebase -i
git config --global rebase.updateRefs true    # move stacked branch refs during rebase
git config --global rerere.enabled true       # replay recorded conflict resolutions
git config --global rerere.autoUpdate true    # stage rerere-resolved files (review before commit)
git config --global push.autoSetupRemote true # first push of a new branch sets upstream
git config --global push.followTags true      # push annotated tags reachable from pushed commits
git config --global fetch.prune true ; git config --global fetch.pruneTags true
git config --global diff.algorithm histogram  # better hunks on moved/reordered code
git config --global diff.colorMoved plain     # moved lines shown differently from edits
git config --global merge.conflictStyle zdiff3 # base section in conflict markers
git config --global commit.verbose true       # show the diff in the commit message editor
git config --global branch.sort -committerdate ; git config --global tag.sort version:refname
git config --global help.autocorrect prompt
```

Per repo, for big trees (see the SKILL.md large-repo section): `git config core.fsmonitor true`
(built-in daemon on Windows and macOS only; on Linux and WSL it needs a hook such as Watchman)
plus `core.untrackedCache true`. `git maintenance start` registers the repo and schedules
hourly prefetch and daily incremental repack via cron, systemd timers, launchd or Task
Scheduler; in WSL without systemd or cron the schedule never runs, so check
`git maintenance run --task=prefetch` manually or enable systemd in `/etc/wsl.conf`.

Separate work and personal identity (also selects the signing key):

```ini
[includeIf "gitdir:~/work/"]
    path = ~/.config/git/work.gitconfig
```

## Aliases

```ini
[alias]
    st = status -sb
    lg = log --graph --oneline --decorate -30
    last = log -1 --stat
    recent = branch --sort=-committerdate --format='%(committerdate:relative)%09%(refname:short)'
    pushf = push --force-with-lease --force-if-includes
    undo = reset --soft HEAD~1
    fixup = "!f() { git commit --fixup=\"$1\" && GIT_SEQUENCE_EDITOR=true git rebase -i --autosquash \"$1~1\"; }; f"
    dft = -c diff.external=difft diff
```

`!` aliases run in the repo root through the shell; quote `$1`. Keep destructive aliases out:
a short name for `reset --hard` gets typed by accident.

## Hooks: pre-commit, prek, lefthook

Hooks in `.git/hooks` are not versioned. Use a manager whose config is committed, and treat it
as executing code from the repo (review before `install`).

| Manager | Config | Pick when |
|---|---|---|
| [pre-commit](https://pre-commit.com/) | `.pre-commit-config.yaml` | Python-centric or mixed repos; huge hook catalog with pinned `rev`s |
| [prek](https://github.com/j178/prek) | same `.pre-commit-config.yaml` | drop-in faster pre-commit reimplementation (Rust); check compatibility notes |
| [lefthook](https://lefthook.dev/) | `lefthook.yml` | JS/Go/polyglot; parallel jobs, single binary, no Python |

```bash
pre-commit install && pre-commit run --all-files   # CI: same command, fails on any change
pre-commit autoupdate                              # bump pinned hook revisions (review the diff)
```

```yaml
# lefthook.yml
pre-commit:
  parallel: true
  jobs:
    - name: format
      glob: "*.{c,h,cpp}"
      run: clang-format -i {staged_files}
      stage_fixed: true     # re-stage files the formatter changed
```

Rules: hooks must be fast (staged files only; full suites go to pre-push or CI), CI runs the same
hooks so `--no-verify` cannot hide failures, and `core.hooksPath` set by another tool silently
disables a manager (check `git config core.hooksPath`).

## gh CLI workflows

```bash
gh repo clone owner/repo -- --filter=blob:none   # extra args go to git clone
gh issue develop 42 --checkout                   # branch linked to the issue
gh pr create --fill --draft                      # title/body from commits
gh pr checkout 123 ; gh pr diff 123 ; gh pr view --web
gh pr checks --watch                             # block until CI finishes
gh run view --log-failed ; gh run rerun --failed # read only failing logs, rerun failed jobs
gh pr merge --auto --squash --delete-branch      # merge when required checks pass
gh release create v1.2.0 --generate-notes
gh api repos/{owner}/{repo}/pulls --paginate --jq '.[].title'   # {owner}/{repo} fill from the current repo
gh extension install dlvhdr/gh-dash              # TUI dashboard of PRs and issues
```

`gh auth status` first; `gh auth setup-git` makes gh the HTTPS credential helper (useful in WSL
instead of copying tokens).

## Terminal UIs

| Tool | Best at |
|---|---|
| [lazygit](https://github.com/jesseduffield/lazygit) | Staging lines and hunks, interactive rebase by keys (squash, fixup, reorder, drop), cherry-pick across branches, custom commands |
| [tig](https://jonas.github.io/tig/) | Fast log, blame and tree browsing in huge repos; `tig blame file`, `tig --all` |
| [gitui](https://github.com/gitui-org/gitui) | Very fast status/staging in large repos; fewer rewrite features |

All three use your git config (pager, signing, hooks). In lazygit set `git.paging.pager` to delta
for highlighted diffs.

## Better diffs

```bash
# delta: syntax-highlighted pager for diff, log -p, show, blame, and add -p
git config --global core.pager delta
git config --global interactive.diffFilter "delta --color-only"
git config --global delta.navigate true          # n/N jump between files
# difftastic: structural (AST) diff, ignores reformatting; opt in per command
git config --global difftool.difftastic.cmd 'difft "$LOCAL" "$REMOTE"'
git config --global difftool.prompt false ; git config --global pager.difftool true
git difftool --tool=difftastic HEAD~1 ; git dft    # alias above
```

Keep `diff.external` out of global config: patches, `git apply` workflows and some tools expect
plain unified diffs. Word-level for prose (LaTeX, Markdown): `git diff --word-diff=color`.

## Git in VS Code and Zed

- **VS Code** built-in Source Control: stage selected lines (select, then "Stage Selected
  Ranges"), 3-way merge editor for conflicts, Timeline view per file, inline blame
  (`git.blame.editorDecoration.enabled`), and the Graph in the Source Control view. Set
  `git config --global core.editor "code --wait"` and use `code --wait --merge` as a mergetool.
- **GitLens** adds rich blame, file and line history, worktree and stash views, and the commit
  graph; the visual rebase editor works as `sequence.editor`. Some views are Pro (paid).
- **Zed** git panel (`Ctrl+Shift+G`): stage per hunk in the Project Diff multibuffer, commit
  (with optional AI commit message), inline blame, file history, stash picker, conflict resolve
  buttons, branch mode (changes since a base branch), Git Graph, worktrees. `zed --wait` as
  `core.editor`. Editor setup itself: `vscode-and-zed`.

## .gitattributes for binaries, EDA and CAD

Commit `.gitattributes` and run `git lfs install` **before** adding the files; later fixes need
`git lfs migrate` (history rewrite).

```gitattributes
* text=auto
*.sh   text eol=lf
*.bat  text eol=crlf
# KiCad: text S-expressions, diffable, but an auto-merged board or schematic can be
# syntactically valid and electrically wrong -> take one side and redo the change in KiCad
*.kicad_pcb  text eol=lf merge=binary
*.kicad_sch  text eol=lf merge=binary
*.kicad_sym  text eol=lf
*.kicad_mod  text eol=lf
*.kicad_pro  text eol=lf
# Large or binary CAD/EDA assets -> LFS; lockable = read-only until `git lfs lock`
*.FCStd  filter=lfs diff=lfs merge=lfs -text lockable
*.step   filter=lfs diff=lfs merge=lfs -text
*.stp    filter=lfs diff=lfs merge=lfs -text
*.stl    filter=lfs diff=lfs merge=lfs -text
*.wrl    filter=lfs diff=lfs merge=lfs -text
*.pdf    filter=lfs diff=lfs merge=lfs -text
# Generated fabrication outputs: hide from diffs and language stats
gerbers/** linguist-generated=true -diff
```

```gitignore
# KiCad: local UI state, backups, caches, locks
*.kicad_prl
*-backups/
fp-info-cache
*.lck
_autosave-*
# FreeCAD backups
*.FCBak
*.FCStd1
```

- FreeCAD `.FCStd` is a zip: no textual diff or merge. Use `git lfs lock` on shared files, and
  `freecad` for scripted exports when you need reviewable diffs.
- KiCad visual review: export plots with `kicad-cli` in CI for each commit (see `kicad`).
- LFS storage and bandwidth are quota-limited per host plan; check before tracking big archives.

## SSH commit signing

```bash
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git config --global commit.gpgsign true ; git config --global tag.gpgsign true
git config --global gpg.ssh.allowedSignersFile ~/.config/git/allowed_signers
echo "you@example.com namespaces=\"git\" $(cat ~/.ssh/id_ed25519.pub)" >> ~/.config/git/allowed_signers
git log --show-signature -1        # "Good git signature" = local verification works
```

Upload the same public key on the host as a **signing** key (separate from the authentication
key entry on GitHub). The key can live in an agent (1Password, Windows OpenSSH agent): point
`user.signingkey` at the public key and, if needed, `gpg.ssh.program` at the agent's signer.
Rebases and filter-repo strip signatures: re-sign with `git rebase --exec 'git commit --amend
--no-edit -S' base`.
