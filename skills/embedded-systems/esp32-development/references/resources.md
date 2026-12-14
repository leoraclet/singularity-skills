# ESP32 development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ESP-IDF Programming Guide (stable)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/) — switch the chip selector to your target; API, Kconfig, security, power.
- [ESP-IDF partition tables](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/partition-tables.html) — CSV format, OTA layout, offsets.
- [ESP-IDF security overview](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/security/security.html) — secure boot v2, flash encryption, NVS encryption, production workflows.
- [ESP-IDF 6.0 migration guide](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/migration-guides/release-6.x/6.0/index.html) — removed drivers, PSA crypto, libc change.
- [ESP-IDF support periods](https://github.com/espressif/esp-idf/blob/master/SUPPORT_POLICY.md) — which releases still get fixes.
- [ESP hardware design guidelines](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32/) — power, strapping, RF layout per chip.
- [Espressif product selector](https://products.espressif.com/) — chips and modules compared.
- [Arduino-ESP32 docs](https://docs.espressif.com/projects/arduino-esp32/en/latest/) — core API, Arduino as an IDF component.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| SDK | [ESP-IDF](https://github.com/espressif/esp-idf) | Apache-2.0; official framework |
| Installer | [EIM (idf-im-ui)](https://github.com/espressif/idf-im-ui) | Apache-2.0; installs and switches IDF versions, CLI and GUI |
| IDE | [ESP-IDF VS Code extension](https://github.com/espressif/vscode-esp-idf-extension) | Apache-2.0; build, flash, JTAG debug, menuconfig UI |
| Flash/eFuse/signing | [esptool](https://github.com/espressif/esptool) | GPL-2.0; esptool, espefuse, espsecure |
| Monitor | [esp-idf-monitor](https://github.com/espressif/esp-idf-monitor) | Apache-2.0; backtrace decode, core dump trigger |
| JTAG | [openocd-esp32](https://github.com/espressif/openocd-esp32) | GPL; Espressif fork with all targets |
| Components | [ESP Component Registry](https://components.espressif.com/) | Versioned drivers and libraries for `idf.py add-dependency` |
| Thread border router | [esp-thread-br](https://github.com/espressif/esp-thread-br) | Apache-2.0; Wi-Fi SoC + 802.15.4 RCP reference |
| Zigbee | [esp-zigbee-sdk](https://github.com/espressif/esp-zigbee-sdk) | Apache-2.0 |
| Wi-Fi for P4 | [esp-hosted-mcu](https://github.com/espressif/esp-hosted-mcu) | Host MCU uses a C6/C5 as network co-processor |
| Simulation | [Wokwi](https://wokwi.com/) | Free tier; ESP32/S3/C3/C6 simulation, CI via wokwi-cli |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Build, flash, monitor an IDF project | [`idf.py mcp-server`](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-guides/tools/idf-py.html) | Espressif, Apache-2.0; recent IDF, needs the `mcp` feature via EIM; check your IDF version has it |
| UART / USB serial console | [serial-mcp](https://github.com/qarnet/serial-mcp) | Community, MIT, small project |

## Learning (books, courses, guides)
- [ESP-IDF examples](https://github.com/espressif/esp-idf/tree/master/examples) — reference code for every subsystem; start from the closest one.
- [Espressif developer portal](https://developer.espressif.com/) — articles on OTA, security, Matter, low power.

## Quick references and cheat sheets
- [idf.py reference](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/tools/idf-py.html) — every subcommand.
- [Fatal errors guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/fatal-errors.html) — panic types and what they mean.

## Communities / where experts answer
- [ESP32 forum](https://esp32.com/) — Espressif engineers answer.
- [ESP-IDF GitHub issues](https://github.com/espressif/esp-idf/issues) — search before reporting; maintainers active.
- [r/esp32](https://www.reddit.com/r/esp32/) — hobby and hardware questions.
