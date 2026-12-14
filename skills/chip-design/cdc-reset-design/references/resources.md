# Clock-Domain Crossing and Reset Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Sunburst Design papers (Clifford Cummings)](https://www.paradigm-works.com/technical-library) — the canonical CDC papers: "Clock Domain Crossing Design & Verification Techniques", "Simulation and Synthesis Techniques for Asynchronous FIFO Design", and the async/sync reset papers.
- [AMD Vivado Design Suite: UG906 (Design Analysis and Closure) and UG903 (Constraints)](https://docs.amd.com/) — `report_cdc` rule meanings, `ASYNC_REG`, `set_max_delay -datapath_only`.
- [AMD UG949 UltraFast Design Methodology](https://docs.amd.com/r/en-US/ug949-vivado-design-methodology) — reset and CDC recommendations for AMD FPGAs.
- [Altera Quartus Prime docs](https://docs.altera.com/) — metastability analysis and synchronizer identification.
- Ginosar, "Metastability and Synchronizers: A Tutorial" (IEEE Design & Test, 2011) — MTBF math and synchronizer pitfalls.
- [AMD UG949: Defining Clock Groups and CDC Constraints](https://docs.amd.com/r/en-US/ug949-vivado-design-methodology/Defining-Clock-Groups-and-CDC-Constraints) — when to use clock groups, false paths, `set_max_delay -datapath_only`, or `set_bus_skew`.
- [AMD UG903: Asynchronous Clock Domain Crossings](https://docs.amd.com/r/en-US/ug903-vivado-using-constraints/Asynchronous-Clock-Domain-Crossings) — constraint precedence and why clock groups void datapath-only max delays.
- [Paradigm Works technical library](https://www.paradigm-works.com/technical-library) — current host of the Cummings CDC, async FIFO, and reset papers (the sunburst-design.com links redirect here).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Structural CDC (ASIC) | Siemens Questa CDC, Synopsys SpyGlass CDC / VC SpyGlass, Cadence Conformal/Jasper CDC (paid) | Industry standard; also RDC checks |
| FPGA CDC | Vivado `report_cdc` / `report_clock_interaction` | Included with Vivado (free Standard edition for many parts) |
| Lint with basic CDC hints | [Verilator](https://verilator.org/) | LGPL-3.0/Artistic-2.0; limited CDC |
| Formal protocol checks | [SymbiYosys](https://symbiyosys.readthedocs.io/) | ISC; stable-while-req, Gray-code one-hot change assertions |
| Reusable CDC IP | [PULP common_cells](https://github.com/pulp-platform/common_cells) | Solderpad; cdc_fifo_gray, cdc_2phase, sync, reset synchronizers |
| Reusable CDC IP (AMD) | XPM_CDC macros (Vivado) | Free; vendor-verified synchronizers and FIFOs |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Vivado `report_cdc` and clock interaction | [vivado-mcp](https://github.com/mapleleavessssssss-wq/vivado-mcp) | Community, Apache-2.0; drives local Vivado over Tcl (synth, impl, timing, CDC, XDC); `install` edits `Vivado_init.tcl` to open a localhost TCP port; `run_tcl` runs arbitrary Tcl; docs mostly Chinese; stdio |

No MCP server as of Nov 2026 for Questa CDC, SpyGlass or Jasper; use their Tcl batch modes, and Verilator/SymbiYosys via CLI.

## Learning (books, courses, guides)
- [Cummings async FIFO paper (SNUG 2002)](https://www.paradigm-works.com/technical-library?term=Simulation+and+Synthesis+Techniques+for+Asynchronous+FIFO+Design) — Gray pointers, full/empty logic: the reference design.
- [ZipCPU blog](https://zipcpu.com/) — CDC, async FIFO formal proofs, reset discussions with working Verilog.
- Synchronization and Arbitration in Digital Systems (Kinniment) — metastability theory.
- [Verification Academy CDC course](https://verificationacademy.com/) — free (registration) CDC methodology.

## Quick references and cheat sheets
- [Cummings "Synchronous Resets? Asynchronous Resets?" (SNUG 2002/2003)](https://www.paradigm-works.com/technical-library) — reset synchronizer structures and trade-offs.
- Vivado XPM_CDC templates (Language Templates window in Vivado) — single, pulse, Gray, handshake, async reset.

## Communities / where experts answer
- [r/FPGA](https://www.reddit.com/r/FPGA/) — very active; CDC questions answered by practitioners.
- [AMD Adaptive Support community](https://adaptivesupport.amd.com/) — Vivado CDC/constraints questions.
- [Verification Academy forums](https://verificationacademy.com/forums) — CDC and verification methodology.
