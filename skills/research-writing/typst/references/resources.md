# Typst: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Typst documentation](https://typst.app/docs/) — tutorial, reference (set/show, scripting, context), guides.
- [Typst changelog](https://typst.app/docs/changelog/) — breaking changes per release; read before upgrading.
- [Guide for LaTeX users](https://typst.app/docs/guides/guide-for-latex-users/) — concept mapping from LaTeX.
- [PDF export and accessibility](https://typst.app/docs/reference/pdf/) — `--pdf-standard` values, PDF/UA-1 rules.
- [HTML export](https://typst.app/docs/reference/html/) — experimental status and feature flag.
- [Typst source and CLI](https://github.com/typst/typst) — Apache-2.0; issues and release notes.
- [Hayagriva](https://github.com/typst/hayagriva) — bibliography format and CSL engine behind `bibliography`.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Packages and templates | [Typst Universe](https://typst.app/universe/) / [typst/packages](https://github.com/typst/packages) | Apache-2.0 repo; per-package licenses |
| LSP, preview, formatting | [Tinymist](https://github.com/Myriad-Dreamin/tinymist) | Apache-2.0; VS Code, Zed, Neovim, Helix |
| Web editor | [typst.app](https://typst.app/) | Free tier; real-time collaboration; paid plans add more |
| Diagrams | [CeTZ](https://github.com/cetz-package/cetz) / [fletcher](https://github.com/Jollywatt/typst-fletcher) | LGPL-3.0 / MIT |
| Units and numbers | [zero](https://github.com/Mc-Zen/zero) / [unify](https://github.com/ChHecker/unify) | MIT / MIT |
| LaTeX conversion | [Pandoc](https://pandoc.org/) (`-t typst`) | GPL-2.0; drafts only, rewrite the preamble |
| CI | [setup-typst](https://github.com/typst-community/setup-typst) | MIT; pins the compiler version |
| PDF validation | [veraPDF](https://verapdf.org/) | GPL-3.0/MPL-2.0; PDF/A and PDF/UA conformance |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| LaTeX-to-Typst conversion, syntax check, render to image | [typst-mcp](https://github.com/johannesbrandenburger/typst-mcp) | Community, MIT; small project, `typst compile` via shell is usually enough |

## Learning
- [Typst tutorial](https://typst.app/docs/tutorial/) — official, from first document to templates.
- [Typst Examples Book](https://sitandr.github.io/typst-examples-book/book/) — community recipes for show rules, scripting, state.
- [Awesome Typst](https://github.com/qjcg/awesome-typst) — curated templates, packages and tools.

## Quick references
- [Symbol reference](https://typst.app/docs/reference/symbols/sym/) — math and text symbol names.
- [Math reference](https://typst.app/docs/reference/math/) — `frac`, `mat`, `cases`, alignment.

## Communities
- [Typst forum](https://forum.typst.app/) — official Q and A.
- [Typst Discord](https://discord.gg/2uDybryKPe) — real-time help, package authors present.
- [r/typst](https://www.reddit.com/r/typst/) — news and showcases.
