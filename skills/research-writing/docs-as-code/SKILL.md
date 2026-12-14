---
name: docs-as-code
description: Running documentation like software — docs in the repo next to code, information architecture and navigation, static site generators (MkDocs Material, Sphinx, Docusaurus, Antora), docstrings and generated API reference, versioned docs, CI checks (prose lint with Vale, markdownlint, link checking, tested code samples), ownership, and keeping docs fresh. Use when setting up or reorganizing a documentation site or docs folder, choosing a doc toolchain, adding docs checks to CI, generating API reference, or fixing stale, duplicated, or hard-to-navigate docs. Mots-clés FR — documentation technique, site de documentation, documentation dans le dépôt, générateur de site statique, référence d'API, documentation obsolète, vérification des liens, intégration continue, versionner la doc, wiki.
license: MIT
---

# Docs as Code

Docs that live apart from code go stale. Put them in the repo, review them in PRs, and test
them in CI.

## 1. Information architecture

- Organize by reader task and doc type (`technical-writing`: tutorials, how-to, reference,
  explanation), not by team or by code module.
- Landing page: what this is, who it's for, and 3-5 entry points (get started, guides,
  reference, troubleshooting).
- Navigation ≤ 3 levels deep; each page has one purpose and a descriptive title; search enabled.
- One source of truth per fact; link instead of copying. Delete or redirect superseded pages.

## 2. Toolchain (open source, pick per ecosystem)

| Tool | Fit |
|---|---|
| Zensical (from the Material for MkDocs team; reads `mkdocs.yml`) | Markdown, fast, most new projects; check your MkDocs plugins are supported yet |
| MkDocs 1.x + Material | Existing sites only: Material's critical-maintenance window runs to 5 May 2027 (extended Sept 2026) and MkDocs 2.0 is incompatible with it (no plugins, TOML config). Plan a move to Zensical or another generator; pin versions meanwhile |
| Sphinx (+ MyST for Markdown) | Python, cross-references, PDF output |
| Docusaurus | JS/React projects, versioned docs, blogs |
| Antora (AsciiDoc) | Multi-repo, multi-version enterprise docs |
| mdBook | Rust, book-style |
| Typeset PDF (papers, reports, manuals) from source | `latex` or `typst`, built in the same CI |
| Generated API reference | Sphinx autodoc / mkdocstrings, TypeDoc, rustdoc, godoc, Doxygen (C/C++), OpenAPI (Redoc) |

## 3. Code documentation

- Docstrings for every public API: purpose, params, returns, raises/errors, example. Comments
  explain *why*; the code shows what.
- Executable examples where supported: Python doctest, Rust doc tests, Go `Example` functions.
- README, CHANGELOG (Keep a Changelog), CONTRIBUTING, and ADRs (`software-architecture`) in the repo.

## 4. CI checks

```bash
vale docs/                         # prose style rules (e.g. Google/Microsoft packages)
markdownlint-cli2 "**/*.md"        # Markdown structure
lychee --no-progress docs/         # broken links
mkdocs build --strict              # or the generator's strict mode: fail on warnings (broken refs, missing pages)
```

Plus: run code samples (extract and execute, or doctests), check generated reference is up to
date, spell check with a project word list (cspell, codespell). Preview builds on PRs.

## 5. Versioning and freshness

- Versioned docs for released products (mike for MkDocs, Docusaurus versions); `latest` and
  supported versions only.
- Docs change in the **same PR** as the behavior (add a PR checklist item).
- Owner per section; "last reviewed" date; periodic review of top-traffic and top-support pages.
- Use analytics and support tickets to find missing docs; search queries with no results are gaps.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Docs build in CI with strict mode, links and samples are checked, navigation follows reader
tasks, and behavior changes cannot merge without their doc updates.
