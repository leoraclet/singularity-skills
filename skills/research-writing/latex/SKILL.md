---
name: latex
description: LaTeX production workflow with TeX Live or MiKTeX — choosing pdfLaTeX, XeLaTeX or LuaLaTeX, latexmk and .latexmkrc, multi-file projects, biblatex with biber, cleveref, siunitx, booktabs, TikZ, PGFplots, circuitikz, minted, fontspec, hyperref load order, reading .log errors, tagged accessible PDF and PDF/A via DocumentMetadata, CI builds, Overleaf git sync, chktex, LaTeX Workshop, and arXiv submission. Use when writing, building, debugging or setting up a .tex, .bib, .cls, .sty or .latexmkrc project, fixing a LaTeX compile error or bibliography problem, making a thesis, paper or report template, producing accessible or archival PDF, or preparing an arXiv or journal submission. For Typst use typst; for report content use technical-reports. Mots-clés FR — document LaTeX, compiler un .tex, erreur de compilation, bibliographie, gabarit de thèse, mémoire, rapport, article scientifique, PDF accessible, soumission arXiv, package, équations, mise en page, dépôt Overleaf.
license: MIT
---

# LaTeX

This skill covers the toolchain. What a good report or app note says is in `technical-reports`,
`application-notes`, `technical-writing`; figures in general in `technical-diagrams`.

## Version check

- Run `tex --version | head -1` (TeX Live year), `latexmk -v`, `biber --version`, and read the
  `LaTeX2e <YYYY-MM-DD>` line at the top of any `.log`. TeX Live 2026 is current (released
  March 2026); the LaTeX kernel ships two releases a year (June and November; the latest listed
  on latex-project.org news is 2026-06-01, verify whether 2026-11-01 is out). latexmk 4.90 and biblatex 3.22 are current on CTAN.
- Tagged PDF (`tagging=on`) needs kernel 2025-11-01 or later. Older systems silently ignore or
  reject the key: upgrade before debugging.
- Frozen distributions matter: arXiv compiles with TeX Live 2025 by default (2023 optional);
  Overleaf offers selectable TeX Live years. Test with the target's year when it differs.

## Setup for professional use

| Choice | Default | When to deviate |
|---|---|---|
| Distribution | TeX Live (scheme-full on desktop; `install-tl` from tug.org, not distro packages, which lag) | MiKTeX on Windows for on-the-fly package install; never mix both on one PATH |
| Windows + WSL2 | One TeX Live inside WSL2, edit with VS Code Remote-WSL | Native Windows only if Windows-only tools (Inkscape CLI, SumatraPDF sync) must call TeX directly |
| Engine | LuaLaTeX for new work (Unicode, OpenType fonts, preferred for tagging) | pdfLaTeX for journal/arXiv templates that require it, or speed on huge docs; XeLaTeX only for legacy fontspec projects or complex-script needs Lua lacks |
| Build | `latexmk` with a committed `.latexmkrc` | `arara` only if the project already uses it |
| Bibliography | biblatex + biber | BibTeX + `.bst` when the publisher's class demands it (IEEEtran, many journals) |

Updates: `tlmgr update --self --all` (TeX Live, per year; a new year needs a fresh install);
MiKTeX Console "Check for updates" for admin and user scope (out-of-sync scopes cause odd errors).

Project layout and `.gitignore`:

```
main.tex  .latexmkrc  preamble.sty (or preamble.tex)  refs.bib
chapters/01-intro.tex  figures/*.pdf|*.svg|*.tikz  data/*.csv  build/   (ignored)
```

Ignore `build/`, `*.aux *.bbl *.bcf *.blg *.fdb_latexmk *.fls *.log *.out *.run.xml *.synctex.gz *.toc *.xdv _minted*`.
Write one sentence per line so diffs and merges stay readable; diff PDFs with `latexdiff`
(`latexdiff-vc --git -r v1 main.tex` for a tracked-changes PDF).

