---
name: cpp-engineering
description: Modern, production C++ — C++20/23 (and checking C++26 status), CMake with vcpkg or Conan, RAII and the rule of zero, smart pointers and ownership, ranges, std::expected and error handling, modules status, C++ Core Guidelines, clang-tidy, sanitizers, GoogleTest or Catch2, undefined-behavior traps, and ABI stability. Use when writing, reviewing, building, or debugging C++ code, setting up a C++ project, dependencies or CI, modernizing legacy C++, or designing a C++ library API. For microcontroller firmware use embedded-c-firmware; for plain C use c-programming. Also for dangling references, string_view or iterator invalidation after vector reallocation, and object lifetime bugs. Mots-clés FR — programmation en C++, langage C++, C++ moderne, pointeurs intelligents, gestion mémoire, comportement indéfini, compilation C++, bibliothèque C++, tests unitaires C++, modernisation de code C++, débogage, pointeur pendant, référence invalide, réallocation de vecteur, durée de vie des objets
license: MIT
---

# C++ Engineering

Follow the repo's existing standard, build, package manager and style first; for new projects
use the defaults below.

## Project setup

```bash
# CMake + Ninja + vcpkg manifest mode (vcpkg.json lists deps, builtin-baseline pins them)
cmake --preset debug          # CMakePresets.json sets toolchain, generator, cache vars
cmake --build --preset debug && ctest --preset debug --output-on-failure
# Conan 2 alternative
conan install . --build=missing -s build_type=Debug && cmake --preset conan-debug
```

- `set(CMAKE_CXX_STANDARD 20)` (or 23) + `CMAKE_CXX_STANDARD_REQUIRED ON` +
  `CMAKE_CXX_EXTENSIONS OFF`. GCC 16 defaults to `gnu++20`. C++23 is the latest published
  ISO standard; C++26 (reflection, contracts, `std::execution`, hardened library) is
  technically complete but its ISO approval was still pending in late 2026: check current status
  and compiler support (cppreference compiler-support page) before relying on it.
- Commit `CMakePresets.json`, `vcpkg.json` (or `conanfile.py` + lockfile), `.clang-format`,
  `.clang-tidy`. Export `compile_commands.json` for clangd and clang-tidy.
- Modern target-based CMake: `target_link_libraries(app PRIVATE fmt::fmt)`; never
  `include_directories`/`link_libraries` globals. Use `FetchContent` only for small, header-only or test deps.
- Modules: CMake 3.28+ builds named modules with Ninja on Clang/MSVC/GCC 14+; `import std` is
  still experimental in CMake. Use modules in new self-contained code only if every target
  toolchain supports them; headers remain the portable default.

## Idioms (Core Guidelines)

- **RAII and the rule of zero**: members that manage themselves (`std::vector`, `std::string`,
  `std::unique_ptr`) so the class declares no destructor or copy/move. If you write one of the
  five, write or `=default`/`=delete` all five.
- Ownership: `std::unique_ptr` by default (`std::make_unique`); `std::shared_ptr` only for real
  shared lifetime; raw `T*`/`T&` mean non-owning; `std::span`/`std::string_view` for borrowed ranges.
- Values over pointers; pass cheap types by value, others by `const&`, sinks by value + `std::move`.
- `const`/`constexpr`/`consteval` by default; `enum class`; `[[nodiscard]]` on results;
  `explicit` single-argument constructors; `override` on every override.
- Ranges and views (`std::views::filter`, `transform`, `std::ranges::sort`), `std::format`/`std::print` (C++23),
  concepts instead of SFINAE, structured bindings, designated initializers.
- Prefer `std::variant`/`std::optional` to inheritance hierarchies for closed sets.

## Correctness traps

