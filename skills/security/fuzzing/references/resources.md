# Fuzzing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [libFuzzer](https://llvm.org/docs/LibFuzzer.html) — harness API, flags (`-dict`, `-merge`, `-use_value_profile`), corpus handling.
- [AFL++ docs](https://aflplus.plus/) — instrumentation, CmpLog, parallel fuzzing, QEMU/Unicorn/FRIDA modes ("fuzzing in depth" guide).
- [Clang sanitizers](https://clang.llvm.org/docs/AddressSanitizer.html) — ASan, UBSan, MSan, TSan options and limitations.
- [Clang source-based coverage](https://clang.llvm.org/docs/SourceBasedCodeCoverage.html) — `llvm-cov` reports to find plateaus.
- [OSS-Fuzz](https://google.github.io/oss-fuzz/) — continuous fuzzing for open-source projects; integration guide and FAQ.
- [ClusterFuzzLite](https://google.github.io/clusterfuzzlite/) — fuzzing in CI for any project (PR and batch modes).
- [Go fuzzing](https://go.dev/doc/security/fuzz/) — native `testing.F` fuzzing.
- [Rust Fuzz Book](https://rust-fuzz.github.io/book/) — `cargo fuzz` and `arbitrary`.
- [AFL++ persistent mode](https://github.com/AFLplusplus/AFLplusplus/blob/stable/instrumentation/README.persistent_mode.md) — in-process loop and shared-memory input for speed.
- [AFL++ CmpLog README](https://github.com/AFLplusplus/AFLplusplus/blob/stable/instrumentation/README.cmplog.md) — `-c` takes a separate binary built with `AFL_LLVM_CMPLOG=1`.
- [Google FuzzTest](https://github.com/google/fuzztest) — Apache-2.0; property-based fuzz tests for C++ that run under GoogleTest and libFuzzer-style engines.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| In-process coverage fuzzing (C/C++) | libFuzzer | Apache-2.0 with LLVM exception; in maintenance mode upstream, still the standard harness API |
| Coverage fuzzing (C/C++, binaries) | [AFL++](https://github.com/AFLplusplus/AFLplusplus) | AGPL-3.0; actively developed; runs libFuzzer harnesses too |
| Custom fuzzers | [LibAFL](https://github.com/AFLplusplus/LibAFL) | Apache-2.0/MIT; Rust library for building fuzzers |
| Python | [Atheris](https://github.com/google/atheris) | Apache-2.0; libFuzzer-based, native extensions too |
| Java/JVM | [Jazzer](https://github.com/CodeIntelligenceTesting/jazzer) | Apache-2.0; used by OSS-Fuzz |
| Structure-aware inputs | [libprotobuf-mutator](https://github.com/google/libprotobuf-mutator) | Apache-2.0; protobuf grammar mutations |
| Firmware (MCU) | [Fuzzware](https://github.com/fuzzware-fuzzer/fuzzware) | Apache-2.0; emulation-based, automatic MMIO modeling |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for fuzzing (AFL++, libFuzzer, Jazzer, OSS-Fuzz); drive via CLI and read crash and coverage output through the shell.

## Learning (books, courses, guides)
- [Trail of Bits Testing Handbook](https://appsec.guide/) — practical chapters on libFuzzer, AFL++, cargo-fuzz, Atheris, coverage analysis.
- [The Fuzzing Book](https://www.fuzzingbook.org/) — free, interactive; grammars, coverage, search strategies.
- [Fuzzing101](https://github.com/antonio-morales/Fuzzing101) — exercises reproducing real CVEs with AFL++.

## Communities / where experts answer
- [AFL++ issues](https://github.com/AFLplusplus/AFLplusplus/issues) — bugs and mode questions.
- [OSS-Fuzz issues](https://github.com/google/oss-fuzz/issues) — integration and build problems.
