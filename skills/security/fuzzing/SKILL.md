---
name: fuzzing
description: Coverage-guided fuzzing to find crashes and security bugs — choosing targets, writing harnesses (libFuzzer, AFL++, cargo-fuzz, Atheris, Jazzer, go-fuzz), sanitizers, seeds and dictionaries, overcoming coverage plateaus, triaging crashes, and continuous fuzzing (OSS-Fuzz, ClusterFuzzLite). Use when fuzzing a parser, decoder, protocol handler, or library, writing a fuzz harness, analyzing fuzzer crashes, or setting up fuzzing in CI. Mots-clés FR — fuzzing, test à données aléatoires, harnais de fuzzing, recherche de failles, plantage, couverture de code, analyse de crash, corpus de départ, faille mémoire, tests de robustesse, intégration continue
license: MIT
---

# Fuzzing

## Pick targets

Highest yield: code that parses untrusted bytes (file formats, network protocols, decoders,
deserializers, compressors, regex/templating engines, firmware radio stacks), especially in
C/C++/unsafe code. Also differential targets (two implementations must agree) and
round-trip targets (`decode(encode(x)) == x`).

## Harness rules

```c
int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size) {
  parse_message(data, size);      // the API under test, called directly
  return 0;
}
```

- **Fast** (thousands of execs/s): no process spawning, no disk/network, no sleeps; reuse
  global init via `LLVMFuzzerInitialize`.
- **Deterministic**: no time, randomness, or threads that change behavior; seed any PRNG
  from the input.
- Reset global state between iterations; free everything (leaks are reported).
- Don't catch and hide crashes; let the sanitizer abort. Never call `exit()` in the target path.
- Structured inputs: split the bytes with `FuzzedDataProvider` (C++), `arbitrary` (Rust),
  `atheris.FuzzedDataProvider` (Python); or grammar/protobuf-based (libprotobuf-mutator).
  One harness can interleave several API calls selected by input bytes to explore sequences.
- Remove fuzzing obstacles under a build flag (`FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`):
  checksums/CRCs, signatures, magic-number checks, decompression size limits that block
  progress.

## Build and run

- Sanitizers: **ASan** (+ LeakSanitizer) for memory errors, **UBSan** for undefined behavior,
  MSan (uninitialized reads; needs all code instrumented), TSan only for thread-specific
  harnesses. Separate builds per sanitizer where incompatible.
- `clang -g -O1 -fsanitize=fuzzer,address,undefined harness.c lib.c -o fuzz && ./fuzz corpus/
  -dict=fmt.dict -max_len=4096 -jobs=8`. AFL++: `afl-clang-fast`, `afl-fuzz -i seeds -o out
  -- ./target @@`, CmpLog (`-c ./target.cmplog`, a second build with `AFL_LLVM_CMPLOG=1`) to solve comparisons, multiple instances (-M/-S). Use AFL++ persistent mode
  (`__AFL_LOOP` + shared-memory input) for a large speedup over fork-per-input; `@@`/stdin
  mode is the slow fallback.
- **Seeds**: small, valid, diverse samples (from tests, real files); minimize the corpus
  (`-merge=1`, `afl-cmin`). **Dictionaries** of format keywords/magic values help a lot.

## Coverage plateaus

Measure coverage (`llvm-cov` with `-fprofile-instr-generate -fcoverage-mapping`, or
`afl-showmap`) and look at what isn't reached. Fixes: better seeds, a dictionary, removing
obstacles (checksums), splitting the harness to target deeper functions directly, CmpLog/
value profiling (`-use_value_profile=1`), structure-aware mutation. A plateau is a harness
problem to solve, not a signal that the code is bug-free. Judge a plateau only after hours
(typically 24 h) on all cores with corpus minimized and coverage inspected.

## Triage crashes

1. Reproduce: `./fuzz crash-<hash>`; minimize (`-minimize_crash=1`, `afl-tmin`).
2. Deduplicate by stack trace (top frames) / sanitizer report type.
3. Classify: read/write overflow, UAF, null deref (usually low severity), assertion,
   timeout/OOM (DoS: in scope?), UB. Writes and UAF are typically the most serious.
4. Root-cause in the debugger; fix; add the minimized input as a regression test and to the
   corpus.

## Continuous fuzzing

OSS-Fuzz for open-source projects; ClusterFuzzLite or CIFuzz in CI (short runs on PRs, longer
batch runs nightly); keep corpora between runs; track coverage over time.

## Languages

C++ unit-test style: Google FuzzTest (property-based fuzz tests in GoogleTest). Rust: `cargo
fuzz` (libFuzzer, needs nightly), `arbitrary` for typed input; panics count as crashes. Go:
native `func FuzzX(f *testing.F)`, `go test -fuzz=FuzzX`. Python: Atheris (with
`atheris.instrument_imports()`). Java/JVM: Jazzer. Embedded: fuzz the parser on host (see
`firmware-testing`); for full firmware, emulation-based fuzzing (e.g. Fuzzware, AFL++ QEMU/
Unicorn mode).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each harness runs fast and deterministically under sanitizers, coverage was inspected and
plateaus addressed, every unique crash is triaged with a minimized regression input, and the
harness runs continuously in CI or OSS-Fuzz.
