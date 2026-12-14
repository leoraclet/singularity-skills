# Design Verification: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEEE 1800 SystemVerilog](https://standards.ieee.org/ieee/1800/) — LRM (free via IEEE GET program) for classes, constraints, covergroups, SVA.
- [Accellera UVM (IEEE 1800.2)](https://www.accellera.org/downloads/standards/uvm) — UVM reference implementation and user guide.
- [cocotb documentation](https://docs.cocotb.org/) — Python coroutine testbenches, runners, simulator support.
- [Verilator manual](https://verilator.org/guide/latest/) — options, timing support, coverage, lint.
- [Accellera Portable Stimulus (PSS)](https://www.accellera.org/downloads/standards/portable-stimulus) — scenario-level stimulus standard (when the project uses it).
- [Upgrading to cocotb 2.0](https://docs.cocotb.org/en/stable/upgrade-2.0.html) — removed and renamed APIs with replacements.
- [Verification Academy UVM Cookbook](https://verificationacademy.com/cookbook/uvm-universal-verification-methodology/) — Siemens' reference UVM patterns (free registration).
- [CHIPS Alliance: four-state logic in Verilator](https://www.chipsalliance.org/news/initial-implementation-verilator/) — status of Verilator's experimental X/Z support.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Python testbenches | [cocotb](https://www.cocotb.org/) | BSD-3; works with Icarus, Verilator, commercial sims |
| Bus VIP for cocotb | [cocotbext-axi](https://github.com/alexforencich/cocotbext-axi), [cocotb-bus](https://github.com/cocotb/cocotb-bus) | MIT / BSD-3 |
| Constrained random in Python | [pyuvm](https://github.com/pyuvm/pyuvm), [cocotb-coverage](https://github.com/mciepluc/cocotb-coverage) | Apache-2.0 / BSD-2 |
| Fast 2-state sim | [Verilator](https://verilator.org/) | LGPL-3.0/Artistic-2.0 |
| 4-state open sim | [Icarus Verilog](https://steveicarus.github.io/iverilog/) | GPL-2.0; X checks |
| VHDL sim / testing | [GHDL](https://ghdl.github.io/ghdl/), [VUnit](https://vunit.github.io/), [OSVVM](https://osvvm.org/) | GPL-2.0 / MPL-2.0 / Apache-2.0 |
| Full SV/UVM simulator | Siemens Questa, Synopsys VCS, Cadence Xcelium (paid) | Industry standard for UVM, coverage merge |
| Free-tier SV/UVM sim | [EDA Playground](https://www.edaplayground.com/) | Free web access to commercial sims for small examples |
| Waveforms | [Surfer](https://surfer-project.org/), [GTKWave](https://gtkwave.github.io/gtkwave/) | EUPL-1.2 / GPL-2.0 |
| Register models | [PeakRDL (SystemRDL)](https://peakrdl.readthedocs.io/) | LGPL-3.0/GPL-3.0; generates UVM RAL, RTL, headers |
| Coverage-driven regressions | Questa VRM, Synopsys Verdi/VC Execution Manager (paid) | Large-project regression management |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Inspect simulation waveforms (VCD/FST) | [waveform-mcp](https://github.com/jiegec/waveform-mcp) | Small community project, MIT; reads VCD/FST (wellen): hierarchy, values at time, change events; read-only; stdio or HTTP (keep HTTP on localhost) |

No mature MCP server as of Nov 2026 for cocotb or the simulators; run cocotb (`make` or the Python runner with pytest), Verilator and Icarus via shell.

## Learning (books, courses, guides)
- [Verification Academy](https://verificationacademy.com/) — free (registration) UVM, coverage, SVA, methodology courses and cookbook.
- SystemVerilog for Verification, 3rd ed. (Spear, Tumbush) — classes, randomization, coverage.
- The UVM Primer (Ray Salemi) — compact introduction to UVM concepts.
- [ChipVerify](https://www.chipverify.com/) — tutorials and examples for SV, UVM, SVA.
- [lowRISC OpenTitan DV methodology](https://opentitan.org/book/doc/contributing/dv/methodology/index.html) — real open-source UVM project: testplans, coverage, sign-off criteria.

## Quick references and cheat sheets
- [cocotb triggers and API reference](https://docs.cocotb.org/en/stable/library_reference.html) — `RisingEdge`, `Timer`, `start_soon`.
- [UVM Class Reference](https://www.accellera.org/downloads/standards/uvm) — included with the Accellera download.

## Communities / where experts answer
- [Verification Academy forums](https://verificationacademy.com/forums) — UVM/SV questions answered by experts.
- [cocotb GitHub discussions](https://github.com/cocotb/cocotb/discussions) and [Gitter/Matrix](https://docs.cocotb.org/) — maintainers active.
- [r/chipdesign](https://www.reddit.com/r/chipdesign/), [r/FPGA](https://www.reddit.com/r/FPGA/) — verification practice.
