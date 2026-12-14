---
name: freecad
description: Expert FreeCAD (1.x and 26.x) workflows — Part Design Body/Sketch modeling, constrained Sketcher geometry, topological naming traps, datum planes, Spreadsheet and expression-driven parametric design, Assembly workbench, TechDraw drawings with tolerances and GD&T, FEM with CalculiX, CAM toolpaths and post processors, Addon Manager, Python console, macros and freecadcmd headless batch, STEP/STL/3MF export, and versioning .FCStd in git. Use when modeling, assembling, drafting, simulating, or generating G-code in FreeCAD, writing a .FCMacro or Python script, running freecadcmd in CI, fixing a model that breaks after an edit, or handling .FCStd/.FCBak files. Mots-clés FR — FreeCAD, modélisation 3D, CAO, esquisse, Part Design, assemblage, mise en plan TechDraw, cotation, analyse par éléments finis, usinage CAM, G-code, macro Python, export STEP, fichier FCStd, tableur paramétrique
license: MIT
---

# FreeCAD

How to do it fast and well in FreeCAD. What a good model is (design intent, feature order,
formats) lives in `cad-modeling`; part engineering in `mechanical-design`; drawing rules and
GD&T meaning in `technical-drawing`; print rules in `3d-printing`.

## 1. Version check

Run `freecadcmd --version` (Windows: `FreeCADCmd.exe --version`) or Help > About.

| Release | What matters |
|---|---|
| 1.0 (Nov 2024) | Topological-naming mitigation merged, Assembly workbench built in, Path renamed **CAM**, Material system |
| 1.1 (Mar 2026), patch 1.1.4 (Sep 2026) | Body origin uses core datums (old files convert on open; saved 1.1 files may not open correctly in 1.0); bodies allow multiple solids by default; Sketcher external geometry is *defining* by default; Projection/Intersection external-geometry tools; Assembly simulation and BOM; redesigned Hole (tapered, NPT/BSP); TechDraw LandmarkDimension and LinkDimension removed; CAM tool library replaced; config/user-data dirs now versioned (migration offered at startup) |
| 26.3 (RC3 on 27 Nov 2026) | First CalVer release (YY.N, three per year; patches YY.N.P). Check whether it is final and read its release notes before upgrading shared projects |

Pin one version per project (note it in the README); everyone on the team opens files with it.
Files go forward, not reliably backward.

## 2. Setup for professional use

- Preferences > General > Document: enable backup files (`.FCBak`), set a sane count; optionally
  turn off thumbnail saving to cut binary churn.
- Preferences > General > Units: pick one unit schema (e.g. Standard mm/kg/s) and decimals.
- Preferences > Part/Part Design: enable automatic refine after booleans (otherwise leftover
  seam edges multiply and fillets fail).
- Preferences > Import-Export > STEP: choose AP242 if offered, mm, and export legacy
  assemblies only if the receiver needs them. Mesh formats: set the maximum mesh deviation
  (section 6).
- Navigation style: choose one (Blender, Gesture, Touchpad, OpenInventor, ...) in the
  navigation cube menu; mismatched styles are the top cause of "the mouse is broken".
- Macros in a project `macros/` folder, set as the macro path, under git.
- Project layout: `cad/part.FCStd` (one part or assembly per file), `cad/params.FCStd` or a
  Spreadsheet per assembly, `export/` (STEP, 3MF, PDF; generated), `scripts/` (headless build).

## 3. Core workflow: a robust Part Design part

1. New document > Part Design > Create Body. Fill a **Spreadsheet** first with aliases
   (`wall_t`, `bolt_d`, `pcb_w`) and units (`3 mm`).
2. Sketch on a **Body origin plane** (XY/XZ/YZ), never on a generated face. For offset planes
   create a Datum Plane attached to an origin plane with an attachment offset driven by an
   expression (`Params.lid_z`).
3. Sketcher: draw roughly, constrain to zero degrees of freedom (the solver message turns
   green: "Fully constrained"). Use construction geometry for centers and symmetry; avoid
   redundant/conflicting constraints (solver messages list them, click to select). Bind
   dimensions to the spreadsheet (`=` in the dimension dialog, then `Params.wall_t`).
4. Pad/Pocket with Type = Dimension / Through all / Up to face only for stable faces; prefer
   Two dimensions or symmetric over "Up to face" on generated faces.
5. Holes with the Hole feature (thread standard, class, depth, countersink) from sketch points.
6. Patterns via Polar/Linear Pattern or MultiTransform (one pattern feature, not copies).
7. Fillets and chamfers **last**, as late single features; each references edges that may renumber.
8. Test: change each driving alias by +/-20 percent, recompute (Ctrl+R or the recompute button),
   check that nothing is red or shows an exclamation mark in the tree.

Decision rules:
- One Body = one solid part. Multiple parts: one Body each, assembled in Assembly.
- Need surfaces or lofts across bodies: Part workbench or the Curves addon, then back to a Body
  with a BaseFeature.
- Repetitive or table-driven family: drive it from a Spreadsheet, or write it as code CAD
  (`cad-modeling`, build123d) instead of fighting the GUI.

