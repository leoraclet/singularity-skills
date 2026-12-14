---
name: source-driven-development
description: Ground every library, framework, CLI, or API call in the documentation or source of the exact version installed, instead of memory. Covers finding the installed version, where to look (bundled source, versioned docs, changelogs), probing behavior with a tiny script, and trust levels for sources. Use when writing code against a third-party library or API, using a flag or config option you have not verified this session, hitting an unexpected error from a dependency, or when a library may have changed since training. Mots-clés FR — documentation officielle, version installée, vérifier l'API, ne pas se fier à la mémoire, note de version (changelog), dépendance, bibliothèque, erreur inattendue, option non vérifiée, rétrocompatibilité, mise à jour.
license: MIT
---

# Source-Driven Development

Memory of an API is a guess about some past version. Most "it should work" failures are a
renamed argument, a removed function, or a changed default. Verify before writing, not after
failing.

## 1. Pin down the version actually in use

Read the lockfile or ask the environment, not the README:

```bash
npm ls react --depth=0 · pnpm why react · pip show pydantic · uv pip show pydantic
python -c "import pydantic; print(pydantic.__version__)" · cargo tree -i serde
go list -m all | grep chi · mvn dependency:tree | grep jackson · tool --version
```

Major version decides which docs apply (pydantic v1 vs v2, React class vs hooks era, Python
`datetime.utcnow()` deprecated in 3.12).

## 2. Look it up, cheapest reliable source first

| Trust | Source | How |
|---|---|---|
| Highest | Installed source / type stubs | `rg 'def model_validate' .venv/lib/*/site-packages/pydantic`, `node_modules/pkg/dist/*.d.ts`, `go doc pkg.Func`, `cargo doc --open`, jump-to-definition |
| High | Built-in help for that version | `python -c "help(x.y)"`, `cmd --help`, `man cmd`, `ri`, `perldoc` |
| High | Versioned official docs and changelog / migration guide | Docs URL with the version (`/v2/`, `/3.12/`); `CHANGELOG.md` between your version and the one you remember |
| Medium | Issue tracker, official examples repo | For "is this a known bug" |
| Low | Blogs, Q&A answers, memory | Only as a lead to verify above |

Search the installed source when docs are vague: it is the ground truth and it is local.
A docs-fetching MCP server (e.g. Context7) is fine when present; still check the version it
returns matches the lockfile.

## 3. Probe before building on it

When behavior is unclear (defaults, edge cases, error types, timezone handling, sorting
stability), write a 3-10 line script against the real library and run it. Cheaper than
debugging the same question inside the feature.

```bash
python -c "from datetime import datetime; print(datetime.fromisoformat('2026-01-01T00:00:00Z'))"
node -e "console.log(new URL('../a', 'http://x/b/c').href)"
```

## 4. Record what you relied on

For a non-obvious API choice, leave the evidence where reviewers see it: a one-line comment
or PR note with the doc link or version ("`strict=True` requires pydantic ≥ 2.0"). Don't
cite memory as a source.

## Red flags

| Thought | Reality |
|---|---|
| "I know this library well" | You know a version of it. Check which one is installed. |
| "The error must be my code" | Check the dependency's changelog for that version first. |
| "Docs page found" | Is it the page for the installed major version? |
| "Deprecated is fine, it still works" | Prefer the replacement unless the repo pins the old pattern. |
| "There's a package for that called X" | Model-recalled package names are often invented, and squatters register them. Confirm on the registry (owner, repo link, age, downloads) before installing (`tool-selection`). |
| "The probe printed no warnings" | Run it with warnings on (`python -W error::DeprecationWarning`, `node --trace-deprecation`) to catch deprecations. |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every third-party call you added or changed was checked against the installed version's source,
help, or versioned docs (or probed), and anything non-obvious has its evidence recorded.
