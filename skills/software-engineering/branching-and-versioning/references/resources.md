# Branching and Versioning Strategy: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Semantic Versioning 2.0.0](https://semver.org/) — the SemVer rules and precedence.
- [Calendar Versioning](https://calver.org/) — CalVer schemes and who uses them.
- [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) — commit message spec that drives automated releases.
- [GitHub rulesets and branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) — required reviews, checks, linear history.
- [GitHub CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) — path-based review routing.
- [GitHub merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) — avoid "green PR, red main".
- [GitLab merge trains](https://docs.gitlab.com/ci/pipelines/merge_trains/) — GitLab equivalent of a merge queue.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Commit message lint | [commitlint](https://commitlint.js.org/) | MIT; CI check, also for squash PR titles |
| Git hooks (any language) | [pre-commit](https://pre-commit.com/) | MIT; large hook ecosystem |
| Git hooks (fast, polyglot) | [Lefthook](https://github.com/evilmartians/lefthook) | MIT; single binary, parallel hooks |
| Git hooks (JS) | [husky](https://typicode.github.io/husky/) + [lint-staged](https://github.com/lint-staged/lint-staged) | MIT; staged-files-only checks |
| Secret scan in hooks/CI | [gitleaks](https://github.com/gitleaks/gitleaks) | MIT |
| Release + version from commits | [release-please](https://github.com/googleapis/release-please) | Apache-2.0; release PRs, monorepo manifest mode |
| Release from commits (JS-centric) | [semantic-release](https://semantic-release.gitbook.io/) | MIT; fully automated publish |
| Monorepo package versions | [Changesets](https://github.com/changesets/changesets) | MIT; per-package changelogs |
| Version from git tags (Python) | [setuptools-scm](https://setuptools-scm.readthedocs.io/) | MIT |
| Stacked PRs | [Graphite](https://graphite.dev/docs) (free tier, paid), [git-branchless](https://github.com/arxanas/git-branchless) (Apache-2.0/MIT), [spr](https://github.com/ejoffe/spr) (MIT) | Or plain `git rebase --update-refs` |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Branches, tags, releases, PRs, Actions | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`, `--toolsets repos,pull_requests,actions`; remote or local |
| GitLab MRs, issues, pipelines | [GitLab MCP server](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_server/) | Official (GitLab), remote; needs GitLab Duo, mostly Premium/Ultimate (paid) |
| Local log, diff, branch, commit | [git](https://github.com/modelcontextprotocol/servers/tree/main/src/git) | Reference server (modelcontextprotocol); plain `git` is usually simpler |

No MCP server for commitlint, release-please, semantic-release or Changesets; run them via CLI/CI.

## Learning (books, courses, guides)
- [DORA: trunk-based development capability](https://dora.dev/capabilities/trunk-based-development/) — research thresholds (three or fewer active branches, daily merges, no code freezes) and pitfalls.
- [trunkbaseddevelopment.com](https://trunkbaseddevelopment.com/) — trunk-based development, release branches, feature flags.
- [Patterns for Managing Source Code Branches (Martin Fowler)](https://martinfowler.com/articles/branching-patterns.html) — trade-offs of each branching model.
- [Google eng practices: small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html) — why and how to keep PRs small.
- [Keep a Changelog](https://keepachangelog.com/) — human-readable changelog conventions.

## Quick references and cheat sheets
- [git cherry-pick docs](https://git-scm.com/docs/git-cherry-pick) — `-x` origin trailer for backports.