| Trap | Fix |
|---|---|
| Dangling `string_view`/`span`/reference to a temporary or a reallocated vector | Own the data, or ensure the source outlives the view; `-Wdangling*`, ASan |
| Iterator invalidation (`push_back`/`erase` while iterating) | `std::erase_if` (C++20); index loops; reserve first |
| Use after move | Treat moved-from as unspecified; reassign before reuse; clang-tidy `bugprone-use-after-move` |
| Signed overflow, shifts, `INT_MIN / -1` | Check before; unsigned or `std::in_range`/`std::cmp_less` for comparisons |
| Narrowing and mixed signed/unsigned | Brace init `T{x}`; `-Wconversion -Wsign-conversion`; `std::ssize` |
| Uninitialized members/locals | Default member initializers; `-Wuninitialized`, MSan |
| Object slicing; deleting via base pointer without virtual dtor | Pass polymorphic types by reference/pointer; `virtual ~Base() = default;` |
| Static init order across TUs | Function-local static or `constinit` |
| Exceptions escaping destructors or `noexcept` move ctors | Destructors never throw; mark moves `noexcept` so containers use them |
| `shared_ptr` cycles; `shared_from_this` before ownership exists | `weak_ptr` for back-edges; create via `make_shared` first |
| Lambda capturing `this`/locals by reference outliving scope | Capture by value or `[self = shared_from_this()]`; avoid `[&]` in async |
| Data races (incl. `shared_ptr` pointee) | `std::mutex` + `std::scoped_lock`, `std::atomic`, `std::jthread`; TSan |
| Type punning via `reinterpret_cast` | `std::bit_cast` or `memcpy`; `std::start_lifetime_as` (C++23, check support) |
| `operator[]` out of bounds | `.at()` at trust boundaries; enable library hardening (`-D_GLIBCXX_ASSERTIONS`, libc++ `_LIBCPP_HARDENING_MODE`) |

## Errors and logging

- Choose one model per layer and document it: exceptions for unrecoverable or rare failures in
  application code; `std::expected<T, E>` (C++23) for expected failures and hot paths;
  error codes at C/ABI boundaries. Never let exceptions cross a C ABI or thread boundary
  (catch and convert; `std::exception_ptr` across threads).
- `-fno-exceptions` codebases (games, embedded, Google style): `std::expected` or
  `tl::expected`, and check every result.
- Logging: spdlog (or the house logger) configured in `main`; libraries accept a logger or callback.

## Build quality gates

| Layer | Setting |
|---|---|
| Warnings | GCC/Clang `-Wall -Wextra -Wpedantic -Wshadow -Wconversion -Wsign-conversion -Wnon-virtual-dtor -Wold-style-cast -Woverloaded-virtual -Wnull-dereference`; MSVC `/W4 /permissive-`; `-Werror` in CI |
| Sanitizers | `-fsanitize=address,undefined` test build; separate TSan build; MSan (Clang) if all deps are rebuilt |
| Static | `clang-tidy -p build` with `bugprone-*,cppcoreguidelines-*,modernize-*,performance-*,clang-analyzer-*`; cppcheck optional |
| Hardening | Same release flags as `c-programming`, plus standard-library hardening mode |
| Format | `clang-format --dry-run -Werror` |

## Testing

GoogleTest + GoogleMock (most common, `gtest_discover_tests`), or Catch2 v3 (BDD sections,
`catch_discover_tests`); doctest for header-only speed. Benchmarks: Google Benchmark or nanobench.
Fuzz untrusted-input code with libFuzzer (`-fsanitize=fuzzer,address`): `fuzzing`. Coverage via
gcovr or llvm-cov. Strategy: `testing-strategy`.

## Concurrency and performance

- `std::jthread` + `std::stop_token`, `std::scoped_lock` for multiple mutexes, `std::atomic`
  with default `seq_cst` until profiled; executors/coroutine libraries (Asio, `std::execution`
  when available) for async. Design: `concurrency-programming`.
- Measure first (`perf`, VTune, Tracy, Google Benchmark): `performance-optimization`.
  Reserve containers, avoid `std::function`/`shared_ptr` in hot loops, prefer contiguous data,
  LTO and PGO for release.

## ABI and interop

- ABI breaks on: changing class layout, virtual function order, inline function bodies,
  template definitions, `std::` types across compilers or standard-library versions, and mixing
  `_GLIBCXX_USE_CXX11_ABI` values. Stable library APIs: pimpl, versioned inline namespaces,
  or a C API (`extern "C"`) with opaque handles; check with abi-compliance-checker / libabigail.
- MSVC: never mix Debug/Release runtimes or `/MD` and `/MT` across DLLs.
- Bindings: pybind11/nanobind (Python), cxx/autocxx (Rust), JNI (Java), C API for everything else.

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

Build graph depth (presets, toolchain files, cross-compiling, linkers, ccache/sccache, reproducible builds): see `build-systems`.
For engines, game loops, and shipping games, see `game-development`; for Qt and Dear ImGui GUI apps, see `desktop-gui-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Configures and builds from a clean checkout with the committed presets and lockfile on every
  supported compiler, warnings clean with `-Werror` in CI.
- clang-tidy and clang-format checks pass; no new owning raw `new`/`delete`.
- Tests pass under ASan+UBSan, threaded code under TSan; fuzzers for parsers run in CI.
- Public library headers reviewed for ABI impact when the library is shipped as a binary.
