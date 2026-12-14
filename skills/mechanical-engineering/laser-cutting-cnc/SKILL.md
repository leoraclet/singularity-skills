---
name: laser-cutting-cnc
description: Laser cutting and engraving plus CNC routing and milling for makers and small shops — diode vs CO2 vs fiber lasers, laser safety (eyewear, enclosures, fume extraction, fire, forbidden materials like PVC), kerf compensation, finger joints and living hinges, LightBurn, LaserGRBL, xTool Studio, test grids; CNC routers and mills with GRBL, FluidNC or LinuxCNC, CAM, feeds and speeds from chip load, tools, workholding, G-code basics and machine safety. Use when buying or setting up a laser cutter or CNC router, preparing SVG/DXF to cut, choosing laser power and speed or router feeds, designing laser-cut boxes, writing or debugging G-code, fixing burning, tear-out, chatter or broken bits, or checking whether a material is safe to laser. Mots-clés FR — découpe laser, gravure laser, fraiseuse CNC, défonceuse CNC, usinage, fraisage, vitesses d'avance et de coupe, G-code, sécurité laser, lunettes de protection, jeu de découpe (kerf), assemblage à entures, matériau interdit, brûlures, broche
license: MIT
---

# Laser Cutting and CNC

Design parts in CAD (`cad-modeling`, `freecad`, `fusion-360`) or vector tools (`inkscape`);
check loads with `mechanical-design` and pick stock with `materials-selection`.

## 0. Hard safety rules (lasers)

- **Never cut PVC, vinyl, PVB, faux leather, or anything chlorinated**: hydrochloric acid gas
  attacks lungs and corrodes the machine. Also refuse PTFE/Teflon and other fluoropolymers
  (toxic fluorinated fumes), polycarbonate (burns, yellows, poor cut), ABS (cyanide-bearing
  fumes, melts), HDPE/PP (melts, catches fire), fiberglass/FR4, carbon fibre with epoxy, and
  coated or unknown plastics. Unknown plastic: Beilstein test (heated copper wire touched to
  the sample; green flame means halogen) or skip it.
- **Eyewear matches the wavelength** of the beam: ~445-455 nm for blue diode, 1064 nm for fiber
  and IR diode, 10.6 µm for CO2. Ordinary sunglasses and the green-tinted glasses bundled with
  cheap machines are not protection. EU marking is EN 207 (scale number LB, which combines
  optical density with damage resistance; EN ISO 19818-1 is replacing it, check current);
  US marking is OD at a wavelength. For an open-frame 5-20 W diode use eyewear rated OD 5+ at
  its wavelength, and everyone in the room wears it. Better: an enclosure with a
  wavelength-rated window (Class 1 machine).
- **Open-frame diode and galvo machines are Class 4** (IEC/EN 60825-1): diffuse reflections
  can blind. Enclose them, or keep the room closed with warning signage.
- **Fire**: never leave a running laser; air assist on; CO2 extinguisher or fire blanket
  within reach; clean the honeycomb and resin build-up; keep a water spray bottle for flare-ups
  on wood.
- **Fumes**: extract outdoors through a duct with an inline fan (aim for slight negative
  pressure in the enclosure), or a filter unit with HEPA plus activated carbon (replace carbon
  on schedule). MDF and plywood glues emit formaldehyde; leather (chrome-tanned) emits chromium
  compounds; acrylic emits MMA monomer. No extraction means no cutting indoors.
- France/EU workplace use: artificial optical radiation rules (Directive 2006/25/EC, Code du
  travail R.4452-1 to R.4452-31) require risk assessment, collective protection first, training
  and marked zones; a fablab or employer must name a responsible person. Machines sold in the
  EU fall under the Machinery Directive, replaced by Machinery Regulation (EU) 2023/1230 from
  20 January 2027 (check current). Modifying a machine (removing interlocks) makes you liable.

## 1. Choose the laser

| Type | Wavelength | Cuts | Engraves / marks | Limits |
|---|---|---|---|---|
| Diode (5-40 W optical) | ~450 nm | Wood/plywood to ~6-10 mm in passes, dark opaque acrylic, card, felt, leather | Wood, anodized alu, coated metal, slate | Cannot cut clear or blue acrylic (transmits blue), no bare metal; slow; open frame |
| CO2 glass/RF tube (40-150 W) | 10.6 µm | All acrylic colours (polished edge), wood, MDF, leather, fabric, rubber (laser-safe grade) | Glass, stone, anodized alu | No bare metal (absorbs poorly); tube is consumable (glass ~2-10k h); water cooling (chiller) |
| Fiber (galvo, 20-100 W) | 1064 nm | Thin metal sheet only with high power or industrial flatbed fiber cutters | Metals, plastics (marking), deep metal engraving; MOPA does colour on stainless | Small field (galvo lens), not for wood or clear acrylic |
| IR diode module (1-2 W) | 1064 nm | No | Metal and plastic marking | Slow, low power |

