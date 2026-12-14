# C++ Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [cppreference](https://en.cppreference.com/w/cpp) — language and library per standard, with [compiler support tables](https://en.cppreference.com/w/cpp/compiler_support).
- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) — Stroustrup/Sutter rules (R, C, ES, CP sections); clang-tidy `cppcoreguidelines-*` maps to them.
- [isocpp.org standard status](https://isocpp.org/std/status) — where C++26 and later are in the ISO process.
- [WG21 papers](https://www.open-std.org/jtc1/sc22/wg21/) — working drafts (free stand-in for the paid ISO text) and proposals.
- [CMake docs](https://cmake.org/cmake/help/latest/) — incl. presets and the cxxmodules manual.
- [OpenSSF Compiler Options Hardening Guide for C and C++](https://best.openssf.org/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.html) — flags with rationale.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Build | [CMake](https://cmake.org/) + [Ninja](https://ninja-build.org/) | BSD-3 / Apache-2.0; industry default; Meson and Bazel also common |
| Packages | [vcpkg](https://github.com/microsoft/vcpkg) / [Conan 2](https://conan.io/) | MIT; vcpkg manifest mode is simplest with CMake, Conan stronger for binary caching and cross builds |
| Compilers | [GCC](https://gcc.gnu.org/) / [Clang](https://clang.llvm.org/) / MSVC | GPL / Apache-2.0 w/ LLVM exception / proprietary (free Community) |
| Language server | [clangd](https://clangd.llvm.org/) | Apache-2.0; needs `compile_commands.json` |
| Lint / static analysis | [clang-tidy](https://clang.llvm.org/extra/clang-tidy/) / [cppcheck](https://github.com/danmar/cppcheck) | Apache-2.0 / GPL-3.0 |
| Deep static analysis | [CodeQL](https://codeql.github.com/) / PVS-Studio (paid) / Coverity (paid; free Scan for OSS) | CodeQL free for public repos |
| Format | [clang-format](https://clang.llvm.org/docs/ClangFormat.html) | Apache-2.0 w/ LLVM exception |
| Sanitizers | [AddressSanitizer and friends](https://clang.llvm.org/docs/AddressSanitizer.html) | Built into GCC/Clang/MSVC (ASan) |
| Unit tests | [GoogleTest](https://github.com/google/googletest) / [Catch2](https://github.com/catchorg/Catch2) / [doctest](https://github.com/doctest/doctest) | BSD-3 / BSL-1.0 / MIT |
| Benchmarks | [Google Benchmark](https://github.com/google/benchmark) | Apache-2.0 |
| Fuzzing | [libFuzzer](https://llvm.org/docs/LibFuzzer.html) / [AFL++](https://github.com/AFLplusplus/AFLplusplus) | Apache-2.0; see `fuzzing` |
| Build cache | [ccache](https://ccache.dev/) | GPL-3.0; big CI win |
| ABI checking | [libabigail](https://sourceware.org/libabigail/) | Apache-2.0 w/ LLVM exception; `abidiff` between releases |
| Compiler explorer | [Compiler Explorer](https://godbolt.org/) | BSD-2; inspect codegen across compilers |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); uses clangd; stdio |
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |

No mature MCP server as of Nov 2026 for CMake, vcpkg, Conan, clang-tidy or sanitizers; run them via shell.

## Learning (books, courses, guides)
- *A Tour of C++*, 3rd ed. (Bjarne Stroustrup) — compact C++20 overview.
- *Effective Modern C++* (Scott Meyers) — C++11/14 move semantics, smart pointers, lambdas; still core.
- *C++ Software Design* (Klaus Iglberger) — value semantics and modern design patterns.
- *Professional CMake* (Craig Scott, paid) — the reference for modern CMake.
- [learncpp.com](https://www.learncpp.com/) — free, current tutorial from basics up.
- [CppCon talks](https://www.youtube.com/user/CppCon) — "Back to Basics" track for idioms.

## Quick references and cheat sheets
- [hackingcpp cheat sheets](https://hackingcpp.com/cpp/cheat_sheets.html) — containers, algorithms, ranges visual references.
- [clang-tidy checks list](https://clang.llvm.org/extra/clang-tidy/checks/list.html) — what each check does.

## Communities / where experts answer
- [Stack Overflow `c++` tag](https://stackoverflow.com/questions/tagged/c%2b%2b) — specific questions.
- [r/cpp](https://www.reddit.com/r/cpp/) and [C++ Slack (cpplang)](https://cppalliance.org/slack/) — news and expert discussion.
