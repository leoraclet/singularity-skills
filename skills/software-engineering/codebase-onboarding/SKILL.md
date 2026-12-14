---
name: codebase-onboarding
description: Rapidly build an accurate mental model of an unfamiliar codebase — entry points, build/test commands, architecture, conventions, and where a change must go. Use when starting work in a new repository, before a non-trivial change in code you haven't read, or when asked to explain how a codebase or feature works. Also when someone just joined a team or project and needs to see how the repo is structured before a first change. Mots-clés FR — prise en main d'un projet, découvrir une base de code, comprendre un dépôt, explorer le code, architecture du projet, nouveau projet, commandes de build et de test, intégration d'un nouveau développeur, documentation du code, nouvel arrivant, structure du dépôt, première modification, organisation du code
license: MIT
---

# Codebase Onboarding

Goal: answer "where does my change go, what does it touch, and how do I verify it" with the
fewest reads. Work outside-in.

## 1. Orient (≈5 reads)

1. `README`, `CONTRIBUTING`, `AGENTS.md`/`CLAUDE.md`, `docs/`: stated conventions win. Look for
   nested instruction files too: the one nearest the file you edit takes precedence.
2. Manifest + lockfile (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `CMakeLists.txt`,
   `west.yml`, `*.xpr`…): language, frameworks, versions, **scripts** (build/test/lint commands).
3. Top-level tree, 2 levels deep, excluding vendored/generated dirs.
4. CI config (`.github/workflows`, `.gitlab-ci.yml`): the commands that *actually* gate merges.
5. `git log --oneline -20` and the most-changed files (`git log --format= --name-only | sort |
   uniq -c | sort -rn | head`): where active work happens. High churn in a large file marks a
   hotspot: most defects and review risk sit there, so read it with care.
6. Monorepo: the workspace file (`pnpm-workspace.yaml`, `nx.json`, `turbo.json`, `go.work`,
   Cargo `[workspace]`, Bazel `MODULE.bazel`/`BUILD`) tells you which package owns the path and
   its scoped build/test target. Run that, not the whole repo.

## 2. Find the spine

- Entry points: `main`, server bootstrap, CLI parser, route table, `reset_handler`/`main.c`,
  top-level RTL module.
- Follow **one real request/feature end-to-end** through the layers. That single trace teaches
  the architecture better than reading many files shallowly.
- Identify core data types/schemas. They define the domain vocabulary.
- Read decision records (`docs/adr/`, `doc/decisions/`) for *why* the structure is as it is;
  `CODEOWNERS` and `git shortlog -sn --since=1.year -- path` tell you who to ask or request review from.

## 3. Learn the conventions from neighbors

Before writing code, open 2-3 files similar to the one you'll create/change and copy their
patterns: error handling, logging, naming, test layout, dependency injection, file structure.
A house helper beats a new one; search before writing (`grep -rn "def retry\|func Retry"`).

## 4. Prove you can build and test

In an unfamiliar repo, read install/build scripts (`postinstall`, `Makefile`, `curl | sh`) before
running them; never echo or commit secrets you find (`.env`, keys). Run the build and the relevant tests **before** changing anything. A baseline failure you
didn't cause must be known up front. If the code you will change has no tests, pin its current
behavior with a few characterization tests (assert what it does now) before editing.

Make the editor navigate the repo (language server, build task, debugger) before reading deeply: `vscode-and-zed`.

## 5. Record

For a long task, write a short `NOTES.md`: commands, architecture sketch (5-10 lines), key
files, conventions, gotchas. When explaining to a user, give the map (components + data flow)
before the details, with `file:line` references.

## Pitfalls

Trusting stale docs over code (verify) · editing generated files (header `Code generated ... DO
NOT EDIT`, `linguist-generated` in `.gitattributes`; find the generator) · missing
the second implementation (feature flags, platform-specific variants, `#ifdef`) · assuming the
test command from the language default instead of the repo's scripts.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

You can name the files the change touches and the second implementations, the exact
build/test/lint commands CI runs (and they pass on the untouched baseline), the neighbor file
whose patterns you follow, and any generated files with their generator.
