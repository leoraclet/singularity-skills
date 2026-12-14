# SystemVerilog RTL Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEEE 1800 SystemVerilog](https://standards.ieee.org/ieee/1800/) — the LRM (free via the IEEE GET program); synthesizable subset semantics.
- [IEEE 1076 VHDL](https://standards.ieee.org/ieee/1076/) — VHDL-2008/2019 LRM.
- [lowRISC Verilog coding style guide](https://github.com/lowRISC/style-guides/blob/master/VerilogCodingStyle.md) — naming (`_i/_o/_q/_d`), reset and FSM conventions used in SKILL.md.
- [AMD UG901 Vivado Synthesis](https://docs.amd.com/r/en-US/ug901-vivado-synthesis) — supported SV constructs and inference templates.
- [Yosys manual](https://yosyshq.readthedocs.io/projects/yosys/) — synthesis commands and supported Verilog/SV.
- [Paradigm Works technical library](https://www.paradigm-works.com/technical-library) — current host of the Cummings nonblocking-assignment, FSM, and reset papers.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Lint | [Verilator](https://verilator.org/) `--lint-only -Wall` | LGPL-3.0/Artistic-2.0; fast, strict |
| Lint/format/parse | [Verible](https://github.com/chipsalliance/verible) | Apache-2.0; style lint, formatter, language server |
| Full SV front end | [slang](https://sv-lang.com/) | MIT; most complete open SV parser/elaborator |
| Synthesis check | [Yosys](https://yosyshq.net/yosys/) (+ [yosys-slang](https://github.com/povik/yosys-slang) for more SV) | ISC |
| SV to Verilog | [sv2v](https://github.com/zachjs/sv2v) | BSD-3; for tools lacking SV |
| Simulation | Verilator, [Icarus Verilog](https://steveicarus.github.io/iverilog/) | Open; commercial Questa/VCS/Xcelium (paid) |
| VHDL | [GHDL](https://ghdl.github.io/ghdl/), [NVC](https://www.nickg.me.uk/nvc/) | GPL |
| Commercial lint/CDC | Synopsys SpyGlass, Siemens Questa Lint, Cadence JasperGold Superlint (paid) | Industry standard RTL sign-off |
| Language server | [svls](https://github.com/dalance/svls), Verible LS, [slang-server](https://github.com/hudson-trading/slang-server) | MIT / Apache-2.0 / MIT |
| Reusable RTL | [PULP common_cells](https://github.com/pulp-platform/common_cells), [Taxi](https://github.com/fpganinja/taxi) (successor of verilog-axi) | Solderpad / CERN-OHL-S-2.0 (reciprocal); FIFOs, arbiters, AXI |

## MCP servers
No mature MCP server as of Nov 2026 for Verilator, Verible or slang; run lint via CLI (`verilator --lint-only -Wall`, `verible-verilog-lint`) and use Verible LS or slang-server through the editor's LSP.

## Learning (books, courses, guides)
- [HDLBits](https://hdlbits.01xz.net/) — graded Verilog exercises; good for checking spec-to-RTL accuracy.
- RTL Modeling with SystemVerilog for Simulation and Synthesis (Stuart Sutherland) — synthesizable SV rules and pitfalls.
- Digital Design and Computer Architecture (Harris, Harris) — RTL fundamentals with SV and VHDL.
- [Sunburst Design papers (Cummings)](https://www.paradigm-works.com/technical-library) — nonblocking assignments, FSM coding, synthesis-vs-simulation mismatches.
- [ZipCPU blog](https://zipcpu.com/) — handshake rules, skid buffers, pipelined design.

## Quick references and cheat sheets
- [Verilator warnings list](https://verilator.org/guide/latest/warnings.html) — meaning of each lint warning and how to fix it.
- [ChipVerify SystemVerilog tutorials](https://www.chipverify.com/systemverilog/systemverilog-tutorial) — construct-by-construct examples.

## Communities / where experts answer
- [r/FPGA](https://www.reddit.com/r/FPGA/), [r/chipdesign](https://www.reddit.com/r/chipdesign/) — RTL design questions.
- [Verification Academy forums](https://verificationacademy.com/forums) — SV language questions.
- [EE Stack Exchange](https://electronics.stackexchange.com/) — Verilog/VHDL Q&A.
