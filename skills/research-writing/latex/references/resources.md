# LaTeX: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [TeX Live](https://tug.org/texlive/) — distribution, `install-tl`, `tlmgr` docs, yearly release notes.
- [MiKTeX](https://miktex.org/) — Windows-first distribution with on-demand package install.
- [LaTeX Project news](https://www.latex-project.org/news/latex2e-news/) — what each kernel release (June/November) changes.
- [LaTeX tagging project](https://latex3.github.io/tagging-project/) — `\DocumentMetadata` usage and the [package tagging status](https://latex3.github.io/tagging-project/tagging-status/) list.
- [CTAN](https://ctan.org/) — every package with its manual (`texdoc pkgname` offline).
- [arXiv TeX submission guide](https://info.arxiv.org/help/submit_tex.html) — TeX Live year, `.bbl` rules, forbidden files.
- [latexmk manual](https://ctan.org/pkg/latexmk) — all rc variables (`$pdf_mode`, `$out_dir`, custom dependencies).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Build automation | [latexmk](https://ctan.org/pkg/latexmk) | GPL-2.0; reruns and biber handled |
| Editor (VS Code) | [LaTeX Workshop](https://github.com/James-Yu/LaTeX-Workshop) | MIT; recipes, SyncTeX, internal viewer |
| Editor (standalone) | [TeXstudio](https://github.com/texstudio-org/texstudio) | GPL-3.0; built-in viewer, grammar check |
| Online collaboration | [Overleaf](https://www.overleaf.com/) | Free tier; git sync paid |
| Lint | [ChkTeX](https://ctan.org/pkg/chktex) / lacheck | GPL; both ship with TeX Live |
| Format | [latexindent.pl](https://github.com/cmhughes/latexindent.pl) | GPL-3.0; YAML config, line wrapping |
| Diff | [latexdiff](https://ctan.org/pkg/latexdiff) | GPL-3.0; tracked-changes PDF between git revisions |
| References | [JabRef](https://www.jabref.org/) / [Zotero](https://www.zotero.org/) + [Better BibTeX](https://retorque.re/zotero-better-bibtex/) | MIT / AGPL-3.0; stable keys, auto-export |
| CI | [xu-cheng/latex-action](https://github.com/xu-cheng/latex-action) / [texlive/texlive Docker](https://hub.docker.com/r/texlive/texlive) | MIT / LPPL+GPL mix; pin the TeX Live year |
| arXiv cleanup | [arxiv_latex_cleaner](https://github.com/google-research/arxiv-latex-cleaner) | Apache-2.0; strips comments and unused files |
| PDF validation | [veraPDF](https://verapdf.org/) | GPL-3.0/MPL-2.0; PDF/A and PDF/UA conformance |
| Accessibility check | [PAC](https://pac.pdf-accessibility.org/) | Free (Windows); PDF/UA and WCAG checks |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for LaTeX: the compile wrappers found are small single-maintainer projects. Run `latexmk`, `chktex` and `biber` via shell and read the `.log`.

## Learning
- [LaTeX Companion, 3rd ed.](https://www.latex-project.org/help/books/) (Mittelbach, Fischer) — the reference for packages and layout (paid).
- [Learn LaTeX](https://www.learnlatex.org/) — free, official-community tutorial with runnable examples.
- [Overleaf documentation](https://www.overleaf.com/learn) — task-oriented articles (biblatex, TikZ, fonts).
- [PGF/TikZ manual](https://tikz.dev/) — HTML version of the TikZ and PGF manual.
- [CircuiTikZ manual](https://ctan.org/pkg/circuitikz) — component catalog with examples.

## Quick references
- [LaTeX2e unofficial reference manual](https://latexref.xyz/) — every kernel command.
- [Comprehensive LaTeX Symbol List](https://ctan.org/pkg/comprehensive) — find a symbol and its package.
- [Detexify](https://detexify.kirelabs.org/classify.html) — draw a symbol, get its command.
- [siunitx manual](https://ctan.org/pkg/siunitx) — units, `S` columns, rounding options.

## Communities
- [TeX - LaTeX Stack Exchange](https://tex.stackexchange.com/) — where package authors answer; post a minimal example.
- [LaTeX-Community forum](https://latex.org/forum/) and [r/LaTeX](https://www.reddit.com/r/LaTeX/) — general help.
- [LaTeX bug reports](https://github.com/latex3/latex2e/issues) — kernel issues; tagging issues at the tagging-project repo.
