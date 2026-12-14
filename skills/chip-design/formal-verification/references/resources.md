# Formal Verification and SVA: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEEE 1800 SystemVerilog](https://standards.ieee.org/ieee/1800/) — Chapter 16 (assertions): sequences, properties, `$past`, `disable iff`, liveness operators.
- [SymbiYosys documentation](https://symbiyosys.readthedocs.io/) — `.sby` format, modes (bmc/prove/cover/live), engines.
- [Yosys HQ docs](https://yosyshq.readthedocs.io/) — Yosys, SBY, EQY, MCY reference.
- [riscv-formal](https://github.com/YosysHQ/riscv-formal) — RVFI-based formal checks for RISC-V cores.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Open formal front end | [SymbiYosys](https://github.com/YosysHQ/sby) | ISC; BMC, k-induction, cover |
| Open tool bundle | [OSS CAD Suite](https://github.com/YosysHQ/oss-cad-suite-build) | Nightly binaries: Yosys, SBY, solvers, Verilator, nextpnr |
| SAT/SMT solvers | [Yices 2](https://yices.csl.sri.com/), [Bitwuzla](https://bitwuzla.github.io/), [Boolector](https://boolector.github.io/) | GPL-3.0 / MIT / MIT; smtbmc back ends (Boolector superseded by Bitwuzla) |
| Model checking engines | [ABC](https://github.com/berkeley-abc/abc) (pdr), [rIC3](https://github.com/gipsyh/rIC3) | MIT-like / GPL-3.0 |
| SV front end | [slang](https://sv-lang.com/) / [yosys-slang](https://github.com/povik/yosys-slang), [sv2v](https://github.com/zachjs/sv2v) | MIT / ISC / BSD-3; more SV for open flows |
| Equivalence | [Yosys EQY](https://github.com/YosysHQ/eqy) | ISC; RTL vs. RTL/netlist |
| Commercial formal | Cadence Jasper, Synopsys VC Formal, Siemens Questa Formal (paid) | Industry standard; apps for CDC, connectivity, X-prop, SEC |
| SVA with full SV (commercial frontend in open flow) | Tabby CAD Suite (YosysHQ, paid) | Verific parser for SBY |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read counterexample and cover traces (VCD) | [waveform-mcp](https://github.com/jiegec/waveform-mcp) | Small community project, MIT; reads VCD/FST (wellen): hierarchy, values at time, change events; read-only; stdio or HTTP (keep HTTP on localhost) |

No mature MCP server as of Nov 2026 for SymbiYosys or the solvers; run `sby -f` and read `logfile.txt` and the trace VCDs.

## Learning (books, courses, guides)
- [ZipCPU formal tutorials](https://zipcpu.com/tutorial/formal.html) — free hands-on course with SymbiYosys; induction, covers, bus properties.
- Formal Verification: An Essential Toolkit for Modern VLSI Design, 2nd ed. (Seligman, Schubert, Kumar) — methodology, assume/guarantee, sign-off.
- [Verification Academy Formal & ABV courses](https://verificationacademy.com/) — free (registration) SVA and formal methodology.
- SystemVerilog Assertions Handbook (Ben Cohen et al.) — SVA semantics and pitfalls.

## Quick references and cheat sheets
- [SBY reference](https://yosyshq.readthedocs.io/projects/sby/en/latest/reference.html) — every `.sby` section and option.
- [ChipVerify SVA tutorials](https://www.chipverify.com/systemverilog/systemverilog-assertions) — operators with examples.

## Communities / where experts answer
- [YosysHQ GitHub discussions](https://github.com/YosysHQ/yosys/discussions) — SBY/Yosys questions.
- [Verification Academy forums (SVA)](https://verificationacademy.com/forums) — assertion semantics, answered by SVA experts.
- [r/FPGA](https://www.reddit.com/r/FPGA/) — open formal practice.
