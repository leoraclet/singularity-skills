# STM32Cube tools: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [STM32CubeMX](https://www.st.com/en/development-tools/stm32cubemx.html) — download, UM1718 user manual (incl. command-line/script mode), release notes.
- [STM32CubeIDE](https://www.st.com/en/development-tools/stm32cubeide.html) — download, RN0114 release notes, user guide.
- [STM32CubeProgrammer](https://www.st.com/en/development-tools/stm32cubeprog.html) — GUI + `STM32_Programmer_CLI`; UM2237 covers every CLI option.
- [STM32CubeCLT](https://www.st.com/en/development-tools/stm32cubeclt.html) — command-line toolset (GCC, CMake, Ninja, programmer, GDB server, SVDs).
- [STM32CubeIDE for Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=stmicroelectronics.stm32-vscode-extension) — ST's VS Code extension pack.
- [STM32 MCU wiki](https://wiki.st.com/stm32mcu/wiki/Main_Page) — how-tos (SWV, external loaders, RDP per family) and tool errata.
- [AN2606 system memory boot mode](https://www.st.com/resource/en/application_note/an2606-introduction-to-system-memory-boot-mode-on-stm32-mcus-stmicroelectronics.pdf) — bootloader pins and interfaces per part.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| HAL/LL sources | [STMicroelectronics on GitHub](https://github.com/STMicroelectronics) | BSD-3-Clause; per-family `STM32Cube<family>` and `stm32<family>xx-hal-driver` repos |
| Open debug server | [OpenOCD](https://openocd.org/) | GPL-2.0; any probe, scriptable `program` command |
| Python probe tool | [pyOCD](https://github.com/pyocd/pyOCD) | Apache-2.0; CMSIS-Pack based flashing and GDB server |
| Rust-style flashing/RTT | [probe-rs](https://github.com/probe-rs/probe-rs) | Apache-2.0/MIT; fast flashing, RTT, works for C firmware too |
| VS Code debug | [Cortex-Debug](https://github.com/Marus/cortex-debug) | MIT; SWO decoding, SVD views, works with ST-LINK GDB server or OpenOCD |
| CI compiler | [arm-none-eabi-gcc-action](https://github.com/carlosperate/arm-none-eabi-gcc-action) | MIT; pins Arm GNU Toolchain releases in GitHub Actions |
| WSL2 USB | [usbipd-win](https://github.com/dorssel/usbipd-win) | GPL-3.0; attach ST-LINK to WSL2 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Probe debug: flash, halt, memory, RTT | [embedded-debugger-mcp](https://github.com/adancurusul/embedded-debugger-mcp) | Community, MIT; probe-rs or OpenOCD; writes to real hardware |
| Build, flash, debug STM32 projects | [stm32-mcp](https://github.com/shieldyguy/stm32-mcp) | Community, MIT, small project; review what it executes before use |

No official ST MCP server as of Nov 2026; `STM32_Programmer_CLI` and CMake via shell cover most needs.

## Learning (books, courses, guides)
- [STM32 MOOCs](https://www.st.com/content/st_com/en/support/learning/stm32-education/stm32-moocs.html) — ST's free video courses (CubeIDE, debugging, security).
- *Mastering STM32*, 2nd ed. (Carmine Noviello, paid) — CubeMX/HAL in depth.
- [Getting started with STM32CubeIDE (wiki)](https://wiki.st.com/stm32mcu/wiki/STM32StepByStep:Getting_started_with_STM32_:_STM32_step_by_step) — step-by-step, incl. SWV printf.

## Quick references and cheat sheets
- [OpenOCD user guide: flash programming](https://openocd.org/doc/html/Flash-Programming.html) — `program` command options.
- [ST-LINK firmware upgrade (STSW-LINK007)](https://www.st.com/en/development-tools/stsw-link007.html) — update probes before debugging odd connection errors.

## Communities / where experts answer
- [ST Community](https://community.st.com/) — per-tool boards; ST staff post releases and known issues there.
- [r/stm32](https://www.reddit.com/r/stm32/) — practical questions.
