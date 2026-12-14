---
name: high-level-synthesis
description: High-level synthesis from C, C++, or other high-level code to RTL for FPGAs and ASICs — writing synthesizable code, pipelining and initiation interval, loop unrolling, array partitioning and memory ports, dataflow between tasks, interface pragmas (AXI4, AXI-Stream), fixed-point types, reading HLS reports, and C/RTL co-simulation, with Vitis HLS, Intel HLS, Catapult, Bambu, and XLS. Use when accelerating an algorithm on an FPGA or ASIC with HLS, optimizing HLS latency, throughput, or resources, fixing an initiation interval that will not reach 1, or integrating an HLS kernel into a system. Mots-clés FR — synthèse de haut niveau, HLS, C vers RTL, Vitis HLS, pipeline, intervalle d'initiation, déroulage de boucles, partitionnement de tableaux, accélération matérielle, co-simulation, point fixe, interface AXI, accélérateur FPGA
license: MIT
---

# High-Level Synthesis

HLS turns loops and arrays into hardware; the code describes an architecture, not a program.
Integration, timing, and on-chip debug are in `fpga-development`; verification of the
generated RTL in `design-verification`.

## 1. Synthesizable code

No dynamic allocation, no recursion, no unbounded loops (fixed or bounded trip counts), no
system calls; pointers only as simple array/port arguments. Use arbitrary-precision and
fixed-point types (`ap_int`, `ap_fixed`, `ac_int`, `ac_fixed`) sized to the needed range;
floating point costs a lot of area and latency.

## 2. Throughput levers (Vitis HLS pragma names; others are similar)

| Goal | Directive | Limits |
|---|---|---|
| New loop iteration every cycle | `PIPELINE II=1` | Loop-carried dependencies (accumulators, read-modify-write of the same array) and memory port count |
| Parallel copies of the loop body | `UNROLL factor=N` | Area grows ~N×; needs enough memory ports |
| More memory ports | `ARRAY_PARTITION` (cyclic/block/complete) or `ARRAY_RESHAPE` | Registers/LUTRAM for complete partitioning |
| Task-level overlap | `DATAFLOW` with streams/ping-pong buffers between functions | Single-producer/single-consumer rules |
| Interfaces | `INTERFACE m_axi` (bursts, memory), `s_axilite` (control), `axis` (streams) | Burst inference needs sequential access |

Fixing II > 1: read the report's reason; break accumulator dependencies (partial sums in
multiple registers, then reduce), partition arrays that are port-bound, restructure
read-modify-write, or declare false dependencies (`DEPENDENCE`) only when proven.

## 3. Flow

1. **C testbench** with golden reference; must pass in C simulation first (fast).
2. Synthesize; read the report: latency, II per loop, resource use, estimated clock (target
   with margin, since post-route timing is worse).
3. **C/RTL co-simulation** to check the RTL against the same testbench (catches interface and
   timing-dependent issues C sim can't).
4. Export IP, integrate, run full implementation and check real timing and resources.

## 4. Tools

AMD Vitis HLS, Altera HLS IP Gen (SYCL-based), Siemens Catapult (ASIC + FPGA), Microchip SmartHLS;
open source: Bambu (PandA), Google XLS (DSLX), and LLVM/MLIR-based research flows.
- AMD: the standalone `vitis_hls` executable/GUI is deprecated; script with an HLS config file
  and `v++ -c --mode hls` (synthesis) plus `vitis-run --mode hls --csim/--cosim/--impl/
  --package`. Legacy Tcl scripts (`open_project`, `csynth_design`) run via
  `vitis-run --mode hls --tcl`; start new projects on config files.
- Intel/Altera: the i++ Intel HLS Compiler was removed from Quartus Pro 24.3.1, and FPGA
  support left the Intel oneAPI DPC++/C++ compiler from 2025.1 (2025.0 is the last with the
  FPGA Support Package). Altera's replacement for the SYCL FPGA flow is **HLS IP Gen**
  (verify current name and version on altera.com). Don't start new work on i++ or oneAPI FPGA.
Pragma names and defaults differ: check the tool's guide for your version (`source-driven-development`).

## Pitfalls

- Optimizing before measuring: start with a correct baseline report, then change one directive.
- External memory bandwidth, not compute, often limits the kernel: compute bytes per operation first.
- Large `UNROLL`/complete partitioning exploding area or compile time.
- C sim passes but co-sim hangs: stream depth too small in dataflow, or unequal read/write counts.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

C simulation and C/RTL co-simulation pass against a golden reference, the report meets
target II, latency, and resources, and post-implementation timing closes at the target clock.
