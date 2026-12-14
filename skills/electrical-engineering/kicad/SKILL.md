---
name: kicad
description: KiCad from schematic to fab outputs - hierarchical sheets, symbol/footprint libraries and sym-lib-table/fp-lib-table, net classes, custom DRC rules (.kicad_dru), diff pairs and length tuning, zones, variants and design blocks, kicad-cli ERC/DRC/Gerber/BOM export, jobsets, KiBot, IPC API (kipy) vs pcbnew SWIG, plugins (iBOM, Freerouting), JLCPCB outputs, git, ngspice. Use when working on .kicad_pro, .kicad_sch, .kicad_pcb, .kicad_sym, .kicad_mod or .kicad_dru files, running kicad-cli or KiBot, writing a KiCad plugin or script, setting up KiCad CI, or preparing KiCad fabrication files. Also for missing footprints or symbols when a project opens on another computer. Mots-clés FR — KiCad, schéma, routage, empreinte, bibliothèque de symboles, règles de conception, classes de nets, paires différentielles, fichiers Gerber, nomenclature (BOM), vérification des règles (DRC), carte électronique, plug-in, intégration continue, empreintes manquantes, bibliothèque introuvable, partager un projet
license: MIT
---

# KiCad

What makes a good board lives in `pcb-layout` and `schematic-review`; this skill is how to get
it out of KiCad fast, reproducibly, and scriptably.

## 1. Version check (do first)

- Run `kicad-cli version` (Windows: `"C:\Program Files\KiCad\10.0\bin\kicad-cli.exe" version`).
  Current major as of Nov 2026: **KiCad 10** (10.0.0 March 2026; 10.0.8 is the latest point
  release seen, check kicad.org/blog). KiCad 11 is in development (nightlies report 10.99).
- Files saved by a newer major do not open in an older one. Pin the major per project and in
  CI (container tag), and say which major you assume in every instruction.
- KiCad 10 changes that bite: libraries ship STEP-only 3D models (no `.wrl`); new
  `${KICAD10_*}` library path variables; design variants are native (KiBot and kicad-cli
  `--variant` understand them); graphical rule editor writes the same `.kicad_dru` language;
  track tuning rewritten with tuning profiles and time-domain (ps) constraints.
- Python: the SWIG `pcbnew` module is deprecated since 9, still present in 10, **removed in 11**.
  New scripts and plugins use the IPC API via `kicad-python` (section 5).

## 2. Project setup for professional use

Commit: `*.kicad_pro`, `*.kicad_sch`, `*.kicad_pcb`, `*.kicad_dru`, project `sym-lib-table` and
`fp-lib-table`, project libraries (`*.kicad_sym`, `*.pretty/`, `3dmodels/`), `*.kicad_jobset`,
KiBot config. Ignore: `*-backups/`, `_autosave-*`, `*.lck`, `fp-info-cache`, `*.kicad_prl`
(per-user view state), and generated output folders.

- **Project-local libraries** for anything you created or modified; reference them as
  `${KIPRJMOD}/lib/project.kicad_sym` in the project tables so the repo is self-contained.
  Global tables only for the stock KiCad libraries. Never edit a stock library in place.
- Nickname discipline: a footprint is stored as `nickname:name`; a renamed nickname breaks every
  link. Pick names once (`proj`, `proj_fp`) and keep them.
- 3D models: path via a variable (`${KIPRJMOD}/3dmodels/x.step`), never an absolute
  `C:\Users\...` path, or teammates and CI lose models silently.
- Board Setup first: import the fab's stackup and capability numbers (min track/space, drill,
  annular ring, mask sliver) as constraints, then net classes. Save as a template project
  (`File > New Project from Template`) for the next board.
- Schematic: hierarchical sheets per function (power, MCU, each interface); reuse a sheet
  file for repeated channels (multi-instance sheets, annotated per instance). Use net class
  directives or labels in the schematic so classes travel with the netlist.
- Text variables (`${REVISION}`, `${PROJECTNAME}`) in title blocks and silkscreen; set them in
  Project Settings so CI can override with `-D`/`--define-var`.

## 3. Core workflow

1. Schematic: symbols from project/stock libs; every symbol has Footprint, MPN, and supplier
   fields (LCSC/Mouser) filled before layout. Run ERC to zero errors; justify each waived
   warning with an exclusion comment.
2. Assign footprints (Footprint Assignment tool), check pin-pad mapping for any custom part.
3. `Tools > Update PCB from Schematic` (F8). Never edit nets on the PCB side; change the
   schematic and update.
4. Board Setup: stackup, constraints, net classes (width, clearance, diff pair gap, via size),
   custom rules (`.kicad_dru`) for what classes cannot express.
5. Place (see `pcb-layout` for order), route critical nets first: diff pairs (`6`), then tune
   (`7` single, `8` pair, `9` skew). Use tuning profiles for per-layer geometry and delay.
