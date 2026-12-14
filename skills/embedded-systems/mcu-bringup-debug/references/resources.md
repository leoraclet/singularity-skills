# MCU Bring-up and On-Target Debugging: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Arm Developer documentation](https://developer.arm.com/documentation) — Cortex-M Generic User Guides and ARMv7-M/ARMv8-M Architecture Reference Manuals (fault status registers, exception entry, EXC_RETURN).
- [Arm CoreSight / ADIv5 / ADIv6 debug interface](https://developer.arm.com/documentation/ihi0031/latest) — SWD/JTAG protocol details.
- [OpenOCD User's Guide](https://openocd.org/doc/html/index.html) — targets, `reset_config`, flash drivers, GDB server.
- [GDB documentation](https://sourceware.org/gdb/documentation/) — remote debugging, watchpoints, Python scripting.
- [ESP-IDF Fatal Errors and Core Dump](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/fatal-errors.html) — panic decoding, core dumps; also check the chip's strapping-pin section in its datasheet.
- [Raspberry Pi Pico SDK and RP2040/RP2350 datasheets](https://www.raspberrypi.com/documentation/microcontrollers/) — XIP, flash safety, BOOTSEL, PIO.
- [Nordic Infocenter / TechDocs](https://docs.nordicsemi.com/) — nRF product specs, errata, MPSL/SoftDevice resource use.
- [Microchip AVR datasheets and fuse docs](https://www.microchip.com/en-us/products/microcontrollers-and-microprocessors/8-bit-mcus/avr-mcus) — fuses, ISP/UPDI.
- Vendor errata sheets for the exact silicon revision — check before blaming your code.
- [FreeRTOS on Arm Cortex-M](https://www.freertos.org/Documentation/02-Kernel/03-Supported-devices/04-Demos/ARM-Cortex/RTOS-Cortex-M3-M4) — interrupt priority misconfiguration, a frequent cause of RTOS crashes on Cortex-M.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Debug server | [OpenOCD](https://openocd.org/) | GPL-2.0; broadest target support |
| Debug/flash (modern) | [probe-rs](https://probe.rs/) | MIT/Apache-2.0; fast flashing, RTT, C and Rust |
| Debug/flash (Python) | [pyOCD](https://pyocd.io/) | Apache-2.0; CMSIS-Pack target support |
| Probe (industry standard) | [SEGGER J-Link](https://www.segger.com/products/debug-probes/j-link/) (paid; EDU version for non-commercial) | Fast, RTT, Ozone debugger, SystemView |
| Open probe firmware | [CMSIS-DAP / Raspberry Pi Debug Probe](https://www.raspberrypi.com/documentation/microcontrollers/debug-probe.html) | Low-cost CMSIS-DAP |
| Black Magic Probe | [Black Magic Debug](https://black-magic.org/) | GPL-3.0; GDB server on the probe |
| IDE debugging | [Cortex-Debug (VS Code)](https://github.com/Marus/cortex-debug) | MIT; SVD peripheral view, RTT, SWO |
| Fault decoding | [CmBacktrace](https://github.com/armink/CmBacktrace) | MIT; HardFault handler with call-stack dump |
| Logging without UART | [SEGGER RTT](https://www.segger.com/products/debug-probes/j-link/technology/about-real-time-transfer/) | Free with J-Link; also supported by probe-rs/OpenOCD |
| ST flashing | [STM32CubeProgrammer](https://www.st.com/en/development-tools/stm32cubeprog.html) | Free; option bytes and RDP recovery |
| ESP flashing | [esptool](https://docs.espressif.com/projects/esptool/en/latest/) | GPL-2.0; eFuse and flash tools |
| AVR programming | [avrdude](https://github.com/avrdudes/avrdude) | GPL-2.0; fuse read/write |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Probe debug: flash, halt, memory, registers, RTT | [embedded-debugger-mcp](https://github.com/adancurusul/embedded-debugger-mcp) | Community, MIT; probe-rs native or OpenOCD via GDB RSP; stdio; writes to real hardware |
| GDB session (attach, breakpoints, backtrace) | [gdb-mcp](https://github.com/Ipiano/gdb-mcp) | Community, MIT, small community project; drives GDB/MI; point it at `arm-none-eabi-gdb` + OpenOCD/gdbserver |
| UART / USB serial console | [serial-mcp](https://github.com/qarnet/serial-mcp) | Community, MIT, small community project; list/open ports, read/write; stdio |
| ESP-IDF build, flash, monitor | [ESP-IDF MCP server](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-guides/tools/idf-py.html#mcp-server) | Official (Espressif), Apache-2.0; built into `idf.py` in recent IDF, check your version; stdio |

## Learning (books, courses, guides)
- [Memfault Interrupt: "How to debug a HardFault on an ARM Cortex-M MCU"](https://interrupt.memfault.com/blog/cortex-m-hardfault-debug) — the clearest walk-through of CFSR/stacked-frame analysis.
- [Arm Application Note: Cortex-M fault handling](https://developer.arm.com/documentation) — search "AN209 Using Cortex-M3/M4/M7 Fault Exceptions".
- The Definitive Guide to ARM Cortex-M3/M4 and Cortex-M23/M33 (Joseph Yiu) — fault model, debug architecture.

## Quick references and cheat sheets
- [CMSIS-SVD files / cmsis-svd-data](https://github.com/cmsis-svd/cmsis-svd-data) — register descriptions for peripheral views in debuggers (stable, low activity; prefer the vendor CMSIS pack for the newest parts).
- [GDB quick reference card](https://sourceware.org/gdb/current/onlinedocs/refcard.pdf) — commands at a glance.

## Communities / where experts answer
- [ST Community](https://community.st.com/), [ESP32 forum](https://esp32.com/), [Nordic DevZone](https://devzone.nordicsemi.com/), [Raspberry Pi forums](https://forums.raspberrypi.com/) — vendor forums for part-specific pitfalls.
- [r/embedded](https://www.reddit.com/r/embedded/) and [EE Stack Exchange](https://electronics.stackexchange.com/) — bring-up help.
- [probe-rs Matrix chat](https://matrix.to/#/#probe-rs:matrix.org) — probe and flashing issues.
