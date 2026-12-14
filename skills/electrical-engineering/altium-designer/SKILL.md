---
name: altium-designer
description: Expert Altium Designer workflow - project structure (.PrjPcb, .SchDoc, .PcbDoc, .SchLib, .PcbLib, .IntLib), Altium 365 workspaces and managed components, Develop/Agile licensing, Query language and design rules (Rule Sets, Constraint Manager), xSignals, Layer Stack Manager and impedance profiles, variants, Draftsman (.PcbDwf), ActiveBOM (.BomDoc), OutJob and Project Releaser for fab outputs, DelphiScript scripting (.PrjScr, .pas), and KiCad import/export. Use when working in Altium Designer or Altium 365, writing rules or queries, setting up OutJobs or releases, scripting Altium, migrating designs between Altium and KiCad, or choosing an Altium subscription. Mots-clés FR — Altium, conception de carte électronique, schéma, routage, règles de conception, empilage des couches, nomenclature (BOM), fichiers de fabrication, sortie Gerber, script Altium, migration KiCad, abonnement Altium
license: MIT
---

# Altium Designer

What makes a good board lives in `pcb-layout` and `schematic-review`; this skill is how to get
it out of Altium fast, reproducibly, and with the data management Altium is bought for.

## 1. Version check (do first)

- `Help > About` (or the license page) shows the build. Current line as of Nov 2026:
  **Altium Designer 26** (26.12.2, released 19 Nov 2026; monthly updates, check the public
  release notes). Same binary serves Altium Develop and Agile tiers; features are unlocked by
  license and workspace.
- Recent changes that matter: Design Rule Sets (26.10: switch/import/export groups
  of rules per interface or fab), up to 128 signal layers behind `PCB.IncreaseSignalLayers`
  (26.8, open beta), new OrCAD import engine (26.9, open beta), .NET 10 runtime and Open CASCADE 7.9
  geometry (26.12). Open-beta features sit in Advanced Settings; do not rely on them for a
  release without testing.
- Files are forward-compatible only in practice: a design saved in 26 may use objects an older
  build drops. Agree one version per team and per project.
- Windows 11 64-bit only (10 still runs, not recommended); VMs and emulators unsupported.
  No macOS/Linux build; from WSL2 you can only script around it, not run it.

## 2. Licensing and tiers (check current pricing pages)

| Offer | What you get | Use when |
|---|---|---|
| Altium Develop | 1 Altium Designer author + 1 Altium 365 workspace, unlimited review users, multi-board, harness, ECAD-MCAD CoDesign, requirements, BOM management; up to 4 extra authors ($995/yr each, check) | Small teams, up to 5 authors |
| Agile Teams | Develop plus advanced access control, PCB co-authoring, design reviews, PLM integrations | More than 5 authors or regulated process |
| Agile Enterprise | Governed platform, extensibility, enterprise integration | Large orgs |
| Older Standard/Pro/Enterprise subscriptions | Pro/Enterprise added workspace data management | Existing contracts; check renewal terms with Altium |

- Licenses are term subscriptions; seat type (on-demand via Altium account vs private license
  server) decides offline use. Check before travel or air-gapped work.
- Free viewing: Altium 365 web viewer for shared projects (no AD install).
- **FOSS alternative:** KiCad (`kicad`) covers schematic, layout, rules, diff pairs and fab output;
  it lacks Altium's managed-library and PLM layer.

## 3. Project setup for professional use

- One `.PrjPcb` per board; schematics as hierarchical sheets (sheet symbols, `Repeat()` for
  multi-channel); one `.PcbDoc`; `.OutJob` files for fab and assembly; `.PcbDwf` Draftsman
  drawing; `.BomDoc` ActiveBOM.
- **Libraries**: prefer Altium 365 managed components (revisioned, lifecycle states, where-used,
  supplier links) over file libraries. Migrate `.SchLib/.PcbLib/.IntLib` with the Library
  Migrator. With file libraries, keep them in the repo and add them to the project, not only to
  installed libraries.
- Component templates enforce parameters (MPN, Manufacturer, Value, Tolerance, Voltage);
  ActiveBOM resolves supply chain from them, so fill them at creation.
