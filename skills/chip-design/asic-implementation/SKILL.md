---
name: asic-implementation
description: ASIC RTL-to-GDSII implementation — synthesis, design for testability (scan, ATPG, MBIST, JTAG), floorplanning, power planning, placement, clock tree synthesis, routing, and sign-off (STA, DRC/LVS, IR drop, EM, LEC), with open (OpenROAD/OpenLane, Yosys, Magic, KLayout) and commercial flows. Use when running or debugging a physical design flow, planning DFT, fixing congestion, timing, DRC, or IR-drop issues, or preparing a tapeout (Sky130, GF180, IHP). Mots-clés FR — conception d'ASIC, flot RTL vers GDSII, synthèse logique, conception pour le test (DFT), plan de masse, placement-routage, arbre d'horloge, signoff, chute de tension (IR drop), vérification physique, tapeout, circuit intégré, fonderie
license: MIT
---

# ASIC Implementation (RTL → GDS)

## Flow and what to check at each stage

| Stage | Key outputs | Must check before moving on |
|---|---|---|
| Synthesis (Yosys, Genus, DC) | Gate netlist | No latches/inferred unexpected logic, no unmapped cells, area/timing estimate, `check_design` clean, LEC RTL vs netlist |
| DFT insertion | Scan chains, test logic | Scan DRC clean, coverage estimate, test mode constraints |
| Floorplan | Die/core size, IO ring, macros, power grid | Utilization (start ~40-70%), macro placement (pins facing logic, channels for routing), power grid IR estimate |
| Placement | Placed cells | Congestion map, timing (with estimated wires), density hotspots |
| CTS | Clock tree | Skew, insertion latency, transition; hold after CTS |
| Routing | Routed design | DRC count trending to 0, timing with extracted parasitics, antenna |
| Sign-off | GDS | STA all corners (SI-aware), DRC, LVS, antenna, ERC, IR drop (static + dynamic), EM, LEC netlist vs RTL, density/fill |

Iterate early stages until clean; problems compound downstream. Keep the flow scripted and
reproducible (OpenLane/OpenROAD-flow-scripts configs, or Tcl), with each run's reports archived.

## Design for testability

- **Scan**: replace flops with scan flops, stitch chains (balanced lengths), test mode
  controls clocks (all scan flops on test clocks controllable from pins) and asynchronous
  resets (controllable/blockable in test mode). No combinational loops; latches transparent
  or scan-able in test mode.
- **ATPG**: stuck-at coverage target ≥ 98-99%, transition-delay (at-speed) faults with
  OCC (on-chip clock controller); test compression (EDT/DFTMAX) to cut tester time.
- **MBIST** for memories (March algorithms), repair if redundancy exists; **boundary scan**
  (IEEE 1149.1 JTAG) for board-level test; IEEE 1500/1687 for core wrappers/IJTAG.
- DFT rules in RTL from the start: avoid clock gating not controllable in test, avoid
  internally generated resets, provide test-mode bypass for clock muxes and PLLs.

## Physical design rules of thumb

- Congestion: lower utilization, spread macros, add routing channels, fix high-pin-density
  cells (avoid huge muxes in small areas), cell padding.
- Timing: fix in RTL/synthesis first (logic depth); physical: floorplan for locality, buffer
  long nets, upsize, low-Vt swap (leakage cost), useful skew.
- Power grid: wide straps on top metals, enough vias, rings around macros; check IR drop
  ≤ ~5-10% of VDD (static and vectorless dynamic); EM limits on narrow straps.
- Power domains, power gating, UPF: `low-power-ic-design`.
- Clock: clock gating (ICG cells, inserted by synthesis), CTS with NDR (non-default rules:
  wider spacing/width) on clock nets for SI.
- Antenna violations: diode insertion or layer hopping.

## Open-source PDK flows

Sky130/GF180/IHP SG13G2. ORFS: `CLOCK_PERIOD` (in the SDC), `CORE_UTILIZATION`,
`PLACE_DENSITY`. OpenLane 2 continues as **LibreLane** (FOSSi Foundation, backward-compatible
configs; the original OpenLane 1 repo points new designs there): `CLOCK_PERIOD`,
`FP_CORE_UTIL`, `PL_TARGET_DENSITY_PCT`; read `metrics.json`/reports per stage. Pin the PDK
version with `ciel` (successor of volare) so reruns are reproducible. DRC/LVS with Magic,
KLayout, Netgen. Efabless has shut down: Caravel/chipIgnite-era instructions are historical;
current shuttles (Tiny Tapeout, wafer.space GF180, IHP open MPW, others) each have their own
wrapper and precheck rules. Run the precheck early.

## Tapeout checklist

All sign-off checks clean or waived with foundry agreement · LEC passes RTL → final netlist ·
timing at all corners/modes with SPEF · IO and ESD per foundry rules · seal ring, fill,
density · DFT patterns generated and simulated (gate-level with SDF) · gate-level simulation
of reset and key tests with timing · documentation of pinout, power, test modes.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every sign-off row of the flow table is clean or waived in writing (STA all corners/modes with
SPEF, DRC, LVS, antenna, IR drop, EM, LEC), DFT coverage meets target with patterns simulated,
the shuttle or foundry precheck passes, and the flow reruns reproducibly from version-controlled
scripts and a pinned PDK.
