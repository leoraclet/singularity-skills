---
name: codebase-migration
description: Large-scale code changes done safely and incrementally — framework or library upgrades, API renames across many files, language or runtime version bumps, replacing a subsystem, and deprecating old paths. Covers codemods (ast-grep, OpenRewrite, jscodeshift, LibCST), expand-contract, strangler fig and branch by abstraction, ratchets to stop regressions, batching PRs, and tracking completion. Use when a change touches dozens of files or many teams, upgrading a major dependency or framework, removing a deprecated API, or migrating between systems without downtime. Mots-clés FR — migration de code, montée de version, mise à jour majeure, refactorisation à grande échelle, dépréciation, migration de framework, remplacer une API obsolète, migration sans interruption, dette technique, codemod
license: MIT
---

# Codebase Migration

A migration is many small, individually shippable changes plus a mechanism that stops the old
pattern coming back. Big-bang branches rot: they conflict daily and can't be reviewed.

## 1. Size it before starting

```bash
rg -c 'oldApi\(' --type ts | sort -t: -k2 -nr | head     # where and how many
ast-grep run -p 'oldApi($$$ARGS)' -l ts --json | jq length  # structural count (no strings/comments)
```

Classify call sites: **mechanical** (codemod), **pattern with variants** (codemod + manual tail),
**judgment** (manual). Read the upgrade guide/changelog for the target version
(`source-driven-development`). Write the end state and the count to drive to zero, and
define "done" up front (full removal, or only high-value call sites). Rule of thumb from
Google's large-scale changes: past ~500 edits, writing the codemod beats hand-editing.
Cross-team migrations stall when they are unfunded mandates: the owning team does the edits;
other teams only review.

## 2. Pick the pattern

| Pattern | Use when |
|---|---|
| **Expand → migrate → contract** (parallel change) | Renaming/reshaping an API, schema, or config: add new alongside old, move callers, delete old |
| **Branch by abstraction** | Replacing an implementation inside one codebase: introduce an interface, switch callers to it, swap implementation behind a flag, delete old |
| **Strangler fig** | Replacing a system or service: route slice by slice to the new one at a proxy/router, retire the old when traffic hits zero |
| **Compatibility shim** | Upgrading a dependency with many callers: adapter keeps old call shape while callers move |

Every intermediate state must build, pass tests, and be deployable. Data and schema moves use
expand-contract with backfill (`databases-sql`).

## 3. Automate with codemods

- Structural, not regex, for code: **ast-grep** (`-p 'old($A)' -r 'new($A)' -U`, many languages),
  **OpenRewrite** (Java/Kotlin, ships upgrade recipes for Spring Boot, JUnit, Java versions),
  **jscodeshift**/ts-morph (JS/TS), **LibCST** (Python, keeps formatting), `gofmt -r`, Go 1.26+
  `go fix` (modernizers; mark a deprecated wrapper `//go:fix inline` and `go fix` rewrites its
  callers),
  `cargo fix --edition`/`cargo clippy --fix`, **Rector** (PHP), **pyupgrade**/ruff `--fix` (Python idioms).
- Check the vendor first: many frameworks ship official codemods (`npx @next/codemod`,
  React codemods, Angular `ng update`); community tools exist too (`django-upgrade`).
- Run the codemod, then formatter, then tests; review the diff by sampling plus `git diff --stat`
  outliers. Keep the codemod script in the repo so it can be re-run after rebases.
- Leave old and new coexisting via **type aliases and forwarding functions**, so no shard needs
  to be atomic across the codebase.

## 4. Stop regressions (the ratchet)

Before migrating callers, block **new** uses: lint rule (ESLint `no-restricted-imports`/
`no-restricted-syntax`, ruff banned-api, Semgrep rule, ast-grep `scan` rule) set to error, with
existing sites listed in a baseline/allowlist that may only shrink. CI fails if the count grows.

## 5. Roll out

- Batch PRs by owner or directory, small enough to review (one codemod run per area); land the
  mechanical batches separately from the hand-edited tail.
- Behavior-preserving steps first; behavior changes behind flags.
- Replacing a subsystem: **shadow/parallel run** first (call both, serve the old result, log
  mismatches; e.g. GitHub's Scientist pattern) until the mismatch rate is zero on real traffic,
  then flip the flag. Shadow only reads or idempotent calls; never duplicate side effects.
- Shards are disposable: each must revert independently. Ignore pre-existing and known-flaky
  test failures per shard rather than blocking on them, but record them for the owners.
- Reviewers rubber-stamp generated diffs: tell them what pattern to expect, and hand-check
  every file where the codemod output differs from that pattern.
- Track progress as the remaining count (dashboard, issue checklist, or the baseline file).
- Deprecation path for public APIs: warn at runtime → keep for a stated period → remove in a
  major (`release-and-dependencies`). Observable behavior is part of the contract (Hyrum's Law).

## Pitfalls

- Regex rewrites hitting strings, comments, or similarly named symbols. Use AST tools.
- Dynamic usages a codemod can't see: reflection, string-built names, config files, templates,
  other repos. Grep for the name as a string too, and check downstream consumers.
- Mixing refactor and behavior change in one batch: impossible to review or bisect.
- Declaring done while the old path still exists: the contract step is the migration.
- Untested legacy areas: add characterization tests before the codemod touches them.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The old API/pattern count is zero (verified by search and the lint rule), the old code path and
shims are deleted, the ratchet rule stays as a guard, and the full test suite passes.
