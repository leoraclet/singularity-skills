---
name: arduino-development
description: Expert Arduino work with Arduino IDE 2.x and arduino-cli — .ino sketch structure, cores and Board Manager URLs (ESP32, RP2040, STM32duino), library management and version pinning, sketch.yaml build profiles, arduino-cli compile/upload/monitor in scripts and CI (compile-sketches action, arduino-lint), Serial Plotter, on-board debugging, AVR memory traps (String, F(), PROGMEM), non-blocking millis() patterns, ISR rules, and moving a sketch to PlatformIO or a native SDK. Use when writing or reviewing an Arduino sketch or library, a sketch runs out of RAM or resets randomly, pinning cores and libraries for reproducible builds, automating builds with arduino-cli, or deciding when to leave Arduino. Mots-clés FR — carte Arduino, croquis Arduino, programme .ino, bibliothèque Arduino, manque de mémoire RAM, redémarrage aléatoire, compilation en ligne de commande, téléversement, moniteur série, interruption, micrologiciel, carte de développement
license: MIT
---

# Arduino development

General firmware rules (volatile, atomic access, timeouts) are in `embedded-c-firmware`; boot
and probe problems in `mcu-bringup-debug`. This skill is the Arduino-specific layer.

## Version check (do first)

`arduino-cli version`, IDE Help → About, `arduino-cli core list` (installed core versions).
Status as of Nov 2026 (check current on GitHub releases):

| Item | Latest seen | Notes |
|---|---|---|
| Arduino IDE | 2.3.11 (Nov 2026) | Bundles arduino-cli; the 1.8.x IDE is legacy |
| arduino-cli | 1.6.0 (Nov 2026) | 1.x keeps backward compatibility within the major; `profile` commands (create, lib add, set-default) from 1.4; `dir:` libraries in profiles from 1.3; uses `GITHUB_TOKEN` for downloads from 1.6 |
| Arduino-ESP32 core | 4.0.0 (Nov 2026, ESP-IDF 6.1) | Major: Bluetooth stack refactor and IDF 6 changes break libraries; 3.3.x stays the conservative choice |

Third-party cores move independently of the IDE; the core version decides behavior far more
than the IDE version. Record core + library versions with every build you ship.

## Professional setup

- Board Manager URLs (IDE: Preferences → Additional boards manager URLs; CLI:
  `arduino-cli config add board_manager.additional_urls <url>`):
  - ESP32: `https://espressif.github.io/arduino-esp32/package_esp32_index.json`
  - RP2040/RP2350 (Earle Philhower core): `https://github.com/earlephilhower/arduino-pico/releases/download/global/package_rp2040_index.json`
  - STM32duino: `https://github.com/stm32duino/BoardManagerFiles/raw/main/package_stmicroelectronics_index.json`
- IDE preferences that matter: Compiler warnings "All", verbose output for compile and upload
  on (errors are only legible there), sketchbook on a local disk (not a synced folder).
- **Pin builds with `sketch.yaml` profiles**: the IDE's global libraries folder has no pinning,
  and two sketches needing different versions of one library break each other.

```yaml
# sketch.yaml, next to the .ino
default_profile: esp32s3
profiles:
  esp32s3:
    fqbn: esp32:esp32:esp32s3:CDCOnBoot=cdc
    platforms:
      - platform: esp32:esp32 (3.3.13)
        platform_index_url: https://espressif.github.io/arduino-esp32/package_esp32_index.json
    libraries:
      - ArduinoJson (7.4.3)
      - dir: libraries/MyDriver          # vendored local library (CLI 1.3+)
  uno:
    fqbn: arduino:avr:uno
    platforms:
      - platform: arduino:avr (1.8.8)
```

`arduino-cli compile --dump-profile` prints a profile matching the current build; `arduino-cli
profile create --profile NAME --fqbn FQBN`, `profile lib add Lib@1.2.3 -m NAME`. A profile
build ignores globally installed cores/libraries, so it is reproducible. Check the
`arduino:avr` version against `arduino-cli core list` before pinning.
- Git: commit the sketch folder with `sketch.yaml`; ignore `build/` and IDE caches.

## Sketch structure rules

- Folder name must equal the main `.ino` name. Extra `.ino` files are concatenated after the
  main one in alphabetical order; prototypes are auto-generated, which fails for functions
  using types declared later, default arguments, or templates. Past ~300 lines, move code to
  `.h`/`.cpp` pairs (normal C++ rules, no auto-prototypes) or `src/` subfolders (compiled
  recursively).
- `setup()` initializes and returns; `loop()` must return fast (cooperative scheduling,
  watchdogs, Wi-Fi stacks on ESP32/ESP8266 run between iterations).
- Libraries: declare `depends=` in `library.properties`; run `arduino-lint --library-manager
  update` before publishing.

## Core patterns

**Non-blocking timing** (replace every `delay()` outside `setup()`):

```cpp
static uint32_t last = 0;
const uint32_t PERIOD_MS = 250;
if (millis() - last >= PERIOD_MS) {   // unsigned subtraction survives the 49.7-day rollover
  last += PERIOD_MS;                  // += keeps a fixed rate; = millis() avoids catch-up bursts
  toggleLed();
}
```

Never compare `millis() > deadline` (breaks at rollover). `micros()` wraps every ~71 minutes.
Build state machines (`switch (state)`) instead of nested waits.

**ISR rules**
- Attach with `attachInterrupt(digitalPinToInterrupt(pin), isr, FALLING)`; on ESP32 mark the
  handler `IRAM_ATTR`.
- In the ISR: set a `volatile` flag or counter, nothing else. No `Serial`, `delay()`,
  `millis()` advancing (it does not advance inside an ISR on AVR), heap, or I2C/SPI library
  calls.