`.latexmkrc` (Perl):

```perl
$pdf_mode = 4;            # 1 pdflatex, 4 lualatex, 5 xelatex
$out_dir = 'build';       # keeps sources clean; viewers and SyncTeX follow it
@default_files = ('main.tex');
set_tex_cmds('-interaction=nonstopmode -file-line-error -synctex=1 %O %S');
$bibtex_use = 2;          # run biber/bibtex as needed; delete .bbl on clean
```

Multi-file: `\input{chapters/01-intro}` for plain splits; `\include` only for whole chapters
(forces a page break, enables `\includeonly` for fast drafts); `subfiles` when each chapter
must compile alone. Keep paths relative to the main file and compile from its directory.

## Core workflow

1. Preamble in this order: `\DocumentMetadata{...}` (if used, before `\documentclass`), class,
   fonts (`fontspec`, then `unicode-math` after any `amsmath`), language (`babel`), general
   packages, `biblatex`, then `hyperref`, then `cleveref` last. Most packages go before
   `hyperref`; documented exceptions (cleveref, `glossaries`, `bookmark`) go after.
2. Build with `latexmk` (`latexmk -pvc` for continuous preview). Never chain manual
   `pdflatex; biber; pdflatex` in scripts: latexmk tracks reruns and dependencies.
3. Cross-references: `\label` right after `\caption` or inside the equation; refer with
   `\cref`/`\Cref` so "Figure", "Eq." and ranges are generated.
4. Units and numbers: `siunitx` (`\qty{3.3}{\volt}`, `\num{1.2e-3}`, `S` columns for
   decimal-aligned tables). Tables: `booktabs` rules only (`\toprule \midrule \bottomrule`),
   no vertical lines; `tabularray` when cells need spanning or complex styling.
5. Bibliography: `\usepackage[backend=biber,style=ieee]{biblatex}` (style per venue),
   `\addbibresource{refs.bib}` (with extension), `\printbibliography`. Keep the `.bib` clean
   with JabRef or Zotero + Better BibTeX (stable citation keys, auto-export).
6. Before sharing: zero undefined references or citations in the log, `chktex` clean,
   fonts embedded (`pdffonts build/main.pdf`).

## Figures: TikZ, PGFplots, circuitikz

- Plot from data, not screenshots: `\addplot table[x=t,y=v,col sep=comma]{data/run1.csv};`
  with `\pgfplotsset{compat=1.18}` (pin the compat level; leaving it out changes styling).
- `circuitikz` for schematics in papers; set `\ctikzset{}` style once (european/american,
  resistor and voltage conventions). For PCB-grade schematics export from the EDA tool as PDF.
- Speed: heavy TikZ recompiles every run. Externalize with `memoize` (successor approach,
  works for any expensive code; read its manual for the extraction mode) or TikZ
  `\usetikzlibrary{external}\tikzexternalize[prefix=build/tikz/]` (needs `-shell-escape`).
  Alternative: compile each figure as a `standalone` document and `\includegraphics` the PDF.
- SVG from Inkscape: export PDF+LaTeX (`inkscape fig.svg --export-type=pdf --export-latex`)
  so labels use document fonts, or use the `svg` package (calls Inkscape, needs shell escape).
  See `inkscape` and `svg-vector-graphics`.

## Code listings and shell escape

| Need | Use |
|---|---|
| No external tools, arXiv/journal safe | `listings` (or `lstlisting` with a language def) |
| Best highlighting | `minted` v3: its `latexminted` helper is on TeX Live's restricted shell-escape allowlist since TL2024, so plain builds work without `-shell-escape` |
| Pretty boxes around either | `tcolorbox` with its `listings`/`minted` library |

`-shell-escape` lets any document run arbitrary commands: never enable it for untrusted
sources (downloaded templates, co-author uploads, CI on pull requests from forks). Prefer
restricted mode (the default) and per-project opt-in in `.latexmkrc`.

## Fonts

