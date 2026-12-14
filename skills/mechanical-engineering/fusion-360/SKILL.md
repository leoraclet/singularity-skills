---
name: fusion-360
description: Expert workflows in Autodesk Fusion (formerly Fusion 360) — parametric timeline, user parameters, part vs assembly vs hybrid design types, components vs bodies and top-down design, joints and motion studies, sketches, T-spline Form modeling, sheet metal and flat patterns, drawings, simulation, generative design, CAM setups, toolpaths and post processors, Fusion Electronics (ex-EAGLE) and ECAD-MCAD, Python/C++/TypeScript API scripts and add-ins, the Fusion MCP server, cloud data management, and STEP/3MF/STL/DXF export. Use when modeling, assembling, drafting, simulating, or programming CNC toolpaths in Fusion, writing a Fusion script or add-in, connecting an agent to Fusion, handling .f3d/.f3z files, or checking what Fusion for personal use or startups allows. Mots-clés FR — Fusion 360, Autodesk Fusion, modélisation 3D, CAO, FAO, usinage CNC, parcours d'outil, assemblage, mise en plan, tôlerie, simulation, script Python, complément, licence personnelle, export STEP
license: MIT
---

# Autodesk Fusion

Good modeling practice (design intent, constraint discipline, export formats) lives in
`cad-modeling`; engineering checks in `mechanical-design`; drawing content in
`technical-drawing`. This skill is how to do those fast and safely in Fusion.

## 1. Version and licence check

- Fusion is a rolling cloud release (version strings like `2606.x`, roughly monthly updates);
  there is no "Fusion 2026". Check Help > About and the monthly "What's New" post before
  relying on a feature or API.
- Recent changes that break habits and scripts:
  - **Intent-Driven Design** (default since the January 2026 update; Hybrid was the old default): a new design is a *Part*,
    *Assembly* or *Hybrid* design. Part designs restrict you to one component; Assembly
    designs expect referenced (inserted) parts. Hybrid is the old free-form behavior. A
    preference sets the default type.
  - **Python 3.14** in the API (from 3.12, January 2026): add-ins shipped as `.pyc` stop
    loading; ship `.py` source. Modules removed from the stdlib (e.g. `distutils` since 3.12) break old scripts.
  - **EAGLE** sales and support ended June 2026; Fusion Electronics is its successor and
    reads EAGLE `.sch`/`.brd`/`.lbr`.
- Licence tiers (check current terms; they change):

| Tier | Key limits |
|---|---|
| Personal use (free, 3-year renewable term) | Non-commercial, under US$1,000/yr revenue (local-currency thresholds in some countries); **10 active editable documents** (each opened referenced design counts); no extensions; reduced CAM (historically rapids at feed rate, no automatic tool changes), electronics, drawing and export options; STEP/STL/3MF export kept |
| Startup (discounted) | Revenue cap ~US$100k and company-age/size criteria vary by country; full commercial features |
| Commercial | Full; Extensions (Manufacturing, Simulation, Design, Nesting...) and cloud credits are extra |
| Education | Free for students/educators; not for commercial work |

  Generative design and many cloud simulation studies consume cloud credits or need an
  extension. FOSS alternative: **FreeCAD** (`freecad`) for parametric modeling, FEM and CAM;
  KiCad (`kicad`) for electronics.

## 2. Setup for professional use

- Preferences: default units (mm), default design type, *General > Design > Default
  modeling orientation* (Z up vs Y up: pick once per team; mismatches rotate every
  exported STL/STEP), turn **off** "Auto project edges on reference" unless you want
  implicit cross-references, set drawing standard (ISO/ASME) and projection angle.
- Data: one Project per product; folders `parts/`, `assemblies/`, `drawings/`, `cam/`,
  `electronics/`. Name documents with part numbers. Use **Milestones** on release versions.
- Version control: Fusion's cloud versions are the source of truth (binary, not
  mergeable). For git, commit exported neutral files (STEP AP242, 3MF, DXF, PDF drawings,
  NC code with post name and version) per release; store `.f3d`/`.f3z` in git LFS only as
  backup. Never edit the same document in parallel: Fusion locks on first edit, later saves fork versions.
- Libraries: tool library (cloud, per team), post processors in the cloud Post Library,
  materials and appearances in a shared library, drawing templates and title block in a
  shared Project.

## 3. Core modeling workflow

1. Choose the design type deliberately: one-off part = Part design; a product = Assembly
   design with each part its own document inserted as a reference (Insert into current
   design), or Hybrid with in-place components when parts must react to each other.