- Read multi-byte shared variables with interrupts off on AVR (8-bit core):
  `noInterrupts(); uint32_t c = count; interrupts();`.

## AVR memory traps (2 KB RAM on ATmega328P)

| Trap | Fix |
|---|---|
| `String` concatenation fragments the heap; random resets after hours | Fixed `char` buffers + `snprintf`; or `String.reserve()` once in `setup()` |
| String literals copied to RAM | `Serial.print(F("text"))`; tables with `PROGMEM` + `pgm_read_byte/word`, `strcpy_P` |
| "Low memory available" warning, globals above ~75% | Stack collides with heap at runtime: shrink buffers, move constants to flash |
| Large local arrays | Make them `static` or global so the size shows in the build report |
| `float` printf | AVR `printf` lacks `%f`; use `dtostrf` or integers in fixed point |

Measure free RAM at runtime (stack pointer minus heap end) during the worst case, not at boot.
ESP32/RP2040 have far more RAM, but `String` fragmentation still kills long-running devices.

## Automation and CI

Read [references/cli-ci.md](references/cli-ci.md) when scripting arduino-cli or writing a CI
workflow (setup-arduino-cli, compile-sketches matrix, arduino-lint, caching).

```bash
arduino-cli core update-index && arduino-cli core install esp32:esp32@3.3.13
arduino-cli compile --profile esp32s3 --warnings all --export-binaries .
arduino-cli upload -p /dev/ttyACM0 --profile esp32s3 .
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
arduino-cli compile -b arduino:avr:uno --build-property "compiler.cpp.extra_flags=-DDEBUG=1" .
```

`--git-url`/`--zip-path` library installs need `library.enable_unsafe_install` set to true:
prefer profile pins over that.

## Debugging and plotting

- **Serial Plotter** (IDE 2): one line per sample, `name:value` pairs separated by commas
  or spaces (`temp:21.5,set:22.0`), `\n` terminated, at the monitor's baud rate. Keep the rate
  under a few hundred lines per second or the UI lags.
- **On-board debugging** (IDE 2 Debug button, `arduino-cli debug`): only where the core
  declares debug support and a probe/built-in debugger exists (e.g. SAMD with a probe, RP2040
  with Picoprobe/Debug Probe, ESP32-S3/C3/C6 built-in USB-JTAG, Arduino Uno R4 and Nano ESP32
  per their docs). Classic AVR boards (Uno R3, Nano) have no debugger path: use Serial logs and a
  logic analyzer (`logic-analyzers`).
- Optimization: turn on the IDE 2 "Optimize for Debugging" toggle (where the core supports it) before a
  debug session, or variables show as optimized out.

## Leaving Arduino (decision rule)

| Need | Move to |
|---|---|
| Multiple targets, pinned deps, unit tests, CI, clang-tidy | `platformio` (keeps the Arduino API) |
| Full ESP-IDF features (Kconfig, partitions, secure boot, OTA design) | ESP-IDF, with Arduino as a component during the transition |
| STM32 peripherals beyond STM32duino, CubeMX config, low power | STM32Cube (`stm32cube-tools`) |
| RP2040 PIO, multicore control, tight USB | Pico SDK (or keep the Philhower core, which exposes most of it) |

Migration to PlatformIO: `.ino` becomes `src/main.cpp` with `#include <Arduino.h>` and
explicit prototypes; libraries go to `lib_deps` with the same pinned versions; board options
(`CDCOnBoot`, partition scheme) map to `board_build.*`/`build_flags`.

## Traps and fixes

| Symptom | Cause / fix |
|---|---|
| "was not declared in this scope" for your own function | Auto-prototype failed: add the prototype or move to `.cpp`/`.h` |
| Library compiles in one sketch, not another | Different global library version or a duplicate library picked: check verbose "Multiple libraries were found", pin via profile |
| Upload timeout on ESP32 | Hold BOOT, check USB cable (data lines), close the Serial Monitor holding the port |
| Native-USB boards (Leonardo, SAMD, RP2040) vanish after upload | Port changes on reset; double-tap reset for bootloader; select the new port |
| WSL2 arduino-cli sees no port | `usbipd attach --wsl --busid X-Y`, re-attach after the board re-enumerates; or upload from Windows |
| Sketch works on Uno, fails on ESP32 | `int` is 32-bit, different pin capabilities and strapping pins (`mcu-bringup-debug`), watchdog from blocking `loop()` |

## High-value shortcuts (IDE 2)

Ctrl+R verify · Ctrl+U upload · Ctrl+Shift+U upload using programmer · Ctrl+Alt+S export
compiled binary · Ctrl+Shift+M serial monitor · Ctrl+T auto format · Ctrl+Shift+F find in files ·
Ctrl+/ comment. Serial Plotter has no default shortcut (Tools menu).

## Licensing and platform notes

IDE (AGPL-3.0) and arduino-cli (GPL-3.0) are free; cores and libraries carry their own
licenses (LGPL is common for cores: shipping closed firmware is fine, but check obligations).
Windows: drivers for CH340/CP210x clones come from the chip vendors. Linux: add the user to
`dialout` (or `uucp` on Arch) for serial access.

Moving an ESP32 sketch to ESP-IDF (Arduino as a component, partitions, secure boot): see `esp32-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The sketch builds from a clean machine with `arduino-cli compile --profile <name>` (core and
  libraries pinned).
- No `delay()` in `loop()` paths that must stay responsive; ISRs only set volatile state.
- On AVR, globals leave headroom and the worst-case free RAM was measured.
- CI compiles every supported board.