LuaLaTeX/XeLaTeX: `\usepackage{fontspec}\setmainfont{Libertinus Serif}` and
`\usepackage{unicode-math}\setmathfont{Libertinus Math}` (always pair text and math families).
Don't load `inputenc`/`fontenc` T1 with these engines. pdfLaTeX: `\usepackage[T1]{fontenc}`
plus a font package (`libertinus`, `newtxtext,newtxmath`). Check names with `luaotfload-tool
--find="Font Name"` or `fc-list`.

## Reading errors

1. Open the `.log` (not the editor summary) and find the first `!` line; later errors are
   usually consequences. With `-file-line-error` it reads `./chapters/x.tex:42: ...`.
2. `l.42` shows where TeX stopped; the cause may be earlier (unclosed brace, `$`).
3. More context: `\errorcontextlines=100` in the preamble; `\listfiles` prints every package
   version at the end of the log (paste it into bug reports).
4. Bisect: comment out half the body (or use `\includeonly`), then build a minimal example
   (`\documentclass{article}` + the two packages involved).

| Message | Usual cause and fix |
|---|---|
| `Undefined control sequence` | Typo or missing package; the last token on the error line is the culprit |
| `Missing $ inserted` | `_`, `^` or math command in text; escape `\_` or wrap in `$...$` |
| `Runaway argument` / `File ended while scanning` | Unbalanced brace in a macro argument |
| `Option clash for package X` | Loaded twice with different options; pass options with `\PassOptionsToPackage` before the class |
| `There were undefined references` persists | Needs another run (latexmk handles); else a label typo or `\label` before `\caption` |
| `Citation 'x' undefined` + biber ran | Key typo, `.bib` not found, or stale `.bcf`: `latexmk -C` and rebuild |
| `biber ... version mismatch` / `Found biblatex control file version 3.x, expected 3.y` | Mixed distributions or stale biber cache; use biber from the same TeX install; clear `biber --cache` dir |
| `Dimension too large` | PGFplots data range; add `/pgf/fpu`, rescale data |
| `TeX capacity exceeded` | Infinite recursion (often a redefined macro), rarely real size |
| `Font ... not found` (fontspec) | Name differs from file; use file name `\setmainfont{X-Regular.otf}` or install the font |
| `Overfull \hbox` | Long URL/word; `\usepackage{xurl}`, hyphenation hints, `microtype` |

## Accessibility and archival PDF

```latex
\DocumentMetadata{lang=en-US, pdfstandard=ua-2, pdfstandard=a-4f, tagging=on}
\documentclass{article}
```

- Requires kernel 2025-11 or later; LuaLaTeX is the recommended engine (math is tagged as
  MathML via `luamml`, loaded automatically). pdfLaTeX works with less complete math tagging.
- Many packages are not yet tag-compatible: check the tagging status list (link in
  resources) before promising PDF/UA; validate with veraPDF and a screen reader, not by trust.
- Add `alt=` to `\includegraphics`; set a real `\title` and `pdftitle` metadata.
- PDF/A only (no tagging): `pdfstandard=a-2b`; replaces the older `pdfx` package approach.

## Quality tools and editors

- `chktex -q main.tex` (warnings: spacing, dashes, quotes); `lacheck` is a lighter
  alternative. Run in CI on changed files.
- `latexindent -w -s -l=indentconfig.yaml file.tex` (`-m` for line wrapping with a
  `modifyLineBreaks` config); commit the YAML so formatting is reproducible.
- VS Code LaTeX Workshop: uses latexmk recipes; set `latex-workshop.latex.outDir` to `build`
  to match `.latexmkrc`; SyncTeX forward/inverse search with the internal viewer. Setup of the
  editor itself: `vscode-and-zed`. TeXstudio: set the default compiler to latexmk
  (Options, Build) so it honors `.latexmkrc`.

## CI

