---
name: fpga-development
description: FPGA design flow end to end — project setup, vendor IP, synthesis and implementation in Vivado, Quartus, Lattice Radiant, or open toolchains (Yosys/nextpnr), pin planning, resource use (BRAM, DSP, LUT), timing closure, on-chip debug, and hardware/software co-design on SoC FPGAs. Use when building or debugging an FPGA design, choosing an FPGA, fixing timing or utilization, using ILA/SignalTap, or integrating with Zynq/Agilex SoC processors. Also for bitstream configuration and boot failures. Mots-clés FR — FPGA, conception FPGA, synthèse, placement-routage, fermeture de timing, contraintes de timing, Vivado, Quartus, ressources logiques, brochage, débogage sur puce, ILA, carte Zynq, programmation de FPGA, bitstream, démarrage, ne démarre pas, configuration du FPGA, débogage FPGA
license: MIT
---

# FPGA Development

## Flow (script it)

RTL → simulation (`design-verification`) → synthesis → implementation (place & route) →
timing analysis (`static-timing-sdc`) → bitstream → on-board test. Run the flow from **Tcl
scripts/Makefiles in version control** (Vivado non-project mode or `write_project_tcl`;
Quartus `quartus_sh -t`; FuseSoC/Edalize, `hdlmake`). Commit sources, constraints, IP config
files (`.xci`/`.ip`), not generated output.

Altera (Quartus) is again a separate company from Intel; docs and downloads are moving to
altera.com. Open source: Yosys + nextpnr (iCE40, ECP5, Gowin, some Xilinx 7-series via openXC7) +
icestorm/Trellis/Apycula; F4PGA. Simulation: Verilator, Icarus, GHDL.

## Map logic to the fabric

- Write RTL that **infers** the hard blocks: BRAM (synchronous read, registered output; check
  the vendor's templates), DSP (multiply-add with pipeline registers in the right places:
  A/B input, M, P), SRL shift registers (no reset), distributed RAM.
- Resets: Xilinx recommends active-high, synchronous, and only where needed; global async
  resets on everything hurt timing and prevent SRL/BRAM/DSP inference.
- Clocks: use PLL/MMCM for generation and global clock buffers; never clock flops from
  logic or GPIO-routed signals without a clock-capable pin and buffer. Clock enables
  instead of derived clocks.
- High-fanout nets: register duplication (`max_fanout` attribute) or BUFG for very high fanout.

C/C++ to RTL (Vitis HLS etc.): `high-level-synthesis`.

## Pin planning

Check bank VCCIO for each IO standard, clock-capable pins for clock inputs, differential pair
pins, DCI/termination options, simultaneous switching limits, and that the PCB matches
(`schematic-review`). Lock pins in constraints early; run the IO planner/DRC before the PCB is
done.

## Timing closure loop

1. Constraints complete and correct first (no unconstrained paths).
2. Look at the worst paths: logic levels? routing delay? crossing SLRs/die regions?
3. Fix at RTL (pipelining, retiming, fewer levels), then tool directives (`Explore`
   strategies, `phys_opt_design`, retiming), then floorplanning (pblocks) last.
4. Check each resource type separately: a design with low LUT use can still fail placement on
   BRAM/DSP. Rough AMD ceilings before closure gets hard: LUT > ~70%, FF > ~50%, BRAM/URAM/DSP
   > ~80% (lower per SLR on multi-die parts). Congestion reports show hotspots.
5. Vivado: `report_qor_assessment` (score and blockers) and `report_qor_suggestions` after
   synthesis; `report_methodology` and `report_design_analysis -logic_level_distribution`
   before tuning. Directives, post-route `phys_opt_design`, and incremental runs are
   "last mile" tools for WNS better than about −0.25 ns; worse than that, go back to RTL,
   constraints, or floorplan. Find the step where WNS degrades most and analyze the checkpoint
   before it.

## On-chip debug

ILA/ChipScope (Vivado), SignalTap (Quartus), Reveal (Lattice), or an open logic analyzer
core: trigger on the condition, capture enough depth, mark debug nets (`mark_debug`) so
synthesis keeps them. Debug cores change timing/placement. Re-verify timing. VIO for poking
control registers. For data paths, add internal counters/status registers readable from
software.

## SoC FPGAs (Zynq, Zynq MPSoC, Agilex/Cyclone SoC, PolarFire SoC)

- Hardware/software interface: AXI4-Lite for registers, AXI4/AXI-Stream + DMA for data.
  Register map documented and generated from one source (SystemRDL, IP-XACT, or a YAML →
  RTL/C header generator).
- Cache coherency: DMA to DDR needs cache maintenance or ACP/HPC coherent ports.
- Linux on the PS: device tree for PL peripherals (`embedded-linux`), UIO or a proper driver,
  FPGA manager for bitstream loading.
- Export hardware handoff (XSA) to Vitis/PetaLinux; keep versions aligned across tools.

## Bring-up

Program via JTAG first; verify clocks with a counter + LED or ILA; check DONE pin and
configuration mode pins; then flash config memory. Keep a known-good minimal bitstream
(blinky + clock check) for board diagnosis.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Zero timing violations across all clocks, no critical warnings unreviewed (unconstrained I/O,
inferred latches, CDC), utilization recorded, and the design verified on hardware against the
simulation testbench vectors or equivalent test.
