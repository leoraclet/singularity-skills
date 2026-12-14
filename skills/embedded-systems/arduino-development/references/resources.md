# Arduino development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Arduino language reference](https://docs.arduino.cc/language-reference/) — core API (`millis`, `attachInterrupt`, `PROGMEM`, `F()`).
- [Arduino CLI docs](https://docs.arduino.cc/arduino-cli/) — commands, configuration keys, [sketch project file (profiles)](https://docs.arduino.cc/arduino-cli/sketch-project-file/).
- [Arduino IDE 2 docs](https://docs.arduino.cc/software/ide/) — debugger, Serial Plotter, preferences.
- [Arduino library specification](https://arduino.github.io/arduino-cli/latest/library-specification/) — `library.properties`, folder layout.
- [Arduino platform specification](https://arduino.github.io/arduino-cli/latest/platform-specification/) — `platform.txt`/`boards.txt` properties you can override with `--build-property`.
- [Arduino-ESP32 docs](https://docs.espressif.com/projects/arduino-esp32/en/latest/) — ESP32 core API and migration guides.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| CLI builds | [arduino-cli](https://github.com/arduino/arduino-cli) | GPL-3.0; everything the IDE does, scriptable |
| IDE | [Arduino IDE 2](https://github.com/arduino/arduino-ide) | AGPL-3.0; Theia-based, bundles arduino-cli |
| CI setup | [setup-arduino-cli](https://github.com/arduino/setup-arduino-cli) | MIT; installs a pinned arduino-cli in GitHub Actions |
| CI multi-board compile | [compile-sketches](https://github.com/arduino/compile-sketches) | GPL-3.0; size deltas and warnings reports on PRs |
| Library/sketch linting | [arduino-lint](https://github.com/arduino/arduino-lint) | GPL-3.0; Library Manager compliance |
| ESP32 core | [arduino-esp32](https://github.com/espressif/arduino-esp32) | LGPL-2.1 |
| RP2040/RP2350 core | [arduino-pico](https://github.com/earlephilhower/arduino-pico) | LGPL-2.1; Pico SDK features exposed |
| Simulation | [Wokwi](https://wokwi.com/) | Free tier; simulates AVR/ESP32/RP2040 sketches, CI via wokwi-cli |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| UART / USB serial console | [serial-mcp](https://github.com/qarnet/serial-mcp) | Community, MIT, small project; read/write the board's serial port |

No mature arduino-cli MCP server as of Nov 2026 (the ones found are small, some unlicensed); run `arduino-cli` via shell.

## Learning (books, courses, guides)
- [Arduino built-in examples](https://docs.arduino.cc/built-in-examples/) — official patterns incl. BlinkWithoutDelay.
- [Nick Gammon: interrupts](https://www.gammon.com.au/interrupts) — deep, practical ISR guide for AVR.
- [Majenko: The Evils of Arduino Strings](https://hackingmajenkoblog.wordpress.com/2016/02/04/the-evils-of-arduino-strings/) — heap fragmentation explained.

## Quick references and cheat sheets
- [arduino-cli command reference](https://arduino.github.io/arduino-cli/latest/commands/arduino-cli/) — every subcommand and flag.
- [AVR libc pgmspace](https://www.nongnu.org/avr-libc/user-manual/group__avr__pgmspace.html) — `PROGMEM` and `pgm_read_*` reference.

## Communities / where experts answer
- [Arduino Forum](https://forum.arduino.cc/) — large, active, with core maintainers.
- [Arduino Stack Exchange](https://arduino.stackexchange.com/) — specific questions.
