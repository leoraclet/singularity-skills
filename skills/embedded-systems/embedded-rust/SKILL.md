---
name: embedded-rust
description: Rust on microcontrollers - no_std crates, embedded-hal 1.0 traits, PACs and HALs (stm32, nRF, RP2040/RP2350, ESP32 esp-hal), Embassy async executor, RTIC, probe-rs and defmt, memory.x and cortex-m-rt linking, panic handlers, interrupts and critical sections, heapless, flashing and on-target testing (defmt-test, embedded-test), choosing Rust vs C, and Ferrocene for safety-certified work. Use when starting or debugging a Rust firmware project, porting C firmware to Rust, writing a driver against embedded-hal, choosing Embassy vs RTIC, a no_std build fails to link or panics on target, or evaluating Rust for a regulated embedded product. Mots-clés FR — Rust embarqué, programmation Rust sur microcontrôleur, micrologiciel en Rust, firmware, portage de C vers Rust, pilote embedded-hal, sonde de débogage, erreur d'édition de liens, panique, carte de développement, interruption
license: MIT
---

# Embedded Rust

General Rust (ownership, error design, crates, clippy): `rust-engineering`. This skill covers
what changes without `std` and on real silicon.

## 1. Rust vs C: decide first

Choose Rust when: new codebase, connected/attack-exposed device, team willing to learn, and the
chip has a maintained HAL (STM32, nRF, RP2040/RP2350, ESP32 family, many RISC-V). Stay in C (or
mix) when: the vendor SDK is the product (BLE/Wi-Fi stacks, certified radio firmware, motor
libraries), the codebase is large and proven, or the team must deliver in weeks. Mixing works:
call C via `bindgen`/`extern "C"`, or expose Rust modules with `cbindgen` into a C build. For
IEC 61508 / ISO 26262 / IEC 62304 work use **Ferrocene** (qualified toolchain, plus a certified
subset of `core` for some targets; check the current target and SIL list) and keep
`unsafe` reviewed under a written policy.

## 2. Project skeleton

1. Target: `rustup target add thumbv7em-none-eabihf` (M4F/M7), `thumbv6m-none-eabi` (M0/M0+),
   `thumbv8m.main-none-eabihf` (M33), `riscv32imac-unknown-none-elf` (ESP32-C6, others). ESP32
   Xtensa (classic, S2, S3) needs the `espup` toolchain; RISC-V ESP chips use stable.
2. Start from a template: `cargo generate` with the `knurling-rs/app-template`, an Embassy example
   for your chip, or `esp-generate` for ESP32. Don't hand-assemble the first `Cargo.toml`.
3. `.cargo/config.toml`: `[build] target = ...`, `runner = "probe-rs run --chip <CHIP>"`,
   `rustflags = ["-C", "link-arg=-Tlink.x", "-C", "link-arg=-Tdefmt.x"]` (the order and the
   presence of `defmt.x` matter; missing it gives "undefined symbol _defmt_*").
4. `memory.x` at the crate root: `FLASH ORIGIN/LENGTH` and `RAM` from the reference manual.
   With a bootloader, FLASH starts after it (see `bootloaders-ota`). Wrong RAM length = stack
   placed in nonexistent memory = HardFault before `main`. Many HALs/Embassy chip crates
   generate `memory.x` from a feature flag; don't also ship your own.
5. Release profile: `opt-level = "s"` or `"z"`, `lto = "fat"`, `codegen-units = 1`,
   `debug = 2` (debug info costs no flash, keeps probe-rs backtraces). Dev profile: set
   `opt-level = 1` at least; unoptimized embedded Rust is often too big and too slow.
6. Pin the toolchain in `rust-toolchain.toml` (channel + targets + components).

## 3. Layers: PAC, HAL, BSP, drivers

- **PAC** (svd2rust/chiptool generated): raw registers, `unsafe`-free typed access. Use for
  peripherals the HAL lacks.
- **HAL**: implements `embedded-hal` 1.0 (blocking), `embedded-hal-async`, `embedded-io(-async)`.
  Prefer the Embassy HALs (`embassy-stm32`, `embassy-nrf`, `embassy-rp`) or `esp-hal` for
  active maintenance; per-family `stm32xxxx-hal` crates vary in upkeep: check last release.
- **Drivers**: write them generic over `embedded-hal` traits (`I2c`, `SpiDevice`, `OutputPin`,
  `DelayNs`) so they run on any HAL and in host tests with `embedded-hal-mock`.
- embedded-hal 1.0 changes from 0.2 (still in old crates): `SpiDevice` owns chip select (share
  a bus with `embedded-hal-bus`), `DelayNs` replaces `DelayMs/DelayUs`, fallible pins with
  associated error types, no `nb`-based traits in the main crate (moved to `embedded-hal-nb`).
  Mixing 0.2 drivers needs a compatibility shim; prefer upgrading the driver.

## 4. Concurrency model: pick one

