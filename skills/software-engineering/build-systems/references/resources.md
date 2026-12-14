# Build Systems: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CMake documentation](https://cmake.org/cmake/help/latest/) — reference; see [cmake-presets(7)](https://cmake.org/cmake/help/latest/manual/cmake-presets.7.html) and [cmake-toolchains(7)](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html).
- [Meson manual](https://mesonbuild.com/) — incl. cross-compilation and wrap dependency system.
- [GNU Make manual](https://www.gnu.org/software/make/manual/) — automatic variables, pattern rules, `.DELETE_ON_ERROR`.
- [Ninja manual](https://ninja-build.org/manual.html) — `-t` tools, `-d stats`, depfiles.
- [Bazel docs](https://bazel.build/docs) and [Bzlmod migration](https://bazel.build/external/migration) — WORKSPACE removed in Bazel 9.
- [Buck2 docs](https://buck2.build/) — concepts, prelude, remote execution.
- [Gradle user manual](https://docs.gradle.org/current/userguide/userguide.html) and [Apache Maven](https://maven.apache.org/) — JVM builds.
- [Reproducible Builds](https://reproducible-builds.org/) — `SOURCE_DATE_EPOCH` spec and practices.
- [Development Containers specification](https://containers.dev/) — devcontainer.json reference and features.
- [Nix reference manual](https://nix.dev/manual/nix/stable/) and [nix.dev](https://nix.dev/) — flakes (experimental), dev shells.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| C/C++ build generator | [CMake](https://github.com/Kitware/CMake) | BSD-3; 4.5.x current (Nov 2026) |
| Build backend | [Ninja](https://github.com/ninja-build/ninja) | Apache-2.0; fast, `-t missingdeps` |
| Alternative generator | [Meson](https://github.com/mesonbuild/meson) | Apache-2.0; clean cross files |
| Monorepo build | [Bazel](https://github.com/bazelbuild/bazel) + [Bazelisk](https://github.com/bazelbuild/bazelisk) | Apache-2.0; 9.x, Bzlmod only |
| Monorepo build | [Buck2](https://github.com/facebook/buck2) | Apache-2.0 / MIT; remote-execution-first |
| Compiler cache | [ccache](https://github.com/ccache/ccache) | GPL-3.0; remote storage backends |
| Compiler cache (Rust, cloud) | [sccache](https://github.com/mozilla/sccache) | Apache-2.0; S3/GCS/Redis backends |
| Fast linker | [mold](https://github.com/rui314/mold) / [lld](https://lld.llvm.org/) | MIT / Apache-2.0 w/ LLVM exception |
| Bazel remote cache | [bazel-remote](https://github.com/buchgr/bazel-remote) | Apache-2.0; self-hosted HTTP/gRPC cache |
| Reproducibility diff | [diffoscope](https://diffoscope.org/) | GPL-3.0; explains binary differences |
| Ninja trace view | [ninjatracing](https://github.com/nico/ninjatracing) | Apache-2.0; `.ninja_log` to Chrome trace |
| Hermetic env | [Nix installer (Determinate)](https://github.com/DeterminateSystems/nix-installer) / [devenv](https://devenv.sh/) | LGPL-2.1 / Apache-2.0 |
| Devcontainer CLI | [devcontainers/cli](https://github.com/devcontainers/cli) | MIT; same env in CI |
| JS monorepo tasks | [Turborepo](https://turborepo.com/) / [Nx](https://nx.dev/) | MIT; task caching, affected graph |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for CMake, Meson, Bazel or ccache; run the CLIs via shell (`cmake --workflow`, `bazel aquery`, `ccache -s`).

## Learning (books, courses, guides)
- [Professional CMake, Craig Scott](https://crascit.com/professional-cmake/) (paid) — the reference book by a CMake co-maintainer.
- [An Introduction to Modern CMake](https://cliutils.gitlab.io/modern-cmake/) — free online guide.
- [Bazel tutorials](https://bazel.build/start) — official getting-started per language.
- [Zero to Nix](https://zero-to-nix.com/) — free introduction to flakes and dev shells.

## Quick references
- [CMake generator expressions](https://cmake.org/cmake/help/latest/manual/cmake-generator-expressions.7.html) — `$<...>` syntax.
- [GCC link options](https://gcc.gnu.org/onlinedocs/gcc/Link-Options.html) and [GNU ld scripts](https://sourceware.org/binutils/docs/ld/Scripts.html) — MEMORY/SECTIONS reference.

## Communities / where experts answer
- [CMake Discourse](https://discourse.cmake.org/) — maintainers answer.
- [NixOS Discourse](https://discourse.nixos.org/) — Nix and flakes questions.
- [Bazel GitHub Discussions](https://github.com/bazelbuild/bazel/discussions) — rules and Bzlmod help ([other channels](https://bazel.build/help)).
