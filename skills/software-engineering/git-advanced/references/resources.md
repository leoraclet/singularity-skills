# Advanced Git: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Git reference manual](https://git-scm.com/docs) — authoritative per-command docs (`rebase`, `worktree`, `sparse-checkout`, `bisect`, `maintenance`).
- [Pro Git book](https://git-scm.com/book/en/v2) — free; internals, rewriting history, submodules, subtree merging.
- [partial clone](https://git-scm.com/docs/partial-clone) and [scalar](https://git-scm.com/docs/scalar) — large-repo performance features.
- [gitattributes](https://git-scm.com/docs/gitattributes) — LFS filters, diff/merge drivers, line endings.
- [BreakingChanges](https://git-scm.com/docs/BreakingChanges) — planned Git 3.0 defaults (SHA-256, reftable, `main`) and removals.
- [git backfill](https://git-scm.com/docs/git-backfill) and [git history](https://git-scm.com/docs/git-history) — batch blob download for partial clones; experimental non-interactive rewrites.
- [Git release notes](https://github.com/git/git/tree/master/Documentation/RelNotes) — when a flag or config appeared.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Remove files/secrets from history | [git filter-repo](https://github.com/newren/git-filter-repo) | MIT-style; replaces `filter-branch` |
| Remove large blobs (simple cases) | [BFG Repo-Cleaner](https://rtyley.github.io/bfg-repo-cleaner/) | GPL-3.0; filter-repo is preferred and more flexible |
| Large files | [Git LFS](https://git-lfs.com/) | MIT |
| Find secrets to purge | [gitleaks](https://github.com/gitleaks/gitleaks), [TruffleHog](https://github.com/trufflesecurity/trufflehog) | MIT / AGPL-3.0 |
| Auto-fixup into the right commit | [git-absorb](https://github.com/tummychow/git-absorb) | BSD-3 |
| Stacked branches, undo | [git-branchless](https://github.com/arxanas/git-branchless) | Apache-2.0/MIT |
| Git-compatible alternative CLI | [Jujutsu (jj)](https://jj-vcs.github.io/jj/latest/) | Apache-2.0; first-class rewriting and undo on top of git repos |
| Interactive history browsing | [tig](https://jonas.github.io/tig/), [lazygit](https://github.com/jesseduffield/lazygit) | GPL-2.0 / MIT |
| Syntax-aware diffs | [difftastic](https://difftastic.wilfred.me.uk/), [delta](https://github.com/dandavison/delta) | MIT |
| Hook managers | [pre-commit](https://pre-commit.com/), [prek](https://github.com/j178/prek), [lefthook](https://lefthook.dev/) | MIT; committed hook config, run the same in CI |
| GitHub from the terminal | [gh CLI](https://cli.github.com/manual/) | MIT; PRs, checks, runs, releases, `gh api` |
| Fast TUI staging | [gitui](https://github.com/gitui-org/gitui) | MIT |
| Git in editors | [GitLens](https://help.gitkraken.com/gitlens/gitlens-home/), [Zed git panel](https://zed.dev/docs/git) | MIT core with paid Pro views / built in; see `vscode-and-zed` |
| Commit signing (keyless) | [gitsign (Sigstore)](https://github.com/sigstore/gitsign) | Apache-2.0 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Local log, diff, show | [git](https://github.com/modelcontextprotocol/servers/tree/main/src/git) | Reference server (modelcontextprotocol); no rebase or filter-repo |
| Secret scanning alerts before a purge | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `secret_protection` toolset; `--read-only` |

No MCP server for filter-repo, jj or git-absorb; history rewrites belong in the CLI with a backup clone.

## Learning (books, courses, guides)
- [GitHub blog: partial and shallow clone](https://github.blog/open-source/git/get-up-to-speed-with-partial-clone-and-shallow-clone/) — choosing clone types for big repos.
- [GitHub blog: sparse-checkout](https://github.blog/open-source/git/bring-your-monorepo-down-to-size-with-sparse-checkout/) — cone mode in monorepos.
- [GitLab blog: What's new in Git](https://about.gitlab.com/blog/whats-new-in-git-2-56-0/) — per-release feature tours by Git contributors (2.56 and earlier).
- [GitHub docs: SSH commit signature verification](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification) — making signed commits show as verified.
- [GitHub docs: removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) — full purge procedure (`--sensitive-data-removal`, mirror push, Support for PR refs), including what the host keeps cached.

## Quick references and cheat sheets
- [git-tooling.md](git-tooling.md) — config, hooks, gh, TUIs, diffs, attributes, signing in one place.
- [Oh Shit, Git!?!](https://ohshitgit.com/) — recovery recipes in plain language.
- [git-config docs](https://git-scm.com/docs/git-config) — every setting in the "useful defaults" block.

## Communities / where experts answer
- [git mailing list archive](https://lore.kernel.org/git/) — maintainers discuss behavior and bugs.
