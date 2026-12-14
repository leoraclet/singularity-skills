---
name: datasheet-component-selection
description: Reading datasheets correctly and selecting electronic components — extracting the parameters that matter, guaranteed vs typical specs, test conditions, derating, lifecycle and sourcing, and comparing candidates. Use when choosing a part (MCU, regulator, op-amp, MOSFET, sensor, connector, passive), reading or summarizing a datasheet, finding a replacement or second source, or checking whether a part meets a requirement. Mots-clés FR — fiche technique, datasheet, choix de composants, sélection de composant, composant équivalent, seconde source, déclassement, approvisionnement, fin de vie, composant obsolète, comparer des composants, régulateur, MOSFET
license: MIT
---

# Datasheet Reading and Component Selection

## Reading a datasheet: where the truth is

1. **Front page = marketing.** Headline numbers are best-case. Confirm every one in the
   electrical characteristics table.
2. **Absolute maximum ratings** are survival limits, not operating conditions. Design to the
   **recommended operating conditions**.
3. **Electrical characteristics**: use **min/max** columns. "Typ" is not guaranteed and often
   not tested. If only typ is given, assume worse and add margin or test.
4. Read **test conditions** for every parameter (supply, load, temperature, frequency) and the
   footnotes ("guaranteed by design", "at T_A = 25 °C only"). Bold/shaded rows often mean
   "over full temperature range".
5. **Graphs** are typical behavior; use them for trends (DC bias, R_DS(on) vs. T), not
   guarantees. MOSFET **SOA** curves are usually single-pulse at T_C = 25 °C: derate to your
   case temperature and pulse shape, and for linear-mode use (hot-swap, eFuse, load switch)
   use a part whose SOA is specified for DC/long pulses.
6. **Thermal metrics**: θ_JA is measured on a JEDEC test board, not yours; use it only to
   compare parts. Estimate T_J from a measured case-top temperature with Ψ_JT (or Ψ_JB from
   board temperature), not θ_JC.
7. Read the **application section and reference layout**; it encodes the vendor's knowledge of
   how the part fails.
8. Read the **errata** (MCUs, FPGAs, complex ICs) and the revision history. Check you have the
   datasheet for the exact suffix (package, temperature grade, option code).

Never state a pinout, register address, timing value, or rating from memory. Extract it from
the datasheet and cite the page/table, or mark it unverified.

## Selection procedure

1. Write the **must-have requirements as numbers** with worst-case conditions (e.g. "V_DS ≥ 40 V,
   R_DS(on) ≤ 10 mΩ at V_GS = 4.5 V and 100 °C, I_D ≥ 15 A continuous on our board").
2. Use parametric search (Digi-Key, Mouser, Octopart, LCSC, vendor selectors); filter on
   musts, sort by a key secondary metric.
3. Shortlist 3; build a comparison table: key specs (min/max), package/thermal, price at your
   volume, stock at multiple distributors, lifecycle status (Active vs NRND/EOL), second
   sources (pin-compatible), tooling/ecosystem (MCUs: SDK, debugger, community).
4. Check derating and thermal at your worst case (see `schematic-review` derating table).
5. Check **assembly**: package your assembler handles (BGA pitch, QFN hand-rework), MSL level
   (J-STD-020 rating; J-STD-033 floor life after opening the dry pack, bake if exceeded),
   peak reflow temperature, footprint availability.
6. **Qualification and supply**: automotive needs AEC-Q100 (ICs), AEC-Q101 (discretes),
   AEC-Q200 (passives) at the right temperature grade; buy only from franchised/authorized
   distributors (counterfeits enter via brokers); subscribe to PCN/EOL notices for chosen parts.
7. Decide and record why (one line per rejected candidate).

## Per category: parameters people miss

| Part | Easy to miss |
|---|---|
| MCU | Peripheral count *simultaneously* available given pin-mux; ADC real ENOB; flash endurance; errata; low-power mode wake sources and currents; supply chain |
| LDO/switcher | Dropout at temp; I_q; stability cap range; min on/off time limits at extreme duty; light-load mode |
| MOSFET | R_DS(on) at *your* V_GS (logic-level?) and hot; Q_g for drive loss; SOA if used linearly; body diode reverse recovery |
| Op-amp | Input CM range and output swing at your supply; GBW vs noise gain; cap-load stability; bias current |
| Ceramic cap | DC-bias derating (can lose 50-80%), dielectric (C0G stable; X7R/X5R vary), voltage and temp rating, flex cracking near board edges |
| Electrolytic | Ripple current, ESR, lifetime at temperature (halves per +10 °C) |
| Inductor | I_sat (definition: 10/20/30% L drop varies by vendor), I_rms, shielding, DCR |
| Crystal | Load capacitance, ESR vs oscillator's gm margin, drive level, tolerance + stability + aging |
| Connector | Current per pin, mating cycles, mating part availability, retention, polarization |
| Sensor | Accuracy over full range and temp (not just at 25 °C), calibration needs, long-term drift, interface timing |

## Replacements / second sources

"Drop-in" requires pin, package, *and* electrical equivalence: check the full characteristic
table side by side (especially timing, thresholds, startup behavior, compensation, and
thermal pad). Note any difference, however small, and evaluate its effect.

## Output

When summarizing a datasheet for a design: key ratings (min/max with conditions), pinout
table, required external components, layout notes, errata relevant to the use, open questions.

Entering the chosen part with MPN/supplier fields and footprints: `kicad` (project libraries, LCSC fields), `altium-designer` (managed components, ActiveBOM).

Supplier qualification, stock levels, shortages and EOL last-time buys: `operations-supply-chain`.
For lifecycle, second-source and BOM-cost planning across a product, see `hardware-product-development`.

For derating rules and component lifetime (electrolytic capacitors, solder fatigue), see `reliability-fmea`; for AEC-Q automotive grades, see `automotive-electronics`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every must-have requirement is checked against a min/max (not typ) value with its test
conditions and cited page/table; derating and junction temperature are computed at the worst
case; lifecycle, stock at ≥ 2 authorized distributors, and a second source (or the risk of
none) are recorded; the decision log names why each rejected candidate lost.
