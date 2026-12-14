# Rust Engineering: ecosystem by domain

Defaults are the crates most production Rust uses today. Before adding one, check crates.io
for recent releases and `cargo deny check` for license and advisory issues; prefer fewer
dependencies with features trimmed (`default-features = false`). Licenses are MIT/Apache-2.0
unless noted. Checked Nov 2026.

## Contents
- [Web backend](#web-backend)
- [Web frontend and WebAssembly](#web-frontend-and-webassembly)
- [Concurrency/async](#concurrencyasync)
- [CLI/TUI](#clitui)
- [GUI desktop and mobile](#gui-desktop-and-mobile)
- [Graphics/rendering and games](#graphicsrendering-and-games)
- [Audio/media](#audiomedia)
- [Simulation and scientific computing](#simulation-and-scientific-computing)
- [Data science and dataframes](#data-science-and-dataframes)
- [AI/ML and LLM clients](#aiml-and-llm-clients)
- [Networking and communication](#networking-and-communication)
- [Serialization](#serialization)
- [Cybersecurity and cryptography](#cybersecurity-and-cryptography)
- [Databases/ORM](#databasesorm)
- [Observability](#observability)
- [Testing](#testing)
- [Embedded/systems](#embeddedsystems)
- [Interop/FFI](#interopffi)

## Web backend
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP API server | [axum](https://github.com/tokio-rs/axum) | [actix-web](https://github.com/actix/actix-web) | MIT; Tokio team, tower middleware ecosystem; actix is fast and mature with its own runtime model |
| Middleware (timeouts, CORS, tracing, compression) | tower / tower-http | actix middleware | Shared by axum, tonic, hyper |
| Low-level HTTP | [hyper](https://github.com/hyperium/hyper) | — | MIT; what axum and reqwest are built on |
| Proxy / load balancer framework | [Pingora](https://github.com/cloudflare/pingora) | — | Apache-2.0; Cloudflare, programmable proxies |
| GraphQL | [async-graphql](https://github.com/async-graphql/async-graphql) | juniper | Integrates with axum/actix |

## Web frontend and WebAssembly
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Full-stack reactive web | [Leptos](https://github.com/leptos-rs/leptos) | [Dioxus](https://github.com/DioxusLabs/dioxus) (web + desktop + mobile) | MIT; fine-grained reactivity, SSR |
| JS bindings for wasm | [wasm-bindgen](https://github.com/wasm-bindgen/wasm-bindgen) | — | Moved from the archived rustwasm org; plus `web-sys`/`js-sys` |
| Run wasm modules | [Wasmtime](https://github.com/bytecodealliance/wasmtime) | wasmer | Apache-2.0 WITH LLVM-exception; Bytecode Alliance, WASI/components |

For most product frontends TypeScript is still the pragmatic choice (see `frontend-engineering`).

## Concurrency/async
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Async runtime | [Tokio](https://github.com/tokio-rs/tokio) | [smol](https://github.com/smol-rs/smol) (small) | MIT; de facto standard, most async crates assume it |
| Future combinators, streams | [futures](https://github.com/rust-lang/futures-rs) | tokio-stream | `buffer_unordered`, `join_all`, `Stream` |
| Data parallelism | [Rayon](https://github.com/rayon-rs/rayon) | std::thread::scope | `par_iter()`; CPU-bound work, never inside async tasks |
| Channels | tokio::sync / std::sync::mpsc | crossbeam-channel, flume | crossbeam for sync multi-consumer |
| Concurrency model checking | [loom](https://github.com/tokio-rs/loom) | — | Exhaustive interleavings for lock-free code |
| Runtime introspection | [tokio-console](https://github.com/tokio-rs/console) | — | Find stuck/slow tasks |

## CLI/TUI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Argument parsing | [clap](https://github.com/clap-rs/clap) (derive) | argh, lexopt (minimal) | Completions, help, env vars |
| TUI | [Ratatui](https://github.com/ratatui/ratatui) | [cursive](https://github.com/gyscos/cursive) | MIT; immediate-mode widgets on crossterm |
| Progress bars | [indicatif](https://github.com/console-rs/indicatif) | — | Pairs with `console` |
| Errors for humans | anyhow + `color-eyre` / miette | — | Pretty diagnostics with source spans (miette) |

## GUI desktop and mobile
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Desktop app with web UI | [Tauri](https://github.com/tauri-apps/tauri) | — | MIT/Apache-2.0; system webview, small binaries, mobile targets too |
| Native-rendered declarative UI | [Slint](https://github.com/slint-ui/slint) | [iced](https://github.com/iced-rs/iced) (Elm-style) | Slint: GPLv3, royalty-free, or paid commercial; also embedded MCUs |
| Immediate-mode tools, debug UIs | [egui](https://github.com/emilk/egui) | — | Easy, great for tools and game overlays |
| React-like, multi-platform | [Dioxus](https://github.com/DioxusLabs/dioxus) | [Xilem](https://github.com/linebender/xilem) (experimental) | Web, desktop, mobile from one codebase |
| GTK | [gtk4-rs](https://github.com/gtk-rs/gtk4-rs) | — | Linux-native look |
| Windowing only | [winit](https://github.com/rust-windowing/winit) | SDL2 bindings | Base for wgpu/egui apps |

## Graphics/rendering and games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| GPU API (Vulkan/Metal/DX12/WebGPU) | [wgpu](https://github.com/gfx-rs/wgpu) | ash (raw Vulkan) | MIT/Apache-2.0; also powers Firefox WebGPU |
| Game engine | [Bevy](https://github.com/bevyengine/bevy) | macroquad (simple 2D), Fyrox | ECS, breaking release every few months; pin the version |
| Images | [image](https://github.com/image-rs/image) | — | Decode/encode common formats |
| Visualization of robotics / multimodal data | [Rerun](https://github.com/rerun-io/rerun) | — | Logging SDK + viewer |

## Audio/media
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Audio I/O | [cpal](https://github.com/RustAudio/cpal) | — | Low-level, cross-platform |
| Playback | [rodio](https://github.com/RustAudio/rodio) | kira (games) | Built on cpal |
| Video | ffmpeg via `ffmpeg-next` bindings | GStreamer bindings | No mature pure-Rust codec stack for general video |

## Simulation and scientific computing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| N-dimensional arrays | [ndarray](https://github.com/rust-ndarray/ndarray) | — | NumPy-like; BLAS optional |
| Linear algebra (small/fixed, geometry) | [nalgebra](https://github.com/dimforge/nalgebra) | glam (graphics math, fast) | Apache-2.0; Dimforge also does rapier physics |
| Dense linear algebra (large, fast) | [faer](https://github.com/sarah-quinones/faer-rs) | ndarray-linalg (LAPACK) | Pure Rust, competitive with MKL/OpenBLAS |
| Statistics, distributions | [statrs](https://github.com/statrs-dev/statrs) | [rand](https://github.com/rust-random/rand) + rand_distr | statrs for PDFs/CDFs, rand for sampling |

## Data science and dataframes
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Dataframes | [Polars](https://github.com/pola-rs/polars) | — | MIT; lazy, multi-threaded, Arrow-based |
| Columnar memory, Parquet | [arrow-rs](https://github.com/apache/arrow-rs) (`arrow`, `parquet`) | — | Apache-2.0; Apache project |
| SQL query engine | [DataFusion](https://github.com/apache/datafusion) | DuckDB via `duckdb` crate | Apache-2.0; embed SQL over Arrow/Parquet |
| CSV | [csv](https://github.com/BurntSushi/rust-csv) | — | Unlicense/MIT; serde integration |

## AI/ML and LLM clients
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Run ONNX models | [ort](https://github.com/pykeio/ort) | tract (pure Rust) | ONNX Runtime bindings; production inference |
| Native inference (LLMs, vision) | [Candle](https://github.com/huggingface/candle) | — | Hugging Face; CPU/CUDA/Metal |
| Training and inference framework | [Burn](https://github.com/tracel-ai/burn) | tch (libtorch bindings) | Backends: wgpu, CUDA, ndarray, LibTorch |
| LLM API clients | Provider's official SDK if one exists, else reqwest + serde | — | Check the provider's docs (see `llm-application-development`) |

Training research belongs in Python; use Rust for serving and embedding models.

## Networking and communication
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client | [reqwest](https://github.com/seanmonstar/reqwest) | [ureq](https://github.com/algesten/ureq) (blocking, small) | Async, rustls or native TLS, JSON |
| gRPC | [tonic](https://github.com/hyperium/tonic) | — | MIT; with [prost](https://github.com/tokio-rs/prost) for protobuf |
| QUIC / HTTP/3 | [quinn](https://github.com/quinn-rs/quinn) | quiche (Cloudflare) | Pure Rust QUIC |
| WebSocket | [tokio-tungstenite](https://github.com/snapview/tokio-tungstenite) | axum's built-in ws | — |
| MQTT | [rumqttc](https://github.com/bytebeamio/rumqtt) | — | Apache-2.0; client in the rumqtt repo |
| DNS | [Hickory DNS](https://github.com/hickory-dns/hickory-dns) | — | Resolver, client, server |
| Non-blocking I/O primitives | [mio](https://github.com/tokio-rs/mio) | — | Under Tokio; use directly only for custom loops |

## Serialization
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Framework | [serde](https://github.com/serde-rs/serde) | — | Universal derive; every format crate builds on it |
| JSON | [serde_json](https://github.com/serde-rs/json) | simd-json (speed) | — |
| Compact binary (embedded, wire) | [postcard](https://github.com/jamesmunns/postcard) | [rmp-serde](https://github.com/3Hren/msgpack-rust) (MessagePack), CBOR (ciborium) | bincode is archived; do not start new code on it |
| Schemas across languages | protobuf (prost), FlatBuffers, Cap'n Proto | — | Pick when other languages read the data |

## Cybersecurity and cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| TLS | [rustls](https://github.com/rustls/rustls) | native-tls / openssl crates | Memory-safe, audited, aws-lc-rs or ring backend |
| Primitives (AEAD, hashes, signatures) | [RustCrypto](https://github.com/RustCrypto) crates (`aes-gcm`, `chacha20poly1305`, `sha2`, `ed25519-dalek`) | [ring](https://github.com/briansmith/ring), aws-lc-rs (FIPS option) | Pick one family per project; use AEADs, never raw block modes |
| Curve25519 | [curve25519-dalek](https://github.com/dalek-cryptography/curve25519-dalek) | — | Ed25519/X25519 |
| Password hashing | `argon2` (RustCrypto) | — | Argon2id with library defaults |
| Secrets in memory | `zeroize`, `secrecy` | — | Wipe keys on drop |
| Advisory scanning | [RustSec](https://github.com/rustsec/rustsec) (`cargo audit`) | cargo-deny | — |

See `secure-code-review` before shipping custom protocols.

## Databases/ORM
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| SQL with compile-time checked queries | [sqlx](https://github.com/launchbadge/sqlx) | — | Async; Postgres, MySQL, SQLite; offline mode for CI |
| ORM, sync, strongly typed | [Diesel](https://github.com/diesel-rs/diesel) | — | Mature; diesel-async for async |
| ORM, async, dynamic | [SeaORM](https://github.com/SeaQL/sea-orm) | — | Built on sqlx |
| SQLite embedded | [rusqlite](https://github.com/rusqlite/rusqlite) | — | Sync, thin over libsqlite3 |
| Redis | [redis-rs](https://github.com/redis-rs/redis-rs) | — | BSD-3-Clause |
| MongoDB | [official driver](https://github.com/mongodb/mongo-rust-driver) | — | Apache-2.0 |

See `databases-sql` for schema and query design.

## Observability
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Structured logs and spans | [tracing](https://github.com/tokio-rs/tracing) + tracing-subscriber | log + env_logger (simple CLIs) | Async-aware |
| Traces/metrics export | [opentelemetry-rust](https://github.com/open-telemetry/opentelemetry-rust) | metrics + Prometheus exporter | Bridge via tracing-opentelemetry |

## Testing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Property-based | [proptest](https://github.com/proptest-rs/proptest) | quickcheck | Shrinking, strategies |
| Snapshots | [insta](https://github.com/mitsuhiko/insta) | — | `cargo insta review` |
| Benchmarks, runner, UB, mutation | see resources.md Tools | — | criterion, nextest, Miri, cargo-mutants |

## Embedded/systems
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Async embedded framework | [Embassy](https://github.com/embassy-rs/embassy) | RTIC (interrupt-driven) | HALs for STM32, nRF, RP2040/RP2350 |
| Flash and debug | [probe-rs](https://github.com/probe-rs/probe-rs) | OpenOCD | `cargo embed`, defmt logging |
| Cortex-M base | [cortex-m](https://github.com/rust-embedded/cortex-m) + embedded-hal | — | Rust Embedded WG |
| ESP32 | [esp-hal](https://github.com/esp-rs/esp-hal) | — | Espressif-backed |

See `embedded-c-firmware` for hardware bring-up practice.

## Interop/FFI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Python extensions | [PyO3](https://github.com/PyO3/pyo3) + [maturin](https://github.com/PyO3/maturin) | — | Build and publish wheels |
| Call C | [bindgen](https://github.com/rust-lang/rust-bindgen) | hand-written `extern "C"` | BSD-3-Clause; generate from headers |
| Expose to C | cbindgen | — | Generate headers from Rust |
| C++ | [cxx](https://github.com/dtolnay/cxx) | — | Safe bridge for both directions |
| Node.js addons | [napi-rs](https://github.com/napi-rs/napi-rs) | — | Prebuilt binaries per platform |
