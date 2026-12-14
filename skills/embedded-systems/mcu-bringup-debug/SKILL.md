---
name: mcu-bringup-debug
description: Bringing up microcontrollers and debugging firmware on target — SWD/JTAG probes, GDB/OpenOCD/pyOCD, Cortex-M HardFault analysis, boot and clock problems, and platform pitfalls for STM32, ESP32, RP2040, nRF, and AVR. Use when a board won't flash or connect, firmware doesn't boot, a HardFault/crash/reset occurs, debugging with GDB on target, or working with platform-specific boot, strapping, or pin constraints. Mots-clés FR — débogage de microcontrôleur, mise en route d'une carte, sonde SWD JTAG, carte qui ne démarre pas, impossible de flasher, plantage HardFault, horloge, démarrage, micrologiciel, firmware, carte de développement, débogueur GDB
license: MIT
---

# MCU Bring-up and On-Target Debugging

## Triage: put the failure in one bucket first

1. **Probe won't connect** → power, SWDIO/SWCLK wiring, target voltage reference (VTref),
   NRST connected, SWD pins reconfigured as GPIO by firmware (connect under reset:
   `reset_config srst_only connect_assert_srst`), read-out protection (RDP), wrong target
   config, low-power mode with debug disabled (`DBGMCU` settings).
2. **Flash fails** → protection/option bytes, wrong flash algorithm/size, voltage range,
   write-protected sectors, flash wait states.
3. **No boot / stuck before main** → boot pins/strapping, vector table (word 0 = initial SP,
   word 1 = reset handler | 1 for Thumb), linker script memory regions, clock config hanging
   (HSE not starting: wait loop without timeout), `SystemInit` errors.
4. **Runtime fault** → HardFault analysis below.
5. **Peripheral doesn't work** → clock enable, pin mux, the peripheral's own enable, IRQ
   enabled in NVIC, logic-analyzer the pins (see `hardware-debugging`).
6. **Low-power/wake issue** → debugger keeps clocks alive (behavior differs without probe),
   wake source config, retention.

Don't jump from "doesn't boot" to rewriting startup code. Gather evidence in order.

Tool how-tos (CubeProgrammer option bytes/RDP, CubeIDE SWV, `pio debug`, Arduino IDE debugger):
`stm32cube-tools`, `platformio`, `arduino-development`.

## Cortex-M HardFault analysis

**Read before reset**; resetting destroys the evidence.

| Register | Address | Meaning |
|---|---|---|
| CFSR (UFSR/BFSR/MMFSR) | 0xE000ED28 | Fault cause bits |
| HFSR | 0xE000ED2C | FORCED = escalated configurable fault |
| MMFAR | 0xE000ED34 | Faulting address (if MMARVALID) |
| BFAR | 0xE000ED38 | Faulting address (if BFARVALID) |

Cortex-M0/M0+ (ARMv6-M) has no CFSR/HFSR/MMFAR/BFAR: every fault is a plain HardFault, so
work from the stacked PC/LR and the instruction at PC. ARMv8-M (M23/M33/M55/M85) adds stack
limit registers (MSPLIM/PSPLIM: overflow shows as `STKOF` in UFSR) and, with TrustZone, a
SecureFault (SFSR 0xE000EDE4, SFAR 0xE000EDE8) visible only from the Secure side.

1. Check LR (EXC_RETURN): bit 2 = 0 → stacked frame on MSP, 1 → PSP (RTOS task). Bit 4 = 0
   → extended frame with FPU registers (stacked frame is 26+ words, PC still at offset 0x18).
2. Stacked frame: r0, r1, r2, r3, r12, lr, **pc**, xPSR. `info symbol <pc>` / `addr2line -e
   app.elf <pc>` gives the faulting instruction; stacked lr gives the caller.