| | Embassy | RTIC | Bare loop + interrupts |
|---|---|---|---|
| Model | async/await tasks, cooperative, interrupt-driven wakers | hardware-scheduled tasks, priority ceiling (SRP) | `#[interrupt]` + shared state |
| Best for | I/O-heavy apps, networking (embassy-net), BLE (trouble, nrf-softdevice), USB | hard real-time, deterministic priorities, provable no-deadlock | tiny apps |
| Pitfall | A blocking call stalls every task on that executor | Resource lock syntax, fewer batteries included | Hand-rolled `unsafe` statics |

Embassy rules: never block in a task (no busy-wait delays, no blocking HAL calls on a shared
executor); use `embassy_time::Timer`, async peripheral APIs, `Channel`/`Signal`/`Mutex` from
`embassy-sync`. Need preemption: run a second `InterruptExecutor` at higher priority. Size task
arenas (`task-arena-size-*` features or the nightly-free static allocation used in your Embassy
version; check its docs) or you get a panic at spawn.

## 5. Interrupts, shared state, critical sections

- Share data with `critical_section::Mutex<RefCell<T>>` (or `embassy_sync::blocking_mutex`);
  pick exactly one `critical-section` implementation (e.g. `cortex-m` feature
  `critical-section-single-core`); multi-core parts (RP2040/RP2350, ESP32 dual core) need the
  HAL's multicore-safe impl. Two impls = link error; zero = link error.
- `static mut` references are denied in edition 2024: use `StaticCell`/`ConstStaticCell`,
  atomics (`portable-atomic` on M0 which lacks CAS), or `Mutex`.
- Keep ISRs short; signal a task instead of doing work. Critical sections block all IRQs: keep
  them to a few microseconds and measure.
- DMA: buffers must be `'static` (or pinned for the transfer duration); dropping a future
  mid-transfer must stop the DMA, which is why the HAL APIs take ownership.

## 6. Memory without a heap

- `heapless::{Vec, String, Deque, spsc::Queue, pool}` with const-generic capacity; handle
  the `Err` on full. `static_cell` for `'static` singletons passed to tasks.
- Heap only when needed: `embedded-alloc` with a fixed arena; never in ISRs.
- Stack overflow is silent on Cortex-M by default: enable `flip-link` (stack at bottom of RAM so
  overflow faults) and measure with `probe-rs`/stack painting.
- Size checks: `cargo size --release -- -A`, `cargo bloat --release`; formatting with `core::fmt`
  (`{:?}` on big types) is a common 10-30 KB surprise: use `defmt`.

## 7. Panics, logging, debugging

- Exactly one panic handler: `panic-probe` (dev, prints over defmt/RTT), `panic-halt`,
  or a custom `#[panic_handler]` that logs to retained RAM and resets (production).
- Logging: `defmt` (deferred formatting, tiny on target, decoded on host) over RTT via
  probe-rs; set `DEFMT_LOG=info`. Ensure the ELF used to decode is exactly the flashed one.
- `probe-rs run` (flash + RTT), `probe-rs attach`, `probe-rs gdb`, VS Code via the probe-rs DAP
  extension. HardFault decoding and general bring-up: `mcu-bringup-debug`.
- ESP32 (C/IDF side: `esp32-development`): `espflash flash --monitor` (UART/USB-JTAG) or probe-rs over USB-JTAG on newer chips.

## 8. Testing

- Host: put logic in a `no_std` library crate testable with `cargo test` on the host (feature-gate
  hardware); drivers against `embedded-hal-mock`.
- On target: `embedded-test` (runs each `#[test]` on hardware through probe-rs, async support)
  or `defmt-test`. Run in CI on a HIL rig (`firmware-testing`).
- `cargo clippy --target <target>`, `cargo deny` for licenses/advisories, `miri` for host-side
  `unsafe` logic.

## Traps

| Symptom | Cause / fix |
|---|---|
| `undefined symbol: _defmt_...` or `__INTERRUPTS` | Missing `-Tdefmt.x`, or PAC `rt` feature off |
| HardFault before main | `memory.x` wrong, or `memory.x` defined twice (HAL + yours) |
| `found duplicate lang item panic_impl` | Two panic crates |
| Embassy app stalls | Blocking call in a task, or interrupt priority set above the executor's |
| Works in debug, fails in release | Timing assumptions, UB in `unsafe`, or optimized-away MMIO without volatile |
| Probe can't connect after flashing | Firmware disabled SWD pins or sleeps: connect under reset (`--connect-under-reset`) |
| Driver crate won't compile | It uses embedded-hal 0.2: upgrade it or use a compatibility adapter |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`cargo build --release` and `cargo clippy` are clean for the target with a pinned toolchain;
the binary fits with recorded flash/RAM headroom (≥20% for future updates); `probe-rs run`
shows defmt logs on hardware; every `unsafe` block has a `// SAFETY:` comment; host and on-target
tests pass in CI; the production panic handler logs and resets instead of halting.
