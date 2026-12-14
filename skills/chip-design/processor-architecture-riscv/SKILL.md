---
name: processor-architecture-riscv
description: Processor and computer architecture with a RISC-V focus — ISA and extensions, privilege modes and CSRs, pipelines and hazards, caches and memory ordering, interrupts, and verifying a core against a reference model. Use when designing, modifying, or verifying a CPU core or RISC-V SoC, writing bare-metal RISC-V code, startup, or trap handlers, analyzing pipeline performance, or reasoning about caches and memory consistency. Mots-clés FR — architecture de processeur, RISC-V, jeu d'instructions, pipeline, aléas, mémoire cache, cohérence mémoire, interruptions, modes privilégiés, cœur de processeur, programmation bas niveau, démarrage (startup), vérification de cœur
license: MIT
---

# Processor Architecture (RISC-V)

## ISA facts that cause bugs

- Base: RV32I/RV64I (+ M mul/div, A atomics, F/D float, C compressed, Zicsr, Zifencei; B bit-
  manip = Zba+Zbb+Zbs, V vector). For application-class targets, design to a ratified profile
  (RVA23 mandates V, and H for supervisor-level; RVB23 for embedded application processors)
  rather than an ad hoc extension list. "G" = IMAFD + Zicsr + Zifencei. Check `-march`/`-mabi` match the core
  (`rv32imac_zicsr_zifencei`/`ilp32`); since GCC 12, Zicsr/Zifencei must be named explicitly.
- `x0` hardwired to 0. Immediate encodings are split and sign-extended: B/J-type offsets are
  multiples of 2 (bit 0 implicit). LUI+ADDI pairs: ADDI sign-extends, so the upper part must
  be adjusted (`%hi` adds 0x800 rounding).
- With C extension, instructions are 16- or 32-bit, aligned to 2 bytes; a 32-bit instruction
  can straddle a cache line/page boundary. Fetch logic must handle it.
- Division by zero doesn't trap (result all ones; remainder = dividend); signed overflow
  `−2^31/−1` → `−2^31`, remainder 0.
- Misaligned loads/stores: may be supported in hardware, trapped, or emulated. The spec allows all three.
- Memory model RVWMO: weak ordering; use `fence` (and `fence.i` after writing code
  memory/self-modifying code), and `.aq`/`.rl` on atomics. LR/SC reservation rules: constrained
  loop for forward progress guarantee.

## Privileged architecture

- Modes M (machine), S (supervisor), U (user). Traps: `mtvec` (direct or vectored mode),
  `mcause` (interrupt bit = MSB; exception code), `mepc` (faulting PC; for ecall/ebreak,
  advance by instruction size in the handler), `mtval` (bad address/instruction),
  `mstatus.MIE/MPIE/MPP`, `mret`.
- Interrupts: `mie`/`mip` for software/timer/external; timer via `mtime`/`mtimecmp` (CLINT/
  ACLINT); external via PLIC (claim/complete) or AIA (APLIC/IMSIC); CLIC for embedded vectored
  preemptive interrupts.
- Delegation (`medeleg`/`mideleg`) to S-mode; PMP for memory protection in M-mode systems;
  Sv32/Sv39/Sv48 paging with `satp`, `sfence.vma` after page table changes.

## Bare-metal startup

Set `gp` (with `.option norelax` around `la gp, __global_pointer$`), `sp` to the stack top
(16-byte aligned per ABI), copy `.data`, zero `.bss`, set `mtvec`, enable FPU (`mstatus.FS`)
if F/D used, then call `main`. Trap handler saves caller-saved registers (or all, for
context switch), handles `mcause`, restores, `mret`.

## Pipeline design (classic 5-stage IF-ID-EX-MEM-WB)

- **Data hazards**: forwarding EX/MEM → EX; load-use needs one stall cycle (or more with
  longer memory latency). Check forwarding from both MEM and WB, and priority (newest wins).
- **Control hazards**: branch resolution stage sets penalty; predict not-taken baseline,
  then BHT/BTB/RAS. Flush wrong-path instructions completely (including side effects:
  stores, CSR writes must not commit).
- **Precise exceptions**: exceptions recorded in pipeline order and taken at commit; younger
  instructions squashed; CSR side effects ordered.
- Structural: multi-cycle units (divider) need stall/scoreboard; register-file write ports.
- Performance: CPI breakdown (stalls by cause) via counters (`mcycle`, `minstret`,
  `mhpmcounter*`). Measure with real benchmarks (CoreMark, Embench), compiled with the right
  flags.

## Caches and memory

Hit/miss/AMAT = hit time + miss rate × miss penalty; associativity vs. conflict misses; write-
back + write-allocate typical; coherence (MESI/MOESI) for multicore; I-cache coherence on
code writes requires `fence.i`; DMA coherence via cache maintenance (CMO extension `cbo.*`)
or coherent interconnect.

## Verification of a core

- Compare against a golden ISA model: **Spike** or **Sail** via lockstep/trace comparison
  (RVFI interface: `riscv-formal` uses it for formal checks of each instruction).
- Test suites: `riscv-tests` (ISA unit tests), `riscv-arch-test` (architectural compliance;
  RISCOF is deprecated in favor of the ACT4 framework, which builds self-checking ELFs from a
  UDB YAML description of the core and checks against Sail), random instruction generators (riscv-dv, FORCE-RISCV), plus booting real
  software (Zephyr, FreeRTOS, Linux for MMU cores).
- Formal (`formal-verification`): riscv-formal checks per-instruction correctness, PC
  continuity, register-file consistency, and liveness.
- Corner cases: interrupts arriving during stalls/branches/multi-cycle ops, exceptions on
  the instruction after a branch, CSR read-modify-write atomicity, misaligned and
  page-crossing accesses, `x0` writes.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`-march`/`-mabi` match the implemented extensions, `riscv-tests` and the architectural tests
pass for every claimed extension, lockstep/trace comparison against Spike or Sail is clean on
random instruction streams with interrupts, and real software (RTOS or Linux for MMU cores)
boots.
