---
name: cad-modeling
description: Building robust, editable 3D CAD models and drawings — design intent, fully constrained sketches, feature order, parameters and variables, references that survive edits, assemblies with skeletons and mates, code-based CAD (build123d, CadQuery, OpenSCAD) for agents, ECAD-MCAD exchange, file formats (STEP, STL, 3MF, DXF), versioning, and drawings for manufacture. Use when creating or modifying a part or assembly in FreeCAD, Onshape, Fusion, SolidWorks, or code CAD, preparing files for a manufacturer or printer, or fixing a model that breaks when dimensions change. Mots-clés FR — modélisation 3D, CAO, conception assistée par ordinateur, esquisse contrainte, assemblage, contraintes d'assemblage, mise en plan, cotation, paramètres, modèle qui casse, fichier STEP, export STL, SolidWorks, pièce paramétrique
license: MIT
---

# CAD Modeling

The goal is a model that is still correct after the next change. Engineering of the part
itself is in `mechanical-design`; print-specific rules in `3d-printing`; drawing rules in
`technical-drawing`. This skill is the hub: tool-specific workflows live in the skills below.

| Working in | Load |
|---|---|
| FreeCAD (.FCStd, Part Design, Assembly, TechDraw, FEM, CAM, freecadcmd) | `freecad` |
| OpenSCAD (.scad, CLI/CI rendering, BOSL2) | `openscad` |
| Autodesk Fusion (.f3d, timeline, CAM, API) | `fusion-360` |
| AutoCAD (.dwg/.dxf, 2D drafting, AutoLISP) | `autocad` |
| Blender (mesh modeling, renders, CAD add-ons) | `blender` |
| build123d / CadQuery | this skill, section 4 |

## 1. Design intent before geometry

Decide what drives the part (mounting hole pattern, mating face, clearance envelope) and make
those the first features and named parameters. Everything else derives from them.

## 2. Sketches and features

- **Fully constrain** every sketch (dimension + geometric constraints); under-constrained
  sketches drift on edit.
- Reference **origin planes, datum planes, and sketches**, not generated faces/edges: those
  get renamed when upstream features change (the topological naming problem; FreeCAD 1.0
  mitigates it but doesn't remove it; see `freecad`).
- Feature order: base shape → major cuts → holes (use the hole feature for standard sizes) →
  patterns → fillets and chamfers **last**.
- Parameters in one place (variables, spreadsheet, config table) with names (`wall_t`,
  `bolt_d`), not magic numbers.
- Symmetry and patterns instead of copies.

## 3. Assemblies

Skeleton / master sketch (or layout part) drives interfaces between parts; mate to datums
and stable features; fix one ground part; check interference and motion range. Standard parts
(fasteners, bearings) from libraries, not modeled by hand.

## 4. Code CAD (preferred when an agent writes the model)

Text models diff, review, and parameterize cleanly. **build123d** or **CadQuery** (Python,
OpenCascade kernel, STEP export); **OpenSCAD** (CSG, mesh only; see `openscad`).
Pin the library version (build123d and CadQuery APIs still change between releases).
Verify geometry programmatically, not by assumption: bounding box, volume, wall thickness at
critical sections, hole positions; export and render a preview image to inspect.

## 5. Formats and exchange

| Need | Format |
|---|---|
| CAD exchange with manufacturer / other CAD | **STEP AP242** (supersedes AP203/AP214; carries PMI/GD&T and assembly structure; AP214 only for legacy receivers) |
| 3D printing | **3MF** (units, multiple objects, colors) or STL (mesh only, unitless: state mm) |
| Laser / waterjet / 2D | DXF (1:1, mm) |
| PCB enclosure fit | Board STEP from KiCad/Altium (ECAD-MCAD); keep-out and connector positions from it |
| Drawing for machining | PDF drawing + STEP |

Never send only a mesh to a machine shop. After export, re-import the STEP (or open it in a
second viewer) and check units, solid count, and that it is a closed solid, not surfaces.

## 6. Drawings

Dimension function (datums from mating features), tolerances only where needed plus a general
tolerance note (e.g. ISO 2768-m for sizes; ISO 22081 for general geometric tolerances, since
ISO 2768-2 is withdrawn), the governing standard (ISO GPS / ISO 8015 or ASME Y14.5-2018),
projection symbol (first-angle in ISO/Europe, third-angle in the US), material and finish,
units, revision, and scale. Threads by callout (M5×0.8-6H),
not modeled helix.

## 7. Versioning

CAD files are binary: Onshape has built-in versions; otherwise use PDM or git with LFS
(`git-advanced`), one commit per meaningful revision, and export STEP alongside for diffable review.

To model a part from a 3D scan or photos, see `3d-scanning-photogrammetry`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Sketches are fully constrained, key dimensions are named parameters, a test change of each
driving parameter rebuilds without errors, and the exported files match what the manufacturer needs.
