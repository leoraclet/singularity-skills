---
name: pcb-layout
description: PCB stackup, placement, routing, grounding, EMC, high-speed and power layout, and fab/assembly readiness, reasoned from current loops. Use when placing or routing a board, reviewing a layout or Gerbers, choosing a stackup, fixing EMC/noise/signal-integrity problems, or preparing files for fabrication (KiCad, Altium, Eagle, EasyEDA). Also for multilayer (4-layer) mixed-signal boards, noisy ADCs and switching regulator (buck) placement. Mots-clés FR — routage, plan de masse, empilage (stackup), placement des composants, circuit imprimé (PCB), découplage, boucle de courant, impédance contrôlée, CEM, fichiers Gerber, conception de carte, bruit, via, carte 4 couches, signaux mixtes, ADC bruité, convertisseur buck, alimentation à découpage
license: MIT
---

# PCB Layout

**Every signal is a current loop.** The return current flows in the reference plane directly
under the trace (at high frequency) or by the lowest-resistance path (DC). Loop **area** sets
radiation and susceptibility; loop **length** sets inductance. Almost every layout rule follows
from keeping loops small and return paths unbroken.

Radiated emission scales roughly: ×2 loop area → +6 dB, ×2 frequency → +12 dB, ×2 current →
+6 dB. Rules-based EMC review catches common mistakes only; final proof is a pre-compliance scan (`emc-compliance`).

## 1. Stackup

- 4-layer default for anything with a fast MCU, switcher, or radio: **Sig / GND / PWR(or GND) /
  Sig**. Every signal layer adjacent to a solid reference plane.
- Don't route signals on layers adjacent to each other without a plane between (broadside
  crosstalk), and avoid splitting ground planes. One continuous GND; partition by placement.
- Terminations, return paths, multi-gigabit loss, PDN target impedance: `signal-integrity`.
- Controlled impedance (50 Ω SE, 90/100 Ω diff) from the fab's stackup calculator, not
  generic formulas; specify impedance in fab notes.

## 2. Placement (before any routing; most of layout quality is decided here)

Place by **how little distance each connection tolerates**:

1. Fixed-position items: connectors, mounting holes, RF antenna/keep-outs, mechanical constraints.
2. **Switching regulator hot loops** (buck: input cap ↔ high-side switch ↔ low-side switch/diode
   ↔ ground; boost: switch ↔ rectifier ↔ output cap): smallest possible area, on one layer,
   input cap pads closest to the IC pins. RF chain and matching networks.
3. Decoupling caps: each at its own supply pin, smallest value closest, via to GND right at the
   cap pad (pad → via, not long trace → via).
4. Crystals and load caps: tight to the pins, equal distances, guard with ground, no signals
   routed between or under.
5. ESD/TVS parts at the connector, nearer the connector than the protected IC; the line runs
   connector → TVS pad → IC with no stub and ideally no via before the TVS; TVS ground via
   straight to the plane. Keep unprotected traces away from the connector-to-TVS segment.
6. Series terminations at the driver; pull-ups/bulk caps; then everything else.

When two parts compete for a spot, move the one that tolerates distance, never the decoupler.
Group by function and keep noisy (switchers, motor drivers, clocks) away from sensitive
(ADC inputs, references, RF, crystals). An unshielded switching inductor within ~15 mm of an
ADC, op-amp, crystal, or RF part is a red flag. Don't invent parts the schematic doesn't
have (extra ferrites, caps) during layout; change the schematic first.

## 3. Routing rules

- **Never route a fast signal across a gap/split** in its reference plane. If it must change
  layers between planes of different nets, add a stitching cap (or GND-GND via) near the
  signal via for the return current.
- Keep reference continuous under high-speed traces; don't let via antipads merge into slots.
- Trace width for current: use IPC-2152 (calculator); e.g. 1 oz outer layer ~0.5 mm carries ~1.5-2 A
  at 10 °C rise. Inner layers carry less. Use polygons for power.
- Differential pairs: matched length (intra-pair skew to spec), constant spacing, symmetric
  vias, no stubs; reference plane continuous along the pair.
- Length matching (DDR, parallel buses) per the interface spec. Match with serpentines away
  from other signals.
- Switch nodes (SW pin): small copper area (it's an antenna), not under sensitive traces.
  Feedback traces from the **load point** (Kelvin), routed away from SW node and inductor.
- Current-sense resistors: Kelvin connections from the inner pad edges.
- Analog/digital: one ground, with analog parts placed over a quiet region and digital return
  currents routed so they don't flow through it. Join at the ADC per its datasheet.
- Ground stitching vias along board edges and around RF/high-speed areas, spaced ≤ λ/20 at the
  highest frequency of concern (FR4: ~7 mm at 1 GHz, ~3 mm at 2.4 GHz).
- Mains/high voltage: creepage and clearance come from the product safety standard (IEC
  62368-1, IEC 60335-1, IEC 61010-1) for the insulation grade, pollution degree, and altitude,
  not from IPC-2221's functional spacing; add slots to gain creepage, keep the isolation
  barrier free of copper on every layer, and note the required distance on the fab drawing.
- Thermal: copper area + via arrays under exposed pads per datasheet; thermal reliefs on
  plane connections for hand-solderable parts; symmetric copper on small passives
  (tombstoning).

## 4. RF specifics (see `rf-design`)

Follow the module/chip vendor's reference layout exactly: antenna keep-out (no copper on
any layer), 50 Ω feed with a grounded coplanar or microstrip calculated for your stackup,
matching network compact with series parts in line and shunt grounds via'd immediately. Don't
stretch a matching network; add length in the 50 Ω line instead.

## 5. Before fab: checks

- DRC with the **fab's** rules (min trace/space, drill, annular ring, solder mask sliver);
  zero errors and zero unconnected items. Read warnings (silkscreen vs. real issues).
- Netlist matches schematic (no ECO drift).
- Print 1:1 and place real connectors/modules on the paper; check 3D model vs. enclosure.
- Footprints: datasheet land pattern first, else IPC-7351B/IPC-7352 density level (most
  boards: nominal); pin 1 markings, polarity marks on diodes/caps/LEDs, courtyard clearance,
  paste reduction on large thermal pads (window paste ~50-70%), no unplugged vias in pads (or
  specify filled/capped vias). Under flush-mounted modules: respect the belly keep-out.
- Fiducials (3, asymmetric), tooling holes/panelization rails per assembler.
- Outputs: Gerbers (RS-274X/X2) + drill + fab drawing (stackup, impedance, finish, color,
  thickness), pick-and-place, BOM with MPNs; check them in a Gerber viewer. IPC-2581 or
  ODB++ can replace the Gerber set when the fab accepts it (one file, carries stackup and netlist).

Tool how-to (rules files, kicad-cli/KiBot outputs, OutJobs, scripting): `kicad`, `altium-designer`.

For thermal resistance networks, thermal vias, and enclosure temperature rise, see `thermal-management`.
For fab capabilities, assembly ordering, reflow and rework, see `pcb-manufacturing-assembly`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

DRC (with the fab's rules) and netlist-vs-schematic compare are clean; each hot loop,
decoupler, crystal, and TVS placement has been checked against its datasheet layout; no fast
net crosses a reference-plane gap (checked net by net, not by eye on one layer); HV spacing
meets the safety standard; and the output files open correctly in an independent Gerber viewer.
