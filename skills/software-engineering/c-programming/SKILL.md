---
name: c-programming
description: Production C for hosted and systems code — C17/C23, CMake or Meson builds, strict compiler warnings, ASan/UBSan/TSan and Valgrind, clang-tidy and cppcheck, undefined-behavior traps, safe string and memory handling, integer overflow checks, CERT C, error handling, and unit tests with Unity, cmocka or Criterion. Use when writing, reviewing, building, or debugging C on Linux, macOS, Windows or BSD (libraries, CLIs, daemons, kernels-adjacent tools), hardening C against memory bugs, or setting up a C project and CI. For microcontroller firmware and MISRA use embedded-c-firmware. Mots-clés FR — programmation en C, langage C, gestion mémoire, fuite mémoire, comportement indéfini, débordement d'entier, pointeurs, débogage C, avertissements du compilateur, tests unitaires C, chaînes de caractères
license: MIT
---

# C Programming

Follow the repo's existing standard, build system, and style first; for new projects use the
defaults below. Firmware, ISRs, registers, MISRA: `embedded-c-firmware`.

## Project setup

```bash
# CMake (default; widest IDE and package-manager support)
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Debug -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
cmake --build build && ctest --test-dir build --output-on-failure
# Meson (simpler syntax, good for GNOME/Linux userland)
meson setup build -Db_sanitize=address,undefined && meson compile -C build && meson test -C build
```

- Pin the standard per target: `set(CMAKE_C_STANDARD 17)` + `CMAKE_C_STANDARD_REQUIRED ON` +
  `CMAKE_C_EXTENSIONS OFF`. C23 (ISO/IEC 9899:2024) is the current standard; GCC 15+ defaults to
  `gnu23`, so old code may break on `bool`/`true`/`false` keywords and `()` now meaning `(void)`.
  Pick C23 only if every supported compiler (including MSVC) handles the features you use.
- Targets, not globals: `target_compile_options`, `target_include_directories(... PUBLIC include)`.
- `compile_commands.json` feeds clang-tidy, clangd and cppcheck. Format with clang-format (commit `.clang-format`).

## Warnings and analyzers

| Layer | Flags / command |
|---|---|
| GCC/Clang baseline | `-Wall -Wextra -Wpedantic -Wshadow -Wconversion -Wsign-conversion -Wformat=2 -Wnull-dereference -Wvla -Wstrict-prototypes -Wmissing-prototypes`; `-Werror` in CI only |
| MSVC | `/W4 /permissive- /sdl` |
| Hardening (release) | `-O2 -D_FORTIFY_SOURCE=3 -fstrict-flex-arrays=3 -fstack-protector-strong -fstack-clash-protection -ftrivial-auto-var-init=zero -fPIE -pie -Wl,-z,relro,-z,now,-z,noexecstack`; `-fcf-protection` (x86) / `-mbranch-protection=standard` (AArch64); drop `_FORTIFY_SOURCE` in ASan builds (incompatible) |
| ASan + UBSan (debug/test) | `-fsanitize=address,undefined -fno-omit-frame-pointer -fno-sanitize-recover=undefined` |
| TSan (threads) | `-fsanitize=thread` (separate build; not combinable with ASan) |
| MSan (Clang, uninit reads) | `-fsanitize=memory`; needs all deps instrumented |
| Valgrind | `valgrind --leak-check=full --error-exitcode=1 ./t` when you cannot rebuild with ASan |
| Static | `clang-tidy -p build` (`bugprone-*,cert-*,clang-analyzer-*,misc-*`), `cppcheck --project=build/compile_commands.json --enable=warning,portability`, GCC `-fanalyzer` |

See the OpenSSF Compiler Options Hardening Guide (in resources) before changing hardening flags.

## Undefined-behavior and safety traps

