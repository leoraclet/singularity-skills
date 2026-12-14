---
name: firmware-testing
description: Testing embedded firmware — host-based unit tests with hardware fakes, HAL abstraction for testability, simulation/emulation (QEMU, Renode), hardware-in-the-loop rigs, and CI for embedded projects. Use when adding tests to firmware, making embedded code testable, setting up embedded CI, or validating drivers and timing on real hardware. Also for testing drivers on a PC without the board, mocking hardware and registers. Mots-clés FR — tests de micrologiciel, tests unitaires embarqués, tests sur cible, simulation matérielle, émulation, intégration continue, banc de test matériel, firmware, pilote, validation, carte de développement, tester sans la carte, test sur PC, sans matériel, simuler le matériel, mock, tests du pilote
license: MIT
---

# Firmware Testing

Most firmware logic (state machines, parsers, protocol handling, control math, scheduling
decisions) doesn't need hardware. Test it on the host in milliseconds; reserve hardware for
what only hardware can tell you.

## Layered strategy

| Layer | What | Tools |
|---|---|---|
| Host unit tests | Pure logic, drivers against fake registers/buses | Unity + CMock (Ceedling), GoogleTest/GMock, CppUTest, Zephyr ztest on `native_sim` |
| Emulation | Boot, RTOS integration, peripherals models | QEMU, Renode (scriptable multi-node, Robot Framework), Zephyr `native_sim`, Wokwi for ESP32/RP2040 |
| Hardware-in-the-loop | Drivers, timing, power, real sensors | Target + debug probe + instrumentation (logic analyzer, relay/power control, signal generators), pytest-embedded, Robot Framework |
| System/field | Endurance, environmental, OTA, power cycling | Rigs running for days; telemetry |

## Make code testable

- **Thin HAL boundary**: application/drivers call an interface (`hal_i2c_write(bus, addr,
  buf, len)`), not vendor HAL directly. Swap a fake implementation on host (link-time
  substitution or function-pointer struct).
- Inject time (`now_ms()` function) so timeouts and schedules are testable without sleeping.
- Keep ISRs thin; logic they trigger is a normal function you can call from tests.
- Fake registers: a struct in RAM shaped like the peripheral (point the driver's base address
  at it) lets you test register-level drivers on host.
- Compile the same sources for host with `-Wall -Wextra` and sanitizers
  (`-fsanitize=address,undefined`). The host compiler finds UB the cross-compiler doesn't.
  Mind differences: `int` width, endianness, alignment, `char` signedness.

## What to test on host

Parsers and framing (including corrupted, truncated, oversized input; fuzz them with libFuzzer
on host), state machines (every transition and illegal event), protocol timeouts and retries,
math against float reference (see `numerical-computing`), ring buffers at wrap and full/empty
boundaries, error paths (fake bus returns NACK/timeout).

## HIL essentials

- Automate power cycling and reset (relay/USB hub control) and flashing (probe-rs, OpenOCD,
  pyOCD, `idf.py flash`); tests must recover a hung target.
- Assertions on observable behavior: UART/RTT output, GPIO edges captured by a logic analyzer
  or a second MCU, current draw measured by a power analyzer.
- Timing tests measure on the wire, not with the device's own timer alone.
- Record artifacts (logs, captures) for each failing run.
- Describe the rig in code, not in a wiki: labgrid (power, serial, USB, flashing as Python
  resources with pytest integration) or Zephyr Twister with a hardware map
  (`--device-testing --hardware-map map.yaml`). Lock a board per job so parallel CI runs
  don't collide.
- Test the unhappy paths on the bench too: brown-out and power loss during flash writes and
  OTA, watchdog reset, sensor disconnected, bus held low.

## CI

Build every target/config (matrix), run static analysis (cppcheck, clang-tidy, MISRA
checker if required), host tests with coverage (gcov/lcov), size report diff (fail on
unexpected RAM/flash growth), emulator tests, and nightly HIL on a self-hosted runner.
Pin toolchain versions (Docker image) for reproducibility. Tool-specific setups: `pio test`
native/on-target in `platformio`, arduino-cli/compile-sketches in `arduino-development`,
headless CubeMX/CubeIDE builds in `stm32cube-tools`. Zephyr: `west twister -p native_sim
-T tests/` runs the same test suites on host, emulators (`qemu_*`), and boards. Quarantine
flaky HIL tests with a ticket instead of retrying silently.

For update test matrices (power-cut campaigns, rollback), see `bootloaders-ota`; for on-target Rust tests, see `embedded-rust`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Logic changes come with host tests; driver changes have been run on target with the result
recorded; the build for every supported target passes in CI.
