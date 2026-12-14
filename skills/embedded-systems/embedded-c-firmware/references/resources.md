# Embedded C Firmware: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Arm CMSIS](https://arm-software.github.io/CMSIS_6/) — CMSIS-Core register access, intrinsics (`__DSB`, `__disable_irq`), startup conventions.
- [Arm Developer documentation](https://developer.arm.com/documentation) — Cortex-M Technical Reference and Architecture Reference Manuals (NVIC, exceptions, caches, memory ordering).
- [MISRA C:2025 / C++](https://misra.org.uk/) (paid) — the coding guideline most safety and automotive projects are audited against.
- [BARR-C:2018 Embedded C Coding Standard](https://barrgroup.com/embedded-systems/books/embedded-c-coding-standard) — free standard focused on bug-prevention rules; compatible with MISRA.
- [NASA/JPL "Power of Ten" rules](https://spinroot.com/gerard/pdf/P10.pdf) — ten short rules for analyzable safety-critical C.
- [SEI CERT C Coding Standard](https://wiki.sei.cmu.edu/confluence/display/c/SEI+CERT+C+Coding+Standard) — undefined behavior, integer and memory-safety rules with examples.
- Vendor reference manuals and errata (ST, Espressif, Nordic, Raspberry Pi, Microchip) — the source of truth for clock, flash, DMA and interrupt-flag sequences; always read the errata sheet for your silicon revision.
- [FreeRTOS on Arm Cortex-M](https://www.freertos.org/Documentation/02-Kernel/03-Supported-devices/04-Demos/ARM-Cortex/RTOS-Cortex-M3-M4) — interrupt priority rules, priority grouping, shifted vs unshifted priority macros.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Cross toolchain | [Arm GNU Toolchain](https://developer.arm.com/downloads/-/arm-gnu-toolchain-downloads) | GPL; `arm-none-eabi-gcc`, `size`, `objdump`, `addr2line` |
| Compiler/analysis alt | [LLVM/Clang + clang-tidy](https://clang.llvm.org/extra/clang-tidy/) | Apache-2.0 with LLVM exception; extra diagnostics, `bugprone-*`, `cert-*` checks |
| Static analysis | [Cppcheck](https://cppcheck.sourceforge.io/) | GPL-3.0; low false positives; MISRA addon (rule texts needed separately) |
| MISRA checking | PC-lint Plus, Polyspace, Helix QAC (paid) | Use when a MISRA compliance report is a contractual deliverable |
| Map/size analysis | [Bloaty](https://github.com/google/bloaty) / `arm-none-eabi-size` | Apache-2.0; find what eats flash/RAM |
| Code generation | [STM32CubeMX](https://www.st.com/en/development-tools/stm32cubemx.html), [ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/stable/) | Free; respect `USER CODE` blocks |
| Lightweight printf | [eyalroz/printf](https://github.com/eyalroz/printf) | MIT; small, no heap, optional float |
| Rust alternative | [Embedded Rust Book](https://docs.rust-embedded.org/book/), [Embassy](https://embassy.dev/), [RTIC](https://rtic.rs/) | MIT/Apache-2.0; ownership-checked peripherals |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| ESP-IDF build, flash, monitor | [ESP-IDF MCP server](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-guides/tools/idf-py.html#mcp-server) | Official (Espressif), Apache-2.0; built into `idf.py` in recent IDF, check your version; stdio |
| PlatformIO build, flash, monitor | [platformio-mcp](https://github.com/jl-codes/platformio-mcp) | Community, MIT, small community project; wraps the `pio` CLI; stdio |
| Version-specific SDK/RTOS API docs | [Context7](https://github.com/upstash/context7) | Upstash, MIT; still check against the vendor reference manual |

No mature MCP server as of Nov 2026 for size/map or MISRA analysis; run `arm-none-eabi-size`, Bloaty, Cppcheck via shell.

## Learning (books, courses, guides)
- [Memfault Interrupt blog](https://interrupt.memfault.com/) — deep, practical posts on Cortex-M, linker scripts, fault handling, code size.
- [Embedded Artistry](https://embeddedartistry.com/) — articles and field notes on firmware architecture and practice.
- Making Embedded Systems, 2nd ed. (Elecia White, O'Reilly, 2024) — design patterns, interrupts, and resource budgeting.
- The Definitive Guide to ARM Cortex-M3/M4 (Joseph Yiu) — exceptions, NVIC priorities, memory system in depth.
- Test-Driven Development for Embedded C (James Grenning) — testable firmware structure (see `firmware-testing`).

## Quick references and cheat sheets
- [GCC ARM options](https://gcc.gnu.org/onlinedocs/gcc/ARM-Options.html) — `-mcpu`, `-mfloat-abi`, `-mthumb` correctness.
- [GNU ld manual](https://sourceware.org/binutils/docs/ld/) — linker script syntax (sections, `KEEP`, `AT>`).
- [cppreference: C](https://en.cppreference.com/w/c) — integer promotion, `stdatomic.h`, standard library behavior.

## Communities / where experts answer
- [r/embedded](https://www.reddit.com/r/embedded/) — broad practitioner community.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — MCU and peripheral questions with datasheet-level answers.
- [Embedded.fm](https://embedded.fm/) — podcast with practitioners.
