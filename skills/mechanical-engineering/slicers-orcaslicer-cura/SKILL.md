---
name: slicers-orcaslicer-cura
description: Expert use of OrcaSlicer and UltiMaker Cura FDM slicers — OrcaSlicer preset inheritance, calibration suite (temperature, flow, pressure advance, retraction, volumetric speed), modifiers, seam and support painting, tree supports, Arachne walls, multi-material prime tower, network printing (Bambu, Klipper/Moonraker, OctoPrint), orca-slicer CLI; Cura profile stack, plugins, start/end G-code, post-processing scripts, support blockers, CuraEngine CLI; choosing between them, PrusaSlicer and Bambu Studio; 3MF project files and versioning profiles. Use when slicing a model, tuning or sharing a slicer profile, calibrating a filament, writing start G-code or a post-processing script, batch slicing from the command line, or debugging .3mf, .gcode or preset files. Mots-clés FR — trancheur, slicer, OrcaSlicer, Cura, profil d'impression, calibration du filament, avance de pression, rétraction, supports, G-code de démarrage, impression 3D, tranchage en ligne de commande, fichier 3MF, Bambu Lab
license: MIT
---

# Slicers: OrcaSlicer and UltiMaker Cura

What good print settings and design rules are lives in `3d-printing`; this skill is how to
get them into the slicer fast, reproducibly, and under version control.

## Version check

- Check the installed version first (Help > About; `orca-slicer --help` prints the build).
  As of Nov 2026: OrcaSlicer 2.5.x (2.5.3), UltiMaker Cura 5.14, PrusaSlicer 2.9.x,
  Bambu Studio 2.9.x. Releases land monthly-ish: check the GitHub releases page before
  quoting a setting name.
- OrcaSlicer 2.5 added Python plugins (File > Plugins, with permissions), Speed Dial, and
  Orca Cloud preset sync; Arc fitting became a choice list (presets upgraded from 2.5 alphas
  could lose it: re-check). A 3MF from a newer Orca refuses to slice on an older CLI unless
  `--allow-newer-file`.
- Cura 5.14 added paint-on-support (enforce/avoid/auto regions), tabbed settings, and moved
  start/end G-code formula evaluation into CuraEngine (conditionals like
  `material_type in ['TPU', 'TPU 95A']` now work). Several support/skin settings were renamed
  (Wall Line Count Skin replaces Skin Outline Count): old profiles import with warnings.

## Which slicer

| Situation | Pick |
|---|---|
| Bambu printer, want calibration prints, Klipper/Moonraker printer, multi-plate projects | OrcaSlicer |
| UltiMaker printer, Digital Factory fleet, need a specific Marketplace plugin, deep per-mesh settings (infill/cutting/support meshes) | Cura |
| Prusa printer, Prusa Connect, best organic supports and vendor profiles | PrusaSlicer |
| Bambu printer, newest firmware features first (H2D, AMS HT), cloud workflow | Bambu Studio |

Lineage: PrusaSlicer (from Slic3r) → Bambu Studio → OrcaSlicer, so settings names and 3MF
layout largely carry across those three; Cura (CuraEngine) is a separate code base with
different names (e.g. "Line Width" vs "extrusion width", "Flow" vs "flow ratio").
All four are AGPL/LGPL, free, Windows/macOS/Linux.

## Setup for professional use

1. **One printer preset per physical printer + nozzle**, inheriting the vendor system
   preset; never edit system presets (updates overwrite them).
2. **Filament presets per brand and color line**, inheriting the generic material, holding
   only calibrated values: flow ratio, pressure advance, temperatures, max volumetric speed,
   retraction overrides.
3. **Process presets per intent** (draft 0.28, functional 0.2 with 4 walls, cosmetic 0.12).
4. Turn on Expert/Advanced view (Orca: top-right Advanced toggle; Cura: Custom > settings
   visibility "Expert", or search).