Specs trap: "40 W" diode listings often quote electrical input; compare **optical output**.
Buy decision: diode for occasional wood/engraving on a budget; CO2 for acrylic, production,
thicker stock; fiber galvo for metal marking. Need metal parts cut: use a laser or waterjet
service bureau (send DXF) rather than a hobby machine.

## 2. Files and kerf

1. Vector paths, stroke only, mm units, closed contours, no duplicate overlapping lines (double
   cuts), text converted to paths. Colours or layers map to cut/score/engrave operations.
2. Order: engrave first, inner cuts before outer contours (the part must not drop before its
   holes are cut). LightBurn's optimizer does this when "inner shapes first" is enabled.
3. **Measure kerf** on the actual material: cut a row of ten 20 mm squares butted together,
   push them tight, measure the total gap and divide by ten. Typical kerf: diode ~0.08-0.15 mm,
   CO2 ~0.1-0.3 mm (wider at the bottom on thick stock, the cut is slightly tapered).
4. **Compensate**: offset outer contours outward and holes inward by kerf/2 (LightBurn: Kerf
   Offset in cut settings; or offset in CAD). Press fits for 3 mm plywood: start at
   kerf/2 + 0.05 mm extra and test.
5. Measure the real sheet thickness with calipers at several points; nominal 3 mm plywood is
   often 2.7-3.2 mm. Parameterize joints on measured thickness.

## 3. Joinery and flexures

- **Finger joints**: finger width ≥ 2× material thickness, odd count per edge so corners
  match; generate with boxes.py or MakerCase, then add kerf compensation. Use T-slots with
  captive nuts for take-apart boxes.
- **Living hinge** (kerf bending): staggered parallel cut lines across the bend, line pitch
  ~1-2 mm, cut length 15-25 mm with 2-4 mm bridges; works in plywood, MDF and thin
  polypropylene; acrylic only very thin and gently (brittle). Test bend radius on scrap.
- Snap fits in acrylic crack: use screws, tabs and glue (solvent cement for acrylic), or
  design the flexing beam long and thin.

## 4. Software and settings

| Need | Tool |
|---|---|
| Most controllers (GRBL, Ruida DSP, galvo), material library, camera alignment | LightBurn (paid; Core for G-code lasers, Pro adds DSP and galvo; check current prices) |
| Free, Windows, GRBL diode lasers | LaserGRBL (GPL, slow-moving but stable) |
| xTool machines | xTool Studio (successor to xTool Creative Space; newer xTool models need Studio) |
| Box and joint generators | boxes.py, MakerCase |

**Material test before every new material** (LightBurn Material Test generator): grid of speed
× power, at the focus you will use; pick the fastest setting that cuts through cleanly with
one or two passes; save it in the material library with thickness and machine. Focus: ramp
test or the machine's focus gauge; for thick stock, focus ~1/3 into the material. Engraving:
set line interval from spot size (~0.08-0.1 mm diode); image modes (Jarvis, Stucki, grayscale)
need a separate test. GRBL lasers: enable laser mode (`$32=1`) and use `M4` (dynamic power,
scales with speed, avoids burnt corners) for cuts and engraves; `M3` is constant power.

## 5. CNC routers and mills: stack

| Layer | Default | Alternatives |
|---|---|---|
| Firmware | grblHAL (32-bit GRBL successor) or FluidNC (ESP32, YAML config, Wi-Fi) | GRBL 1.1 (8-bit, finished, legacy machines); LinuxCNC (PC real-time, mills/lathes, best for retrofits); Mach4, Masso (paid) |
| Sender | gSender or UGS | CNCjs (web), Candle, bCNC; LightBurn's MillMage (paid) |
| CAM | FreeCAD CAM (FOSS, `freecad`) | Fusion Manufacture (`fusion-360`; personal-use limits), Estlcam (cheap paid, simple 2.5D), Carbide Create (Core free for Carbide 3D machines, Pro paid), Kiri:Moto (free browser), Vectric VCarve (paid, sign-making standard) |
| Simulation | CAMotics or the CAM's simulator | Always simulate before cutting |

## 6. Feeds and speeds