- **Version control**: Altium 365 workspace projects carry their own version history and
  visual compare; use it. For file-based projects in Git (AD supports Git and SVN): files are
  binary, so no text merges. Use Git LFS for `.PcbDoc/.SchDoc/.PcbLib`, lock files per
  person, review with Altium's compare (schematic/PCB) rather than `git diff`.
  Ignore: `History/`, `Project Logs for */`, `Project Outputs for */`, `__Previews/`,
  `*.PcbDocPreview`, `*.SchDocPreview`, `*.PrjPcbStructure` (check what your build generates).
- Preferences that matter: `System > Backup` (autosave, set short), `PCB Editor > Interactive
  Routing` (conflict mode, gloss), `Data Management > Templates`, units/grids per document.
  Export preferences (`.DXPPrf`) and share them across the team.

## 4. Core workflow

1. Schematic from managed components; annotate (`Tools > Annotation`), then
   `Project > Validate PCB Project` (ERC) to zero errors; set the Error Reporting matrix first.
2. Define directives on the schematic (net classes, differential pairs `_P/_N`, parameter sets
   for rules) so constraints travel with the design.
3. `Design > Update PCB Document` (ECO). Never edit connectivity on the PCB side.
4. Layer Stack Manager: fab's stackup, then impedance profiles (single-ended and differential
   per layer); routing Width and Differential Pairs Routing rules point at the profiles.
5. Rules (`Design > Rules` or Constraint Manager): fab capability first, then classes, then
   specific scopes. Set priority deliberately (section 5).
6. Place (order from `pcb-layout`), rooms for multi-channel copies (`Design > Rooms > Copy
   Room Formats`), route critical nets, xSignals for length matching through series parts.
7. Polygons last; repour all; DRC (`Tools > Design Rule Check`) online and batch, zero
   violations; compare schematic vs PCB (`Project > Show Differences`).
8. Draftsman for fab/assembly drawings; ActiveBOM for BOM; OutJob(s) for every output;
   release through Project Releaser to Altium 365 or a ZIP.

## 5. Rules and the Query language

- A rule = scope (query) + constraint. When several rules of a type match, the **highest
  priority** (lowest number) wins. Put narrow scopes above broad ones; `All` at the bottom.
- Test every scope in the Filter panel (it selects what the query matches) before saving.
- Prefer net classes, diff pair classes, xSignal classes, and rooms over long OR-lists of nets.
- Rule Sets (26.10+) group rules per interface or fab; export a fab's set once and import it
  into new boards.
- Query, rule recipes and xSignals: [references/query-and-scripting.md](references/query-and-scripting.md).

## 6. Advanced techniques

- **xSignals**: `Design > xSignals > Run xSignals Wizard` builds pin-to-pin signals through
  series resistors/caps (DDR, terminated buses); then Matched Length rules scope
  `InxSignalClass(...)`.
- **Impedance**: Layer Stack Manager solver gives width/gap per profile; confirm with the fab's
  stackup and put impedance tables in Draftsman notes. SI reasoning: `signal-integrity`.
- **Variants**: Variant Manager (fitted, not fitted, alternate part, parameter changes);
  OutJob outputs and Draftsman views take a variant; ActiveBOM per variant.
- **Multi-channel**: sheet symbol `Repeat(CH,1,8)` plus rooms; lay out one channel, copy room
  formats to the others.
- **Design reuse**: snippets and reuse blocks (managed in Altium 365) for proven circuits.
- **ECAD-MCAD CoDesign**: push/pull board and components to SolidWorks, Creo, Inventor, Fusion,
  NX via the CoDesigner panel; STEP export for others (`freecad`).
- **Simulation**: mixed-signal simulation built in; for vendor LTspice models compare with
  `ltspice`.

## 7. Automation and scripting

- **OutJob is the automation**: one `Fabrication.OutJob` (Gerber X2 or ODB++/IPC-2581, NC
  drill, IPC netlist, Draftsman PDF) and one `Assembly.OutJob` (pick and place, BOM, assembly
  drawings), with output containers and variants set. Project Releaser runs them, checks
  validation outputs (DRC, ERC, differences), and packages the release. Keep OutJobs in a
  shared template so every board gets the same files.
