---
name: build-systems
description: Build systems and build engineering across languages — modern CMake (targets, presets, toolchain files, install/export, FetchContent vs find_package), Meson, Make and Ninja, Bazel (Bzlmod) and Buck2, Gradle and Maven pointers, cross-compilation and sysroots, linkers (lld, mold, LTO, linker scripts basics), reproducible builds, compiler caching (ccache, sccache, remote cache), monorepo builds, Nix for hermetic dev environments, and devcontainers. Use when writing or fixing CMakeLists.txt, CMakePresets.json, meson.build, Makefiles, BUILD.bazel or MODULE.bazel, a cross toolchain file, slow or flaky builds, cache misses, link errors or slow links, non-reproducible binaries, choosing a build tool for a monorepo, or setting up flake.nix, devenv, or devcontainer.json. Mots-clés FR — système de build, compilation, compilation croisée, édition de liens, CMake, Makefile, build lent, build reproductible, cache de compilation, environnement de développement, chaîne d'outils, intégration continue
license: MIT
---

# Build Systems

Language-specific flags, warnings, and package managers live in `cpp-engineering`,
`c-programming`, `rust-engineering`, `java-engineering`, `kotlin-engineering`, `go-engineering`.
CI wiring and pipeline caching: `ci-cd-pipelines`. Firmware toolchains: `embedded-c-firmware`,
`embedded-linux`. This skill covers the build graph itself.

## Rules that apply to every build

1. **Out-of-source, one command from clean.** `git clone && <one command>` must build and test.
   Never commit build dirs; never require a manually exported env var.
2. **Declare every input.** A build step that reads a file, env var, tool, or network not
   declared in the graph is the root cause of most "works on my machine", stale incremental
   builds, and cache poisoning.
3. **Pin the toolchain** (compiler version, build tool version, lockfiles) and record it in the
   repo (presets, `.bazelversion`, `gradle/wrapper`, `flake.lock`, devcontainer image digest).
4. **Measure before optimizing.** Get a trace first: `ninja -C build -d stats` and
   `.ninja_log` (visualize with ninjatracing), `bazel --profile` + `bazel analyze-profile`,
   Gradle `--scan`/`--profile`, `cmake --profiling-format=google-trace`, Clang `-ftime-trace`.
5. **Clean-build test in CI** at least nightly; incremental-only CI hides missing deps.

## Choose the tool

| Situation | Default | Why / when not |
|---|---|---|
| C/C++ library or app, needs IDE + package-manager support | CMake + Ninja | Ubiquitous; vcpkg/Conan integrate. Meson if you control all consumers and want a cleaner DSL |
| C/C++ in Linux distro / GNOME / systemd ecosystem | Meson + Ninja | Native there; good cross files; built-in subprojects/wraps |
| Tiny project, single platform, or a task runner | Make (or `just` for tasks) | Fine below ~20 files; does not scale to header deps, multi-config, or Windows |
| Large polyglot monorepo, many teams, remote cache/exec needed | Bazel (Bzlmod) or Buck2 | High setup cost; only worth it when build time or correctness pain is real and someone owns it |
| JVM | Gradle (Kotlin DSL) or Maven | Maven for convention and simple builds; Gradle for custom logic, Android, Kotlin multiplatform |
| JS/TS monorepo | pnpm workspaces + Turborepo or Nx | Task-level caching; not a compiler-level build graph |
| Rust / Go | cargo / go build | Do not wrap in another system unless polyglot monorepo forces it |

Do not migrate build systems to fix a problem a cache, a missing dependency edge, or a split
target would fix. A migration plan needs a measured baseline and a parity check (same
artifacts, same tests, same flags).

## CMake (modern practice)

- `cmake_minimum_required(VERSION 3.25...4.5)` style range: floor = oldest CMake you support,
  max = newest you tested (sets policies to NEW up to it). CMake 4 removed compatibility with
  versions below 3.5 (error "Compatibility with CMake < 3.5 has been removed"); for third-party
  code you cannot fix, configure with `-DCMAKE_POLICY_VERSION_MINIMUM=3.5`, and plan for the
  floor rising to 3.10.
- **Targets, not variables.** `target_include_directories/compile_definitions/link_libraries`
  with `PRIVATE` (own use), `PUBLIC` (own + consumers), `INTERFACE` (consumers only). Never
  global `include_directories`, `link_libraries`, `add_definitions`, or edits to
  `CMAKE_CXX_FLAGS` in the project file (toolchain files and presets may set flags).
