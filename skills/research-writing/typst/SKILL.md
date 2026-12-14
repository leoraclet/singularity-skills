---
name: typst
description: Typst typesetting workflow — typst compile and watch CLI, set and show rules, templates and Typst Universe packages (@preview), math, bibliography with Hayagriva or BibLaTeX .bib, figures and tables, CeTZ, fletcher, zap and circuiteria diagrams, zero and unify for units, codly code blocks, scripting with functions, state and context, tagged PDF, PDF/UA-1 and PDF/A export, experimental HTML export, migrating from LaTeX, Tinymist LSP in VS Code or Zed, and CI. Use when writing, building, debugging or templating a .typ document, report, thesis, slides or paper in Typst, converting LaTeX to Typst, publishing a Typst package or template, or producing accessible PDF from Typst. For LaTeX use latex; for report content use technical-reports. Mots-clés FR — document Typst, compiler un fichier .typ, gabarit, modèle de document, thèse, rapport, mise en page, bibliographie, convertir de LaTeX, PDF accessible, formules mathématiques, paquets, alternative à LaTeX.
license: MIT
---

# Typst

This skill covers the tool. Content and structure of reports: `technical-reports`,
`application-notes`, `technical-writing`.

## Version check

- `typst --version`; `typst info` prints version, font and package paths. Typst 0.15.1 is
  current (0.15.0 released 15 June 2026). Pre-1.0: minor releases break things, so pin the version in CI
  and in templates (`typst.toml` `compiler = "0.15.0"`).
- Breaking in 0.15: backslashes in paths are errors (use `/`); removed `path` element (use
  `curve`), `pattern` (use `tiling`), `pdf.embed` (use `pdf.attach`); `--timings` needs a
  file name; `typst eval` supersedes `typst query`; some CSL style names deprecated with a
  warning (e.g. `vancouver` is now `nlm-citation-sequence`); small baseline/layout shifts in boxes and math.
- Breaking in 0.14: type-to-string comparisons removed; empty labels and empty link URLs error.
- Packages declare the compiler they need; an old package on a new compiler is the most
  common breakage. Bump the package version before debugging your own code.

## Setup for professional use

```
main.typ            # content only: #import "template.typ": conf ; #show: conf.with(...)
template.typ        # set/show rules, page, fonts, title block
chapters/*.typ      # #include "chapters/intro.typ"
figures/  data/  refs.bib (or refs.yml)  fonts/   (commit fonts with a permissive license)
```

- Commit sources and `fonts/`; ignore `*.pdf` outputs unless releases need them. Text-based,
  so git diff/merge works; one sentence per line keeps diffs small.
- `--root .` sets the project root; files outside it are unreachable (absolute paths
  in Typst resolve against the root, not the filesystem).
- Fonts: Typst embeds its default fonts (Libertinus Serif, New Computer Modern, DejaVu Sans
  Mono). Make builds reproducible with `--font-path fonts --ignore-system-fonts`; list what it
  sees with `typst fonts --variants`.
- Package cache: `@preview` packages download once into the cache dir (Linux
  `~/.cache/typst/packages`, Windows `%LOCALAPPDATA%\typst\packages`). Local packages:
  `{data-dir}/typst/packages/local/name/version/` imported as `@local/name:version`.

## Core workflow

1. Start: `typst init @preview/charged-ieee:0.1.4 paper` (or your template), or a blank
   `main.typ`. Always import packages with an exact version: `#import "@preview/cetz:0.5.3"`.
2. Iterate: `typst watch main.typ` or Tinymist preview (instant, click-to-jump both ways).
3. Style with rules, never by formatting each element:
   - `#set text(font: "Libertinus Serif", size: 11pt, lang: "en")`, `#set page(paper: "a4",
     margin: 2.5cm, numbering: "1")`, `#set par(justify: true)`, `#set heading(numbering: "1.1")`.
   - `#show heading.where(level: 1): it => { pagebreak(weak: true); it }` to transform;
     `#show link: underline`; `#show "Typst": name => box[#name]` for text matches.
   - Templates are functions: `#let conf(title: none, doc) = { set page(...); ...; doc }`
     and `#show: conf.with(title: [Report])` at the top of `main.typ`.