2. Create **User Parameters** first (Modify > Change Parameters): `wall = 2 mm`,
   `clearance = 0.2 mm`, `bolt_d = 3 mm`. Use expressions (`wall * 2 + clearance`) in
   every dimension that carries intent. Favorite the parameters you edit often.
3. **Components, not bodies**: every physical part is a component; create the component
   first, *activate* it (radio button), then sketch. A body in the root component is a
   modeling tool, not a part. Rule: if it gets its own part number, joint, material or
   BOM line, it is a component.
4. Sketches: sketch on origin planes or construction planes driven by parameters; fully
   constrain (lines turn black; check the sketch palette for "fully constrained"); keep one
   purpose per sketch; dimension from origin/symmetry, not from model edges that may
   disappear. Use *Project* deliberately and name the sketches that drive downstream features.
5. Features: base solid, then main cuts, then details (fillets, chamfers) last. Use
   Combine (cut/join/intersect) with *Keep Tools* for tool bodies. Group timeline features
   and name groups (`mounting bosses`).
6. Test the model: change each key parameter to an extreme and roll the timeline; fix the
   first red/yellow feature before anything after it (later errors usually cascade).
7. Assemble: ground one component; use **Joints** (rigid, revolute, slider, cylindrical,
   pin-slot, planar, ball) between joint origins on real features; *As-built joint* when
   parts are already in place. Add joint limits, then **Motion Study** or *Drive Joints* to
   check range and interference (Inspect > Interference).
8. Physical material per component (density for mass), then Inspect > Properties for mass
   and center of gravity.

## 4. Advanced techniques

- **Top-down / skeleton**: a master sketch or skeleton component holds layout geometry;
  part components reference it. Cross-component references create *Derive* or in-context
  links: use **Derive** from a separate master document for multi-document products
  (updates propagate on demand), and avoid chains of in-place references between
  sibling parts.
- **Configurations** (configured designs): one design, a table of variants driving
  parameters, feature suppression and appearance; use instead of copied files for size
  families.
- **Form (T-spline)**: start from a primitive with few faces, model half with symmetry,
  keep quads, use creases sparingly, Repair Body/Convert before Finish Form; the result is
  a solid you then cut/shell parametrically. Freeze Form features early in the timeline.
- **Surface workspace**: patch, stitch, thicken; for imported meshes use Mesh > Prepare
  > Convert (faceted vs prismatic) and remodel critical faces.
- **Sheet metal**: define a sheet metal rule (thickness as a parameter, bend radius, K
  factor, relief shapes) per material/supplier; flanges from a base face; **Create Flat
  Pattern**, then export the flat pattern as DXF (right-click it in the browser) for
  laser/waterjet. Check bend allowance against the shop's table.
- **Drawings**: create from the design; base view + projected views, section, detail and
  break views; drawings associate to a design version (update when the design changes).
  Use a company template with title block attributes; set projection in drawing settings.
- **Simulation**: static stress, modal, thermal, buckling and nonlinear studies;
  simplify (remove fillets/cosmetics with the Simplify environment), check contacts and
  constraints, refine mesh until results converge; verify against a hand calculation (`mechanical-design`).
- **Generative design**: define preserve/obstacle geometry, loads, manufacturing
  methods and materials; outcomes cost cloud credits; always re-model the chosen outcome
  as a clean parametric part or validate it with a separate simulation.

## 5. CAM (Manufacture workspace)

1. **Setup**: machine (from the machine library, for kinematics and simulation), WCS
   origin on a probe-able stock corner/feature, stock size with allowance, fixture components.
2. Tools from a team tool library with real holders and feeds/speeds per material.
3. Strategy order: facing, 3D Adaptive or 2D Adaptive roughing, rest machining, 2D
   contour/pocket finishing, drilling/bore, chamfer. Leave stock on roughing, finish with
   a final pass.
4. Simulate with stock and machine; check collisions, gouges, rapid moves through stock.
5. Post with the machine's verified post (`.cps`, JavaScript-based); edit a copy, never the
   library original; record post name and version in the NC program. Use **NC Programs** to
   group operations per setup and output file.
6. Prove the first part: single-block, reduced rapids, air cut above the stock.

## 6. Electronics and ECAD-MCAD

- In Fusion Electronics, the PCB is linked to a 3D PCB in a design: push board outline,
  mounting holes and keep-outs from mechanical to electronics and components back to 3D,
  in one direction at a time.
