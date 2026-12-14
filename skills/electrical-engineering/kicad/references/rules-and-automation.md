# KiCad custom rules and automation cookbook

Checked against the KiCad 10.0 manual, kicad-cli reference, kicad-python sources and KiBot docs
(Nov 2026). Re-check flags with `kicad-cli <cmd> --help` on the installed version.

## Contents
- Custom DRC rules (.kicad_dru)
- kicad-cli release pipeline
- Jobsets
- KiBot config and GitHub Actions
- IPC API (kicad-python / kipy)
- IPC plugin skeleton
- Legacy SWIG pcbnew

## Custom DRC rules (.kicad_dru)

File `<project>.kicad_dru`, edited in Board Setup » Custom Rules (or the KiCad 10 graphical
rule editor, which writes the same language). Header is `(version 1)`.

**Evaluation order is reverse: the last matching rule in the file wins.** Put general rules
first, specific ones later.

```lisp
(version 1)

# general: all objects inside a named rule area
(rule "dense area"
  (condition "A.intersectsArea('BGA_fanout')")
  (constraint clearance (min 0.1mm)))

# specific: HV net class, later in the file so it is checked first
(rule "HV clearance"
  (condition "A.hasNetclass('HV') && A.Net != B.Net")
  (constraint clearance (min 2.5mm)))

(rule "HV creepage"
  (condition "A.hasNetclass('HV')")
  (constraint creepage (min 5mm)))

(rule "BGA neckdown"
  (condition "A.intersectsCourtyard('U3')")
  (constraint track_width (min 0.2mm) (opt 0.25mm))
  (constraint clearance (min 0.05mm) (opt 0.08mm)))

(rule "USB pair"
  (condition "A.inDiffPair('/USB')")
  (constraint diff_pair_gap (opt 0.15mm))
  (constraint diff_pair_uncoupled (max 5mm))
  (constraint skew (max 0.1mm)))

(rule "pair to others"
  (condition "A.inDiffPair('*') && !AB.isCoupledDiffPair()")
  (constraint clearance (min 0.3mm)))

(rule "DDR byte lane"
  (condition "A.hasNetclass('DDR_DQ0')")
  (constraint length (min 40mm) (max 45mm))
  (constraint skew (max 10ps)))      # time units force time-domain matching

(rule "few vias on clocks"
  (condition "A.hasNetclass('CLK')")
  (constraint via_count (max 2)))

(rule "no copper under antenna"
  (condition "A.intersectsArea('ANT_KEEPOUT')")
  (constraint disallow track via zone))

(rule "power power-stage parts"
  (layer outer)
  (severity warning)
  (condition "A.hasComponentClass('Power_Stage')")
  (constraint courtyard_clearance (min 0.5mm)))
```

Useful functions: `hasNetclass()`, `inDiffPair()`, `isCoupledDiffPair()`, `intersectsArea()`,
`enclosedByArea()`, `intersectsCourtyard()`, `memberOfSheet()`, `hasComponentClass()`,
`getField()`, `isPlated()`, `isMicroVia()`; properties like `A.Type == 'Via'`, `A.Net`.
Other constraint types include `hole_clearance`, `edge_clearance`, `hole_size`,
`annular_width`, `via_diameter`, `track_angle`, `zone_connection`, `thermal_spoke_width`,
`physical_clearance`, `silk_clearance`, `text_height`. Full list: manual, Custom design rules.

Check a rule took effect: right-click two items » Inspect » Clearance Resolution shows which
rule won.

## kicad-cli release pipeline

```bash
set -euo pipefail
P=board            # project base name
O=out/${REV:-dev}
mkdir -p "$O"/gerbers
kicad-cli sch erc --format json --severity-error --exit-code-violations -o "$O/erc.json" $P.kicad_sch
kicad-cli pcb drc --schematic-parity --refill-zones --format json \
  --severity-error --exit-code-violations -o "$O/drc.json" $P.kicad_pcb   # exit 5 = violations
kicad-cli pcb export gerbers --board-plot-params -o "$O/gerbers/" $P.kicad_pcb
kicad-cli pcb export drill --format excellon --excellon-separate-th --generate-map \
  --map-format gerberx2 -o "$O/gerbers/" $P.kicad_pcb
kicad-cli pcb export pos --format csv --units mm --side both --exclude-dnp -o "$O/cpl.csv" $P.kicad_pcb
kicad-cli sch export bom --fields 'Reference,Value,Footprint,MPN,LCSC,QUANTITY' \
  --group-by Value,Footprint,MPN --exclude-dnp -o "$O/bom.csv" $P.kicad_sch
kicad-cli pcb export step --subst-models --no-dnp -o "$O/$P.step" $P.kicad_pcb
kicad-cli pcb export ipc2581 -o "$O/$P.xml" $P.kicad_pcb
kicad-cli sch export pdf -o "$O/schematic.pdf" $P.kicad_sch
kicad-cli pcb render --side top -o "$O/top.png" $P.kicad_pcb
```

