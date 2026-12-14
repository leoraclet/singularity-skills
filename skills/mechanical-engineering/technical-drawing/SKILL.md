---
name: technical-drawing
description: Tool-agnostic engineering drawing practice for manufacture and inspection — ISO 128/129 and ASME Y14 basics, first vs third angle projection, choice of views, sections, details and auxiliary views, dimensioning from datums, tolerance notes and general tolerances (ISO 2768-1, ISO 22081, ISO 8015), title block content, revision control and ECOs, and a pre-release drawing checklist. Use when creating, reviewing or checking a 2D part or assembly drawing in any CAD tool (TechDraw, Fusion, SolidWorks, Onshape, AutoCAD), preparing a drawing package for a machine shop or sheet metal supplier, or answering what a drawing must state. Mots-clés FR — dessin technique, mise en plan, cotation, tolérancement, vues en coupe, projection européenne, cartouche, nomenclature, tolérances générales, plan de fabrication, dessin de définition, indice de révision, plan pour atelier d'usinage
license: MIT
---

# Technical Drawing

The drawing is a contract: what is not specified cannot be rejected. Which tolerances and
fits are needed, and why, is `mechanical-design`; how to model and export is
`cad-modeling`; tool-specific steps are in `fusion-360`, `autocad`, `freecad`.

## 1. Pick the governing system first

| Item | ISO (Europe, most of world) | ASME (US) |
|---|---|---|
| Drawing practice | ISO 128 series (2020 restructure: -1 fundamentals, -2 lines, -3 views/sections), ISO 129-1 dimensioning | ASME Y14.100 (practices), Y14.3 (views), Y14.2 (lettering/lines), Y14.1/Y14.1M (sheets) |
| GD&T | ISO GPS: ISO 1101, ISO 5459 (datums), ISO 8015 (fundamentals) | ASME Y14.5-2018 |
| Default size principle | **Independency** (ISO 8015): size controls only size; form needs explicit spec or envelope (E) | **Rule #1 envelope**: size limits also control form |
| Projection | First angle | Third angle |
| Revisions | Company procedure; ISO 7200 title block fields | ASME Y14.35 |

Never mix: state the system in the title block or notes ("Tolerancing ISO 8015",
"Interpret per ASME Y14.5-2018"). Check the current edition of each standard before citing a year.

## 2. Projection and views

- Draw the projection symbol (truncated cone) in the title block: first angle = right view
  on the left; third angle = right view on the right. A missing symbol is a real cause of
  mirrored parts.
- Front (principal) view = most informative shape, in functional or machining orientation.
- Minimum number of views that fully define the part; usually 2-3 for prismatic parts, 1
  plus a section for turned parts (diameter symbol ⌀ replaces the side view).
- **Sections** for internal features instead of hidden lines: full, half, offset,
  aligned, revolved/removed. Label A-A with viewing arrows; ribs, shafts, fasteners, keys
  and pins are not hatched when cut lengthwise. Hatch at 45°, varied per part in assemblies.
- **Detail views** (scale stated, e.g. B (5:1)) for small features; **auxiliary views** for
  true shape of inclined faces; partial and break views to save space (dimension stays true length).
- Hidden lines only when they clarify; centerlines on every hole and axis of symmetry.
- Standard scales: 1:1, 2:1, 5:1, 10:1, 1:2, 1:5, 1:10 (ISO 5455). Sheet sizes A4-A0 or
  ANSI A-E; keep text ≥ 3.5 mm (ISO) / 0.12 in (ASME) at plotted size.

## 3. Dimensioning strategy

1. Choose datums from **function**: the faces/axes that locate the part in its assembly
   (mating face = A, locating bore = B, anti-rotation feature = C). Same datums the
   inspector will fixture on.
2. Dimension every feature from datums (baseline/ordinate), not in chains, unless the
   chain itself is functional (tolerance accumulation: `mechanical-design` stack-ups).
3. Each feature dimensioned **once**, in the view where its shape is clearest, outside the
   outline where possible; no dimensions to hidden lines.
4. No over-dimensioning: an extra overall dimension becomes reference, in parentheses `(120)`.
5. Use feature callouts: `4× ⌀6.6 THRU`, `⌴ ⌀11 ↧6.4` (counterbore), `M5×0.8-6H ↧10`,
   `R2 TYP` sparingly (TYP is ambiguous across standards: prefer `n×`).
