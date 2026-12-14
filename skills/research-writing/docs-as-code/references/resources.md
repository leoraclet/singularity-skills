# Docs as Code: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Diátaxis](https://diataxis.fr/) — the four doc types used to organize information architecture
- [Write the Docs: Docs as Code](https://www.writethedocs.org/guide/docs-as-code/) — the practice, rationale, and case studies
- [CommonMark spec](https://spec.commonmark.org/) — the Markdown standard most tools follow
- [Keep a Changelog](https://keepachangelog.com/) — CHANGELOG format
- [Semantic Versioning](https://semver.org/) — version numbers that docs versions track
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — machine-readable HTTP API definitions for generated reference

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Markdown site (most projects) | [MkDocs](https://www.mkdocs.org/) + [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) | BSD-2 / MIT; Material's maintenance window (fixes to Nov 2026) has ended and [MkDocs 2.0 is incompatible with it](https://squidfunk.github.io/mkdocs-material/blog/2026/02/18/mkdocs-2.0/); for new sites use its successor [Zensical](https://zensical.org/) (MIT, builds Material projects) |
| Python docs, cross-refs, PDF | [Sphinx](https://www.sphinx-doc.org/) + [MyST Parser](https://myst-parser.readthedocs.io/) | BSD / MIT; autodoc, intersphinx |
| JS/React docs, versioning | [Docusaurus](https://docusaurus.io/) | MIT; built-in versions and i18n |
| Multi-repo AsciiDoc | [Antora](https://antora.org/) | MPL-2.0 |
| Book-style (Rust) | [mdBook](https://rust-lang.github.io/mdBook/) | MPL-2.0 |
| Python API reference in MkDocs | [mkdocstrings](https://mkdocstrings.github.io/) | ISC |
| TypeScript API reference | [TypeDoc](https://typedoc.org/) | Apache-2.0 |
| C/C++ API reference | [Doxygen](https://www.doxygen.nl/) | GPL-2.0 (output unrestricted) |
| OpenAPI rendering | [Redoc](https://github.com/Redocly/redoc) | MIT |
| Versioned MkDocs | [mike](https://github.com/jimporter/mike) | BSD-3 |
| Prose linting | [Vale](https://vale.sh/) | MIT; Google/Microsoft style packages |
| Markdown linting | [markdownlint-cli2](https://github.com/DavidAnson/markdownlint-cli2) | MIT |
| Link checking | [lychee](https://lychee.cli.rs/) | MIT/Apache-2.0; fast, CI-friendly |
| Spell checking | [cspell](https://cspell.org/) / [codespell](https://github.com/codespell-project/codespell) | MIT / GPL-2.0 |
| Hosting with PR previews | [Read the Docs](https://about.readthedocs.com/) / [GitHub Pages](https://docs.github.com/en/pages) | Free for open source |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Current MkDocs/Sphinx/Docusaurus config docs | [Context7](https://github.com/upstash/context7) | Upstash, MIT; version-specific docs; still check the version it returns |
| PR previews, CI runs, docs issues | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`, `--toolsets`; remote or local |
| Prose linting | [Vale-MCP](https://github.com/ChrisChinchilla/Vale-MCP) | Community, MIT; small community project; runs your local `vale` with the repo `.vale.ini`; read-only |

Builds, link checks and markdownlint run faster as plain CLI commands.

## Learning (books, courses, guides)
- *Docs Like Code* (Anne Gentle) — workflow, review, and CI for docs in repos
- *Docs for Developers* (Bhatti et al., Apress) — planning, writing, measuring, and maintaining docs
- [Google developer documentation style guide](https://developers.google.com/style) — default house style
- [The Good Docs Project templates](https://www.thegooddocsproject.dev/) — open templates per doc type (README, how-to, reference)

## Communities / where experts answer
- [Write the Docs](https://www.writethedocs.org/) — conferences, Slack, and guide
- [Material for MkDocs discussions](https://github.com/squidfunk/mkdocs-material/discussions) and [Sphinx discussions](https://github.com/sphinx-doc/sphinx/discussions) — toolchain questions
