---
name: thermal-management
description: Thermal design of electronics — thermal resistance networks, junction temperature from datasheet metrics (θJA, θJC, ψJT, ψJB), heatsink selection, PCB copper area and thermal vias, thermal interface materials, natural and forced airflow and fan selection, enclosure temperature rise, component derating and lifetime, thermal simulation tools, and IR-camera or thermocouple measurement. Use when a part runs hot, estimating junction temperature, choosing a heatsink, fan, or thermal pad, sizing copper and vias under a power package, designing a sealed or vented enclosure, derating for ambient temperature, or planning a thermal test. Mots-clés FR — gestion thermique, dissipation thermique, radiateur, dissipateur, résistance thermique, température de jonction, ventilateur, pâte thermique, vias thermiques, échauffement, refroidissement, boîtier, déclassement en température, caméra thermique
license: MIT
---

# Thermal Management

Quick single-part estimate and the θ/ψ definitions: `physical-modeling` (thermal quick model).
Loss calculation of converters: `power-supply-design`; motor drives: `motor-control-drives`;
copper and via layout mechanics: `pcb-layout`.

## 1. Workflow

1. **Power list**: every part dissipating above ~0.1 W, at worst case (max load, max ambient,
   hot R_DS(on), min efficiency). Sum it: total heat the enclosure must reject.
2. **Limits**: T_j,max from datasheets minus derating margin (10-20 °C; more for long life);
   electrolytic capacitor, battery (charge typically 0-45 °C), display, and touch-temperature
   limits (accessible surfaces: see IEC 62368-1 TS limits in `electrical-safety`).
3. **Network**: junction → case/board → heatsink/copper → internal air → enclosure wall →
   ambient. Series resistances add; parallel paths combine like resistors.
4. **Estimate**, pick the cheapest cooling that leaves margin (copper → heatsink → vents →
   fan), then **simulate** if margin under ~20 °C or several hot parts share air.
5. **Measure** at max ambient (or measure at room and add ΔT, only if nothing is
   temperature-dependent, which losses usually are).

## 2. Junction temperature: use the right metric

- `T_j = T_ref + P · R` where R must match the actual heat path.
- θ_JA (JEDEC JESD51 test board, still air) is for comparing packages only; real boards can
  be 2× better or worse.
- θ_JC(top) or θ_JC(bot) only when a heatsink or the board takes essentially all the heat
  through that face.
- From a measurement: `T_j ≈ T_top + ψ_JT · P` (IR camera or thermocouple on the package) or
  `T_j ≈ T_board + ψ_JB · P`. ψ_JT is invalid once a heatsink is fitted (use θ_JC with the
  case temperature then). Many ICs also report die temperature via a sensor: prefer it.
- Losses rise with temperature (R_DS(on) +50-100% hot; leakage); iterate once or twice.

## 3. PCB as heatsink

- FR-4 is a poor conductor (~0.3 W/m·K); copper ~390 W/m·K. Heat spreads in copper planes,
  so area and thickness of copper connected to the thermal pad dominate.
- Thermal via (0.3 mm drill, 25 µm plating, 1.6 mm board) ≈ 150-200 K/W each; arrays in
  parallel: 9-16 vias under a QFN pad bring the through-board path to ~10-20 K/W. Use the
  datasheet's recommended via pattern; fill/tent or plug vias in pads to stop solder wicking.
- Rules of thumb for small power packages: θ_JA drops steeply as connected 1 oz copper grows to
  ~5-10 cm², then flattens; 2 oz copper or inner planes extend it. Use the vendor's
  board-level thermal model or the TI AN-2020 calculator rather than a single number.
- Spread hot parts apart; keep them away from temperature-sensitive parts (references,
  crystals, electrolytics, sensors); don't put the thermal relief spokes on power pads.

## 4. Heatsinks and TIMs

- Required sink: `θ_SA ≤ (T_j,max − margin − T_A,local)/P − θ_JC − θ_CS`. Use the **local**
  air temperature inside the enclosure, not room temperature.
- Catalog θ_SA is for a specific orientation (fins vertical) and airflow; natural-convection
  values degrade if fins are horizontal or crowded (under ~6 mm fin spacing for natural convection).
- TIM (θ_CS): thin bond line matters more than conductivity. Grease/paste ~0.1-0.5 K/W on a
  TO-220; insulating pads (silicone, polyimide) ~0.5-2 K/W; gap pads for tolerance stacks
  (thickness × compression spec). Isolated mounting at mains potential: pad or isolated
  package plus creepage to the sink (`electrical-safety`).
- Mounting pressure per datasheet torque or clip; uneven contact can double θ_CS.