| Trap | Fix |
|---|---|
| Signed overflow (`a + b`, `a * b`, `INT_MIN / -1`, `abs(INT_MIN)`) | `ckd_add/ckd_mul` (C23 `stdckdint.h`) or `__builtin_*_overflow`; check before, never after |
| Size arithmetic `malloc(n * sz)` overflows | `calloc(n, sz)` or overflow-checked multiply; `size_t` for sizes and indices |
| Unsigned/signed comparison, `-1 < sizeof x` false | `-Wsign-compare`; keep sizes `size_t`, cast once, deliberately |
| Shift by ≥ width or negative; left-shift into sign bit | Shift unsigned types; bound the count |
| Integer promotion (`uint8_t` math is `int`; `~u8` negative) | Cast the result to the intended width; `-Wconversion` |
| `strcpy`/`strcat`/`sprintf`/`gets` | `snprintf` (check return ≥ size means truncation), explicit-length `memcpy`; `strlcpy` where available (glibc 2.38+, BSD, macOS) |
| `strncpy` assumed to terminate | It does not when truncating; terminate manually or avoid it |
| Off-by-one on the NUL | Buffers sized `len + 1`; keep (pointer, length) pairs, not bare `char *` |
| `scanf("%s")`, `atoi` | Width-limited `%63s`; `strtol` with `errno = 0`, `endptr` and range checks |
| Use after free / double free | Set pointer to `NULL` after `free`; single owner per allocation; ASan in tests |
| Returning pointer to a local / VLA from untrusted size | Caller-provided buffer or heap; no VLAs (`-Wvla`) |
| Uninitialized reads (incl. struct padding sent over wire) | `= {0}` / C23 `= {}`; `memset` before serializing; MSan/Valgrind |
| Strict aliasing (`*(uint32_t *)buf`) and misalignment | `memcpy` into a typed variable; compilers optimise it away |
| `memset` of secrets removed by optimiser | `memset_explicit` (C23), `explicit_bzero`, `SecureZeroMemory` |
| Format string from input `printf(s)` | `printf("%s", s)`; `-Wformat-security`; `__attribute__((format))` on wrappers |
| Data race on shared variable; `volatile` as sync | `_Atomic`/`stdatomic.h` or a mutex; TSan |
| `realloc` result assigned over the only pointer | `tmp = realloc(p, n); if (!tmp) {...} p = tmp;` |
| TOCTOU on files (`access` then `open`) | `open` with `O_CREAT\|O_EXCL\|O_NOFOLLOW`, then `fstat` the descriptor |
| `system`/`popen` with user input | `posix_spawn`/`execve` with an argv array |

CERT C (SEI) is the rule reference for reviews; cite rule IDs (e.g. INT32-C, STR31-C, MEM30-C).
Security review method: `secure-code-review`; crypto use: `crypto-review`.

## Idioms

- Opaque types in headers (`typedef struct parser parser;` + create/destroy), `static` for
  everything not exported, one header per module with include guards or `#pragma once`.
- Ownership in names and docs: who frees, which function borrows. Pair every acquire with a
  release on one exit path (`goto cleanup;` pattern is idiomatic and fine).
- `const` on pointed-to data that is not modified; `restrict` only when provably non-aliasing.
- C23 conveniences when allowed: `nullptr`, `constexpr` objects, `typeof`, `[[nodiscard]]`,
  `[[maybe_unused]]`, `#embed`, `static_assert` without message, digit separators `1'000'000`.
- Fixed-width types (`stdint.h`) for wire/file formats; handle endianness explicitly.

## Errors and logging

- Return an error code (enum, `0` = success, or `-errno` style) and pass outputs through pointer
  arguments; mark functions `[[nodiscard]]` / `__attribute__((warn_unused_result))`.
- Check every allocation, I/O and syscall result; on `EINTR` retry; log `strerror(errno)`
  immediately (later calls clobber `errno`).
- Libraries never `exit()` or print; they return errors and let the caller log. `assert` only
  for programmer errors (removed under `NDEBUG`).

## Testing

- Unit tests: Unity (tiny, also embedded), cmocka (mocks via `--wrap`, TAP/JUnit output) or
  Criterion (auto-registration, parametrized, per-test process isolation). Register with
  `ctest`/`meson test`; run every test binary under ASan+UBSan in CI.
- Coverage: `--coverage` + gcovr, or Clang `-fprofile-instr-generate -fcoverage-mapping` + llvm-cov.
- Parsers, decoders and anything reading untrusted bytes get a libFuzzer/AFL++ harness: `fuzzing`.
- Debugging crashes: `gdb`/`lldb`, core dumps, `rr` for record/replay; method in `systematic-debugging`.

## Concurrency and performance

- C11 `threads.h` support is uneven across platforms; prefer pthreads (POSIX) or the platform API, `stdatomic.h`
  with explicit memory orders only after measuring. Design rules: `concurrency-programming`.
- Profile before optimising (`perf`, `valgrind --tool=callgrind`, Tracy): `performance-optimization`.
  Cache-friendly layouts and fewer allocations beat micro-tweaks; try `-O2 -flto` and PGO.

## Interop

- Export a C ABI (`extern "C"` guards in headers for C++ consumers); stable struct layout,
  version symbols, never expose allocator ownership across a DLL boundary (provide `_free`).
- Called from Python (cffi, ctypes), Rust (`bindgen`), Go (cgo), Zig (direct `@cImport`).

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

For Linux kernel C (driver model, kernel style, checkpatch, patch submission), see `linux-kernel-development`.
Cross-compilation, linker scripts, caching and reproducible builds: see `build-systems`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Clean build with the warning set above on every supported compiler, `-Werror` in CI.
- clang-tidy and cppcheck report no new findings; clang-format check passes.
- All tests pass under ASan+UBSan (and TSan for threaded code); Valgrind clean where ASan
  cannot run; fuzz harnesses for untrusted-input parsers run in CI for a bounded time.
- Release build uses the hardening flags; no banned functions (`gets`, `strcpy`, `sprintf`) remain.