## 4. Topological naming: what 1.0+ fixed and what still bites

1.0+ keeps a persistent element map, so many face/edge references survive upstream edits.
Still fragile:
- Sketches attached to faces whose topology changes (a pocket splits a face; a feature is
  reordered or deleted). Attach to origin/datum planes instead.
- Fillet/chamfer edge lists after the edge count changes upstream.
- External geometry (Sketcher) from generated edges: project from sketches or datums.
- Files from 0.21 or older: references were stored the old way; re-check every feature after
  opening, and re-attach from datums.
- Part workbench booleans and Draft objects are less protected than Part Design features.
Fix order: check the tree for errors, open each failed feature, re-pick the reference, prefer
moving the reference to a datum rather than re-picking a face again.

## 5. Advanced techniques

- **Expressions**: any property accepts `Params.alias`, `Body.Shape.BoundBox.ZMax`,
  conditionals `cond ? a : b`, unit math (`2 * wall_t + 0.2 mm`); reference by label with the
  `<<My Label>>.Length` form. A cyclic dependency error means the graph loops: break it with a
  datum or a separate spreadsheet cell.
- **Spreadsheet configuration tables**: one sheet per variant set, switching via a configuration
  table (right-click a cell range; check current docs), or a master alias selecting rows.
- **ShapeBinder / SubShapeBinder** to bring geometry from another Body or file
  (cross-body references go through binders, never direct face picks).
- **App::Link** and Part containers for repeated parts in assemblies (one source, many links).
- **Assembly workbench**: insert parts (from this or other documents), ground one part, add
  joints (Fixed, Revolute, Slider, Cylindrical, Ball, Distance...). Use joints on datums or
  circular edges; check DOF with simulation (1.1+), generate a BOM. A2plus/Assembly3/Assembly4
  are legacy addons: open old projects with them, start new ones in the built-in workbench.
- **TechDraw**: page from template, base view + projection group (set first/third angle in the
  page), section and detail views, dimensions with tolerances (over/under tolerance
  properties, format spec), datum and feature-control frames from the symbol library, balloons
  linked to the BOM. Export PDF for release, DXF for 2D cutting. Rules in `technical-drawing`.
- **FEM**: Analysis container > material > fixed and force constraints > Gmsh or Netgen mesh >
  CalculiX (`ccx`) solver. Refine the mesh until results converge; sanity rules in
  `mechanical-design` (section on FEA). Check the `ccx` binary path in FEM preferences
  (bundled with official builds); 1.1 also adds electrostatics, truss and membrane elements.
- **CAM**: Job from a Body > stock > tool controllers from the tool library > operations
  (Profile, Pocket, Adaptive, Drilling) > simulate > post process with the post for your
  controller (grbl, linuxcnc, ...). Dry-run the G-code in a viewer before the machine.
- **SheetMetal addon**: base wall, bends, unfold to a TechDraw/DXF flat pattern with the
  correct K-factor of the shop.

## 6. Export: right file, right tolerance

| Target | How |
|---|---|
| Manufacturer / other CAD | Select Bodies (not the document root) > File > Export > STEP. Re-import the STEP in a fresh document: count solids, check units |
| 3D print | Mesh export of the Body as 3MF (or STL in mm); set deviation first |
| Laser / waterjet | TechDraw DXF export of a 1:1 view, or Draft > export DXF of the sketch |
| Drawing | TechDraw > export PDF |

Mesh tolerance: preferences maximum deviation (or `LinearDeflection` in code) around 0.01 mm
for small precise parts, 0.05 mm for large ones; angular deflection around 5 degrees. Too
coarse gives faceted holes that print undersize; too fine bloats files and slows slicers.
Then go to `slicers-orcaslicer-cura`.

## 7. Automation and scripting

- Python console (View > Panels > Python console) echoes every GUI command when "Show script
  commands in python console" is on: do the action once by hand, copy the echo into a macro.
- Macros: Macro > Macros... ; `.FCMacro` files are plain Python; addon macros from
  FreeCAD-macros via the Addon Manager.
- Headless: `freecadcmd script.py` (GUI module unavailable; `--safe-mode` disables addons;
  `-c "code"` runs a string). AppImage: `./FreeCAD.AppImage freecadcmd script.py`.
  Pass inputs by environment variable; `--pass` exists for script args but check how your
  version exposes them in `sys.argv`.

```python
# scripts/build.py : FC_DOC=cad/part.FCStd WALL_T="3 mm" freecadcmd scripts/build.py
import os, FreeCAD as App, Import, MeshPart
doc = App.openDocument(os.environ["FC_DOC"])
sheet = doc.getObject("Spreadsheet")
sheet.set(sheet.getCellFromAlias("wall_t"), os.environ.get("WALL_T", "3 mm"))
doc.recompute()
bad = [o.Label for o in doc.Objects if not o.isValid()]
if bad:
    raise SystemExit(f"recompute failed: {bad}")
body = doc.getObject("Body")
Import.export([body], "export/part.step")
mesh = MeshPart.meshFromShape(Shape=body.Shape, LinearDeflection=0.01,
                              AngularDeflection=0.0873, Relative=False)
mesh.write("export/part.3mf")      # .stl also works; format from extension
print(body.Shape.Volume, body.Shape.BoundBox)   # assert these in CI
```