## 5. Air: natural and forced convection

- Natural convection + radiation from a surface: h ≈ 6-10 W/m²·K combined (painted or plastic,
  emissivity ~0.9); bare polished aluminum radiates poorly (ε ~0.05): anodize or paint.
- Sealed enclosure estimate: `ΔT_internal ≈ P / (h · A_surface)`, using only surfaces exposed to
  free air. Example: 10 W in a 0.1 m² box at h ≈ 7 → ~14 °C internal rise above ambient.
- Vented: inlet low, outlet high, ≥ ~2× inlet area for outlets; filters and grilles cut flow.
- Forced air: air temperature rise `ΔT_air = P / (ρ·c_p·Q)` ≈ `1.76 · P[W] / Q[CFM]` °C at sea
  level. Pick a fan where its curve crosses the system impedance curve: free-air CFM is never
  achieved. Fan laws: flow ∝ rpm, pressure ∝ rpm², power ∝ rpm³, noise +~15 dB per 2× rpm.
- Altitude: air density at 2000 m ~80% of sea level; derate forced-air cooling accordingly
  (check datasheet altitude derating).
- Fans fail first (bearing life L10 at temperature): fan tach monitoring, redundancy, or a
  design that survives fan failure with thermal shutdown.

## 6. Derating and lifetime

- Semiconductors: run T_j ≥ 10-20 °C below max; power derating curves above 25 °C case.
- Aluminum electrolytics: life roughly doubles per 10 °C lower core temperature (vendor
  formula includes ripple self-heating). Place away from heat sources; this is often the
  product's life limiter.
- Arrhenius "2× failure rate per 10 °C" is a rough rule; use the vendor's activation energy
  or reliability model when lifetime is a spec.
- Li-ion cells: limit storage and operation temperature; heat ages them fast (`battery-systems`).
- Plastics: check RTI and HDT of the enclosure material near hot parts; PLA prints soften
  around 55-60 °C (`3d-printing`).

## 7. Simulation

| Need | Tool |
|---|---|
| First estimate | Hand network in a spreadsheet or Python, vendor calculators |
| PCB conduction with copper planes | KiCad/Altium export to FEM: Elmer FEM, FreeCAD FEM, or vendor tools |
| Airflow + conduction (CFD) | OpenFOAM (chtMultiRegionFoam, FOSS, steep curve), SimScale (cloud, paid; check current free tier), Ansys Icepak / Simcenter Flotherm (paid, industry standard) |
| Package-level detail | Vendor thermal models (compact Delphi/2R models) inside CFD |

Calibrate the model with one measurement before trusting it for variants.

## 8. Measurement

- Thermocouples (type K or T, 36-40 AWG fine wire) bonded with thermal epoxy or Kapton tape,
  bead in contact, lead dressed along the surface for ~1-2 cm to cut conduction error. Log
  until steady state (change under 1 °C over 10-15 min; large systems take an hour+).
- IR camera: set emissivity (black tape or matte paint dot ε ~0.95 on shiny parts, never trust
  readings on bare metal or glossy packages); small parts need enough pixels on target
  (spot-size ratio); good for finding the hot spot, then confirm with a thermocouple.
- Die temperature: on-chip sensor, or a diode/body-diode V_f calibrated vs temperature.
- Test chamber or hot box at max rated ambient; with enclosure closed and in final orientation.
- Mains-powered DUT: thermocouples on live parts need isolated readouts and the
  precautions in `electrical-safety`.

## Traps

| Trap | Fix |
|---|---|
| Using θ_JA from the datasheet for a real board | Board-level estimate, ψ_JT from measurement, or simulation |
| Room-temperature ambient in calculations | Use max rated ambient + internal air rise |
| Fan free-air CFM used for flow | Intersection of fan and system curves |
| IR camera on shiny metal | Emissivity tape/paint, then thermocouple |
| Thermal pad not soldered (voids) | Via pattern and paste stencil per datasheet; X-ray if critical |
| Electrolytic cap next to the heatsink | Move it or compute its life at actual temperature |

For temperature-driven lifetime (Arrhenius, capacitor life, thermal-cycling fatigue), see `reliability-fmea`.
CFD setup, y+, convergence and mesh independence for airflow and conjugate heat transfer: `cfd-simulation`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every significant dissipator has a worst-case power and a computed T_j with a heat-path-
appropriate metric; margins to T_j,max and to capacitor/battery/plastic limits hold at max
ambient including enclosure air rise; heatsink, TIM, copper/vias, and fan choices are justified
by the network or a calibrated simulation; and a steady-state measurement at (or corrected
to) max ambient in the final enclosure confirms the estimate within a few degrees.
