# High-Level Synthesis: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [AMD Vitis HLS user guide (UG1399)](https://docs.amd.com/r/en-US/ug1399-vitis-hls) — pragmas (`PIPELINE`, `UNROLL`, `ARRAY_PARTITION`, `DATAFLOW`, `INTERFACE`), reports, co-simulation.
- [Vitis HLS libraries and examples](https://github.com/Xilinx/Vitis-HLS-Introductory-Examples) — official small examples per directive.
- [Altera oneAPI FPGA / HLS documentation](https://docs.altera.com/) — SYCL-based FPGA flow and optimization guide.
- [Siemens Catapult HLS](https://eda.sw.siemens.com/en-US/ic/catapult-high-level-synthesis/) (paid) — ASIC + FPGA HLS; `ac_int`/`ac_fixed` types.
- [Algorithmic C (AC) datatypes](https://github.com/hlslibs/ac_types) — open-source `ac_int`, `ac_fixed`, `ac_channel` headers (Apache-2.0).
- [Microchip SmartHLS](https://www.microchip.com/en-us/products/fpgas-and-plds/fpga-and-soc-design-tools/smarthls-compiler) — HLS for PolarFire.
- [Intel oneAPI DPC++/C++ Compiler 2025 system requirements](https://www.intel.com/content/www/us/en/developer/articles/system-requirements/oneapi-dpcpp/2025.html) and [FPGA Support Package download page](https://www.intel.com/content/www/us/en/developer/tools/oneapi/fpga-download.html) — FPGA support ends at compiler 2025.0; Altera points users to HLS IP Gen.
- [Quartus Prime Pro 24.3.1 release notes: deprecated/removed features](https://www.intel.com/content/www/us/en/docs/programmable/683706/24-3-1/deprecated-features-and-functions.html) — Intel HLS Compiler (i++) removed.
- [AMD UG1399: vitis, v++, and vitis-run Commands](https://docs.amd.com/r/en-US/ug1399-vitis-hls/vitis-v-and-vitis-run-Commands) — the current command-line HLS flow replacing standalone `vitis_hls`.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| AMD FPGA HLS | Vitis HLS (part of Vitis/Vivado) | Free for many devices; industry standard for AMD |
| Open HLS (C/C++) | [PandA Bambu](https://panda.dei.polimi.it/) | GPL-3.0; ASIC and FPGA targets |
| Open HLS (DSL) | [Google XLS](https://google.github.io/xls/) | Apache-2.0; DSLX language, ASIC-oriented |
| MLIR-based HLS | [CIRCT](https://circt.llvm.org/) | Apache-2.0 with LLVM exception; research/compilers |
| HLS libraries | [Vitis Libraries](https://github.com/Xilinx/Vitis_Libraries) | Apache-2.0; DSP, vision, BLAS kernels |
| Fixed-point types | `ap_fixed` (Vitis), [ac_types](https://github.com/hlslibs/ac_types) | Header-only |
| ML to HLS | [hls4ml](https://fastmachinelearning.org/hls4ml/) | Apache-2.0; neural nets to Vitis/Catapult HLS |

## MCP servers
No mature MCP server as of Nov 2026 for Vitis HLS, Bambu or XLS; drive them via `vitis_hls -f script.tcl` (or `v++`), the `bambu` CLI and Bazel/XLS tools in a shell.

## Learning (books, courses, guides)
- [Parallel Programming for FPGAs (Kastner, Matai, Neuendorffer)](https://kastner.ucsd.edu/hlsbook/) — free book on HLS architecture thinking with Vitis HLS.
- [AMD Vitis tutorials](https://github.com/Xilinx/Vitis-Tutorials) — official step-by-step HLS and acceleration tutorials.
- High-Level Synthesis Blue Book (Michael Fingeroff, Siemens) — HLS coding style for hardware.
- [Vitis HLS Introductory Examples](https://github.com/Xilinx/Vitis-HLS-Introductory-Examples) — one directive per example, good for checking intended behavior.

## Quick references and cheat sheets
- UG1399 "HLS Pragmas" chapter — exact pragma syntax and defaults for your Vitis version.
- UG1399 "Optimization techniques" — II violations, dependencies, burst inference.

## Communities / where experts answer
- [AMD Adaptive Support community (HLS board)](https://adaptivesupport.amd.com/) — Vitis HLS questions.
- [r/FPGA](https://www.reddit.com/r/FPGA/) — HLS practice and trade-offs.
- [Bambu GitHub](https://github.com/ferrandi/PandA-bambu) — open HLS issues and discussions.
