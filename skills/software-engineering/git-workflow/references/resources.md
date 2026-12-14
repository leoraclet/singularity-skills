# Git Workflow: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Git reference manual](https://git-scm.com/docs) — per-command docs (`add -p`, `rebase`, `reflog`, `revert`, `bisect`).
- [Pro Git book](https://git-scm.com/book/en/v2) — free; branching, rebasing, undoing things, recovery.
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) — commit message convention used by many repos.
- [git-push docs](https://git-scm.com/docs/git-push) — `--force-with-lease` and `--force-if-includes` semantics.
- [git-interpret-trailers](https://git-scm.com/docs/git-interpret-trailers) and [Developer Certificate of Origin](https://developercertificate.org/) — commit trailers and what `Signed-off-by` certifies.
- [GitHub Docs: pull requests](https://docs.github.com/en/pull-requests) — PR flow, reviews, resolving conflicts in the UI.
- [GitLab Docs: merge requests](https://docs.gitlab.com/user/project/merge_requests/) — GitLab equivalent.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| PRs from the terminal | [GitHub CLI](https://cli.github.com/manual/), [glab](https://gitlab.com/gitlab-org/cli) | MIT |
| Staging hunks visually | [lazygit](https://github.com/jesseduffield/lazygit), [tig](https://jonas.github.io/tig/) | MIT / GPL-2.0 |
| Readable diffs | [delta](https://github.com/dandavison/delta) | MIT |
| Conflict resolution | `git mergetool` with [Meld](https://meldmerge.org/) or [KDiff3](https://invent.kde.org/sdk/kdiff3) | GPL-2.0 |
| Stop secrets before commit | [gitleaks](https://github.com/gitleaks/gitleaks) via [pre-commit](https://pre-commit.com/) | MIT |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| PRs, issues, reviews, checks | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`, `--toolsets`; remote or local |
| GitLab MRs, issues, pipelines | [GitLab MCP server](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_server/) | Official (GitLab), remote; needs GitLab Duo, mostly Premium/Ultimate (paid) |
| Local status, diff, commit | [git](https://github.com/modelcontextprotocol/servers/tree/main/src/git) | Reference server (modelcontextprotocol); plain `git` is usually simpler |

## Learning (books, courses, guides)
- [How to Write a Git Commit Message (cbeams)](https://cbea.ms/git-commit/) — the seven rules for subjects and bodies.
- [Learn Git Branching](https://learngitbranching.js.org/) — interactive visual practice for rebase, cherry-pick, reset.
- [Atlassian Git tutorials: merging vs rebasing](https://www.atlassian.com/git/tutorials/merging-vs-rebasing) — when each is appropriate.
- [GitHub Skills](https://skills.github.com/) — free hands-on courses on PRs and conflicts.

## Quick references and cheat sheets
- [Oh Shit, Git!?!](https://ohshitgit.com/) — fixes for common mistakes.
- [GitHub Git cheat sheet](https://education.github.com/git-cheat-sheet-education.pdf) — one-page command list.
- [git-reflog docs](https://git-scm.com/docs/git-reflog) — recovering "lost" commits.

## Communities / where experts answer
- [Stack Overflow [git] tag](https://stackoverflow.com/questions/tagged/git) — most recovery questions already answered.
