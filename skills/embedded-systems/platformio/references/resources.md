# PlatformIO: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [PlatformIO docs](https://docs.platformio.org/en/latest/) — Core CLI, `platformio.ini` options, frameworks, platforms.
- [platformio.ini option reference](https://docs.platformio.org/en/latest/projectconf/index.html) — every section and option, incl. interpolation and `extends`.
- [Advanced scripting](https://docs.platformio.org/en/latest/scripting/index.html) — `extra_scripts`, SCons construction environments, custom targets.
- [Unit testing](https://docs.platformio.org/en/latest/advanced/unit-testing/index.html) — frameworks, native/embedded runners, simulators.
- [PlatformIO Core releases](https://github.com/platformio/platformio-core/releases) — changelog (Apache-2.0).
- [Arduino-ESP32 migration 2.x to 3.0](https://docs.espressif.com/projects/arduino-esp32/en/latest/migration_guides/2.x_to_3.0.html) — API changes when moving off Arduino-ESP32 2.0.17.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| IDE integration | [PlatformIO IDE for VS Code](https://github.com/platformio/platformio-vscode-ide) | Apache-2.0; the reference UI for PlatformIO; stable, low activity repo |
| ESP32 Arduino 3.x/4.x platform | [pioarduino platform-espressif32](https://github.com/pioarduino/platform-espressif32) | Apache-2.0; community fork tracking Espressif releases, own VS Code extension |
| Official ESP32 platform | [platform-espressif32](https://github.com/platformio/platform-espressif32) | Apache-2.0; Arduino 3.x from 8.0.0, Arduino 4.0.0 / IDF 6.1.1 from 9.0.0 ([releases](https://github.com/platformio/platform-espressif32/releases)) |
| STM32 platform | [platform-ststm32](https://github.com/platformio/platform-ststm32) | Apache-2.0; STM32Cube, STM32duino, Zephyr, libopencm3 |
| RP2040/RP2350 Arduino | [platform-raspberrypi (maxgerhardt)](https://github.com/maxgerhardt/platform-raspberrypi) | Apache-2.0; community platform for the Earle Philhower core |
| Emulator for tests | [Renode](https://github.com/renode/renode) | MIT; works with `test_testing_command` |
| WSL2 USB | [usbipd-win](https://github.com/dorssel/usbipd-win) | GPL-3.0; pass boards to WSL2 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Boards, build, upload, monitor | [platformio-mcp](https://github.com/jl-codes/platformio-mcp) | Community, MIT, small project; wraps the `pio` CLI; uploads to real hardware |
| Probe debug: flash, halt, memory, RTT | [embedded-debugger-mcp](https://github.com/adancurusul/embedded-debugger-mcp) | Community, MIT; independent of PlatformIO |

No official PlatformIO MCP server as of Nov 2026; `pio` via shell does everything these wrap.

## Learning (books, courses, guides)
- [PlatformIO tutorials](https://docs.platformio.org/en/latest/tutorials/index.html) — official walk-throughs incl. debugging and unit testing per platform.
- [platform-espressif32 versions table](https://github.com/sivar2311/platform-espressif32-versions) — maps platform releases (official and pioarduino) to Arduino/IDF versions.

## Quick references and cheat sheets
- [Core CLI reference](https://docs.platformio.org/en/latest/core/userguide/index.html) — every `pio` subcommand and flag.
- [Board explorer](https://docs.platformio.org/en/latest/boards/index.html) — board IDs and their debug tools.

## Communities / where experts answer
- [PlatformIO Community](https://community.platformio.org/) — maintainers and experts (maxgerhardt) answer most questions.
- [pioarduino Discord](https://discord.gg/Nutz9crnZr) — fork maintainers.
