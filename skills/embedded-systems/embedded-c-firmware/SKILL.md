---
name: embedded-c-firmware
description: Writing and reviewing safe, deterministic embedded C/C++ firmware — volatile and memory-mapped registers, interrupts and shared data, memory/stack budgets, HAL usage, DMA and caches, error handling, and coding standards (MISRA/BARR-C/Power-of-Ten ideas). Use when writing or reviewing microcontroller firmware, drivers, ISRs, or bare-metal code for STM32, ESP32, nRF, RP2040, AVR, or similar, or reviewing a firmware diff. Also for race conditions on variables shared with an ISR, corrupted counters, atomic access and critical sections. Mots-clés FR — programmation embarquée, micrologiciel, firmware, code C embarqué, microcontrôleur, registres, interruption, pilote, bare-metal, revue de code, pile mémoire, DMA, carte de développement, gestionnaire d'interruption, variable partagée corrompue, accès atomique, section critique, condition de course
license: MIT
---

# Embedded C Firmware

## Rules that prevent most firmware bugs

**Types and registers**
- Fixed-width types (`uint32_t`, `int16_t`) for data and registers; `bool` from `stdbool.h`;
  plain `char` only for text. Explicit casts at width changes; watch integer promotion
  (`uint8_t a = 200, b = 100; a + b` is `int` 300; `~u8` is negative `int`).
- Registers: access through the vendor CMSIS/HAL struct definitions, which are `volatile`.
  Never compute register addresses by hand when a header exists.
- `volatile` for: memory-mapped registers, variables shared between an ISR and main, and
  variables modified by DMA. **`volatile` does not make access atomic or ordered with respect
  to other variables.**

**Interrupts and shared data**
- ISRs: short, bounded, no blocking, no `printf`, no heap. Set a flag/push to a queue/give a
  semaphore; do the work in the main loop/task.
- **Clear the interrupt flag** in the ISR (per the reference manual's required sequence; some
  flags clear on read of a status register then data register). Clearing at the very end of
  the ISR on Cortex-M can re-trigger the IRQ due to write buffering; clear early or read back
  (`__DSB()`).
- Shared multi-byte data or read-modify-write (`reg |= bit`, `counter++`) between ISR and
  main: protect with a critical section (disable that IRQ or `__disable_irq()`/restore saved
  PRIMASK; keep it short), use atomic bit-band/set-clear registers (BSRR, `GPIO_OUT_SET`), or
  C11 atomics / LDREX/STREX on cores that support them. Single aligned 32-bit reads are atomic
  on Cortex-M; 64-bit and bitfields are not.
- Cortex-M NVIC: **lower number = higher priority**. Only use the number of priority bits the
  chip implements. With FreeRTOS, ISRs calling `...FromISR` APIs must have priority numerically
  ≥ `configMAX_SYSCALL_INTERRUPT_PRIORITY`. Every IRQ resets to priority 0 (the highest), so
  set each one explicitly; assign all priority bits to preemption (STM32:
  `NVIC_PRIORITYGROUP_4`); keep `configASSERT` defined so the port's priority check catches
  mistakes. CMSIS `NVIC_SetPriority` takes the unshifted value; the `configMAX_SYSCALL_...`
  macro is the shifted one (`configLIBRARY_...` is the unshifted form).
- Barriers: `__DSB()` before `__WFI()` and after a write that must land before going on;
  `__DSB(); __ISB();` after changing VTOR, MPU, CONTROL, or CPACR (FPU enable).

**Memory**
- No dynamic allocation after initialization (or none at all); static pools/buffers sized at
  compile time. No recursion. Avoid large stack objects and VLAs.
- Know your budget: check `arm-none-eabi-size` and the map file; measure stack high-water mark
  (stack painting, FreeRTOS `uxTaskGetStackHighWaterMark`); enable MPU stack guard if available.
  Quote RAM/flash numbers only from these tools.
- `printf`/`sprintf` with floats can pull in 10-30 kB; use a lightweight printf or integers.
- Alignment: no casting `uint8_t*` buffers to `uint32_t*` (unaligned faults on M0, and strict
  aliasing UB). Use `memcpy` for (de)serialization; handle endianness explicitly.

**DMA and caches** (Cortex-M7, A-class, ESP32 PSRAM)
- Buffer ownership belongs to the DMA from start until the transfer-complete callback; don't touch it.
- With D-cache: **clean** before DMA reads memory (TX), **invalidate** after DMA writes (RX).
  Buffers aligned and sized to the cache line (32 bytes on M7), or placed in a non-cacheable
  MPU region / DTCM (if DMA can reach it; check the bus matrix).

**Control flow and errors**
- Check every return status (`HAL_StatusTypeDef`, `esp_err_t`). Define what happens on failure
  (retry with bound, degrade, safe state, reset).
- Bounded loops: every wait on hardware has a timeout. No `while (!(REG & FLAG));` forever.
  Never use `HAL_MAX_DELAY` in production paths.
- `switch` with `default`; braces always; one exit path in functions that hold resources.
- Watchdog: kick it from the main loop only after confirming all tasks are alive, never
  from a timer ISR (which keeps running when the main loop is dead).
- Asserts for invariants (`configASSERT`, custom `ASSERT` that logs PC and halts in debug,
  resets with a recorded reason in release).

**Init and hardware**
- Order: clock tree → enable peripheral clock → configure pins (alternate function, pull,
  speed) → configure peripheral → enable interrupts in NVIC → enable peripheral.
- Generated code (STM32CubeMX, ESP-IDF menuconfig output): edit only inside
  `USER CODE BEGIN/END` blocks, or regeneration erases your changes (workflow: `stm32cube-tools`).
- Read the **reference manual and errata** for the exact part when programming clocks, flash
  wait states, option bytes, DMA, low-power modes, or boot. Call-site reading isn't enough.

## Reviewing firmware diffs

File an issue only if it is real, introduced by the diff, demonstrable from the code, and
something the author would fix. Severity: **P0** brick/data loss/memory corruption/hard fault ·
**P1** functional failure in a real condition (race, missed interrupt, timeout path) · **P2**
resource/maintainability. Hunt in this order: ISR/main races and missing `volatile` ·
peripheral init order and clock enables · interrupt flag handling · buffer bounds and
DMA/cache ownership · blocking/unbounded waits · integer width/promotion/overflow (timers,
ADC scaling, tick wraparound: compare with `(int32_t)(now - deadline) >= 0`) · RAM/flash cost.

## Language notes

C++ in firmware: no exceptions/RTTI (`-fno-exceptions -fno-rtti`), no heap-allocating STL;
`constexpr`, templates, `std::array`, RAII lock guards are fine and helpful. Rust (embassy,
RTIC, `embedded-hal`) gives ownership checks for peripherals and shared state.

## Build hygiene

`-Wall -Wextra -Werror` (plus `-Wconversion` for new code), static analysis (`cppcheck`,
`clang-tidy`, MISRA checker if required), link-time GC (`-ffunction-sections
-fdata-sections -Wl,--gc-sections`), reproducible builds with pinned toolchain version.

For Rust on microcontrollers and Rust-vs-C decisions, see `embedded-rust`.

For safety-critical firmware (MISRA compliance, watchdog design, tool qualification, SIL/ASIL), see `functional-safety`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Builds warning-free at the project's warning level; every hardware wait has a timeout;
every ISR-shared variable is `volatile` and every multi-byte or read-modify-write access to it
is protected; every IRQ priority is set explicitly; static analysis is clean or each finding
is justified; RAM/flash/stack numbers come from the map file and a measured high-water mark.
