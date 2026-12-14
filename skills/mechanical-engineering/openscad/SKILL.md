---
name: openscad
description: Expert OpenSCAD code CAD — stable 2021.01 vs the 2026.11 line and nightly snapshots with the fast Manifold backend, modules, functions and children(), list comprehensions, Customizer parameters, BOSL2 and other libraries, hull/minkowski performance, $fn/$fa/$fs rules, linear_extrude/rotate_extrude, import/surface, command-line rendering (-o stl/3mf/png, -D overrides), CI pipelines, multi-color 3MF export, and when to switch to CadQuery or build123d for STEP. Use when writing or debugging .scad files, rendering OpenSCAD headless or in CI, generating parametric parts or variants for 3D printing, speeding up a slow render, or exporting STL/3MF from OpenSCAD. Mots-clés FR — OpenSCAD, CAO par code, modélisation paramétrique, fichier .scad, rendu en ligne de commande, export STL, export 3MF, personnalisation de paramètres, rendu lent, impression 3D, intégration continue, pièce paramétrique
license: MIT
---

# OpenSCAD

How to write OpenSCAD that renders fast, stays parametric, and exports cleanly. General CAD
practice and format choice live in `cad-modeling`; print design rules in `3d-printing`.

## 1. Version check

Run `openscad --version` and in code `echo(version());`.

| Line | Status (Nov 2026) |
|---|---|
| 2021.01 | Last stable for years; CGAL-only rendering (slow); what distro packages and old tutorials assume |
| 2026.11 | Release candidates RC0/RC1 (Nov 2026); check openscad.org downloads for the final. Manifold is the default 3D backend (`--backend` CGAL\|Manifold); new builtins `textmetrics`, `fontmetrics`, `object()`/`has_key`, `import()` as a function (JSON data), `fragments()`; 3MF import and richer 3MF export options |
| Nightly snapshots | files.openscad.org/snapshots; experimental features (`lazy-union`, `roof`, `vector-swizzle`, `discretization-by-error`, Python engine) via `--enable` or Preferences > Features |

Rules: use 2026.11 (or a snapshot) for anything non-trivial; Manifold turns minutes into
seconds. If a project must stay on 2021.01, avoid new builtins and say so in the README.
Library versions (BOSL2) assume a recent OpenSCAD: check their README.

## 2. Setup for professional use

- Preferences > Advanced: 3D backend Manifold (snapshots older than 2026.11 default to CGAL);
  raise the cache sizes for big models. Features tab: enable only what you use, and document it.
- Libraries: per-user folder (File > Show Library Folder; Windows `Documents\OpenSCAD\libraries`,
  Linux `~/.local/share/OpenSCAD/libraries`) or `OPENSCADPATH`. For reproducible projects
  vendor libraries as git submodules under `lib/` pinned to a commit and set `OPENSCADPATH=lib`.
- External editor: Preferences > Editor or Design > Automatic Reload and Preview with VS Code
  (`vscode-and-zed`); OpenSCAD reloads on save.
- Project layout: `src/part.scad` (top-level calls only), `src/lib/*.scad` (modules, `use`d),
  `params/part.json` (Customizer sets), `Makefile` or script, `out/` ignored by git.
- `.scad` is text: commit it; ignore generated STL/3MF/PNG except release artifacts.

## 3. Core workflow

1. Parameters at the top with Customizer annotations; derived values after a
   `/* [Hidden] */` section.
2. Model in modules with named arguments; one module per physical part; an `assembly()` module
   places parts for preview only.
3. Preview with F5 (OpenCSG), render with F6 before every export; fix every warning.
4. Choose the part to export with a parameter (`part = "lid";`) and `if` branches, so the CLI
   can export each part separately.
5. Verify: bounding box and volume via `--summary` (section 6), visual PNG check, slicer import.