6. Zones last; refill (`B`) and rerun DRC before every output. Check "unconnected items" = 0.
7. DRC with schematic parity; fix, do not exclude, unless the exclusion has a written reason.
8. Outputs via a jobset or KiBot, never by hand-clicking the plot dialog for a release.
9. Inspect outputs in an independent Gerber viewer (gerbv or the fab's viewer) and the 3D
   view against the enclosure (`freecad`).

Decision rules: class-wide limits go in net classes; geometry-, area- or pair-specific limits
go in custom rules; anything the fab checks goes in constraints, from the fab's numbers.

## 4. Advanced techniques

- **Custom rules** (`.kicad_dru`, editable in Board Setup or the graphical editor): HV creepage,
  BGA neck-down, diff pair uncoupled length, via count per net, courtyard rules per area.
  Syntax and examples: [references/rules-and-automation.md](references/rules-and-automation.md).
- **Diff pairs**: nets must be named `X_P/X_N` or `X+/X-`; set gap in the net class or tuning
  profile; route with `6`, tune skew with `9`. Time-domain constraints (`500ps`) match delay
  across layers with different velocities.
- **Design blocks**: save a proven sub-circuit (schematic) and its layout (PCB, KiCad 10) to a
  block library; reuse instead of copy-paste.
- **Multi-channel layout**: lay out one channel, then the Multichannel tool (KiCad 9+), or the
  ReplicateLayout plugin on older versions, copies placement and routing to the rest.
- **Variants** (10): one schematic, per-variant DNP/field values; export each with `--variant`
  and `${VARIANT}` in output paths.
- **Zones**: priority numbers decide overlap; use rule areas (keepouts) named so rules can
  target them (`A.intersectsArea('name')`); hatched fills exist for flex/HV.
- **Pin/gate swap** to untangle routing, then push back to the schematic.
- **Importers**: Altium, CADSTAR, EAGLE, EasyEDA, and in 10 Allegro, PADS, gEDA. Expect to
  rework rules, zones, and library links; never trust an imported board without a full DRC.

## 5. Automation and scripting

Read [references/rules-and-automation.md](references/rules-and-automation.md) when writing a
kicad-cli pipeline, KiBot config, or IPC API script.

- **kicad-cli** (headless, no GUI): `sch erc`, `pcb drc --schematic-parity
  --exit-code-violations --format json` (exit code 5 on violations), `pcb export gerbers
  --board-plot-params`, `pcb export drill`, `pos`, `step`, `glb`, `ipc2581`, `odb`, `3dpdf`,
  `pcb render`, `sch export bom/netlist/pdf`, `fp/sym upgrade`, `jobset run`.
- **Jobsets** (`.kicad_jobset`, KiCad 9+): define outputs once in the GUI, run identically in
  CI with `kicad-cli jobset run -f release.kicad_jobset project.kicad_pro`.
- **KiBot** (AGPL-3.0) for richer pipelines: preflights `erc`/`drc` (not the old
  `run_erc`/`run_drc`), fab-specific samples (JLCPCB, PCBWay), iBOM, diffs, variants. GitHub
  Action `INTI-CMNB/KiBot@v2_k10`, or container `ghcr.io/inti-cmnb/kicad10_auto_full`.
- **IPC API** (`pip install kicad-python`, `import kipy`): talks to a **running** KiCad with
  Preferences » Plugins » API server enabled. In 9/10: PCB editor only, no plotting, no
  headless. KiCad 11 adds schematic support and `kicad-cli api-server` for headless use. Wrap
  edits in `begin_commit()`/`push_commit()` so they form one undo step.
- **SWIG `pcbnew`**: only for maintaining existing 9/10 scripts or headless board edits on 10.
  Do not start new work on it.
- **Plugins**: IPC plugins are a folder with `plugin.json` (schema
  `https://go.kicad.org/api/schemas/v1`) in the plugins directory; KiCad builds a venv per
  plugin. Distribute via the Plugin and Content Manager (PCM).

## 6. Integration

| Need | Route |
|---|---|
| MCAD fit, enclosure | `freecad` with KiCad StepUp workbench (push/pull board outline and models), or `kicad-cli pcb export step --subst-models` |
| Circuit simulation | Built-in ngspice in Eeschema (section 7); for LTspice-only vendor models, `ltspice` or ngspice LTspice compatibility mode |
| Autorouting | Freerouting via its PCM plugin (Specctra DSN out, SES back); route critical nets by hand first and lock them |
| Assembly aid | Interactive HTML BOM plugin (also a KiBot output) |
| SI/EMC checks | Stackup and impedance from the fab calculator; analysis in `signal-integrity`, `emc-compliance` |
| Altium exchange | KiCad imports Altium projects and libraries; Altium imports KiCad via its Import Wizard (`altium-designer`) |
| Part data | `datasheet-component-selection` for choosing parts; kicad-jlcpcb-tools for LCSC numbers |

## 7. ngspice simulation in Eeschema

- Assign models through the Simulation Model dialog (stores `Sim.*` fields); use built-in
  ideal models for passives and sources, vendor `.lib`/`.sub` via `Sim.Library` relative to
  `${KIPRJMOD}`.
- Directives (`.tran 1u 10m`, `.ac dec 100 1 1meg`, `.include`) go in a text item or the
  simulator dialog; analyses include OP, DC, AC, TRAN, noise, pole-zero, FFT.
- Exclude non-simulatable parts (connectors, mounting holes) from simulation, not from the BOM.
- Vendor models written for PSpice/LTspice: enable the matching compatibility mode in
  simulator settings; convergence trouble: add `.options` (gmin, reltol) before rewriting models.

## 8. Fab output (JLCPCB, PCBWay, others)

- Use the fab's own KiBot sample or their published KiCad guide; check current rules for
  their layer naming, drill format, and stencil options.
- Assembly: BOM needs a supplier part column (LCSC for JLCPCB); CPL from `pcb export pos
  --format csv --units mm`; rotations often differ from the fab's library, so check the
  rendered preview on their site and fix with a rotation-offset field (kicad-jlcpcb-tools or
  KiBot rotation filter).
- Prefer IPC-2581 or ODB++ when the fab accepts it; otherwise Gerber X2 + Excellon + job file.

## 9. Traps and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Footprints or 3D models missing on another PC/CI | Absolute paths or global-only libs | `${KIPRJMOD}` paths, project lib tables, commit libs |
| CI DRC differs from desktop | Zones not refilled, different KiCad major | `pcb drc --refill-zones`; pin container tag |
| DRC clean but parity broken | Ran DRC without schematic | `--schematic-parity`, fix in schematic, F8 |
| Diff pair router refuses a pair | Net names lack `_P/_N` or `+/-` suffix | Rename nets in schematic |
| Tuned lengths disagree router vs DRC | Mixed layers, via delay ignored | Tuning profile with via delay; time-domain constraint |
| Old plugin vanished or errors after upgrade | SWIG API changes / removal in 11 | Port to kipy; pin KiCad 10 meanwhile |
| IPC script "connection refused" | API server disabled or KiCad not running | Enable in Preferences » Plugins; start KiCad |
| Fab places parts rotated | Library zero orientation differs from fab | Rotation offsets per part, verify in fab preview |
| Merge conflict in `.kicad_pcb` | Two people edited the board | Lock the board per person; merge schematic only; diff visually |
| STEP export lacks models | VRML-only references | Point to STEP; `--subst-models` |

## 10. Version control and diffs

S-expression files diff as text but are unreadable at scale: review visually. KiBot `diff`
output (uses KiDiff) or KiRI render per-commit visual diffs of schematic and layout; a quick
alternative is `kicad-cli sch export svg` / `pcb export svg` on both revisions and an image
diff. Do not hand-merge `.kicad_pcb` conflicts; take one side and redo the other change.

## 11. High-value shortcuts (PCB editor defaults; check Preferences » Hotkeys)

`X` route, `6` route diff pair, `7`/`8`/`9` tune single/pair/skew, `V` via/layer switch while
routing, `/` switch posture, `D` drag (keep connections), `B` refill zones, `E` properties,
`Ctrl+F` find, `` ` `` highlight net under cursor, `F8` update from schematic,
`Alt+3` 3D viewer.

## 12. Platform notes

- Windows + WSL2: run the GUI natively on Windows (WSLg works but is slow with large boards);
  run `kicad-cli`/KiBot in WSL2 or Docker for CI parity. Keep the repo on one filesystem side;
  KiCad on Windows editing files under `\\wsl$` is slow.
- Linux: IPC plugins use the first `python3` on PATH; macOS/Windows use the bundled Python.
- Config and plugin paths are per major version (`.../KiCad/10.0/`); a new major offers to
  import the previous settings on first launch. Full hotkey list: `Ctrl+F1`.

For fab/finish choice, PCBA ordering, stencils, reflow and panel rules beyond export, see `pcb-manufacturing-assembly`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `kicad-cli sch erc --exit-code-violations` and `kicad-cli pcb drc --schematic-parity
  --refill-zones --exit-code-violations` both exit 0 on the pinned KiCad major (or every
  exclusion has a written reason).
- The project opens on a clean machine/container with no missing symbols, footprints, or 3D
  models (all paths project-relative, libraries committed).
- Fab outputs come from a committed jobset or KiBot config, not manual plotting, and were
  checked in an independent Gerber viewer and the fab's preview (rotations, polarity).
- New scripts use the IPC API (kipy), or the SWIG use is justified and pinned to KiCad 10.