3. Decode CFSR:
   - `PRECISERR` + BFAR valid: bad address access (NULL+offset, freed pointer, wrong peripheral
     base or peripheral clock off).
   - `IMPRECISERR`: a buffered write faulted earlier than PC. Temporarily disable write
     buffering (`ACTLR.DISDEFWBUF` on M3/M4) to make it precise.
   - `UNDEFINSTR`/`INVSTATE`: jumped to bad address, corrupted function pointer, Thumb bit
     clear, stack corruption overwrote a return address.
   - `UNALIGNED`, `DIVBYZERO` (if trapping enabled), `STKERR`/`MSTKERR`: stack overflow.
   - `NOCP`: FPU used but not enabled (CPACR) or FPU context not configured for RTOS.
4. Add a HardFault handler that saves these registers and the stacked frame to retained RAM or
   flash and logs them after reboot. Field crashes need this.

GDB essentials: `monitor reset halt`, `load`, `break`, `x/8xw $sp`, `p/x *(uint32_t*)0xE000ED28`,
`info registers`, watchpoints on corrupted variables (`watch -l var`), `bt` (needs a sane
stack/frame info). Use SEGGER RTT or SWO/ITM for printf without UART. ESP32: `idf.py monitor`
decodes backtraces automatically; panic handler + core dump to flash.

## Platform pitfalls (verify against the current datasheet/TRM)

**STM32**: BOOT0 state; PA13/PA14 are SWD (don't repurpose during development);
peripheral clock enable before access (`__HAL_RCC_xxx_CLK_ENABLE`); flash wait states before
raising SYSCLK; some GPIO speed settings affect EMI; RDP level 2 is permanent on most families
(newer U5/H5-class parts allow regression only with a provisioned key: check before setting it); on H7, DMA
can't reach DTCM and D-cache needs maintenance; on F1 the AFIO remap rules; option bytes
(BOR level, watchdog hardware start).

**ESP32 (classic)**: strapping pins GPIO0, 2, 5, 12 (MTDI selects flash voltage: high at boot
selects 1.8 V, so modules with 3.3 V flash fail to boot; keep it low or burn the VDD_SDIO eFuse), 15; GPIO6-11 connected to SPI flash on most modules;
GPIO34-39 input-only without pull-ups; ADC2 unusable while Wi-Fi is active; WROVER uses
GPIO16/17 for PSRAM. Newer variants (S2/S3/C3/C6) have different strapping and USB pins.
Watchdogs (task WDT, interrupt WDT) fire if a task hogs a core; don't busy-wait. Use
IRAM_ATTR for ISRs that run while flash cache is disabled.

**RP2040/RP235x**: external QSPI flash with XIP (code running during flash writes must be in
RAM: `__not_in_flash_func`); flash erase/writes require the other core paused (`multicore_lockout`
or `flash_safe_execute`); PIO state machines have 32-instruction memory per block (RP2040);
inter-core FIFO is 8 deep (RP2040): don't block in ISRs on it; GPIO default pulls; USB
boot via BOOTSEL.

**nRF52/53**: SoftDevice/MPSL reserves some peripherals, priorities, and RAM; use the
provided APIs for timeslots; errata workarounds are applied in `system_nrf52.c`: keep it
updated. DC/DC needs the inductor fitted before enabling.

**AVR**: fuses (clock source, BOD, reset disable can lock you out of ISP), `PROGMEM` for
constants in flash (`pgm_read_*`), 8-bit atomicity (16-bit variables shared with ISRs need
`ATOMIC_BLOCK`), 2 kB RAM on ATmega328P: watch the String class and stack.

For bootloader-to-app jumps, VTOR relocation and slot linking, see `bootloaders-ota`; for Rust targets with probe-rs and defmt, see `embedded-rust`.
ESP32 family selection, IDF partitions, OTA, secure boot and panic decoding: see `esp32-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

You can flash, connect, halt, and step reliably; the root cause of any fault is identified
from the fault registers and stacked PC, not guessed; and a crash-capture mechanism exists
for field failures.
