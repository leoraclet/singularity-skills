---
name: inkscape
description: Inkscape 1.x vector editing and automation — Layers and Objects dialog, path operations and Shape Builder, node editing, clones and symbols, align and distribute, Live Path Effects, text on path, exporting PNG/PDF/EPS/plain SVG and optimized SVG, PDF+LaTeX (pdf_tex) figures for papers, command-line export and `--actions` batch scripts, Python extensions with inkex (.inx + .py), laser cutter and pen plotter files (hairlines, mm units, DXF), icon and diagram workflows, and handing SVG to Manim, LaTeX, Typst, or Blender. Use when editing or creating .svg files in Inkscape, running the `inkscape` CLI for conversion or batch export, writing an Inkscape extension, preparing figures for a paper or slides, or making laser-cut / vinyl / plotter artwork. Mots-clés FR — dessin vectoriel, éditeur vectoriel, fichier SVG, logo, icône, vectorisation, tracé, découpe laser, traceur, export PNG ou PDF, figure pour un article, schéma, extension Inkscape, traitement par lots.
license: MIT
---

# Inkscape

Inkscape's native format is Inkscape SVG (SVG plus `inkscape:`/`sodipodi:` metadata). Keep that
as the editable source; every other file is a build product made by an export command.

## Version check

`inkscape --version`. As of Nov 2026 the stable line is **1.4.x (1.4.4)**; 1.5 is in development
(tabs, new PDF engine, multipage format that 1.4.2 and older cannot open). Facts that matter:

- 1.0 replaced the whole CLI: `-e/--export-png`, `-A`, `--verb`, `-z` are gone. Use
  `--export-filename`/`--export-type` and `--actions`. Old forum answers mostly use 0.92 syntax.
- 1.2: Layers and Objects merged into one dialog; multipage documents; Export dialog redone.
- 1.3: Shape Builder tool (`X`), on-canvas pattern editing, Document Resources dialog.
- 1.4: Filter Gallery, Swatches dialog refresh, Affinity Designer import, many new CLI actions
  (SVG 1.1 down-conversion, strip Inkscape data, unlink clones, stroke to path, PNG compression).

Check the installed version before using a newer action: `inkscape --action-list | grep name`.

## Setup for professional use

- Preferences (`Ctrl+Shift+P`): Behavior, Transforms: "Store transformation: Optimized" and
  "Scale stroke width" off for technical drawings; Input/Output, SVG output: set numeric precision
  (5 to 6) for small diffs. Imported Images: link, not embed, for large rasters.
- Document Properties (`Ctrl+Shift+D`): set display units and **scale so 1 user unit = 1 mm
  (or 1 px for screen work)**; a mismatched scale is the root of most sizing bugs.
- Templates: save a configured blank as a template (File, Save Template) for figure, slide, and
  laser documents with fonts, palette, and page size preset.
- Version control: commit the Inkscape SVG source; gitignore exports, or regenerate them in a
  build step. SVG is XML, so diffs work if you avoid re-saving untouched files (Inkscape rewrites
  ids and precision). Linked images use relative paths; check `sodipodi:absref` does not leak
  local paths.
- WSL2: use the Windows build for GUI work; for scripts either the Windows `inkscape.com`
  (console binary, takes Windows paths: `wslpath -w`) or the Linux package inside WSL. Do not mix
  font sets: Linux Inkscape sees only WSL fonts.

## Core workflow (figure or diagram)

1. Start from the right template and page size (final print size, not "big then scale").
2. Structure with **layers** (sublayers for background, artwork, labels, annotations) in the
   Layers and Objects dialog (`Ctrl+Shift+L`); lock what you are not editing. Give important
   objects ids in Object Properties (`Ctrl+Shift+O`) so scripts can export them.
3. Draw with snapping on (`%` toggles); use the grid for diagrams. Use Align and Distribute
   (`Ctrl+Shift+A`) with "relative to" set deliberately (first selected, page, selection).
4. Build shapes from primitives with path operations: Union `Ctrl++`, Difference `Ctrl+-`,
   Intersection `Ctrl+*`, Division `Ctrl+/`, Cut Path `Ctrl+Alt+/`, or Shape Builder `X` for
   click-to-merge regions. Clean up with node editing (`N`): Simplify `Ctrl+L` sparingly.
