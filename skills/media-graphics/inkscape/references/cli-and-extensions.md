# Inkscape CLI actions and inkex extensions

## Contents
- Export options worth knowing
- Action recipes
- Shell mode for batches
- Makefile pattern
- Extension template (.inx + .py)
- Testing and running extensions headless

## Export options worth knowing

| Option | Effect |
|---|---|
| `-o FILE`, `--export-filename` | Output; type inferred from extension |
| `--export-type=pdf,png` | Several types in one go (file name from input) |
| `-C` / `-D` / `-a x0:y0:x1:y1` | Area: page / drawing bbox / explicit |
| `--export-area-snap` | Snap bitmap area to whole pixels (crisp icons) |
| `-d DPI`, `-w`, `-h` | Bitmap resolution or pixel size |
| `--export-margin=N` | Margin around the area |
| `--export-page=all\|n[,a-b]` | Pages of a multipage document |
| `-i ID[;ID]`, `-j` | Export objects by id; `-j` hides everything else |
| `-l`, `--export-plain-svg` | Strip Inkscape/Sodipodi namespaces |
| `-T`, `--export-text-to-path` | Outline text (PDF/PS/EPS/SVG) |
| `--export-latex` | PDF/PS/EPS without text plus `.pdf_tex` overlay |
| `--export-pdf-version=1.5`, `--export-ps-level=3` | Format versions |
| `--export-png-color-mode=RGBA_8`, `--export-png-compression=0..9`, `--export-png-antialias=0..3` | PNG details |
| `-b COLOR`, `-y OPACITY` | Background for bitmaps |
| `--export-ignore-filters` | Vector output without rasterized filters |
| `--export-overwrite` | Save the input in place after actions |
| `-p`, `--pipe` | Read SVG from stdin |
| `--pages`, `--pdf-poppler` | PDF import: which page, Poppler import (text as paths) |

Confirm against `inkscape --help` for the installed version; `inkscape --action-list` lists
every action with its argument hint.

## Action recipes

```bash
# Rotate every ellipse 30 degrees and save in place
inkscape --actions="select-by-element:ellipse;transform-rotate:30" --export-overwrite a.svg

# Two exports of one object with different backgrounds
inkscape --actions="export-id:Logo;export-id-only;export-background:white;export-filename:logo_w.png;export-do;export-background:black;export-filename:logo_b.png;export-do" brand.svg

# Clean a file for other tools (1.4 actions; names vary, check --action-list)
inkscape --action-list | grep -i -E "clone|stroke|svg1|clean|vacuum"

# Bounding boxes of all objects (CSV: id,x,y,w,h in user units)
inkscape --query-all fig.svg
```

`select-by-id`, `select-by-class`, `select-by-element`, `select-all`, `select-clear` set the
selection; transforms, path operations (`path-union`, `path-difference`, ...), and object
actions act on it. Actions run in order; `export-do` can repeat. Actions prefixed `win.` in the
action list (e.g. `path-offset`, `path-reverse`) need a GUI window (`--with-gui`); `app.` ones
run headless.

## Shell mode for batches

One Inkscape process for many files is much faster than a launch per file.

```bash
{
  for f in figs/*.svg; do
    echo "file-open:$f; export-type:pdf; export-latex; export-filename:${f%.svg}.pdf; export-do; file-close"
  done
} | inkscape --shell
```

Errors print to stderr per line; check that every expected output exists afterwards.

## Makefile pattern

```make
SVGS := $(wildcard figs/*.svg)
figs/%.pdf: figs/%.svg
	inkscape $< --export-type=pdf --export-latex --export-filename=$@
all: $(SVGS:.svg=.pdf)
```

## Extension template (.inx + .py)

Put both files in the user extensions folder (path printed by `inkscape --user-data-directory`,
then `extensions/`; on Windows usually `%APPDATA%\inkscape\extensions`). Restart Inkscape to
load a new `.inx`; edits to the `.py` apply on the next run.

`hairline_cut.inx`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<inkscape-extension xmlns="http://www.inkscape.org/namespace/inkscape/extension">
  <name>Set Cut Lines</name>
  <id>org.example.hairline_cut</id>
  <param name="width_mm" type="float" min="0.001" max="5" precision="3" gui-text="Stroke width (mm)">0.01</param>
  <param name="color" type="string" gui-text="Stroke color">#ff0000</param>
  <effect>
    <object-type>path</object-type>
    <effects-menu><submenu name="Laser"/></effects-menu>
  </effect>
  <script>
    <command location="inx" interpreter="python">hairline_cut.py</command>
  </script>
</inkscape-extension>
```

`hairline_cut.py`:

```python
import inkex

class HairlineCut(inkex.EffectExtension):
    def add_arguments(self, pars):
        pars.add_argument("--width_mm", type=float, default=0.01)
        pars.add_argument("--color", default="#ff0000")

    def effect(self):
        width = self.svg.viewport_to_unit(f"{self.options.width_mm}mm")  # mm to user units
        targets = self.svg.selection.filter(inkex.PathElement) or self.svg.descendants().filter(inkex.PathElement)
        for el in targets:
            el.style["fill"] = "none"
            el.style["stroke"] = self.options.color
            el.style["stroke-width"] = width

if __name__ == "__main__":
    HairlineCut().run()
```

Notes:
- Parameter `name` in the `.inx` must match the `--option` name in `add_arguments`.
- Base classes: `EffectExtension` (modify document), `OutputExtension` (save as),
  `InputExtension` (open), `GenerateExtension` (insert new content), `ColorExtension` (recolor).
- Use `viewport_to_unit` / `to_dimensionless` for units; never assume 1 user unit = 1 px.
- Messages to the user: `inkex.errormsg("...")` (stderr); do not print to stdout (that is the SVG).

## Testing and running extensions headless

```bash
python hairline_cut.py --width_mm=0.02 input.svg > output.svg    # needs inkex importable
uv add inkex   # or use Inkscape's bundled Python, which ships inkex matching the app
```

The bundled `inkex` matches the Inkscape version; the PyPI release can lag behind it (check
both). The extensions repo uses pytest with `ComparisonMixin` tests that compare output against
stored reference files; copy that pattern for regression tests.