6. Holes: position with GD&T position to datums, not ± coordinates, when they mate
   (`mechanical-design` covers bonus tolerance and fits).
7. Check completeness: could a machinist make it and an inspector accept it without the CAD
   model or a phone call? If the model is the authority (MBD/PMI, ASME Y14.41), say so in a note.

## 4. Tolerances and notes

- General tolerance note for everything not explicitly toleranced, e.g.
  `General tolerances ISO 2768-mK`: the `K` (geometric part of ISO 2768-2) is legacy since
  ISO 2768-2 was withdrawn; for new drawings use `ISO 2768-m` plus a general geometric
  specification per ISO 22081, or explicit GD&T. Under ASME: title block tolerance blocks
  by decimal places (`.X ±0.5  .XX ±0.25`) plus angular.
- Explicit tolerances only on functional features; fits by ISO 286 code (`⌀10 H7`).
- Surface texture per ISO 21920-1 (replaced ISO 1302) or ASME Y14.36: a general symbol for
  the whole part plus exceptions.
- Standard notes block: units (`All dimensions in mm`), material (exact grade and
  standard, e.g. `EN AW-6061-T6`), finish/coating with thickness and whether dimensions
  are before or after, edge breaks (`Break sharp edges 0.2-0.5×45°` or ISO 13715 symbol),
  heat treatment, marking, and the governing standards.
- Sheet metal: inside bend radius, K-factor or "flat pattern for reference", grain
  direction if relevant, burr side. Welding: ISO 2553 / AWS A2.4 symbols.

## 5. Title block and revision control

- Title block (ISO 7200 fields as a minimum): owner, title, part/drawing number, revision,
  sheet n/N, scale, projection symbol, units, general tolerance and standard, material,
  mass, drawn/checked/approved with dates, legal status (draft/released), CAD source file.
- Drawing number ≠ revision: the number never changes for a form-fit-function-compatible
  part; an incompatible change gets a **new part number** (interchangeability rule).
- Revisions: letters (A, B, C; skip I, O, Q, S, X, Z per ASME Y14.35) or numbers for
  prototypes (P1, P2 or 0x); revision table with zone, description, ECO/ECN number, date,
  approver; mark changes with a revision triangle/cloud on the sheet.
- Release PDF (vector, fonts embedded) + STEP of the same revision with matching
  filenames: `PN-1234_revC.pdf`, `PN-1234_revC.step`. The released PDF is the controlled record.
- Assembly drawings: balloons keyed to a BOM/parts list (item, part number, description,
  qty, material), only assembly-level dimensions, torque and adhesive notes.

## 6. Drawing checklist (run before release)

- [ ] Governing standard, units, projection symbol present and consistent.
- [ ] Every feature fully defined once; no double or missing dimensions; datums functional.
- [ ] Every dimension either toleranced, basic (boxed), reference (parentheses) or covered by the general note.
- [ ] Threads, holes and fits by standard callout; thread depth and hole depth distinct.
- [ ] Material, finish, edge break, heat treatment and marking notes complete.
- [ ] Views: minimum set, sections labelled, scales stated, nothing overlaps or is cut by the border.
- [ ] Title block complete, revision matches revision table and file names; checker signed.
- [ ] Drawing matches the current model (dimensions regenerate, no dangling annotation).
- [ ] Inspectable: a CMM or calipers can measure each requirement from stated datums.
- [ ] PDF plotted at sheet size is legible (text height, line weights, hatch density).

## 7. Common mistakes

| Mistake | Fix |
|---|---|
| Dimension chain to a mating hole | Baseline from the datum, or position tolerance |
| `±0.01` everywhere "to be safe" | Tolerance by function; every tight tolerance costs machining and inspection |
| ISO 2768-mK on a new drawing without saying which edition | ISO 2768-m + ISO 22081 note, or explicit GD&T |
| Mixing ISO symbols with ASME interpretation | One system, stated in the title block |
| Revision changed without updating STEP or the revision table | Release PDF + STEP + table together |
| Hidden-line clutter | Section view |
| Dimensions on an isometric view | Isometric for orientation only; dimension orthographic views |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The checklist in section 6 passes, a second person (or a fresh agent with only the PDF)
can list every requirement and its tolerance without the CAD model, and the released PDF,
STEP and revision table carry the same part number and revision.