- Set expressions from code: `obj.setExpression("Length", "Spreadsheet.wall_t * 2")`.
- CI: run the script on each commit with the pinned AppImage (Linux) or the portable build;
  fail on invalid objects, compare volume/bounding box against expected values, upload the
  STEP/3MF as artifacts.
- API reference: the wiki Power users hub and the auto-generated SourceDoc; check signatures
  there, they change between majors.
- Agents driving a running FreeCAD: `freecad-mcp` (see resources); it executes arbitrary
  Python, so keep backups and review code before it runs.

## 8. Integration

- **KiCad** (`kicad`): KiCad StepUp addon loads the board STEP with components, syncs the
  board outline sketch both ways, and exports enclosure-aligned models; constrain the
  enclosure to the board's mounting holes, not to its outline only.
- **Slicers** (`slicers-orcaslicer-cura`): export 3MF per part, one Body per object.
- **OpenSCAD** (`openscad`): the OpenSCAD workbench imports `.scad` as CSG (requires the
  openscad binary path in preferences); fine for reuse, poor for editing.
- **Fusion / AutoCAD** (`fusion-360`, `autocad`): exchange via STEP (3D) and DXF (2D).
- **Blender** (`blender`): export mesh (glTF/OBJ/STL) for renders; never round-trip back.

## 9. Version control of .FCStd

`.FCStd` is a zip (Document.xml, GuiDocument.xml, BREP shapes, thumbnails). Git sees binary.
- `.gitignore`: `*.FCBak`, `*.FCStd1`, `export/` (or commit exports only on release tags).
- Large or many files: Git LFS (`git-advanced`); FreeCAD files do not merge: lock or assign owners.
- Readable diffs: `.gitattributes` line `*.FCStd diff=fcstd`, then
  `git config diff.fcstd.textconv "sh -c 'unzip -p \"\$0\" Document.xml'"`.
- Commit STEP exports at milestones for viewer diffs; keep parameters in a Spreadsheet so
  value changes show in the Document.xml diff.
- Alternative: keep the model as Python (build script or code CAD) and treat `.FCStd` as output.

## 10. Traps and fixes

| Symptom | Fix |
|---|---|
| Feature red after editing an early sketch | Re-attach to origin/datum; re-pick fillet edges; see section 4 |
| "Shape is invalid" / fillet fails | Enable refine; fillet before patterns only if necessary; reduce radius below adjacent edge length |
| Pad result has multiple solids | Sketch has overlapping/open profiles; Sketcher > validate sketch; 1.1+ allows compounds, so it no longer errors |
| Sketch "under-constrained" forever | Select the remaining DOF via the solver message; lock with a coincident to origin |
| Assembly parts fly away on solve | Ground one part; joint references on circular edges or datums; check joint offsets |
| STEP opens with wrong scale elsewhere | Export settings units = mm; export Bodies, not the root document |
| STL holes undersize in print | Mesh deviation too coarse; also add print clearance (`3d-printing`) |
| Addon missing after upgrade | 1.1+ uses versioned config dirs: run the migration or reinstall via Addon Manager |
| Macro works in GUI, fails in freecadcmd | It imports `FreeCADGui` or touches ViewObject; guard with `App.GuiUp` |
| File from 1.1 broken in 1.0 | Expected (origin datum change): upgrade the other machine |

## 11. Shortcuts that matter

`V, F` fit all; `V, S` fit selection; `0`-`6` standard views (0 isometric, 1 front, 2 top,
3 right); `Space` toggle visibility; `Ctrl+R` recompute (check Tools > Customize > Keyboard
on your version); `Esc` leaves a tool; double-click a tree item to edit it.

## 12. Platform notes

- Windows: `FreeCADCmd.exe` in the install `bin` folder; paths with spaces need quotes. Avoid
  OneDrive-synced project folders (partial saves of the zip).
- WSL2: use the Linux AppImage headless with `freecadcmd` for CI-like runs; GUI under WSLg works
  but is slower than native Windows. Keep files on the Linux filesystem for speed.
- macOS: the binary is inside `FreeCAD.app/Contents/Resources/bin/`.

For CNC router setup, feeds and speeds and laser cutting, see `laser-cutting-cnc`; for turning a scan into a model, see `3d-scanning-photogrammetry`.

Trustworthy FEM and CfdOF setups (mesh convergence, BCs, y+, validation): `fea-simulation` and `cfd-simulation`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Every sketch reports fully constrained; driving dimensions live in a Spreadsheet.
- Changing each driving alias and recomputing leaves no invalid object (scripted check passes).
- Exported STEP re-imports as the expected number of solids in mm; 3MF/STL uses the set deviation.
- Drawings carry tolerances, projection method and revision; `.FCStd` is committed with
  `.FCBak` ignored and the FreeCAD version recorded.