4. Cross-reference: label after the element `<fig:loop>`, refer with `@fig:loop`. Equation
   references need `#set math.equation(numbering: "(1)")`.
5. Build: `typst compile main.typ build/main.pdf`; multi-page images with a page
   pattern `typst compile main.typ out/p{0p}.png --ppi 200`.
6. Before sharing: no warnings in the CLI output, every figure has alt text, fonts are the
   intended ones (`pdffonts`).

## Content essentials

| Element | Idiom |
|---|---|
| Math | `$x^2$` inline, `$ x^2 $` (spaces) display; `frac(a, b)` or `a/b`; `mat(1, 2; 3, 4)`; `vec`, `cases`, `sum_(i=1)^n`; multi-letter names need a function or quotes (`"Re"`) |
| Figure | `#figure(image("figures/bode.svg", alt: "Bode plot ..."), caption: [Loop gain ...]) <fig:bode>` |
| Table | `#figure(table(columns: (auto, 1fr), align: (left, right), table.header[*Part*][*Value*], [R1], [4.7 kΩ]), caption: [...])`; booktabs look with `stroke: none` + `table.hline()` |
| Numbers, units | `zero` (`#num[1.2e-3]`, `#zi.V[3.3]`, `format-table` for decimal-aligned columns) or `unify` (`#qty("3.3", "volt")`, siunitx-like) |
| Code | Raw blocks with a language tag are highlighted natively; `codly` adds line numbers, highlights and frames; `#raw(read("src/main.c"), lang: "c", block: true)` to include files |
| Bibliography | `#bibliography("refs.bib", style: "ieee")` (default style ieee); cite `@key` or `#cite(<key>, form: "prose")`; Hayagriva `.yml` for richer fields; CSL file path for any other style; several bibliographies with `target:` (0.15) |
| Diagrams | `cetz` (TikZ-like canvas), `cetz-plot` / `lilaq` (data plots), `fletcher` (arrows, flowcharts, state machines, commutative diagrams), `zap` (electronic schematics), `circuiteria` (block-level digital circuits) |
| Theorems, slides | `theorion` or `great-theorems`; `touying` for presentations |

Check current versions on Typst Universe; the versions above were current in Nov 2026.

## Scripting (what experts use)

- Everything is an expression: `#let`, `#if`, `#for x in arr [...]`, closures `(x) => x * 2`,
  dictionaries, `array.map/filter/fold`, `str.split`, `calc.*`.
- Data in: `csv("data/run.csv")`, `json(...)`, `yaml(...)`, `toml(...)`, `read(...)`
  (paths resolve relative to the current file). Generate tables from CSV with a loop instead
  of pasting numbers, so figures and text cannot drift apart.
- `context` is required to read anything that depends on position or document state:
  `#context counter(page).get()`, `#context here().position()`, `query(heading)`.
- `state("key", init)` with `.update(f)` and `context s.get()` for running totals or
  conditional content; prefer counters for numbering.
- Inputs from CLI: `typst compile --input draft=true main.typ`, read with
  `sys.inputs.at("draft", default: "false")` (always strings).
- Output-dependent code: `#context if target() == "html" [...] else [...]`.

## Export: PDF, accessibility, HTML

- PDF is tagged by default (baseline accessibility). `--pdf-standard ua-1` enables PDF/UA-1
  checks: set `#set document(title: [...])` and `#set text(lang: ...)`, give every image
  `alt:`, write natural-language descriptions for math, wrap decoration in `pdf.artifact`.
  PDF/UA-2 is not supported yet.
- PDF/A: `--pdf-standard a-2b` (also `a-1a/1b`, `a-2a/2u`, `a-3*`, `a-4`, `a-4f`, `a-4e`);
  since 0.15 several compatible standards at once (e.g. `ua-1` and `a-2a`). Attach source data
  with `pdf.attach` (PDF/A-3). Validate with veraPDF.
- `--no-pdf-tags` makes the file inaccessible and blocks PDF/UA and accessible PDF/A levels;
  avoid it.