`feed (mm/min) = RPM × flutes × chip load (mm/tooth)`; surface speed `Vc = π·D·RPM/1000` (m/min).

1. Pick chip load from the tool maker's chart for the tool diameter and material. Starting
   points for a hobby router with 6 mm carbide end mills: softwood/plywood/MDF ~0.1-0.25
   mm/tooth, hardwood ~0.08-0.2, acrylic ~0.08-0.15 (single flute, avoid melting), aluminium
   ~0.03-0.08 (1-2 flutes). Smaller tools scale down roughly with diameter.
2. Hobby spindles run 8-24k RPM, so chip load usually forces a **higher feed or lower RPM**,
   not the reverse. Too low a chip load rubs: heat, burn marks, melted plastic, dull bits.
3. Depth: wood slotting ~0.5-1× D per pass; aluminium on a light router ~0.1-0.25× D full
   slot. Prefer adaptive/trochoidal clearing: deep axial cut (1-2× D), small stepover (10-25%
   of D), steady load.
4. Calculators: FSWizard, the tool maker's app, or Fusion's tool library. Then listen: chatter
   means lower stickout, lighter stepover, or a stiffer setup, rarely "slower".

## 7. Tools and workholding

- Wood: 2-flute upcut (chip evacuation, fuzzy top), downcut (clean top, packs chips; shallow
  passes), **compression** for plywood (clean both faces, depth > the up-cut section). V-bits
  for engraving and V-carving, ball nose for 3D. Aluminium: 1-3 flute uncoated or ZrN/DLC,
  sharp polished flutes; air blast or mist; chips must leave the cut. Acrylic: single-flute
  O-flute.
- Shortest stickout that reaches; collet matching the shank exactly (6 mm vs 1/4 in is not
  interchangeable); clean collet and nut; tighten with two wrenches.
- Workholding: screw or clamp to a spoilboard, painter's tape + CA glue for thin sheet,
  vacuum table for production. Leave tabs or an onion skin on through-cuts. Map clamp
  positions in CAM and check rapids clear them.
- **Tramming**: spindle square to the table; sweep a dial indicator on an arm (or a tram
  tool) front/back and left/right; aim for under ~0.05 mm across ~150 mm. Then surface the
  spoilboard with a flattening bit so it is parallel to the gantry. Square the gantry (equal
  diagonals) first.

## 8. G-code you must read

`G21` mm (`G20` inch; a mismatch scales the job 25.4×), `G90` absolute / `G91` relative,
`G17` XY plane, `G54` work offset, `G0` rapid, `G1` feed move, `G2`/`G3` arcs CW/CCW,
`F` feed, `S` spindle RPM or laser power, `M3`/`M4`/`M5` spindle or laser on/dynamic/off,
`M8`/`M9` coolant, `G53` machine coordinates, `G28` return home position. Check the header
of every post output: units, WCS, safe Z retract before the first rapid. Zero Z on the
surface or the spoilboard consistently with the CAM setup.

## 9. Machine safety

Eye and hearing protection; dust extraction (wood dust is a carcinogen, MDF fine dust is
worse: shoe, cyclone, mask FFP2/FFP3); no gloves, loose sleeves or hair near a spinning tool;
reachable E-stop that cuts spindle power; never leave a router running (chips and MDF dust
can ignite from a dull bit); air cut above the stock for every new program; hand never on
the workpiece while the spindle turns.

## Traps

| Symptom | Likely cause |
|---|---|
| Laser parts do not fit | No kerf compensation, nominal instead of measured thickness, beam not focused |
| Charring, flaming on wood | Too slow or too much power, no air assist, too many passes |
| Cuts not through on one side | Bed not level, warped sheet (pin it down), focus off |
| Diode won't cut acrylic | Clear/blue acrylic transmits 450 nm: use opaque dark acrylic or CO2 |
| Router edge burnt | Chip load too low (RPM too high or feed too slow), dull bit |
| Plywood top tear-out | Upcut bit: switch to downcut or compression |
| Part dimensions off by a fixed amount | Wrong tool diameter in CAM, or steps/mm not calibrated |
| Snapped small bit | Too deep per pass, chips not evacuated, plunging straight down: ramp or helix |
| Job 25.4× too big or small | G20/G21 mismatch between post and machine |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The material is confirmed laser-safe (or the router dust handled), eyewear matches the
wavelength and extraction runs, kerf was measured and compensated on the actual sheet, a
material test or air cut proved the settings, feeds come from a chip load calculation, the
G-code header (units, WCS, safe Z) was checked, and a first part fits.
