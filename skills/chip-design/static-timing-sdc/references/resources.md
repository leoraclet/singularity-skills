# Static Timing Analysis and Constraints: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Synopsys SDC (open source format, Tcl)](https://www.synopsys.com/community/interoperability-programs/tap-in.html) — SDC is freely licensed through the TAP-in program; the de facto constraint format.
- [AMD UG903 Using Constraints](https://docs.amd.com/r/en-US/ug903-vivado-using-constraints) — XDC/SDC on Vivado: clocks, generated clocks, I/O delays, exceptions, priority rules.
- [AMD UG906 Design Analysis and Timing Closure](https://docs.amd.com/r/en-US/ug906-vivado-design-analysis) — `report_timing_summary`, `report_clock_interaction`, `report_methodology`.
- [AMD UG949 UltraFast Methodology](https://docs.amd.com/r/en-US/ug949-vivado-design-methodology) — timing closure strategy.
- [Altera Quartus Timing Analyzer docs](https://docs.altera.com/) — SDC on Quartus, `derive_pll_clocks`, source-synchronous examples.
- [OpenSTA documentation](https://github.com/The-OpenROAD-Project/OpenSTA) — commands (`report_checks`, `check_setup`) and supported SDC.
- [AMD UG949: Timing Exceptions Precedence and Priority Rules](https://docs.amd.com/r/en-US/ug949-vivado-design-methodology/Timing-Exceptions-Precedence-and-Priority-Rules) — which overlapping constraint wins in Vivado.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Open STA | [OpenSTA](https://github.com/The-OpenROAD-Project/OpenSTA) | GPL-3.0; used inside OpenROAD flows |
| ASIC sign-off STA | Synopsys PrimeTime, Cadence Tempus (paid) | Industry standard; SI, POCV, multi-corner |
| FPGA timing | Vivado, Quartus Timing Analyzer | Bundled; free tiers for many parts |
| Open FPGA timing | nextpnr built-in timing analysis | ISC; basic SDC subset |
| Constraint checks | Synopsys GCA / Spyglass Constraints, Cadence Conformal Constraint Designer (paid) | Constraint lint and SDC equivalence |
| Parasitics | OpenRCX (in OpenROAD), StarRC/Quantus (paid) | SPEF for sign-off timing |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| OpenSTA queries in an OpenROAD session | [OpenROAD MCP](https://github.com/The-OpenROAD-Project/OpenROAD-MCP) | Official (The OpenROAD Project), BSD-3-Clause; interactive OpenROAD/OpenSTA sessions plus ORFS report images; executes arbitrary Tcl, so sandbox it; young project; stdio |
| Vivado timing reports and baseline comparison | [vivado-mcp](https://github.com/mapleleavessssssss-wq/vivado-mcp) | Community, Apache-2.0; drives local Vivado over Tcl (synth, impl, timing, CDC, XDC); `install` edits `Vivado_init.tcl` to open a localhost TCP port; `run_tcl` runs arbitrary Tcl; docs mostly Chinese; stdio |

No MCP server as of Nov 2026 for PrimeTime or Tempus; use their Tcl batch modes (`pt_shell -f`, `tempus -files`).

## Learning (books, courses, guides)
- Static Timing Analysis for Nanometer Designs (Bhasker, Chadha; Springer) — standard STA text: OCV, SI, multicycle, generated clocks.
- Constraining Designs for Synthesis and Timing Analysis (Gangadharan, Churiwala; Springer) — SDC semantics in depth.
- [ZipCPU and AMD forum articles on I/O constraints](https://zipcpu.com/) — practical source-synchronous and I/O timing.
- [VLSI System Design / OpenROAD tutorials](https://openroad-flow-scripts.readthedocs.io/) — STA in open flows.

## Quick references and cheat sheets
- UG903 "Multicycle paths" section — setup/hold multiplier pairs with diagrams.
- [OpenSTA command reference (doc/OpenSTA.pdf in the repo)](https://github.com/The-OpenROAD-Project/OpenSTA/tree/master/doc) — all commands and options.

## Communities / where experts answer
- [AMD Adaptive Support community (timing board)](https://adaptivesupport.amd.com/) — constraint and closure questions.
- [r/FPGA](https://www.reddit.com/r/FPGA/), [r/chipdesign](https://www.reddit.com/r/chipdesign/) — STA practice.
- [OpenROAD GitHub discussions](https://github.com/The-OpenROAD-Project/OpenROAD/discussions) — OpenSTA usage.
