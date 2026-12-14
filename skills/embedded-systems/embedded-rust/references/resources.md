# Embedded Rust: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [The Embedded Rust Book](https://docs.rust-embedded.org/book/) — no_std, memory.x, peripherals, interrupts, C interop.
- [The Embedonomicon](https://docs.rust-embedded.org/embedonomicon/) — how cortex-m-rt, linker scripts and the vector table work.
- [embedded-hal 1.0 docs and migration guide](https://docs.rs/embedded-hal/latest/embedded_hal/) — trait definitions; migration notes in the repo.
- [Embassy book](https://embassy.dev/book/) — executor, HALs, time, sync, networking.
- [RTIC book](https://rtic.rs/) — tasks, resources, priority ceiling.
- [probe-rs docs](https://probe.rs/docs/) — CLI, VS Code DAP, supported probes and targets.
- [defmt book](https://defmt.ferrous-systems.com/) — logging macros, filters, decoders.
- [esp-hal / esp-rs book](https://docs.espressif.com/projects/rust/book/) — Rust on ESP32 (no_std and std).
- [Ferrocene](https://ferrocene.dev/) — qualified Rust toolchain (ISO 26262, IEC 61508, IEC 62304); check current targets and certificates.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Flash, debug, RTT | [probe-rs](https://github.com/probe-rs/probe-rs) | Apache-2.0/MIT; CMSIS-DAP, ST-Link, J-Link, ESP USB-JTAG |
| Logging | [defmt](https://github.com/knurling-rs/defmt) | Apache-2.0/MIT; deferred formatting |
| Async framework | [Embassy](https://github.com/embassy-rs/embassy) | Apache-2.0/MIT; executor + HALs + net/USB/BLE |
| Real-time framework | [RTIC](https://github.com/rtic-rs/rtic) | Apache-2.0/MIT; SRP scheduling |
| On-target tests | [embedded-test](https://github.com/probe-rs/embedded-test) | Apache-2.0/MIT; `cargo test` on hardware |
| Static collections | [heapless](https://github.com/rust-embedded/heapless) | Apache-2.0/MIT |
| ESP32 HAL | [esp-hal](https://github.com/esp-rs/esp-hal) | Apache-2.0/MIT; official Espressif support |
| Cortex-M runtime | [cortex-m / cortex-m-rt](https://github.com/rust-embedded/cortex-m) | Apache-2.0/MIT |
| Stack overflow protection | [flip-link](https://github.com/knurling-rs/flip-link) | Apache-2.0/MIT |
| Size analysis | [cargo-binutils](https://github.com/rust-embedded/cargo-binutils), [cargo-bloat](https://github.com/RazrFalcon/cargo-bloat) | Apache-2.0/MIT (cargo-bloat MIT, stable, low activity) |
| Safety-certified toolchain | [Ferrocene](https://github.com/ferrocene/ferrocene) | Apache-2.0/MIT source; certification and support (paid) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Probe debug: flash, halt, memory, RTT | [embedded-debugger-mcp](https://github.com/adancurusul/embedded-debugger-mcp) | Community, MIT; probe-rs native; writes to real hardware |
| Flash + monitor with defmt decoding | [flashprobe-mcp](https://github.com/okhsunrog/flashprobe-mcp) | Community, MIT, very small project; probe-rs or espflash |

Prefer `probe-rs run` / `cargo run` in the shell; MCP adds little for build-flash-log loops.

## Learning (books, courses, guides)
- [Discovery book](https://docs.rust-embedded.org/discovery-mb2/) — hands-on with the micro:bit v2.
- [Ferrous Systems embedded training](https://github.com/ferrous-systems/rust-training) — open training slides (nRF52/RP2040 exercises).
- [Awesome Embedded Rust](https://github.com/rust-embedded/awesome-embedded-rust) — HALs, BSPs, driver crates by chip.
- [Comprehensive Rust: bare-metal day](https://google.github.io/comprehensive-rust/bare-metal.html) — Google's course section on no_std and microcontrollers.

## Quick references and cheat sheets
- [embedded-hal driver crates list](https://github.com/rust-embedded/awesome-embedded-rust#driver-crates) — check a driver exists before writing one.
- [probe-rs supported targets](https://probe.rs/targets/) — chip names for `--chip`.

## Communities / where experts answer
- [Rust Embedded Matrix room](https://matrix.to/#/#rust-embedded:matrix.org) — working group chat.
- [Embassy Matrix room](https://matrix.to/#/#embassy-rs:matrix.org) — maintainers answer.
- [Rust users forum, embedded tag](https://users.rust-lang.org/c/embedded/) — longer questions.