- `--board-plot-params` uses the plot settings saved in the board (set once in the Plot
  dialog), so desktop and CI agree.
- Variants (10): add `--variant NAME` to exports and BOM, use `${VARIANT}` in `-o` paths.
  DRC/ERC have no `--variant`.
- `QUANTITY` and `DNP` are generated columns; check them in `kicad-cli sch export bom --help`. The
  default field list is `Reference,Value,Footprint,QUANTITY,DNP`.

## Jobsets

Create in the project manager (Jobsets), add outputs (Gerbers, drill, BOM, STEP, ERC/DRC),
save `release.kicad_jobset`, commit it. CI:

```bash
kicad-cli jobset run --stop-on-error -f release.kicad_jobset board.kicad_pro
```

Default choice for simple projects; use KiBot when you need fab-specific packaging, iBOM,
visual diffs, or filters.

## KiBot config and GitHub Actions

Start from a fab sample in the KiBot repo (`docs/samples/JLCPCB.kibot.yaml`,
`PCBWay.kibot.yaml`) and import it rather than writing Gerber options by hand.

```yaml
kibot:
  version: 1

preflight:
  erc: true          # replaces run_erc
  drc: true          # replaces run_drc; supports GUI exclusions and parity
  fill_zones: true

import:
  - file: JLCPCB     # bundled fab template

outputs:
  - name: ibom
    type: ibom
    dir: assembly
```

```yaml
# .github/workflows/kibot.yml
on: [push, pull_request]
jobs:
  fab:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: INTI-CMNB/KiBot@v2_k10      # v2_dk10 = KiBot dev code
        with:
          config: board.kibot.yaml
          dir: out
      - uses: actions/upload-artifact@v4
        if: always()
        with: { name: fab, path: out }
```

Other CI systems: run inside `ghcr.io/inti-cmnb/kicad10_auto_full:<kibot-version>` and call
`kibot -c board.kibot.yaml -d out`. Pin a version tag, not `latest`, for reproducible releases.
Internal templates are imported by name without extension (`JLCPCB`, `PCBWay`, `Elecrow`); see the KiBot imports docs for their parameters.

## IPC API (kicad-python / kipy)

Requires KiCad running with Preferences » Plugins » Enable IPC API server. KiCad 9/10: PCB
editor only; no plotting/export (use kicad-cli). Pin a `kicad-python` release compatible
with your KiCad and call `KiCad().check_version()` if unsure.

```python
from kipy import KiCad
from kipy.geometry import Vector2

kicad = KiCad()
board = kicad.get_board()

commit = board.begin_commit()          # one undo step
fps = [fp for fp in board.get_footprints()
       if fp.reference_field.text.value.startswith("TP")]
for fp in fps:
    fp.position += Vector2.from_xy_mm(0, 1)
board.update_items(fps)
board.push_commit(commit, "Nudge test points")
```

Other calls on the board: `get_tracks()`, `get_nets()`, `get_items_by_net()`,
`get_selection()`, `create_items()`, `remove_items()`, `refill_zones()`, `save()`.
Check attribute names (e.g. `reference_field`) against the installed kipy docs; the API is
still growing between releases.

## IPC plugin skeleton

Folder in the plugins directory (Windows `Documents\KiCad\10.0\plugins`, Linux
`~/.local/share/KiCad/10.0/plugins`):

```json
{
  "$schema": "https://go.kicad.org/api/schemas/v1",
  "identifier": "com.example.nudge-testpoints",
  "name": "Nudge test points",
  "description": "Moves TP footprints",
  "runtime": { "type": "python", "min_version": "3.9" },
  "actions": [{
    "identifier": "nudge",
    "name": "Nudge test points",
    "description": "Move all TP* footprints 1 mm down",
    "show-button": true,
    "scopes": ["pcb"],
    "entrypoint": "nudge.py"
  }]
}
```

Dependencies go in `requirements.txt`; KiCad builds a venv per plugin
(`Recreate Plugin Environment` in PCB editor preferences if it breaks).

## Legacy SWIG pcbnew

Works in KiCad 9 and 10 only (removed in 11). Acceptable for headless board edits on 10 that
the IPC API cannot do yet:

```python
import pcbnew
b = pcbnew.LoadBoard("board.kicad_pcb")
for fp in b.GetFootprints():
    if fp.GetReference().startswith("TP"):
        fp.SetPosition(fp.GetPosition() + pcbnew.VECTOR2I_MM(0, 1))
pcbnew.SaveBoard("board.kicad_pcb", b)
```

Run with KiCad's bundled Python on Windows/macOS. Mark such scripts for porting before KiCad 11.