- HTML export is experimental: `--features html --format html` (or `TYPST_FEATURES=html`);
  0.15 adds MathML equations and minified output (`--pretty` to format). Multi-file bundle
  export (pages, PDFs, assets from one project) is also experimental. Not for production
  sites yet: use `docs-as-code` tooling for websites.

## Migrating from LaTeX

| Easier in Typst | Harder or missing |
|---|---|
| Templates and styling (show rules vs `\renewcommand` hacks) | Journal and conference classes: only a few venues accept Typst |
| Compile speed (incremental, milliseconds) and error messages | arXiv does not accept Typst sources (upload the PDF) |
| Scripting, loops over data, conditional content | Some niche packages (advanced chemistry, linguistics, music) have no equivalent |
| Fonts and Unicode out of the box | Microtypography (protrusion exists; expansion and fine kerning less mature than `microtype`) |
| Package manager built in, pinned versions | Pre-1.0 breaking changes each minor release |

- Convert a draft with `pandoc -f latex -t typst main.tex -o main.typ`, then rewrite the
  preamble as a template by hand; macros do not translate.
- Keep the `.bib` as is; Typst reads BibLaTeX `.bib` directly.
- `mitex` renders LaTeX math strings inside Typst for bulk-imported equations.

## Automation and CI

```yaml
- uses: actions/checkout@v7
- uses: typst-community/setup-typst@v5
  with: { typst-version: 0.15.1 }
- run: typst compile --root . --font-path fonts --pdf-standard ua-1 main.typ main.pdf
```

- Cache the package dir between runs or vendor packages; Typst Universe outages then do not
  break builds.
- `typst compile --deps deps.json --deps-format json` lists every file read (for Make or
  incremental CI); `typst eval` extracts metadata (e.g. labelled values) for scripts.
- Publish a package or template: `typst.toml` manifest, PR to `typst/packages`; follow its
  naming and license rules.

## Editors

Tinymist (LSP, preview, formatter via typstyle, PDF export) is the standard: VS Code extension
"Tinymist Typst"; Zed's Typst extension uses Tinymist too. Pin the Tinymist compiler version
to the CLI version you build with, or previews and CI disagree. Editor setup: `vscode-and-zed`.
The typst.app web editor offers real-time collaboration (free tier; paid plans add storage and
features).

## Traps

| Trap | Fix |
|---|---|
| `file not found (searched at ...)` for an image outside the folder | Set `--root` to the project root |
| Package fails after upgrading Typst | Bump the package version; check its `compiler` field |
| `set` rule inside a function has no effect afterwards | Set rules are scoped to the enclosing block; apply them in the template's returned body |
| Show rule recursion or style lost | Use `it => ...` and return `it` or its fields; avoid `show: x => x` loops |
| `context` value is `none` or stale | Wrap the whole expression in `context`; it may need more layout iterations (Typst runs up to 5) |
| Different fonts locally vs CI | `--ignore-system-fonts --font-path fonts` everywhere |
| Citation style name deprecation warning after 0.15 | Use the renamed style (check the bibliography docs) |

## High-value shortcuts

Tinymist in VS Code: "Typst Preview" command (side-by-side live preview, click to jump);
export to PDF/PNG/SVG from the command palette (Ctrl+Shift+P, type "Typst"); Ctrl+click
on a reference or import to jump to its target.

## Platform notes

- Windows: single binary (`winget install --id Typst.Typst`); WSL2 users should run the
  Linux binary inside WSL and keep projects on the Linux filesystem for fast `watch`.
- Fonts installed on Windows are invisible to WSL Typst; pass `--font-path /mnt/c/Windows/Fonts`
  only for local drafts, never in CI.

Slide decks with Touying and choosing a slides tool: see `presentations-slides`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `typst compile` with the pinned version, `--root` and committed fonts succeeds with no
  warnings, locally and in CI.
- Every package import has an exact version that supports the pinned compiler.
- Figures have alt text and captions; references and citations resolve (no `??`).
- If accessibility or archiving is required, the export uses `--pdf-standard ua-1` (and/or
  a PDF/A level) and veraPDF passes.
