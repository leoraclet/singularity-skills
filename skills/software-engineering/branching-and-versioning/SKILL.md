---
name: branching-and-versioning
description: Team-level version control strategy — choosing a branching model (trunk-based, release branches, GitFlow), PR size and stacked PRs, merge strategies (squash, rebase, merge commit), branch protection and CODEOWNERS, commit conventions and hooks, and choosing a versioning scheme (SemVer, CalVer, monorepo and API versioning). Use when setting up or changing a repo's workflow, choosing how to merge PRs, organizing releases and hotfixes, configuring pre-commit hooks or commit message rules, or deciding how to version a product, library, or monorepo. Mots-clés FR — stratégie de branches, gestion de versions, fusion de branches, squash, rebase, merge request, pull request, versionnage sémantique, hooks de pré-commit, dépôt monorepo, correctif urgent, protection de branche, mise en production
license: MIT
---

# Branching and Versioning Strategy

## Branching model (pick the simplest that fits)

| Model | Use when | Cost |
|---|---|---|
| **Trunk-based** (short-lived branches, ≤ 1-2 days, merge to `main` often; feature flags for unfinished work) | Default for continuously deployed apps/services | Needs good CI and flags |
| **Trunk + release branches** (`release/1.4` cut from main; fixes land on main first, then cherry-pick) | Shipped software with several supported versions | Backport discipline |
| **GitFlow** (develop/release/hotfix branches) | Rarely justified today; only for strict, infrequent, versioned releases | Long-lived branches, merge pain |

Long-lived feature branches are the main source of painful merges and integration bugs:
integrate daily, hide incomplete work behind flags. DORA's measured thresholds for
trunk-based work: **three or fewer active branches**, each merged to trunk **at least daily**,
and no code freezes or integration phases. Review that takes days defeats this: aim for
review turnaround within a working day. Delete each feature flag once fully rolled out (track
an owner and removal date).

## Pull requests

- Small: under ~400 changed lines reviews well; one purpose per PR. Split refactors from
  behavior changes.
- **Stacked PRs** for big features: chain of small dependent PRs (branch on branch). Keep them
  in sync with `git rebase --update-refs` (see `git-advanced`) or a stack tool (Graphite,
  git-branchless, spr). After the bottom PR is squash-merged, its commits no longer exist on
  main: rebase the rest with `git rebase --onto main <old-bottom-tip> <next-branch>` (or let the
  stack tool restack) instead of a plain rebase, which would replay the squashed commits.
- Description: what, why, how verified, risk, rollback. Draft PRs for early feedback.

## Merge strategy

| Strategy | Result | Choose when |
|---|---|---|
| **Squash merge** | One commit per PR on main | Default for most teams: clean, revertable history; PR = unit of change |
| **Rebase merge** | PR's commits replayed linearly | Commits are curated and individually meaningful |
| **Merge commit** | Preserves the branch topology | Release branches merging back, or when history of branches matters |

Pick one per repo and enforce it in settings. Linear history (squash/rebase) makes `bisect`
and `revert` simple.

## Guardrails on `main`

Branch protection / rulesets: required PR review, required status checks (all CI), up-to-date
or merge queue (avoids "green PR, red main" from semantic conflicts), no force-push, no direct
pushes, signed commits if required. `CODEOWNERS` routes reviews by path. Merge queue for busy
repos (GitHub merge queue, GitLab merge trains). With GitHub's merge queue, every
required workflow must also trigger on `merge_group` (external CI: on `gh-readonly-queue/*`
branches), or the check never reports and nothing merges. Protect release tags too: a
tag ruleset on `v*` that blocks update and deletion keeps published versions immutable.

## Commit conventions and hooks

- **Conventional Commits** (`feat:`, `fix:`, `feat!:`/`BREAKING CHANGE:` footer, `chore:`,
  `docs:`, `refactor:`, `test:`) when releases are automated from commits; enforce with
  commitlint in CI (and on the PR title when squash-merging, since that becomes the commit).
- Hooks via **pre-commit** (Python, language-agnostic), lefthook, or husky + lint-staged (JS):
  format, lint, secret scan (gitleaks) on staged files only, so hooks stay under a few seconds.
  Hooks are a convenience; **CI is the enforcement** (hooks can be skipped).

## Choosing a versioning scheme

| Scheme | Use for |
|---|---|
| **SemVer** `MAJOR.MINOR.PATCH` | Libraries, SDKs, CLIs, anything with consumers who need compatibility signals |
| **CalVer** (`2026.11.0`, `YY.MM`) | Apps/products released on a schedule where "compatibility" isn't the message (Ubuntu, pip) |
| Build/commit IDs only | Continuously deployed internal services: deploy by commit SHA/image digest; no human version needed |

- Version is derived by the pipeline from tags/commits (release-please, semantic-release,
  Changesets, `setuptools-scm`, `git describe`), never hand-edited in several files.
- Tags: annotated (`git tag -a v1.4.0 -m …`), immutable, `v` prefix chosen once and kept.
- **Monorepos**: independent versions per package (Changesets, release-please manifest mode)
  unless packages always ship together (then one fixed version).
- **APIs** version separately from the code: see `api-design`. SemVer details, lockfiles, and
  release automation: see `release-and-dependencies`.

- SemVer details agents get wrong: `0.y.z` promises nothing (any MINOR may break); pre-releases
  sort before the release (`1.0.0-rc.1` lower than `1.0.0`); `+build` metadata is ignored for
  precedence; a published version is never re-released with changed content (bump instead).

## Hotfix flow (trunk + release branches)

Fix on `main` with a test → cherry-pick to `release/x.y` (`git cherry-pick -x <sha>` records the
origin) → tag a patch release → verify. Fixing only the release branch guarantees the bug
returns in the next release.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The model, merge strategy and versioning scheme are written down (CONTRIBUTING or README) and
  enforced in repo settings/rulesets, not just agreed.
- Required checks run on PRs and on the merge queue event; a test PR proves a red check blocks merge.
- A release can be cut from CI with no hand-edited version strings; tags are protected.
