# Zig Engineering: ecosystem by domain

The Zig ecosystem is young and every package pins a Zig version: before adding one, check its
`build.zig.zon` `minimum_zig_version` (or README) against yours, and its last commit. Many
projects are moving from GitHub to Codeberg; follow the README's "moved" note. The standard
library covers more than in most languages (HTTP, JSON, crypto, compression), so try it first.
Add packages with `zig fetch --save URL`. Checked Nov 2026.

## Contents
- [Web backend](#web-backend)
- [CLI/TUI](#clitui)
- [GUI desktop](#gui-desktop)
- [Graphics/rendering and games](#graphicsrendering-and-games)
- [Simulation, data science, AI/ML](#simulation-data-science-aiml)
- [Networking and serialization](#networking-and-serialization)
- [Cybersecurity and cryptography](#cybersecurity-and-cryptography)
- [Databases](#databases)
- [Concurrency and async I/O](#concurrency-and-async-io)
- [Embedded/systems](#embeddedsystems)
- [Interop/FFI and C libraries](#interopffi-and-c-libraries)

## Web backend
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP server | [http.zig](https://github.com/karlseguin/http.zig) | `std.http.Server` (std, low level) | MIT; most used, active, router + middleware |
| Full-stack framework | [Jetzig](https://github.com/jetzig-framework/jetzig) | [Tokamak](https://github.com/cztomsik/tokamak) (DI-style server framework) | MIT; both young; Jetzig has templating, jobs, mail |
| WebSocket server/client | [websocket.zig](https://github.com/karlseguin/websocket.zig) | — | MIT; same author as http.zig |

For a production web service with a large team, Go or Rust is the safer choice; use Zig where
its low-level control is the point. (zap, once popular, is archived.)

## CLI/TUI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Argument parsing | [zig-clap](https://github.com/Hejsil/zig-clap) | `init.minimal.args` by hand for tiny tools | MIT; comptime-parsed help text |
| TUI | [libvaxis](https://github.com/rockorager/libvaxis) | — | MIT; modern terminal features, widgets, used by real apps |
| Config/app dirs | [known-folders](https://github.com/ziglibs/known-folders) | — | MIT; XDG and platform dirs |

## GUI desktop
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Immediate-mode GUI | [DVUI](https://github.com/david-vanderson/dvui) | [zgui](https://github.com/zig-gamedev/zgui) (Dear ImGui bindings) | MIT; pure Zig, SDL/raylib/web backends |
| Native widgets | [Capy](https://github.com/capy-ui/capy) | GTK or Win32 via C interop | MPL-2.0; slow-moving, check Zig version support |

For shipping consumer desktop apps, Zig GUI options are immature; consider Tauri/Slint (Rust)
or Qt (C++) and call Zig through the C ABI.

## Graphics/rendering and games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| 2D/3D games, quick start | [raylib-zig](https://github.com/raylib-zig/raylib-zig) | [sokol-zig](https://github.com/floooh/sokol-zig) (thin cross-platform gfx/app/audio) | MIT / Zlib; the old Not-Nik repo is archived, use this org |
| Game libraries set | [zig-gamedev](https://github.com/zig-gamedev/zig-gamedev) | zmath, zgui, zphysics as separate repos | MIT; math, physics, audio, ImGui bindings |
| Engine | [Mach](https://github.com/hexops/mach) | — | MIT/Apache-2.0; pins nominated Zig dev versions, expect churn |
| Images | [zigimg](https://github.com/zigimg/zigimg) | stb_image via C interop | MIT; read/write common formats |

## Simulation, data science, AI/ML
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Model inference | [ZML](https://github.com/zml/zml) | ONNX Runtime / llama.cpp via C API | Apache-2.0; Zig + MLIR/XLA, targets multiple accelerators |
| Linear algebra, SIMD | `@Vector` builtin + std.math | BLAS/LAPACK via C interop | Native SIMD vectors are a language feature |

Dataframes, plotting, scientific stacks and training frameworks do not exist in mature form;
use Python, Julia, or Rust (Polars) and call Zig kernels through the C ABI if needed.

## Networking and serialization
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client | `std.http.Client` | libcurl via C interop | std; TLS 1.2/1.3 built in; takes `Io` since 0.16 |
| Sockets, DNS | `std.Io.net` | [libxev](https://github.com/mitchellh/libxev) loop | std is the default since 0.16's I/O interface |
| JSON | `std.json` | — | std; parse into typed structs, `parseFromSlice` with an allocator |
| Config / data files | ZON (`std.zon`) | YAML/TOML packages (check maintenance) | std; Zig Object Notation, used by build.zig.zon |
| Compression | `std.compress` (flate, gzip, zstd, xz) | zlib via allyourcodebase | std |

## Cybersecurity and cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Hashes, AEAD, signatures, KDFs | `std.crypto` | [libsodium](https://github.com/jedisct1/libsodium) (ships a build.zig) | std; broad modern set (ChaCha20-Poly1305, AES-GCM, Ed25519, X25519, Argon2, ML-KEM); use high-level APIs, constant-time compare via `std.crypto.timing_safe` |
| Passwords | `std.crypto.pwhash` (argon2, bcrypt, scrypt) | libsodium | std |
| TLS | `std.crypto.tls` (client) | OpenSSL/BoringSSL via C | Server-side TLS: terminate at a proxy |

The std crypto has had no formal third-party audit; for regulated work prefer libsodium or
a FIPS-validated C library. See `secure-code-review`.

## Databases
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| PostgreSQL | [pg.zig](https://github.com/karlseguin/pg.zig) | libpq via C interop | MIT; native protocol, pooling |
| SQLite | [zig-sqlite](https://github.com/vrischmann/zig-sqlite) | SQLite amalgamation via C directly | MIT; comptime-checked statements |

No ORM ecosystem; write SQL (see `databases-sql`).

## Concurrency and async I/O
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Tasks, groups, cancellation | `std.Io` (`io.async`, `std.Io.Group`, `Io.Queue`) | `std.Thread` + `std.Thread.Mutex` | std since 0.16; `Io.Threaded` is the stable implementation, `Io.Evented` is experimental |
| Event loop (io_uring, kqueue, IOCP) | [libxev](https://github.com/mitchellh/libxev) | `Io.Evented` when stable | MIT; used by Ghostty; predates std.Io |

## Embedded/systems
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Microcontrollers (RP2040/RP2350, STM32, nRF, ESP) | [MicroZig](https://github.com/ZigEmbeddedGroup/microzig) | Bare `-target thumb-freestanding` + linker script | Zlib; HALs and board support; coverage varies by chip |
| WebAssembly | `-target wasm32-wasi` / `wasm32-freestanding` | — | Built in; small binaries with `-Doptimize=small` |

See `embedded-c-firmware` for hardware bring-up practice.

## Interop/FFI and C libraries
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Import C headers | [translate-c](https://codeberg.org/ziglang/translate-c) package | `zig translate-c` CLI for a one-off look | MIT; official, replaces `@cImport` (removed 0.17) |
| Build C/C++ deps with zig build | [All Your Codebase](https://github.com/allyourcodebase) packages | Add C sources to a module with `addCSourceFiles` | Reproducible, cross-compiles with your target |
| Cross-compile C/C++ projects | `zig cc` / `zig c++` | — | Drop-in clang; bundled libc for many targets |
| Called from Python, Node, Go, Rust | `export fn` + C header | — | Use the C ABI; no Zig-specific binding generators worth defaulting to |