- Don't hardcode `-Wall`/`/W4` as raw strings for all compilers: use generator expressions
  `$<$<CXX_COMPILER_ID:MSVC>:/W4>` or a preset-provided warnings variable.
- Dependencies: `find_package(X CONFIG REQUIRED)` first; `FetchContent_Declare(... FIND_PACKAGE_ARGS)`
  (3.24+) to fall back to fetching; pin `GIT_TAG` to a commit hash or use `URL` + `URL_HASH`.
  Never `ExternalProject` for something consumed at configure time.
- Install and export: `install(TARGETS ... EXPORT XTargets)`, `install(EXPORT ... NAMESPACE X::)`,
  `configure_package_config_file` + `write_basic_package_version_file`; test with a
  separate consumer project that does `find_package(X)` against the install prefix.
- `CMAKE_EXPORT_COMPILE_COMMANDS=ON` for clangd and clang-tidy. Multi-config generators
  (Ninja Multi-Config, Visual Studio, Xcode) ignore `CMAKE_BUILD_TYPE`; use `--config`.
- File globbing (`file(GLOB)`) misses added files unless `CONFIGURE_DEPENDS`; prefer explicit
  source lists in libraries.

### Presets

Commit `CMakePresets.json` (project-owned: generator, toolchain, cache vars, binaryDir) and
gitignore `CMakeUserPresets.json` (per-developer). Use `configurePresets` with a hidden base
plus `inherits`, matching `buildPresets`/`testPresets`, and a `workflowPresets` entry so CI runs
`cmake --workflow --preset ci`. Pick the lowest schema `version` your minimum CMake supports
(3.25 = version 6 with workflows; 3.28 = version 8 with `$schema`); CMake 4.5 reads up to 13.
Set `"binaryDir": "${sourceDir}/build/${presetName}"`. Put `CMAKE_TOOLCHAIN_FILE` (vcpkg or
cross) in the preset, not in `CMakeLists.txt`.

## Meson, Make, Ninja

- Meson: `meson setup build --buildtype=debugoptimized`, `meson compile -C build`,
  `meson test -C build`; dependencies via `dependency('x')` with `wrap` fallback; cross via
  `--cross-file` (`[binaries]`, `[host_machine]`, `[properties] sys_root`). `meson.build` is
  not Turing-complete by design: if you need loops over generated lists, use a custom target.
- Make: auto header deps with `-MMD -MP` and `-include $(DEPS)`; `.DELETE_ON_ERROR:`;
  `.PHONY` for non-files; never recursive make for one project (it loses the global DAG);
  `$(MAKE) -j$(nproc)`; quote nothing with spaces (Make cannot handle spaces in paths).
- Ninja is a backend: generate it, never hand-write it. `ninja -t browse`, `-t query`,
  `-t missingdeps` (finds generated headers missing an order dependency).

## Bazel and Buck2

- Bazel 9 removed WORKSPACE entirely: dependencies go in `MODULE.bazel` (Bzlmod) from the
  Bazel Central Registry; rules must be explicitly `load()`ed (no autoloads). Pin with
  `.bazelversion` + Bazelisk; commit `MODULE.bazel.lock`.
- Hermeticity checks: `--incompatible_strict_action_env`, sandboxing on, no
  `local = True` without a reason, toolchains registered via `register_toolchains` instead of
  host compilers. `bazel aquery` shows the exact command lines and inputs of an action.
- Remote cache before remote execution: a shared cache (bazel-remote, BuildBuddy, EngFlow,
  NativeLink) gives most of the win; CI writes, developers read-only, to stop poisoning.
- Buck2 (Meta, Rust, Starlark, remote-execution-first): good for very large repos; smaller
  ecosystem than Bazel. Pick it only with a team ready to own prelude/toolchain config.

## JVM pointers

Gradle: always the wrapper (`./gradlew`) with `distributionSha256Sum`; Kotlin DSL; version
catalog `gradle/libs.versions.toml`; enable configuration cache and build cache; no logic in
`allprojects {}`, use convention plugins in `build-logic/`. Gradle 9 is current (check
current minimum JVM to run it). Maven: Maven Wrapper, enforcer plugin (`requireMavenVersion`,
`dependencyConvergence`), pin every plugin version; Maven 4 has been in release-candidate stage
(check current). Depth: `java-engineering`, `kotlin-engineering`.

