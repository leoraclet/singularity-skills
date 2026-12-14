# Firmware Testing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ThrowTheSwitch (Unity, CMock, Ceedling)](https://www.throwtheswitch.org/) — C unit test framework, mock generator, and build runner.
- [GoogleTest / GoogleMock](https://google.github.io/googletest/) — C++ tests and mocks for firmware compiled on host.
- [CppUTest](https://cpputest.github.io/) — C/C++ test harness with memory-leak detection, used in Grenning's TDD book.
- [Zephyr Test Framework (ztest) and Twister](https://docs.zephyrproject.org/latest/develop/test/index.html) — on `native_sim`, QEMU and hardware.
- [QEMU documentation](https://www.qemu.org/docs/master/) — Arm/RISC-V machine emulation for boot and integration tests.
- [Renode documentation](https://renode.readthedocs.io/) — multi-node SoC simulation with Robot Framework tests.
- [pytest-embedded](https://docs.espressif.com/projects/pytest-embedded/en/latest/) — pytest plugin for flashing and talking to targets (ESP-IDF, serial, QEMU).
- [labgrid](https://labgrid.readthedocs.io/) — Python/pytest framework that models HIL rigs (power, serial, USB, flashing) as code; LGPL-2.1.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| C unit tests + mocks | [Ceedling](https://www.throwtheswitch.org/ceedling) | MIT; Unity + CMock + build/coverage |
| C++ tests | [GoogleTest](https://github.com/google/googletest) | BSD-3 |
| Fake functions | [fff](https://github.com/meekrosoft/fff) | MIT; single-header C fakes; stable, low activity |
| Emulation | [Renode](https://renode.io/) | MIT; scriptable peripherals, CI-friendly |
| Emulation (ESP32/RP2040/AVR) | [Wokwi](https://wokwi.com/) | Free tier for hobby; paid CI plans |
| Fuzzing | [libFuzzer](https://llvm.org/docs/LibFuzzer.html) | Apache-2.0 with LLVM exception; fuzz parsers on host |
| Sanitizers | [ASan/UBSan (Clang/GCC)](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html) | Built into compilers |
| Coverage | [gcovr](https://gcovr.com/) / lcov | BSD-3 / GPL-2.0; HTML and Cobertura reports |
| Flashing in HIL | [probe-rs](https://probe.rs/), [OpenOCD](https://openocd.org/), [pyOCD](https://pyocd.io/) | Apache-2.0/MIT, GPL-2.0, Apache-2.0 |
| HIL acceptance tests | [Robot Framework](https://robotframework.org/) | Apache-2.0; also drives Renode |
| Size tracking in CI | [Bloaty](https://github.com/google/bloaty) | Apache-2.0; diff flash/RAM between builds |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| ESP32/RP2040/AVR simulation in CI | [Wokwi CLI MCP](https://github.com/wokwi/wokwi-cli) | Official (Wokwi), MIT; `wokwi-cli mcp`, experimental; needs a Wokwi token (paid CI plans) |
| Probe debug: flash, halt, memory, registers, RTT | [embedded-debugger-mcp](https://github.com/adancurusul/embedded-debugger-mcp) | Community, MIT; probe-rs native or OpenOCD via GDB RSP; stdio; writes to real hardware |
| UART / USB serial console | [serial-mcp](https://github.com/qarnet/serial-mcp) | Community, MIT, small community project; list/open ports, read/write; stdio |

No mature MCP server as of Nov 2026 for Renode or Ceedling; drive them via `renode`/Robot Framework and `ceedling` in shell.

## Learning (books, courses, guides)
- Test-Driven Development for Embedded C (James W. Grenning, Pragmatic Bookshelf) — the standard text on host-based firmware TDD and fakes.
- [Memfault Interrupt blog: unit testing and CI posts](https://interrupt.memfault.com/) — Ceedling/CppUTest setup, HIL rigs, code-size CI.
- [Embedded Artistry](https://embeddedartistry.com/) — testing and abstraction-layer articles.
- [Memfault: Embedded C/C++ unit testing basics](https://interrupt.memfault.com/blog/unit-testing-basics) — host testing with CppUTest, fakes and stubs for firmware.

## Quick references and cheat sheets
- [Unity assertion reference](https://github.com/ThrowTheSwitch/Unity/blob/master/docs/UnityAssertionsReference.md) — every `TEST_ASSERT_*` macro.
- [Zephyr Twister docs](https://docs.zephyrproject.org/latest/develop/test/twister.html) — testcase.yaml and platform filters.

## Communities / where experts answer
- [ThrowTheSwitch forums/GitHub](https://github.com/ThrowTheSwitch) — Unity/CMock/Ceedling issues.
- [Renode GitHub issues](https://github.com/renode/renode/issues) — emulation questions and bug reports.
- [r/embedded](https://www.reddit.com/r/embedded/) — testing practice discussions.