```openscad
/* [Size] */
width   = 60;   // [20:1:200]
wall    = 2.4;  // [0.8:0.4:5]
part    = "box"; // [box, lid, both]
/* [Hidden] */
$fa = 1; $fs = 0.4;          // resolution by size, not a global $fn
eps = 0.01;                  // overlap to avoid coincident faces

module box(w = width, t = wall) {
  difference() {
    cube([w, w, 30]);
    translate([t, t, t]) cube([w - 2*t, w - 2*t, 30]);   // open top: extends past
  }
}
if (part == "box" || part == "both") box();
```

## 4. Language rules experts rely on

- Variables are immutable and lexically scoped; the **last assignment in a scope wins** for the
  whole scope. Use `let()` and functions, not reassignment.
- `use <lib.scad>` imports modules/functions only (no top-level code or variables);
  `include <lib.scad>` pastes the file. BOSL2 needs `include <BOSL2/std.scad>`.
- `children()`, `children(i)`, `$children` make operator modules:
  `module mirror_copy(v=[1,0,0]) { children(); mirror(v) children(); }`.
- List comprehensions build geometry data:
  `pts = [for (i = [0:n-1]) let(a = i*360/n) r*[cos(a), sin(a)]];` then `polygon(pts)`;
  `each` flattens, `[for (...) if (cond) x]` filters; function literals
  `f = function(x) x*x;` enable higher-order helpers.
- `$` variables (`$fn`, `$fa`, `$fs`, custom `$tol`) are dynamically scoped: pass tolerance
  down the tree without threading arguments.
- Modifiers for debugging: `#` highlight, `%` transparent background (not rendered),
  `!` render only this, `*` disable.
- `assert(cond, "msg")` on module inputs; `echo()` for values; `--hardwarnings` in CI.

## 5. Resolution and performance

- Fragments: if `$fn > 0` it wins (min 3); else `ceil(max(min(360/$fa, 2*PI*r/$fs), 5))`.
  Defaults `$fa=12`, `$fs=2` are coarse. Set `$fa=1; $fs=0.4` (around a 0.4 mm nozzle) and use
  `$fn` only locally (hex nut `$fn=6`, or matching mating parts). A global `$fn=128` makes a
  2 mm pin as heavy as a 200 mm ring.
- Preview fast, export fine: `$fs = $preview ? 1 : 0.4;`.
- `minkowski()` costs roughly the product of both shapes' complexity; prefer 2D `offset(r=...)`
  then extrude, `hull()` of spheres/cylinders at corners, or BOSL2 `cuboid(rounding=...)`.
- `hull()` is cheap (convex hull of points); chain hulls pairwise for swept shapes.
- Wrap expensive, reused subtrees in `render()` to cache them; with Manifold most models no
  longer need it.
- Coincident faces cause preview flicker and degenerate unions: extend cutters by `eps` past
  the surface.
- Many small unions in loops: one `union()`/`for` is fine with Manifold; with CGAL, batch them.

## 6. 2D to 3D, import

- `linear_extrude(height, center, twist, slices, scale)`; for twist set `slices` explicitly.
- `rotate_extrude(angle=...)`: the 2D profile must lie entirely on the +X side of the Y axis.
- `offset(r=)` rounds, `offset(delta=, chamfer=)` keeps corners; shell = `difference(){ offset(r=t) s(); s(); }`.
- `import("part.stl")`, `import("plate.svg")`, `import("outline.dxf", layer="cut")`; meshes must be
  watertight or Manifold rejects them (repair first). `surface(file="height.png", center=true)`
  for height maps (scale Z afterwards). 2026.11: `data = import("cfg.json");` reads data.
- Text: `text(str, size, font="Liberation Sans:style=Bold", halign="center")`; ship the font
  or use the bundled Liberation fonts so CI renders the same.

## 7. Command line and CI

