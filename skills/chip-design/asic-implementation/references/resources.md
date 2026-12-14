# ASIC Implementation (RTL to GDS): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OpenROAD documentation](https://openroad.readthedocs.io/) — open place-and-route, CTS, global/detailed routing, STA integration.
- [OpenROAD-flow-scripts (ORFS)](https://openroad-flow-scripts.readthedocs.io/) — scripted RTL-to-GDS flow; config variables, metrics, platform setup.
- [LibreLane (successor to OpenLane 2)](https://librelane.readthedocs.io/) — FOSSi-maintained continuation of OpenLane 2 after efabless closed (2025); check which your shuttle expects.
- [Yosys manual](https://yosyshq.readthedocs.io/projects/yosys/) — synthesis commands, ABC mapping, `check`, `stat`.
- Foundry PDK and sign-off rule decks — DRC/LVS/antenna/density rules; the authority for tapeout.
- [IEEE 1149.1 (JTAG), 1500, 1687 (IJTAG)](https://standards.ieee.org/) (paid) — boundary scan and embedded instrument access.
- [IEEE 1801 (UPF)](https://standards.ieee.org/ieee/1801/) (paid) — power intent; see `low-power-ic-design`.
- [FOSSi Foundation: LibreLane announcement](https://fossi-foundation.org/blog/2025-08-17-librelane) — OpenLane 2's successor and its governance after Efabless.
- [wafer.space](https://wafer.space) — GF180MCU shuttle service with its own LibreLane template and precheck.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Synthesis | [Yosys](https://yosyshq.net/yosys/) | ISC; open synthesis; Synopsys DC / Cadence Genus (paid) are the industry standard |
| Full open flow | [OpenROAD-flow-scripts](https://github.com/The-OpenROAD-Project/OpenROAD-flow-scripts) | BSD-3; sky130, gf180, ihp-sg13g2, asap7 |
| STA | [OpenSTA](https://github.com/The-OpenROAD-Project/OpenSTA) | GPL-3.0; PrimeTime / Tempus (paid) for foundry sign-off |
| Equivalence (LEC) | [Yosys EQY](https://github.com/YosysHQ/eqy) | ISC; Conformal / Formality (paid) for sign-off |
| DRC/LVS | [KLayout](https://www.klayout.de/), [Magic](http://opencircuitdesign.com/magic/), [Netgen](http://opencircuitdesign.com/netgen/) | GPL; Calibre (paid) for commercial foundries |
| Layout viewing | KLayout | GPL; GDS/OASIS viewing and scripting |
| Open tool bundle | [IIC-OSIC-TOOLS](https://github.com/iic-jku/IIC-OSIC-TOOLS) | Apache-2.0; Docker image with tools and PDKs |
| Open PDK manager | [ciel / volare](https://github.com/fossi-foundation/ciel) | Apache-2.0; pinned PDK versions |
| Tapeout shuttle | [Tiny Tapeout](https://tinytapeout.com/) | Low-cost educational shuttle with precheck and templates |
| DFT/ATPG | Siemens Tessent, Synopsys TestMAX (paid) | Industry standard; open DFT is limited (see OpenROAD DFT work) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Place-and-route / STA sessions (OpenROAD, ORFS) | [OpenROAD MCP](https://github.com/The-OpenROAD-Project/OpenROAD-MCP) | Official (The OpenROAD Project), BSD-3-Clause; interactive OpenROAD/OpenSTA sessions plus ORFS report images; executes arbitrary Tcl, so sandbox it; young project; stdio |

No mature MCP server as of Nov 2026 for Yosys, Magic or KLayout; script them with `yosys -s`/pyosys and KLayout batch Python.

## Learning (books, courses, guides)
- [Tiny Tapeout guides](https://tinytapeout.com/) — beginner-to-tapeout walkthroughs on open PDKs.
- [ORFS tutorials](https://openroad-flow-scripts.readthedocs.io/en/latest/tutorials/FlowTutorial.html) — flow stages, reports and tuning.
- CMOS VLSI Design (Weste, Harris) — physical design, power, clocking, DFT fundamentals.
- VLSI Test Principles and Architectures (Wang, Wu, Wen) — scan, ATPG, compression, BIST.
- [Zero to ASIC course](https://www.zerotoasiccourse.com/) (paid) — practical open-PDK tapeout course.

## Quick references and cheat sheets
- [ORFS flow variables](https://openroad-flow-scripts.readthedocs.io/en/latest/user/FlowVariables.html) — `CORE_UTILIZATION`, `PLACE_DENSITY`, etc.
- [Yosys command reference](https://yosyshq.readthedocs.io/projects/yosys/en/latest/cmd_ref.html) — every pass and option.

## Communities / where experts answer
- [Open-source silicon Slack](https://open-source-silicon.dev/) — OpenROAD/OpenLane/PDK channels.
- [Tiny Tapeout Discord](https://tinytapeout.com/) — linked from the site; tapeout and precheck help.
- [OpenROAD GitHub discussions](https://github.com/The-OpenROAD-Project/OpenROAD/discussions) — maintainers answer flow questions.
- [r/chipdesign](https://www.reddit.com/r/chipdesign/) — implementation and career questions.