5. Commit presets to git (see Version control). Orca user presets live in
   `%APPDATA%\OrcaSlicer\user\default\` (Windows), `~/.config/OrcaSlicer/user/default/`
   (Linux), `~/Library/Application Support/OrcaSlicer/user/default/` (macOS); with Orca Cloud
   login a `user/<UUID>/` folder replaces `default`. Help > Show Configuration Folder opens it.
   A `data_dir` folder next to the executable (portable install) overrides these paths.
   Cura: Help > Show Configuration Folder (`%APPDATA%\cura\5.14\` on Windows; on Linux
   `~/.local/share/cura/5.14/` plus `~/.config/cura/5.14/`, honouring `XDG_*`; macOS
   `~/Library/Application Support/cura/5.14/`).

### OrcaSlicer preset inheritance

Three preset types (`machine`, `filament`, `process`) are JSON. A user preset stores
`"inherits": "<parent name>"` plus only the keys that differ; the parent resolves first, then
the child overrides. Vendor bundles add `machine_model` and shared non-selectable bases
(`"instantiation": "false"`, e.g. `fdm_machine_common`). Filament and process presets carry
`compatible_printers` (or a condition): a preset that vanishes after renaming a printer
failed that check. Renaming a parent orphans children: edit `inherits` by hand.

### Cura profile stack

Values resolve top-down through the global stack (and one stack per extruder):
`user` → `quality_changes` (your saved custom profile) → `intent` → `quality` → `material`
→ `variant` (nozzle) → `definition_changes` (Machine Settings dialog) → `definition`
(printer `.def.json`, inheriting `fdmprinter.def.json`). Consequences: a value in the
user layer beats everything; clearing it (the reset arrow) reveals the next layer down;
start/end G-code and machine size belong in `definition_changes`, not a quality profile.
Export a custom profile as `.curaprofile` (Preferences > Profiles) to share it.

## Core workflow: model to verified G-code

1. Import 3MF (keeps units, parts, colors, modifiers) or STEP (Orca and PrusaSlicer mesh it
   on import; Cura needs a plugin) rather than STL when you have it.
2. Orient for load and supports (lay-on-face tool), then auto-orient only as a hint.
3. Choose printer + filament + process presets; never start from "Default".
4. Override per object or region, not globally (next section).
5. Slice; in preview check line-type view for overhang/bridge colors, then the
   volumetric-flow view: any segment at the filament's max volumetric speed means the
   speed settings are fiction and the limit is governing.
6. Scrub layers at every feature change (first layer, top of supports, bridges, seams).
7. Save the project 3MF next to the CAD source, then send or export.

## Per-object overrides, modifiers, painting

| Need | OrcaSlicer | Cura |
|---|---|---|
| Different settings for one object | Object list > right-click > Add settings | Per Model Settings tool |
| Settings inside a volume (denser infill around a hole) | Add modifier (box/cylinder/STL) | Per Model Settings > mesh type "Modify settings for overlaps" (infill mesh) |
| Settings by Z band | Height range modifier | Post-processing ChangeAtZ / TweakAtZ, or modifier mesh |
| Cut a pocket for an insert or magnet | Negative part, or Cut tool with connectors | Cutting mesh |
| Block supports | Support painting (blocker) or support blocker part | Support Blocker tool or 5.14 paint-on-support |
| Force supports | Support painting (enforcer) with support set to manual | Paint-on-support enforce |
| Seam placement | Seam painting; seam position Aligned/Rear/Nearest/Random | Z Seam Alignment + "User Specified" X/Y |

A modifier that "does nothing" usually changed an object-level setting (layer height cannot
vary inside a modifier volume; use a height range modifier for it): check which settings the
modifier's Add settings list offers.

## Advanced techniques

- **Calibration suite (Orca, Calibration menu)**: run in the order the Calibration Guide
  gives: Temperature → Flow ratio → Pressure advance → Retraction → Max flowrate (volumetric
  speed) → Tolerance → Cornering → Input shaping → VFA (fan/resonance artifacts). Each test
  creates a temporary project with its own overrides; type the result into the *filament*
  preset (flow ratio, PA, temps, max volumetric speed), not the process preset, then save.
  Use PA "Pattern" or "Line" on bed-slingers, "Tower" for high-speed CoreXY. Adaptive PA
  (filament setting) needs a PA-vs-flow table from repeated PA tests at several speeds.
- **Walls**: Arachne (`wall_generator = arachne`) varies line width for thin features and
  text; Classic gives more predictable dimensions and is better for tight-tolerance parts
  and some vase/seam cases. Cura uses Arachne-style variable walls only.
- **Scarf joint seam** (Orca, "Scarf joint seam (beta)": None/Contour/Contour and hole)
  ramps the start and end of a loop to hide the seam; enable "conditional" to apply only on
  smooth contours. Needs tuned PA and retraction first, or it looks worse than a plain seam.
- **Supports**: tree(auto) with style organic for figurines; normal snug/grid for flat
  mechanical overhangs that need a clean underside; set top Z distance to a multiple of
  layer height and use a support interface filament (PETG under PLA) for flat undersides.
- **Multi-material**: tune flush volumes per color pair (dark to light needs more), flush
  into infill/objects/support to cut waste, and the prime tower (Type 1 on Bambu; Orca 2.5.2
  adds per-filament prime volume). Purge-block ooze on Klipper is often extra `M400` waits:
  check custom tool-change G-code.
- **Plates (Orca)**: one project, many plates with per-plate settings and print sequence;
  "By object" sequence needs printer clearance radius/height set in the printer preset.
- **Cura per-mesh types**: infill mesh, cutting mesh, support mesh, anti-overhang mesh give
  CSG-like control without editing the model.

## Automation and scripting

OrcaSlicer CLI (flags per the Orca wiki CLI pages; vector values comma-separated, setting
keys use hyphens on the CLI):

```bash
orca-slicer model.3mf --load-settings "machine.json;process.json" \
  --load-filaments "pla.json" --arrange 1 --slice 0 \
  --outputdir out --export-3mf out/sliced.gcode.3mf --export-statistics --debug 2