```bash
openscad -o out/box.stl --export-format binstl src/part.scad       # binary STL (CLI default is ASCII)
openscad -o out/lid.3mf -D 'part="lid"' -D width=80 src/part.scad   # string values need inner quotes
openscad -o out/a.3mf -p params/part.json -P large src/part.scad    # Customizer parameter set
openscad -o out/box.png --render --autocenter --viewall --imgsize=1200,900 \
         --colorscheme=Tomorrow src/part.scad                         # preview image for review
openscad -o out/box.stl --summary all --summary-file out/box.json src/part.scad  # bbox, volume, time
openscad -o out/f.png --animate 60 src/anim.scad                    # frames f00000.png... using $t
openscad -o out/box.3mf -O export-3mf/color-mode=model src/part.scad   # list keys: --help-export
openscad -d out/box.d -o out/box.stl src/part.scad                  # make dependency file
```

- `--backend Manifold` forces the fast engine on builds where CGAL is still the default.
- Linux CI without a display: PNG export may need `xvfb-run -a openscad ...` (STL/3MF do not).
  Docker images: `openscad/openscad` (tags `trixie`, `bookworm`, `dev`; pin a dated tag).
- CI job: render every part with `--hardwarnings`, parse the summary JSON and assert bounding
  box/volume ranges, upload STL/3MF/PNG artifacts; use `make -j` with `-d` dep files to only
  rebuild changed parts.
- Windows: `openscad.com` is the console wrapper (prints to the terminal); `openscad.exe` detaches.

## 8. Multi-part and multi-color 3MF

- Default: top level is unioned into one object. For separate objects in one 3MF, the
  experimental `lazy-union` feature exports top-level children as separate objects; verify in
  the slicer.
- Colors: with Manifold, `color()` survives into 3MF (`export-3mf/color-mode=model`); slicers map
  colors/materials differently, so check the filament assignment in the slicer.
- Most robust route: export each part (`-D part="..."`) to its own 3MF/STL with a shared origin,
  then assemble in the slicer as parts of one object (`slicers-orcaslicer-cura`).

## 9. Libraries

| Library | Use for |
|---|---|
| BOSL2 | Attachments/anchors (`attach`, `position`), rounding, threads and screws, sweeps, VNF polyhedra; the default general library |
| NopSCADlib | Vitamins (screws, bearings, electronics), BOM and assembly views for full projects |
| threads-scad | Minimal printable ISO threads (stable, rarely changes) |
| UB.scad | Large maker-oriented helper set |

Pin library commits; BOSL2 is pre-1.0 and renames things.

## 10. When to leave OpenSCAD

Need STEP for a machine shop, true fillets on arbitrary edges, or selecting faces of the
result: use build123d or CadQuery (B-rep, OpenCascade; see `cad-modeling`), or FreeCAD
(`freecad`, which can import .scad via its OpenSCAD workbench). OpenSCAD output is mesh only.

## 11. Traps and fixes

| Symptom | Fix |
|---|---|
| Render takes minutes | 2021.01/CGAL: switch to Manifold build; remove `minkowski`; lower `$fn` |
| Preview fine, F6 shows nothing / "not 2-manifold" | Coincident faces or zero-thickness walls: add `eps` overlap; repair imported meshes |
| Variable "does not change" in loop | Immutable scoping: compute with `let`/comprehension |
| Circles faceted, holes print small | `$fs` too large; also add hole clearance (`3d-printing`) |
| `-D name=foo` ignored or error | Strings need `-D 'name="foo"'`; the variable must exist at top level |
| Library module not found in CI | `OPENSCADPATH` not set or submodule not checked out |
| STL huge | Global `$fn` too high; binary STL; prefer 3MF |
| rotate_extrude error | Profile crosses the Y axis |

## 12. Shortcuts that matter

F4 reload and preview, F5 preview, F6 render, F7 export STL, Alt plus mouse wheel on a number
to step it (editor), Ctrl+D/Ctrl+Shift+D comment/uncomment (check Help > Keyboard shortcuts).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `openscad --hardwarnings -o part.3mf` renders each part with no warnings on the pinned version and backend.
- Summary JSON bounding box/volume match expectations; a PNG preview was checked.
- Parameters have Customizer annotations; no global `$fn`; libraries pinned.
- Exported 3MF/STL imports in the slicer with correct units, part count, and colors.
