# RTOS and Real-Time Concurrency: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [FreeRTOS documentation](https://www.freertos.org/Documentation/00-Overview) — kernel API, task notifications, stream buffers, `configASSERT`, stack overflow checking, Cortex-M interrupt priority notes.
- [Zephyr Project documentation](https://docs.zephyrproject.org/latest/) — kernel services, devicetree, Kconfig, west, tracing, thread analyzer.
- [Eclipse ThreadX](https://github.com/eclipse-threadx) — ThreadX RTOS (MIT since its move to the Eclipse Foundation), docs in the `rtos-docs` repo.
- [Apache NuttX](https://nuttx.apache.org/) — POSIX-style RTOS docs, for when a POSIX API matters.
- [Arm: Cortex-M interrupt priorities and RTOS (CMSIS-RTOS2)](https://arm-software.github.io/CMSIS_6/) — RTOS2 API and priority grouping.
- [FreeRTOS direct-to-task notifications](https://www.freertos.org/Documentation/02-Kernel/02-Kernel-features/03-Direct-to-task-notifications/01-Task-notifications) — when notifications replace semaphores/queues and their limits (one receiver).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| RTOS kernel | [FreeRTOS](https://github.com/FreeRTOS/FreeRTOS-Kernel) | MIT; most widely used |
| RTOS + ecosystem | [Zephyr](https://zephyrproject.org/) | Apache-2.0; drivers, networking, BLE |
| RTOS (certifiable) | [Eclipse ThreadX](https://threadx.io/) | MIT; safety certifications from its Azure RTOS history |
| Trace visualization | [SEGGER SystemView](https://www.segger.com/products/development-tools/systemview/) | Free for non-commercial; works with FreeRTOS/Zephyr |
| Trace analysis (pro) | [Percepio Tracealyzer](https://percepio.com/tracealyzer/) (paid) | Industry standard; FreeRTOS, Zephyr, ThreadX |
| Zephyr tracing | [Zephyr tracing subsystem](https://docs.zephyrproject.org/latest/services/tracing/index.html) | CTF output viewable in Trace Compass |
| Timing measurement | Logic analyzer ([sigrok/PulseView](https://sigrok.org/)) | GPL-3.0; GPIO-toggle timing |
| Schedulability analysis | [MAST](https://mast.unican.es/) / hand response-time analysis | Free academic tool; RTA equations in Buttazzo |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| GDB session (attach, breakpoints, backtrace) | [gdb-mcp](https://github.com/Ipiano/gdb-mcp) | Community, MIT, small community project; drives GDB/MI; point it at `arm-none-eabi-gdb` + OpenOCD/gdbserver |
| Version-specific SDK/RTOS API docs | [Context7](https://github.com/upstash/context7) | Upstash, MIT; still check against the vendor reference manual |

No mature RTOS-aware MCP server as of Nov 2026 (FreeRTOS, Zephyr, ThreadX, SystemView, Tracealyzer); use OpenOCD `-rtos auto` with GDB and the trace tools directly.

## Learning (books, courses, guides)
- [Mastering the FreeRTOS Real Time Kernel](https://github.com/FreeRTOS/FreeRTOS-Kernel-Book) — official free tutorial book (now on GitHub).
- Hard Real-Time Computing Systems (Giorgio Buttazzo, Springer) — RM/EDF, response-time analysis, resource protocols.
- [Zephyr "Getting Started" and kernel concepts](https://docs.zephyrproject.org/latest/kernel/index.html) — threads, scheduling, ISRs, synchronization.
- [Nordic DevAcademy nRF Connect SDK Fundamentals](https://academy.nordicsemi.com/) — free Zephyr-based course with threads and devicetree.
- [Memfault Interrupt blog](https://interrupt.memfault.com/) — FreeRTOS/Zephyr debugging, stack analysis, deadlock hunting.

## Quick references and cheat sheets
- [FreeRTOS "RTOS on Cortex-M" (interrupt priorities)](https://www.freertos.org/Documentation/02-Kernel/03-Supported-devices/04-Demos/ARM-Cortex/RTOS-Cortex-M3-M4) — `configMAX_SYSCALL_INTERRUPT_PRIORITY` explained.
- [Zephyr devicetree guide](https://docs.zephyrproject.org/latest/build/dts/index.html) — macros (`DT_NODELABEL`, `DT_ALIAS`), overlays, bindings.
- [Zephyr Kconfig search](https://docs.zephyrproject.org/latest/kconfig.html) — look up any `CONFIG_` symbol.

## Communities / where experts answer
- [FreeRTOS Community Forums](https://forums.freertos.org/) — maintainers answer kernel questions.
- [Zephyr Discord and mailing lists](https://zephyrproject.org/community/) — active maintainers and SIG channels.
- [r/embedded](https://www.reddit.com/r/embedded/) — RTOS design discussions.
