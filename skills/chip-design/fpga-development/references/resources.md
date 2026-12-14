# FPGA Development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [AMD Technical Information Portal](https://docs.amd.com/) — Vivado user guides: UG949 (UltraFast methodology), UG901 (synthesis, inference templates), UG903 (constraints), UG908 (programming and ILA debug), UG892 (design flows, non-project Tcl).
- [Altera FPGA documentation](https://docs.altera.com/) — Quartus Prime handbooks, Timing Analyzer, Signal Tap, Agilex/Cyclone device docs.
- [Lattice Radiant / Diamond docs](https://www.latticesemi.com/) — iCE40/ECP5/Nexus device and tool guides, Reveal.
- [Microchip Libero SoC / PolarFire docs](https://www.microchip.com/en-us/products/fpgas-and-plds) — PolarFire and PolarFire SoC.
- [Gowin docs](https://www.gowinsemi.com/en/support/database/) — GW1N/GW2A device and EDA docs.
- [AMBA AXI and AXI-Stream specifications](https://developer.arm.com/Architectures/AMBA) — the bus protocols for PS/PL interfaces.
- [AMD UG906: Last Mile Timing Closure](https://docs.amd.com/r/en-US/ug906-vivado-design-analysis/Stage-3-Last-Mile-Timing-Closure) — WNS entry criteria for directive/phys_opt/incremental closure.
- [AMD UG1700: Timing Closure Considerations](https://docs.amd.com/r/en-US/ug1700-vitis-accelerated-data-center/Timing-Closure-Considerations) — per-resource utilization ceilings (LUT, FF, BRAM, DSP, URAM).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| AMD flow | Vivado (Standard edition free for many parts; Enterprise paid) | Industry standard for AMD 7-series/UltraScale/Versal |
| Altera flow | Quartus Prime Lite/Standard/Pro | Lite free; Pro needed for Agilex/Stratix 10 |
| Open synthesis + P&R | [Yosys](https://yosyshq.net/yosys/) + [nextpnr](https://github.com/YosysHQ/nextpnr) | ISC; iCE40, ECP5, Nexus, Gowin (Apycula), Xilinx via openXC7 |
| Open bundle | [OSS CAD Suite](https://github.com/YosysHQ/oss-cad-suite-build) | Prebuilt Yosys/nextpnr/icestorm/Trellis/Verilator |
| Open 7-series | [openXC7](https://github.com/openXC7) | Experimental; check part support |
| Build orchestration | [FuseSoC](https://fusesoc.readthedocs.io/) + [Edalize](https://edalize.readthedocs.io/) | BSD-2; tool-agnostic cores and builds |
| SoC builder | [LiteX](https://github.com/enjoy-digital/litex) | BSD-2; SoCs with CPU, DRAM, Ethernet on many boards |
| Register maps | [PeakRDL (SystemRDL)](https://peakrdl.readthedocs.io/) | LGPL/GPL; RTL, C headers, docs from one source |
| Open logic analyzer core | [LiteScope](https://github.com/enjoy-digital/litescope) | BSD-2; ILA alternative in LiteX designs |
| Programming | [openFPGALoader](https://github.com/trabucayre/openFPGALoader) | Apache-2.0; JTAG/flash for many vendors and cables |
| Embedded Linux on SoC FPGAs | PetaLinux / [AMD Yocto layers (meta-xilinx)](https://github.com/Xilinx/meta-xilinx) | Free; see `embedded-linux` |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Vivado project flow, reports, programming | [vivado-mcp](https://github.com/mapleleavessssssss-wq/vivado-mcp) | Community, Apache-2.0; drives local Vivado over Tcl (synth, impl, timing, CDC, XDC); `install` edits `Vivado_init.tcl` to open a localhost TCP port; `run_tcl` runs arbitrary Tcl; docs mostly Chinese; stdio |

Quartus MCP servers as of Nov 2026 are tiny or unlicensed; use `quartus_sh -t` Tcl scripts. Drive Yosys/nextpnr/openFPGALoader via CLI.

## Learning (books, courses, guides)
- [ZipCPU blog](https://zipcpu.com/) — practical FPGA design, debugging, formal, bus design.
- [Nandland](https://nandland.com/) — beginner FPGA tutorials in Verilog and VHDL.
- [fpga4fun](https://www.fpga4fun.com/) — short projects and fundamentals.
- [HDLBits](https://hdlbits.01xz.net/) — browser-based Verilog exercises with instant checking.
- Digital Design and Computer Architecture, RISC-V ed. (Harris, Harris) — RTL foundations used in FPGA work.
- [Project F](https://projectf.io/) — modern FPGA graphics and design tutorials with open tools.

## Quick references and cheat sheets
- [AMD UG949 UltraFast Design Methodology](https://docs.amd.com/r/en-US/ug949-vivado-design-methodology) — the checklist for resets, clocks, timing closure.
- Vivado Language Templates (in-tool) — inference templates for BRAM, DSP, SRL, XPM macros.

## Communities / where experts answer
- [r/FPGA](https://www.reddit.com/r/FPGA/) — very active, vendor-neutral.
- [AMD Adaptive Support community](https://adaptivesupport.amd.com/) — Vivado/Vitis questions.
- [Altera community forums](https://community.intel.com/) — Quartus questions.
- [nextpnr GitHub discussions](https://github.com/YosysHQ/nextpnr/discussions) — open-toolchain help.