5. Repeat elements as **clones** (`Alt+D`; Select Original `Shift+D`) or **symbols** (Object, Symbols
   dialog), so one edit updates all.
6. Text: real text while editing; convert a **copy** to paths only for outputs that need it.
7. Export with a command (below) so it is reproducible; open the output to check.

## Advanced techniques

- **Live Path Effects** (`Ctrl+&`): non-destructive. Workhorses: Corners (fillet/chamfer), Offset,
  Pattern Along Path, Taper Stroke, Power Stroke, Boolean Operation, Measure Segments (dimensions
  for technical drawings), Roughen, Bend. Flatten them (Path, Object to Path) before exporting to
  tools that ignore LPEs (most do not read them; they get the computed path only if flattened or
  saved as plain SVG).
- **Text on path**: select text and path, Text, Put on Path; shift start with
  `startOffset` in the XML editor. Flow text into a shape: Text, Flow into Frame (SVG 2 text: use
  the 1.4 action to convert to SVG 1.1 text for other renderers).
- **Clones with tiling**: Edit, Clone, Create Tiled Clones for patterns and grids.
- **Markers and arrows**: markers dialog in Fill and Stroke; for exports to other tools run
  Stroke to Path so arrows survive.
- **XML editor** (`Ctrl+Shift+X`): set ids, `viewBox`, attributes exactly; faster than dialogs for
  precise edits.
- **Command palette** (`?`): run any action by name, including the 1.4 cleanup actions.
- **Icons**: 16/24/32 px page with pixel grid, snap to whole pixels, strokes on half-pixel
  centers, `currentColor` fills set in the XML editor, export plain SVG then SVGO
  (`svg-vector-graphics`). Use multipage for an icon set and `--export-page`/`export-id` per icon.

## Automation and scripting

Command line (1.x syntax; read [references/cli-and-extensions.md](references/cli-and-extensions.md)
for the full action cookbook and an inkex extension template):

```bash
inkscape fig.svg --export-type=pdf --export-filename=fig.pdf                 # vector PDF
inkscape fig.svg -o fig.png --export-dpi=300 --export-area-drawing           # raster
inkscape fig.svg -o fig.plain.svg --export-plain-svg --export-text-to-path   # for other tools
inkscape fig.svg --export-type=pdf --export-latex                            # fig.pdf + fig.pdf_tex
inkscape icons.svg --export-id="home;search" --export-id-only --export-type=svg,png  # per object
inkscape --actions="export-id:logo;export-id-only;export-filename:logo.png;export-do" a.svg
```

- Each export option has an action (drop `--`, replace `=` by `:`); `export-do` writes, so one
  call can export several files. Batch many files with `--shell` (actions read line by line from
  stdin) instead of one process per file: much faster.
- Editing without export: `--actions="..."` plus `--export-overwrite` saves in place; use
  `--batch-process` when only actions are given.
- Query geometry for scripts: `inkscape --query-all fig.svg` prints id,x,y,w,h per object.
- **Extensions** (Python, `inkex`): an `.inx` (menu and parameters) plus a `.py` subclassing
  `inkex.EffectExtension`; drop both in the user extensions folder (`inkscape
  --user-data-directory`, then `extensions/`). `inkex` is also usable headless on SVG files
  (`python my_ext.py --id=rect1 in.svg > out.svg`) and testable with pytest.
- CI: install the Linux package (or AppImage) headless; no display is needed for export.
  Make a `Makefile` rule `%.pdf: %.svg` so figures rebuild when sources change.

## Laser cutting, vinyl, and plotters

- Document units mm, scale 1 user unit = 1 mm; page = material size.
- Cut lines: stroke only, no fill, **hairline** stroke width (Fill and Stroke, unit "Hairline";
  exported to other renderers as a 1 px non-scaling stroke) or the width your machine's software
  expects (often 0.01 to 0.1 mm), color-coded per operation (e.g. red cut, blue score, black
  raster engrave). Check your machine software's color table.
- Before export: Object to Path on everything, unlink clones, text to path, remove hidden and
  duplicate overlapping lines (double cuts burn), Path, Combine where order does not matter.