- Exchanging with KiCad: KiCad imports EAGLE `.sch`/`.brd`; for mechanics use the board
  STEP from KiCad (`kicad`) inserted as a component, and a DXF or sketch for the outline.
  Electronics design rules are in `pcb-layout`.

## 7. Automation and scripting

- APIs: Python and C++ in desktop Fusion (Utilities > Add-Ins > Scripts and Add-Ins,
  `Shift+S`); TypeScript for the cloud **Automation API** (APS Design Automation for
  Fusion, paid in Flex tokens), the only headless option. Desktop Fusion has no CLI.
- Script = `run(context)` once; add-in = `run` + `stop`, registers commands and event
  handlers (keep handler objects in a global list or they are garbage-collected).
- Debug from VS Code via the Scripts and Add-Ins dialog (Debug). Check the API docs for
  each object: the API changes monthly.

```python
import adsk.core, adsk.fusion, traceback

def run(context):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        design = adsk.fusion.Design.cast(app.activeProduct)
        params = design.userParameters
        p = params.itemByName('wall')
        if p:
            p.expression = '3 mm'
        else:
            params.add('wall', adsk.core.ValueInput.createByString('3 mm'), 'mm', 'wall thickness')
        em = design.exportManager
        em.execute(em.createSTEPExportOptions('C:/out/part.step', design.rootComponent))
    except Exception:
        ui.messageBox(traceback.format_exc())
```

- Batch variants: loop parameter values, set `expression`, call `adsk.doEvents()` if UI
  must refresh, export per value with `createSTEPExportOptions`, `createSTLExportOptions`,
  `createC3MFExportOptions`. Internal API units are **cm**; `ValueInput.createByReal(1.0)` means 10 mm.
- **Fusion MCP server** (official, local): Preferences > General > API > enable the MCP
  server; Streamable HTTP at `http://127.0.0.1:27182/mcp` (default port, changeable in
  the same preference), only while Fusion runs, no auth. It acts on the live open document: save a version before letting an agent model.
  The separate cloud **Fusion Data MCP Server** reads hubs/projects/items via OAuth.

## 8. Traps and fixes

| Trap | Fix |
|---|---|
| Bodies copied between components or "Copy/Paste" instead of "Paste New" | Linked copies change together; use Paste New for independent parts |
| Sketching while root (not the part) is active | Activate the component first; move features with "Move to component" only as repair |
| Timeline red after an edit to an early sketch | Fix the first failing feature; re-select lost faces; dimension sketches to origin, not edges |
| Joint flips or drifts | Joint on stable features (axes, faces), set offsets as parameters, lock ground component |
| STL/STEP rotated 90° in other software | Modeling orientation (Y-up vs Z-up) mismatch; set the preference before modeling |
| 10-document limit hit (personal) | Make documents read-only/archive; assemblies count each opened reference |
| Script values off by 10× | API uses cm internally; use `createByString('5 mm')` |
| Add-in stops loading after update | Python version jump: ship `.py`, not `.pyc`; check removed stdlib modules |
| Flat pattern DXF has splines | Laser software may choke: export with polyline option or convert in CAM software |
| CAM simulation fine, machine crashes | Wrong post or machine definition; WCS mismatch; verify with an air cut |
| Drawing out of date | Drawings track a design version; update reference after design edits |

## 9. High-value shortcuts (default keymap)

`S` toolbox search, `D` dimension, `E` extrude, `Q` press pull, `J` joint, `M` move,
`L` line, `C` center circle, `I` inspect/measure, `Shift+S` scripts and add-ins, `F6`
fit, right-click marking menu (repeat last command at top).

## 10. Platform notes

Windows and macOS only; no Linux client (WSL2/Wine are unsupported: run Fusion on the
Windows side and script it from Windows paths). Use forward slashes or raw strings in
script paths; files exported to `\\wsl$\...` paths may fail; export to a Windows folder
and copy. Offline mode exists but needs periodic sign-in.

For feeds and speeds, workholding, tramming and hobby CNC/laser controllers, see `laser-cutting-cnc`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Every part is its own component (or referenced document) with a material, and key
  dimensions are user parameters; extreme parameter values rebuild without timeline errors.
- Joints move through their limits without interference.
- Exports (STEP AP242/3MF/DXF/PDF/NC) re-open correctly in a second tool with right units
  and orientation, and a version or milestone marks what was released.
- CAM: simulated with machine and stock, posted with a named, verified post.