```yaml
- uses: actions/checkout@v7
- uses: xu-cheng/latex-action@v4
  with:
    root_file: main.tex
    latexmk_use_lualatex: true
    texlive_version: 2026   # pin; `latest` changes under you
- uses: actions/upload-artifact@v7
  with: { name: pdf, path: build/main.pdf }
```

The action's default `args` include `-pdf`, which overrides `$pdf_mode` in `.latexmkrc`: use
its engine inputs (or set `args`) to match. Docker anywhere: `texlive/texlive:latest` (also
`latest-small`, `latest-medium`, `latest-full` tags; pin a historic tag for reproducibility) then `latexmk`.
Cache nothing between runs except fonts if timing matters; a clean build catches missing files.

## Overleaf

Git integration and GitHub sync are paid features (check current plans). Workflow: clone the
Overleaf project git URL, keep `.latexmkrc` and `main.tex` at root (Overleaf honors
`latexmkrc`), set the TeX Live version in project settings to match CI. Overleaf has a
compile timeout on the free plan: externalize figures before it bites.

## arXiv

- Upload sources, not the PDF: `.tex`, figures (PDF/PNG/JPG for pdfLaTeX), the `.bbl`
  generated by the same biblatex/biber version arXiv uses (TL2025: biblatex 3.20, bbl 3.3);
  name it after the main file. Mismatched `.bbl` versions are the top biblatex failure.
- No hidden files or directories (removed at announcement, which breaks minted's `_minted`
  caches or `.latexmkrc`), no aux files, no unused figures, no `\pdfoutput` switching.
- Strip comments before upload (`arxiv_latex_cleaner`); comments are public.
- Packages must be in arXiv's TeX Live; ship any custom `.sty`. Engine choice is limited:
  prefer pdfLaTeX for arXiv versions of a paper.

## Traps

| Trap | Fix |
|---|---|
| Distro TeX Live (apt) years behind, `tlmgr` disabled | Install upstream TeX Live, put it first on PATH |
| MiKTeX installs packages silently on a build server | Set "install missing packages" to Ask/No in CI; use a pinned image |
| `hyperref` loaded early, links/bookmarks broken | Move it near the end; `cleveref` after it |
| Figures float far away | `[tbp]`, `\FloatBarrier` (placeins); never `[H]` everywhere |
| Overleaf builds, local fails (or reverse) | Different TeX Live year or engine; pin both |
| `-shell-escape` on in CI for fork PRs | Untrusted code execution; disable or isolate |

## High-value shortcuts

LaTeX Workshop: Ctrl+Alt+B build, Ctrl+Alt+V view PDF, Ctrl+Alt+J SyncTeX forward,
Ctrl+click in the PDF for inverse search. TeXstudio: F5 build and view, F6 compile, F7 view.

## Platform notes

- Windows native: MiKTeX or TeX Live; long paths and spaces in usernames break some tools
  (use a short project path). SumatraPDF does not lock PDFs (Acrobat does: rebuild fails).
- WSL2: keep projects in the Linux filesystem (`~/`), not `/mnt/c` (slow file watching for
  `latexmk -pvc`). Windows fonts are reachable via `OSFONTDIR=/mnt/c/Windows/Fonts`.
- macOS: MacTeX = TeX Live plus GUI apps; TL2026 dropped Mojave and Catalina.

Paper structure, venues, peer review and open-access deposit: see `academic-writing`.

Keeping a synced .bib from a Zotero library (Better BibTeX citekeys): `literature-search`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `latexmk` builds from a clean clone (`latexmk -C` first) with zero errors, zero undefined
  references or citations, and no `Rerun` warnings left in the log.
- The engine and TeX Live year are pinned identically in `.latexmkrc`, CI and Overleaf.
- `chktex` reports no new warnings; `pdffonts` shows every font embedded.
- If accessibility or archiving was required: veraPDF passes the declared PDF/UA or PDF/A
  profile and figures carry alt text.
- For arXiv: the source package compiles there in preview with a matching `.bbl` and no
  hidden files.