orca-slicer part.stl --info                 # mesh info, no slicing
orca-slicer old.3mf --uptodate --export-3mf new.3mf   # migrate a project's config schema
```

`--slice 0` = all plates, `--slice N` = plate N; `--datadir DIR` isolates CI from your user
presets; `--export-settings` dumps the fully resolved config for diffing. Load fully
self-contained inputs (a project 3MF, or presets exported from the GUI); a user preset that
only `inherits` a system preset may not resolve outside the GUI, so confirm with
`--export-settings` before trusting the result. Windows binary:
`orca-slicer.exe` in the install folder; macOS: `OrcaSlicer.app/Contents/MacOS/OrcaSlicer`.

CuraEngine (the Cura app itself has no headless mode):

```bash
export CURA_ENGINE_SEARCH_PATH=/path/to/Cura/resources/definitions:/path/to/Cura/resources/extruders
CuraEngine slice -v -j ultimaker_s5.def.json -s layer_height=0.2 -s infill_sparse_density=20 \
  -e0 -s material_print_temperature=210 -l model.stl -o model.gcode
```

Setting order matters: global `-s` first, then `-e<n>` extruder settings, then `-l` model
(per-object `-s` after it). The engine does not apply quality/material/intent profiles:
pass every resolved value with `-s`, or slice in the GUI once and copy values from
the G-code header/`;SETTING_3` footer. Missing-value errors name the key to add.

Cura post-processing script: a class subclassing `Script` with `getSettingDataString()`
(JSON settings) and `execute(self, data)` that receives and returns the list of G-code layer
strings. Drop it in the configuration folder's `scripts/`, restart, add it under
Extensions > Post Processing > Modify G-Code. Copy `SearchAndReplace.py` from Cura's repo as
the template. Orca/PrusaSlicer instead run any executable from Process > Others >
Post-processing scripts (path receives the G-code file as last argument; on Windows quote
the interpreter path).

Start G-code: Orca uses `[bed_temperature_initial_layer_single]`-style placeholders and
`{if ...}` macros; Cura uses `{material_bed_temperature_layer_0}` and, since 5.14, engine
evaluated expressions. For Klipper, keep logic in a `PRINT_START` macro and pass values
(`PRINT_START BED=[bed_temperature_initial_layer_single] EXTRUDER=[nozzle_temperature_initial_layer]`).

## Integration

- CAD to slicer: export 3MF from `freecad`, `openscad` (`openscad -o part.3mf`), or
  `cad-modeling` tools; OpenSCAD to Orca CLI makes a fully scripted model-to-G-code pipeline.
- Printers: Orca print hosts include OctoPrint, Moonraker (Klipper), PrusaLink, PrusaConnect,
  Duet, Repetier, Obico, SimplyPrint, Flashforge, Elegoo Link, Creality Print; Bambu printers
  use the Bambu network plug-in (proprietary download on first run) or LAN mode. Cura talks to
  UltiMaker printers via Digital Factory/LAN and to OctoPrint/Moonraker only via community
  Marketplace plugins that lag Cura releases (verify against your version, or upload through
  the printer's web UI). Digital Factory needs an UltiMaker account; fleet features are paid tiers.
- Rendering a sliced part or making product shots: `blender`.

## Version control

- Commit: user preset JSON (Orca `user/default/{machine,filament,process}/*.json`),
  exported `.curaprofile`, custom `*.def.json`, post-processing scripts, start/end G-code
  as separate `.gcode` snippet files you paste or template in.
- 3MF is a zip (Orca: `Metadata/project_settings.config` JSON, `model_settings.config`,
  `plate_N.gcode` in sliced files; Cura: `Cura/*.cfg` stack containers). Store project 3MF
  with Git LFS; for reviewable diffs also commit `--export-settings` output or unzip the
  config entries in a pre-commit hook.
- Do not commit generated `.gcode`/`.gcode.3mf` except as release artifacts with the preset
  commit hash in the file name.

## Traps and fixes

| Trap | Fix |
|---|---|
| Calibrated values lost after preset update | They were typed into a system preset or the process preset; move them into a user filament preset |
| Flow ratio applied twice (Orca has filament flow ratio and process "print flow ratio") | Keep process flow ratio at 1.0; calibrate filament flow ratio only |
| Speeds raised but print time unchanged | Max volumetric speed or acceleration limits govern; check flow view and printer limits (Klipper `max_accel` also caps) |
| PA test result ignored on Klipper | Slicer PA is off and printer.cfg PA governs, or start G-code resets it; pick one owner |
| CLI result differs from GUI | CLI loaded unresolved or default presets; export resolved settings from GUI, use `--datadir` |
| Cura profile "not supported" after printer change | quality/intent profiles are bound to definition+variant+material; recreate from the matching quality |
| Post-processing script silently not applied | Script error: check `cura.log`; Orca: script path or interpreter wrong, check slicing log |
| Bambu printer not reachable after firmware update | Authorization firmware limits third-party control: use Bambu Connect/Studio or LAN Developer Mode; check current |
| STEP imports with missing faces (Orca 2.5.0/2.5.1) | Update to 2.5.2+ or convert to 3MF in CAD |

## High-value shortcuts (OrcaSlicer 2.5 defaults; rebindable in 2.5)

`Ctrl+R` slice plate, `Ctrl+G` export sliced file, `A` / `Shift+A` arrange all / this plate,
`Q` auto-orient, `F` place face on bed, `C` cut, `L` paint supports, `P` paint seam,
`N` multi-material painting, `Ctrl+K` clone, `Ctrl+Shift+R` reload from disk (after a CAD
change), `Space` Speed Dial, `Ctrl+F` search settings. Cura: check Preferences and the
Help menu; its bindings are fewer and differ.

## Platform notes

- Windows + WSL2: run the slicer natively on Windows; call `orca-slicer.exe` from WSL via
  its `/mnt/c/...` path for CI-style scripts, passing Windows paths (`wslpath -w`) as args.
- Linux: AppImage needs FUSE; Flatpak sandbox limits post-processing scripts to allowed
  paths (grant with Flatseal or `flatpak override --filesystem=`).
- macOS: post-processing script must be executable (`chmod +x`) with a shebang.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Printer, filament, and process presets are user presets inheriting system ones, with
  calibrated values in the filament preset and committed to git.
- The slice preview shows no volumetric-limit plateaus, sensible seam placement, and
  supports only where intended; first layer and transitions were scrubbed.
- The project 3MF is saved with the CAD source; any CLI pipeline reproduces the GUI result
  (same print time and filament estimate within ~1%).