- **Scripting**: DelphiScript (default; VBScript/JScript legacy, behind
  `Legacy.Scripts.SupportOldLanguages`). Script project `.PrjScr`, units `.pas`, forms
  `.dfm`. Run via `File > Run Script`, or bind to a menu/toolbar/hotkey as process
  `ScriptingSystem:RunScript` with `ProjectName|ProcName` parameters. API entry points:
  `PCBServer`, `SchServer`, `GetWorkspace`, `Client`. Examples and patterns in
  [references/query-and-scripting.md](references/query-and-scripting.md).
- **No supported headless/CI mode.** Generate outputs on a Windows workstation via OutJob or
  Project Releaser, commit or release them, and run downstream checks (Gerber diff, BOM checks)
  in CI. Community scripts launch `X2.EXE` with a `-R` process switch for batch runs; treat
  as unsupported and test on your build.
- **Data APIs**: Altium 365 and Octopart data via the Nexar GraphQL API (developer.altium.com,
  nexar.com); good for BOM/where-used automation outside AD.

## 8. Integration and migration

| Need | Route |
|---|---|
| KiCad to Altium | `File > Import Wizard > KiCad Design Files` (install the KiCad Importer extension); reads `.kicad_pro/.kicad_sch/.kicad_pcb/.kicad_sym/.kicad_mod`. Older docs list support up to KiCad 8; test files from KiCad 10, else save down or re-export |
| Altium to KiCad | KiCad's importer reads `.PrjPcb/.SchDoc/.PcbDoc` and `.SchLib/.PcbLib/.IntLib` (see `kicad`); save PcbDoc in binary format |
| After either import | Rebuild rules, polygons/zones, diff pair and length constraints by hand; full DRC and netlist compare against the source |
| OrCAD/Allegro/PADS/EAGLE in | Import Wizard (new OrCAD engine is open beta in 26) |
| MCAD | CoDesigner or STEP (`freecad`) |
| EMC/SI review | `emc-compliance`, `signal-integrity` |
| Part selection | `datasheet-component-selection`; Octopart data in Components panel |

## 9. Traps and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Rule ignored | A higher-priority broad rule matches first | Reorder priorities; check with `PCB Rules and Violations` panel |
| Scope matches nothing | Typo in class/net name, query case | Test the query in the Filter panel |
| ECO keeps re-adding/removing parts | Mismatched unique IDs or component links | `Project > Component Links`, fix unique IDs, then ECO |
| Polygons stale in outputs | Not repoured after edits | Repour all before DRC and OutJob; enable repour on modify |
| Gerbers miss layers or are mirrored | OutJob layer config copied from another stackup | Regenerate layer list from the current stackup; review in CAMtastic or the fab's viewer |
| Wrong variant in BOM/drawings | Variant not set in OutJob/Draftsman | Set variant per output; release per variant |
| Teammate's file library parts break | Library not in project or path absolute | Add libs to project or move to managed components |
| Merge conflict on .PcbDoc | Binary file edited by two people | Lock files; one owner per board; Altium 365 co-authoring (Agile) |
| Imported KiCad board has wrong clearances | Rules not imported faithfully | Recreate rules from the source's constraints, then DRC |
| Script fails after update | API change, legacy examples | Check the current scripting API docs; rerun on a copy |

## 10. High-value shortcuts (defaults; check `View > Toolbars > Customize`)

PCB: `Ctrl+W` interactive route, `Shift+R` cycle conflict mode while routing, `*` (numpad)
next signal layer with via, `Shift+Space` corner style, `Tab` pause for properties, `Q` toggle
mm/mil, `Shift+S` single-layer mode, `L` view configuration, `2`/`3` 2D/3D, `Shift+F` find
similar, `T`,`D` design rule check, `Ctrl+M` measure.

## 11. Platform notes

- Windows only. With WSL2: keep projects on the Windows filesystem (`C:\...`), not `\\wsl$`;
  use WSL2 for post-processing (Gerber checks, BOM scripts, KiCad conversions via `kicad-cli`).
- Large boards: GPU with DirectX 11+ and 32 GB RAM recommended; disable heavy 3D options
  when panning is slow.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Validate Project (ERC) and batch DRC report zero errors (or every waiver documented), and
  schematic vs PCB differences show none.
- Every rule scope was tested in the Filter panel and rule priorities are ordered narrow to broad.
- Fab and assembly outputs came from committed OutJobs or a Project Releaser release, with the
  right variant, and were checked in an independent Gerber/ODB++ viewer.
- Components are managed (or project-local file libraries are committed) so the project opens
  on another seat with no missing parts.