- Formats: plain SVG or PDF for most laser software (LightBurn, Glowforge, xTool); DXF (Save As,
  Desktop Cutting Plotter R14) for CAD-centric tools; HPGL for cutters/plotters; pen plotters
  like AxiDraw use their own Inkscape extension. View, Display Mode, Visible Hairlines to see
  them when zoomed out. Check scale by exporting a 100 mm test square first.

## Integration with other tools

| Target | Do |
|---|---|
| LaTeX paper (`latex`) | Export PDF + LaTeX; in the document `\usepackage{graphicx,xcolor}`, `\def\svgwidth{\columnwidth}`, `\input{fig.pdf_tex}` so labels use the paper's fonts and math. Or the CTAN `svg` package (`\includesvg`, needs `--shell-escape` and Inkscape on PATH) |
| Typst (`typst`) | `#image("fig.svg")` directly; text to path or install the same fonts, check rendering |
| Manim (`manim`) | Plain SVG, text to path, no filters or masks, LPEs flattened; `SVGMobject("fig.svg")`; index parts by drawing order |
| Blender (`blender`) | File, Import, Scalable Vector Graphics: curves you can extrude; Object to Path first, closed paths for fills |
| Web and apps | Plain SVG then SVGO (`svg-vector-graphics`); keep `viewBox`, add `title` |
| Raster/video pipelines | PNG at target pixel size, or `--export-type=png` per page/id (`media-processing`) |

Diagram content and figure design rules: `technical-diagrams`.

## Traps and fixes

| Symptom | Fix |
|---|---|
| `--export-png` / `-e` / `--verb` unknown | 0.92 syntax; use `-o x.png` and `--actions` |
| Exported size wrong (e.g. 3.78x) | Document scale/units mismatch (px vs mm); fix in Document Properties, re-export |
| Strokes thicken or thin when scaling | "Scale stroke width" toggle in the selector toolbar; set explicitly |
| Text changes font on another machine or in Manim/Blender | Not installed there; export a text-to-path copy, or embed fonts in PDF |
| Clipped/filtered objects look different elsewhere | Other renderers lack filter support; rasterize that part or simplify |
| pdf_tex labels misplaced or overflowing | Labels left-aligned and short; use `\svgwidth`, avoid font scaling in LaTeX; re-export after edits |
| "Optimized SVG" breaks the file | Scour-based and unmaintained; save plain SVG, run SVGO with `viewBox` kept |
| Laser does double cuts or skips lines | Duplicate overlapping paths, fills instead of strokes, or groups with transforms; flatten and dedupe |
| CLI slow over many files | One process with `--shell`, not a loop of launches |
| Windows CLI prints nothing | Use `inkscape.com` (console) not `inkscape.exe` in scripts |

## High-value shortcuts

| Key | Action |
|---|---|
| `?` | Command palette |
| `Ctrl+Shift+L` / `Ctrl+Shift+A` / `Ctrl+Shift+F` | Layers and Objects / Align / Fill and Stroke |
| `Ctrl+Shift+E` | Export dialog |
| `Ctrl++` `Ctrl+-` `Ctrl+*` `Ctrl+/` | Union / Difference / Intersection / Division |
| `X` | Shape Builder |
| `N`, `Ctrl+L` | Node tool, Simplify |
| `Ctrl+Shift+C` | Object to Path |
| `Ctrl+K` / `Ctrl+Shift+K` | Combine / Break Apart |
| `Alt+D` / `Shift+D` | Clone / Select original |
| `Ctrl+&` | Path Effects dialog |
| `Ctrl+Shift+X` | XML editor |
| `5` / `3` | Fit page / zoom to selection |

Shortcuts are configurable; check Preferences, Keyboard if one differs.

For laser safety, kerf compensation, material tests and CNC routing, see `laser-cutting-cnc`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The Inkscape SVG source is committed and every delivered file regenerates from it with a
  scripted `inkscape` command.
- Outputs open correctly in the target (paper PDF, Manim, Blender, laser software, browser) at
  the intended physical or pixel size; text renders in the intended font or is outlined.
- Laser/plotter files: stroke-only, correct units and colors, no duplicate paths, test square
  measured.
