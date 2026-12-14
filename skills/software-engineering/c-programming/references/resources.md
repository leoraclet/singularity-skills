# C Programming: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [WG14 (ISO C committee)](https://www.open-std.org/jtc1/sc22/wg14/) — working drafts (the final C23 draft is a free stand-in for the paid ISO/IEC 9899:2024 text) and C2y proposals.
- [cppreference: C reference](https://en.cppreference.com/w/c) — language and library per standard version.
- [GCC C status](https://gcc.gnu.org/projects/c-status.html) and [Clang C status](https://clang.llvm.org/c_status.html) — which C23/C2y features each compiler supports.
- [SEI CERT C Coding Standard](https://wiki.sei.cmu.edu/confluence/display/c/SEI+CERT+C+Coding+Standard) — rules and recommendations with rule IDs.
- [OpenSSF Compiler Options Hardening Guide for C and C++](https://best.openssf.org/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.html) — warning and hardening flags with rationale.
- [CMake docs](https://cmake.org/cmake/help/latest/) / [Meson docs](https://mesonbuild.com/) — build systems.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Build | [CMake](https://cmake.org/) + [Ninja](https://ninja-build.org/) / [Meson](https://mesonbuild.com/) | BSD-3 / Apache-2.0; CMake is the de facto default |
| Compilers | [GCC](https://gcc.gnu.org/) / [Clang](https://clang.llvm.org/) / MSVC | GPL / Apache-2.0 w/ LLVM exception / proprietary (free Community) |
| Sanitizers | [AddressSanitizer and friends](https://clang.llvm.org/docs/AddressSanitizer.html) | Built into GCC/Clang; ASan, UBSan, TSan, MSan |
| Memory checking without rebuild | [Valgrind](https://valgrind.org/) | GPL-2.0; Memcheck, Helgrind, Callgrind; Linux/macOS (limited) |
| Lint / static analysis | [clang-tidy](https://clang.llvm.org/extra/clang-tidy/) / [cppcheck](https://github.com/danmar/cppcheck) | Apache-2.0 / GPL-3.0; `cert-*`, `bugprone-*` checks |
| Deep static analysis | [CodeQL](https://codeql.github.com/) / Coverity (paid; free for OSS via Scan) | CodeQL free for public repos |
| Format | [clang-format](https://clang.llvm.org/docs/ClangFormat.html) | Apache-2.0 w/ LLVM exception |
| Unit tests | [Unity](https://github.com/ThrowTheSwitch/Unity) / [cmocka](https://cmocka.org/) / [Criterion](https://github.com/Snaipe/Criterion) | MIT / Apache-2.0 / MIT |
| Fuzzing | [libFuzzer](https://llvm.org/docs/LibFuzzer.html) / [AFL++](https://github.com/AFLplusplus/AFLplusplus) | Apache-2.0; see `fuzzing` |
| Coverage | [gcovr](https://github.com/gcovr/gcovr) / llvm-cov | BSD-3 / Apache-2.0 |
| Record/replay debugging | [rr](https://github.com/rr-debugger/rr) | MIT; Linux x86-64/AArch64 |
| Packages | [vcpkg](https://github.com/microsoft/vcpkg) / [Conan](https://conan.io/) | MIT; same as C++ |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); uses clangd for C; stdio |
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; coverage of C libraries is thin, verify against upstream docs |

No mature MCP server as of Nov 2026 for compilers, sanitizers, Valgrind or clang-tidy; run them via shell.

## Learning (books, courses, guides)
- *Modern C* (Jens Gustedt) — C17/C23-era idioms by a WG14 member; free edition on the author's site.
- *Effective C*, 2nd ed. (Robert C. Seacord) — secure, correct C by a CERT C author.
- *The C Programming Language*, 2nd ed. (Kernighan & Ritchie) — classic, but pre-C99; pair with a modern book.
- [Beej's Guide to C Programming](https://beej.us/guide/bgc/) — free, practical tutorial and library reference.

## Quick references and cheat sheets
- [cppreference C keywords and headers](https://en.cppreference.com/w/c/header) — header-by-header index.
- [UBSan checks list](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html) — what each `-fsanitize=` sub-check catches.

## Communities / where experts answer
- [Stack Overflow `c` tag](https://stackoverflow.com/questions/tagged/c) — specific questions.
- [r/C_Programming](https://www.reddit.com/r/C_Programming/) — discussion and code review.