## Cross-compilation

Vocabulary: build = where the compiler runs, host = where output runs (GNU/Meson), target =
what a compiler you build will emit. CMake calls host the "target system".

Toolchain file minimum (`cmake/aarch64-linux-gnu.cmake`):

```cmake
set(CMAKE_SYSTEM_NAME Linux)
set(CMAKE_SYSTEM_PROCESSOR aarch64)
set(CMAKE_SYSROOT /opt/sysroots/aarch64)
set(CMAKE_C_COMPILER aarch64-linux-gnu-gcc)
set(CMAKE_CXX_COMPILER aarch64-linux-gnu-g++)
set(CMAKE_FIND_ROOT_PATH_MODE_PROGRAM NEVER)   # run build-machine tools
set(CMAKE_FIND_ROOT_PATH_MODE_LIBRARY ONLY)    # link only sysroot libs
set(CMAKE_FIND_ROOT_PATH_MODE_INCLUDE ONLY)
set(CMAKE_FIND_ROOT_PATH_MODE_PACKAGE ONLY)
```

- Bare metal: `CMAKE_SYSTEM_NAME Generic` and
  `CMAKE_TRY_COMPILE_TARGET_TYPE STATIC_LIBRARY` (try_compile cannot link without a startup
  file). Clang cross: one compiler, `--target=aarch64-linux-gnu --sysroot=...`.
- Tools that must run during the build (code generators) must be built for the build machine:
  a separate host build or `CMAKE_CROSSCOMPILING_EMULATOR` (qemu-user) for tests.
- Sysroot sources: distro `debootstrap`/multiarch, Yocto/Buildroot SDK, or Zig `zig cc` as a
  drop-in cross C compiler with bundled libc headers.
- `pkg-config` leaks host libraries: set `PKG_CONFIG_SYSROOT_DIR` and `PKG_CONFIG_LIBDIR`.

## Linking

- Faster links: `lld` (portable, `-fuse-ld=lld`), `mold` (fastest on Linux, MIT since 2.0),
  or GNU `gold` (deprecated by binutils). In CMake 3.29+: `CMAKE_LINKER_TYPE=MOLD|LLD`.
- Static library order matters for GNU ld (dependents before dependencies); cycles need
  `--start-group ... --end-group`. lld and mold don't care, so a link that works with lld
  can fail with ld.
- `undefined reference` triage: `nm -C lib.a | grep sym` (exists?), C vs C++ mangling
  (`extern "C"`), ABI mismatch (`_GLIBCXX_USE_CXX11_ABI`, `-fPIC` missing in a static lib
  linked into a shared one), wrong order, or a symbol hidden by `-fvisibility=hidden`.
- LTO: `CMAKE_INTERPROCEDURAL_OPTIMIZATION ON` after `check_ipo_supported()`; ThinLTO
  (`-flto=thin`) for big codebases. All objects and static libs must use a compatible
  compiler for LTO.
- Linker scripts (embedded): `MEMORY` regions, `SECTIONS` placing `.text`/`.rodata` in flash,
  `.data` load address in flash and run address in RAM (`AT>`), `.bss` NOLOAD, `KEEP()` for
  vector tables, symbols for startup copy loops. Always emit a map file
  (`-Wl,-Map=app.map,--print-memory-usage`) and check section sizes in CI.
- Shared libraries: set SONAME and versioning; on Linux prefer `$ORIGIN`-relative RPATH for
  relocatable bundles; check with `readelf -d`, `ldd`, `otool -L` (macOS), `dumpbin /dependents`.

## Caching

| Cache | Use | Key settings |
|---|---|---|
| ccache | C/C++ local + CI | `CMAKE_<LANG>_COMPILER_LAUNCHER=ccache`; `ccache -s` hit rate; `base_dir` + `hash_dir=false` for path-independent hits; `sloppiness` only with understood trade-offs; remote backend via `remote_storage` (HTTP/Redis) |
| sccache | C/C++, Rust, CUDA; cloud backends | `RUSTC_WRAPPER=sccache`; S3/GCS/Azure/Redis/WebDAV storage; `sccache --show-stats` |
| Bazel/Buck2 remote cache | Action-level, cross-language | Read-only for developers; CI populates |
| Gradle build cache | Task outputs | `org.gradle.caching=true`; remote node optional |

