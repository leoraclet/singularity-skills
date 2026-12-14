# Processor Architecture (RISC-V): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [RISC-V ratified specifications](https://riscv.org/specifications/ratified/) — Unprivileged and Privileged ISA manuals, extension specs (B, V, Zc*, CMO, AIA, CLIC status).
- [riscv-isa-manual (GitHub)](https://github.com/riscv/riscv-isa-manual) — source and latest builds of the ISA manuals.
- [RISC-V ELF psABI](https://github.com/riscv-non-isa/riscv-elf-psabi-doc) — calling convention, `gp` relaxation, relocations.
- [RISC-V Assembly Programmer's Manual](https://github.com/riscv-non-isa/riscv-asm-manual) — pseudo-instructions, `%hi/%lo`, `.option`.
- [RISC-V profiles (RVA/RVB/RVM)](https://github.com/riscv/riscv-isa-manual) — profiles chapter of the ISA manual (former riscv-profiles repo is archived); which extensions a "compliant" core needs.
- [GCC RISC-V options](https://gcc.gnu.org/onlinedocs/gcc/RISC-V-Options.html) — `-march`/`-mabi` strings and extension naming.
- [riscv-arch-test ACT4 framework](https://github.com/riscv-non-isa/riscv-arch-test/tree/act4) — architectural test framework replacing the deprecated RISCOF; needs a UDB YAML core description.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Golden ISA simulator | [Spike (riscv-isa-sim)](https://github.com/riscv-software-src/riscv-isa-sim) | BSD-3; reference for lockstep comparison |
| Formal ISA model | [Sail RISC-V](https://github.com/riscv/sail-riscv) | BSD-2; official executable specification |
| ISA unit tests | [riscv-tests](https://github.com/riscv-software-src/riscv-tests) | BSD-3 |
| Compliance | [riscv-arch-test](https://github.com/riscv-non-isa/riscv-arch-test) with the ACT4 framework | BSD-3; RISCOF is deprecated (legacy suites only) |
| Random instruction gen | [riscv-dv](https://github.com/chipsalliance/riscv-dv), [FORCE-RISCV](https://github.com/openhwgroup/force-riscv) | Apache-2.0; FORCE-RISCV stable, low activity |
| Formal core checks | [riscv-formal](https://github.com/YosysHQ/riscv-formal) | ISC; RVFI per-instruction checks |
| Toolchain | [riscv-gnu-toolchain](https://github.com/riscv-collab/riscv-gnu-toolchain), LLVM/Clang | GPL / Apache-2.0 |
| Emulation | [QEMU RISC-V](https://www.qemu.org/docs/master/system/target-riscv.html) | GPL-2.0; boot software before RTL |
| Reference cores | [CVA6, CV32E40P (OpenHW)](https://github.com/openhwgroup), [Ibex (lowRISC)](https://github.com/lowRISC/ibex) | Solderpad; verified open cores to compare designs |
| Benchmarks | [CoreMark](https://github.com/eembc/coremark), [Embench](https://www.embench.org/) | Apache-2.0 / GPL-3.0 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Debug core traces and lockstep mismatches (VCD/FST) | [waveform-mcp](https://github.com/jiegec/waveform-mcp) | Small community project, MIT; reads VCD/FST (wellen): hierarchy, values at time, change events; read-only; stdio or HTTP (keep HTTP on localhost) |

No mature MCP server as of Nov 2026 for Spike, Sail, riscv-dv or RISCOF; run them via CLI and diff the commit logs.

## Learning (books, courses, guides)
- Computer Organization and Design RISC-V Edition, 2nd ed. (Patterson, Hennessy) — pipeline, hazards, caches with RISC-V.
- Computer Architecture: A Quantitative Approach, 6th ed. (Hennessy, Patterson) — branch prediction, OoO, memory hierarchy.
- Digital Design and Computer Architecture, RISC-V Edition (Harris, Harris) — build a RISC-V core in SystemVerilog.
- [The RISC-V Reader (Patterson, Waterman)](http://www.riscvbook.com/) — concise ISA guide.
- [RISC-V International learning portal](https://riscv.org/community/training/) — free courses and training listings.

## Quick references and cheat sheets
- [RISC-V green card / reference card](https://github.com/jameslzhu/riscv-card) — encodings and instruction formats on one page (stable, low activity).
- [RISC-V CSR list (Privileged spec, chapter "CSR Listing")](https://riscv.org/specifications/ratified/) — CSR addresses and access rules.

## Communities / where experts answer
- [RISC-V International lists and tech groups](https://lists.riscv.org/) — spec discussions and clarifications.
- [OpenHW Group](https://www.openhwgroup.org/) — verified open cores and their verification environments.
- [r/RISCV](https://www.reddit.com/r/RISCV/) — practitioners and hobbyists.
