---
name: 3d-printing
description: Designing for and running 3D printing — choosing FDM, resin (SLA/MSLA), or powder (SLS/MJF); design rules for walls, overhangs, holes, clearances, and threads; print orientation for strength; materials (PLA, PETG, ABS/ASA, TPU, nylon, PC, composites); slicer settings that matter; printer calibration; troubleshooting warping, stringing, layer shifts, and under-extrusion; and resin safety. Use when designing a part to be 3D printed, choosing a process or material, setting up a slicer profile, calibrating a printer, or diagnosing a failed or weak print. Mots-clés FR — impression 3D, imprimante 3D, trancheur, filament, résine, pièce imprimée, déformation (warping), fils parasites, calibration de l'imprimante, orientation d'impression, tolérances d'impression, impression ratée, surplomb, PLA PETG
license: MIT
---

# 3D Printing

Model in CAD with these rules from the start (`cad-modeling`); check strength needs with
`mechanical-design`. Export **3MF** (or STL in mm).

## 1. Process

| Process | Good for | Limits |
|---|---|---|
| FDM | Functional parts, jigs, enclosures; cheap, fast iteration | Anisotropic (weak between layers), visible layers, supports on overhangs |
| Resin SLA/MSLA | Fine detail, smooth surfaces, small parts | Brittle (standard resins), post-processing, toxic uncured resin |
| SLS / MJF (nylon) | Strong functional parts, no supports, complex geometry | Service bureau cost; powder removal openings needed |

## 2. FDM design rules (0.4 mm nozzle)

- Walls as multiples of line width (0.8, 1.2, 1.6 mm); minimum ~0.8 mm.
- Overhangs ≤ ~45° without support; chamfer instead of fillet on downward-facing edges;
  bridges short (≤ ~20-30 mm, printer-dependent).
- Holes print undersized: add ~0.1-0.3 mm or drill/ream; horizontal holes as teardrops.
- Clearances: ~0.2-0.3 mm per side for sliding fits, ~0.4-0.5 mm for loose; print a
  tolerance test on the actual printer.
- Threads: heat-set brass inserts (best), captive hex nuts, or modeled threads ≥ M6.
  Self-tapping screws into plain holes for light duty.
- Small chamfer on the bottom edge hides elephant's foot.

## 3. Orientation and strength

Parts are weakest in Z (layer adhesion): orient so main tensile/bending stresses run along
layers (XY). **More perimeters/walls add strength faster than more infill** (3-4 walls; infill
15-40% gyroid/cubic typical). Hotter printing and less part cooling improve layer bonding up to a point.

## 4. Materials

| Material | Use | Notes |
|---|---|---|
| PLA | Prototypes, indoor parts | Easy; softens ~55-60 °C; creeps under load |
| PETG | Functional, tougher, some heat | Strings; sticks too well to PEI (use release agent/textured plate) |
| ABS / ASA | Heat ~90-100 °C, ASA UV-stable outdoors | Needs enclosure; warps; fumes: ventilate |
| TPU | Flexible parts, gaskets | Slow; direct drive extruder preferred |
| PA (nylon), PA-CF, PC | Strong/hot/tough engineering parts | **Must be dried**; hardened nozzle for fiber-filled; enclosure |

Dry hygroscopic filament (PETG, PA, TPU, PC) in a dryer before printing; store with desiccant.
Heat deflection and glass-transition figures vary by brand and fill: use the filament's TDS,
and remember printed parts are weaker than molded ones (often 50-80% in XY, much less in Z).

Emissions and heat: all FDM printing releases ultrafine particles; ABS/ASA/PC/PA also VOCs
(styrene from ABS): print them in an enclosure with filtration or ducted extraction, not in a
bedroom. PTFE-lined hotends must stay below ~240 °C (PTFE degrades and its fumes are toxic);
use an all-metal hotend for PC, PA, and high-temperature materials.
Fire: confirm firmware thermal-runaway protection is on (Marlin `THERMAL_PROTECTION_*`) and
test it; don't print unattended or overnight without a smoke detector, and keep IPA away.

## 5. Slicer and calibration

Slicers: PrusaSlicer, OrcaSlicer, Cura, Bambu Studio (all open source); for slicer-specific
workflows (presets, modifiers, CLI, post-processing) use `slicers-orcaslicer-cura`. Calibrate in order:
first-layer Z offset and bed level → temperature tower → flow/extrusion multiplier → pressure /
linear advance → retraction → max volumetric speed → input shaping (Klipper, or the printer's
built-in calibration). Change one setting at a time and keep the profile under version control.
Calibrate per filament (brand and color change flow and temperature); OrcaSlicer has built-in
calibration prints for each step. Recalibrate pressure advance after changing nozzle,
hotend, or input-shaper settings.

## 6. Troubleshooting

| Problem | Likely causes |
|---|---|
| Warping / corners lift | Bed adhesion (clean plate, glue/brim), bed temp, drafts (enclosure), large flat parts in ABS/PA |
| Stringing | Wet filament, too hot, retraction, travel moves |
| Under-extrusion / gaps | Partial clog, wet filament, too fast for the hotend's volumetric limit, low temp |
| Layer shifts | Belt tension, too fast acceleration, nozzle collisions with curled edges |
| Weak layer bonding | Too cold, too much part cooling, orientation |
| Elephant's foot | First layer squish too high, bed too hot |

## 7. Resin

Wear nitrile gloves and eye protection, ventilate; uncured resin is a skin sensitizer. Hollow
large parts with drain holes (two holes at least, so air can enter and resin drain; trapped
resin cracks parts later), wash (IPA or water-washable), post-cure under UV; supports at an
angle with the cosmetic side up. IPA is flammable and its waste holds resin: cure the waste
in sunlight and filter it; never pour liquid resin or wash water down the drain.

For choosing between printed, machined and molded materials and food-contact rules, see `materials-selection`.

Moving a printed prototype to CNC, molding or sheet metal: `design-for-manufacturing`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The part follows the process design rules, is oriented for its load, the material suits its
temperature/environment, and a test print (or tolerance coupon) confirmed fits on the actual printer.