Cache misses checklist: absolute paths in flags (`-ffile-prefix-map`), `__DATE__`/`__TIME__`,
timestamps in generated headers, different compiler path or version, `-g` differences, PCH,
env vars in the key. Never cache incremental artifacts across differing toolchains.

## Reproducible builds

Same source + same toolchain → bit-identical output. Set `SOURCE_DATE_EPOCH` (from the last
commit time), `-ffile-prefix-map=$PWD=.`, sorted inputs (no unsorted globs or `readdir`
order), deterministic archives (`ar D`, `tar --sort=name --mtime=@$SOURCE_DATE_EPOCH --owner=0
--group=0 --numeric-owner`), no embedded hostnames/usernames/build IDs from random seeds. Verify
by building twice in different directories and comparing with `diffoscope`. Publish SBOM and
provenance per `release-and-dependencies`.

## Monorepos

- Graph-aware "affected" builds: only build/test targets downstream of changed files (Bazel
  `rdeps`, Nx/Turborepo affected, Gradle configuration on demand). Fall back to full build when
  build config itself changes.
- Enforce module boundaries (Bazel `visibility`, Gradle module deps, Nx tags) or the monorepo
  becomes one big ball of mud.
- One version policy for third-party deps per repo; conflicts are the real monorepo cost.

## Hermetic dev environments

- **Nix**: flakes remain an experimental feature (enable `nix-command flakes`) but are the
  de facto standard; commit `flake.lock`. A `devShells.default` with `pkgs.mkShell
  { packages = [...]; }` plus direnv `use flake` gives per-project toolchains. devenv and Flox
  are friendlier layers. Determinate Systems' installer is the common way to install on
  macOS/Linux/WSL. Nix pins the toolchain, not the build graph: keep CMake/Cargo inside it.
- **Devcontainers**: `.devcontainer/devcontainer.json` (spec at containers.dev) with an image
  pinned by digest or a Dockerfile, `features` for tools, `postCreateCommand` for setup;
  works in VS Code, JetBrains, Codespaces, and the `devcontainer` CLI (use the CLI in CI so dev
  and CI share one environment). Bind-mounting the source from Windows into a Linux container
  is slow: clone inside WSL2 or a named volume. Editor side: `vscode-and-zed`.
- Choose: Nix when you need exact cross-platform toolchain pins without containers;
  devcontainer when the team already lives in Docker/Codespaces; both is fine (Nix inside the
  container image).

## Traps

| Symptom | Likely cause | Fix |
|---|---|---|
| Incremental build uses stale generated header | Missing dependency edge on the generator | Declare outputs/`add_custom_command(OUTPUT ...)` + `DEPENDS`; `ninja -t missingdeps` |
| Works with `-j1`, fails with `-j` | Undeclared ordering dependency | Add the edge; never "fix" with `-j1` |
| CMake picks host library while cross-compiling | `CMAKE_FIND_ROOT_PATH_MODE_*` not set, pkg-config leak | Toolchain file modes above; sysroot pkg-config vars |
| ccache hit rate near 0 in CI | Absolute paths differ per runner, timestamps | `base_dir`, `-ffile-prefix-map`, stable checkout path |
| Release binary differs between two CI runs | Timestamps, paths, ordering | Reproducible-builds checklist, `diffoscope` |
| Bazel cache poisoned by one dev machine | Developers allowed to write to remote cache | CI-only writes; `--remote_upload_local_results=false` for devs |
| Link takes minutes | GNU ld/BFD on a big binary, full debug info | mold or lld, `-gsplit-dwarf`, ThinLTO only in release |
| FetchContent re-downloads every configure | Unpinned tag or `FETCHCONTENT_UPDATES_DISCONNECTED` off | Pin hash; `FETCHCONTENT_BASE_DIR` cached in CI |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- A clean clone builds and tests with one documented command (preset, workflow, or wrapper) on
  every supported platform, and CI runs the same command.
- Toolchain and dependency versions are pinned in committed files (presets/toolchain file,
  lockfiles, `.bazelversion`, `flake.lock`, image digest).
- `-j$(nproc)` and clean builds pass; the dependency check (`ninja -t missingdeps` or
  equivalent) is clean.
- Cache hit rate on a no-change rebuild is reported (for example `ccache -s` above 90%) when
  caching was in scope.
- For release artifacts: two builds in different directories are bit-identical, or each
  remaining difference is explained.
