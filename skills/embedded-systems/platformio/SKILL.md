---
name: platformio
description: Expert PlatformIO use — platformio.ini environments and inheritance, build_flags and build_src_filter, lib_deps and platform version pinning, frameworks (Arduino, ESP-IDF, Zephyr, STM32Cube), custom boards, extra_scripts (pre/post SCons), pio test (native host and on-target Unity/GoogleTest), debugging, monitor filters, pio check static analysis, pio ci, PIO Remote, and the pioarduino fork for ESP32 Arduino 3.x/4.x. Use when editing platformio.ini, a build fails in pio run, pinning dependencies for reproducible firmware builds, writing an extra_script, setting up pio test or CI, choosing between official espressif32 and pioarduino, or migrating an Arduino sketch to PlatformIO. Mots-clés FR — PlatformIO, fichier platformio.ini, compilation du micrologiciel, dépendances de bibliothèques, figer les versions, build échoue, script de compilation, tests unitaires, intégration continue, migration depuis Arduino, carte de développement
license: MIT
---

# PlatformIO

Engineering rules for the firmware itself live in `embedded-c-firmware`, testing strategy in
`firmware-testing`, probe/fault work in `mcu-bringup-debug`. This skill is how to drive
PlatformIO well.

## Version check (do first)

Run `pio --version`, `pio pkg list` (installed platforms/frameworks per env). Status as of Nov
2026 (check current on GitHub releases):

| Item | Latest seen | Notes |
|---|---|---|
| PlatformIO Core | 6.2.0 (Sep 2026) | Needs Python 3.9+; PVS-Studio removed from `pio check`; `pio run -p` sets upload and monitor port; SCons 4.11 |
| `platformio/espressif32` | 9.0.0 (30 Nov 2026) | 9.0.0: Arduino-ESP32 4.0.0 + ESP-IDF 6.1.1. 8.0.0 (Oct 2026) was the first official release with Arduino 3.x (3.3.12 on IDF 5.5) and ESP-IDF 6.1. Releases 7.x and older ship Arduino 2.0.17 only |
| `pioarduino/platform-espressif32` | 61.04.00 (Nov 2026) | Community fork, tracks Espressif within days: Arduino 4.0.0 on IDF 6.1; `55.03.x` line = Arduino 3.3.x |
| `platformio/ststm32` | 20.1.0 (30 Nov 2026) | STM32duino 3.1.0, Zephyr 4.5 (20.0.0: STM32Cube packages refresh, C0 boards) |

### ESP32 Arduino: official vs pioarduino (decision rule)

- Need the newest chips (P4, C61, H4 class; official 9.0.0 has only initial C5/H2 support) or a
  fix released this week: **pioarduino**: `platform = https://github.com/pioarduino/platform-espressif32/releases/download/61.04.00/platform-espressif32.zip`
  (pin the release URL, never `.../latest`). It has its own VS Code extension ("pioarduino IDE")
  and core installer; don't run both extensions in one VS Code profile.
- Official platform, registry and PlatformIO Labs support: `platform = espressif32 @ 9.0.0` for
  Arduino 4.0.0 (IDF 6.1.1; Bluetooth refactor breaks some libraries), `@ 8.0.0` to stay on
  Arduino 3.3.x.
- Existing projects on `espressif32` 6.x/7.x are on Arduino 2.0.17: moving to 3.x is an API
  migration (LEDC, timers, I2S, WiFi events changed), not a version bump. Read Espressif's
  "Migration from 2.x to 3.0" guide first.

## Professional project setup

```ini
[platformio]
default_envs = esp32s3

[env]                                   ; shared by every env
framework = arduino
monitor_speed = 115200
build_flags = -Wall -Wextra -DCORE_DEBUG_LEVEL=3
lib_deps =
    bblanchon/ArduinoJson @ 7.4.3       ; exact pins: PlatformIO has no lockfile
lib_ldf_mode = chain

[env:esp32s3]
platform = espressif32 @ 8.0.0
board = esp32-s3-devkitc-1
board_build.partitions = partitions.csv
monitor_filters = esp32_exception_decoder, time

[env:native]
platform = native                        ; host tests, no framework
framework =
build_flags = -std=c++17 -fsanitize=address,undefined
lib_deps =
test_framework = unity
```

- **Pin everything**: platform (`@ 8.0.0`), libraries (exact `@x.y.z`, or git URL `#tag`/`#sha`),
  and overridden packages via `platform_packages`. `^`/`~` ranges and unpinned platforms change
  builds under you. `pio pkg outdated` shows what you could update; update in a dedicated commit.
- Structure: `src/` app, `lib/<name>/` private libraries (each with `src/` or flat sources and
  optional `library.json`), `include/` headers, `test/` tests, `boards/` custom boards,
  `scripts/` extra scripts. Reuse with `extends = env:base` and `${env:base.build_flags}`.
- Git: commit `platformio.ini`, `boards/`, `scripts/`, `partitions.csv`, `.vscode/extensions.json`;
  ignore `.pio/`, `.vscode/c_cpp_properties.json`, `.vscode/launch.json` (regenerated).
- `build_unflags` removes platform defaults (e.g. `-std=gnu++11` before adding `-std=gnu++17`).
- `build_src_filter = +<*> -<experimental/>` selects sources per env (old name `src_filter`).
- `pio run -t compiledb` writes `compile_commands.json` for clangd (`vscode-and-zed`).

## Core workflow

1. `pio run -e <env>`; read the first error, not the last. `-v` shows the full compiler lines.
2. `pio run -e <env> -t upload` (`-p PORT` to choose the port); `pio device monitor -e <env>`.
3. Library not found or wrong one picked: check `pio pkg list -e <env>`, the Library Dependency
   Finder mode (`lib_ldf_mode = chain` default, `deep+` follows conditional includes),
   `lib_compat_mode = strict` to reject libraries for other frameworks, and `lib_ignore`.
4. Size: `pio run -t size` and `-t checkprogsize`; inspect the map with
   `build_flags = -Wl,-Map,${BUILD_DIR}/firmware.map`.
5. Clean when switching platform versions: `pio run -t clean` or delete `.pio/build/<env>`.

## Frameworks

| `framework =` | Notes |
|---|---|
| `arduino` | Per-platform core (AVR, ESP32, STM32duino, RP2040 via community platform) |
| `espidf` | Uses IDF CMake under the hood; `sdkconfig.<env>` per env; `pio run -t menuconfig` |
| `arduino, espidf` | Arduino as an IDF component; needs a matching IDF/Arduino pair |
| `zephyr` | Zephyr project in `zephyr/` folder (`prj.conf`, `CMakeLists.txt`); west is not used, so module set is limited |
| `stm32cube` | HAL/LL from STM32Cube packages; no `.ioc` support, see `stm32cube-tools` |

## Advanced techniques

Read [references/cookbook.md](references/cookbook.md) when writing extra scripts, custom board
JSON, custom monitor filters, simulator-based tests, or a CI workflow.

- **extra_scripts** run inside SCons: `pre:` before the platform build script (change flags,
  defines, env vars), `post:` after (add actions on `.elf`/`.bin`, custom targets). One
  `Import("env")` line at top; build-time values via `env.Append(CPPDEFINES=...)`.
- **Custom board**: `boards/<id>.json` copied from the nearest official board, then adjust
  `build.mcu`, `build.f_cpu`, memory sizes, `upload.protocols`, `debug.openocd_target`.
- **Per-env sdkconfig/partitions** for ESP32 variants; `board_build.filesystem = littlefs` and
  `pio run -t uploadfs` for data partitions.
- **Monitor filters**: `esp32_exception_decoder` turns backtraces into file:line (needs the
  same `.elf` that is running), `log2file`, `time`, `send_on_enter`, `hexlify`. Custom filters
  are Python classes in `monitor/filter_<name>.py`.

## Testing

- `test/test_<suite>/test_main.cpp` per suite; Unity by default (`test_framework = unity`,
  also `googletest`, `doctest`, `custom`). The macro `PIO_UNIT_TESTING` is defined in test
  builds: guard your `main()`/`setup()` with it if `test_build_src = yes`.
- Native: `pio test -e native` needs a host compiler on PATH (on Windows use MSYS2/MinGW or
  run under WSL2). Keep hardware-free logic in `lib/` so native tests can link it.
- On target: `pio test -e esp32s3 --upload-port COM5`; add `delay(2000)` before `UNITY_BEGIN()`
  on boards that reset when the serial port opens. Filter with `-f`/`-i`; `--without-uploading`
  to rerun against already flashed firmware.
- Emulators: `test_testing_command` launches QEMU/Renode/simavr with the built firmware.

## Debugging

`debug_tool = stlink | jlink | cmsis-dap | esp-prog | esp-builtin`, `debug_init_break = tbreak setup`,
`debug_build_flags = -O0 -g3 -ggdb3`, `debug_svd_path` for peripheral views. `pio debug
--interface=gdb -- -x .pioinit` starts a GDB session from the shell. ESP32-S3/C3/C6 have a
built-in USB-JTAG: `debug_tool = esp-builtin`, no external probe.

## Static analysis and CI

- `pio check -e <env> --fail-on-defect=high` with `check_tool = cppcheck, clangtidy`,
  `check_skip_packages = yes` (don't analyze framework code), `check_flags`.
- CI: cache `~/.platformio` (key on `platformio.ini` hash), `pip install platformio==6.2.0`,
  `pio run`, `pio test -e native`, `pio check`. For libraries/examples: `pio ci --lib=. --board=uno
  --board=esp32dev examples/Basic`.
- Set `PLATFORMIO_DISABLE_UPGRADE_CHECK=1` (Core 6.2+) and a fixed `PLATFORMIO_CORE_DIR` in CI.
- **PIO Remote** (`pio remote agent start`, `pio remote run -t upload`, `pio remote test`)
  needs a PlatformIO account and the cloud relay; users reported a full outage in Sep 2026.
  For HIL in CI prefer a self-hosted runner next to the boards (`firmware-testing`).

## Integration

- `arduino-development`: migrating a sketch: rename `.ino` to `src/main.cpp`, add
  `#include <Arduino.h>` and forward declarations, move libraries to `lib_deps` with pins.
- Native SDKs: ESP-IDF's own `idf.py`, Zephyr `west`, and STM32CubeMX (`stm32cube-tools`)
  get new features first; leave PlatformIO when you need full Kconfig/west modules/CubeMX flows.
- `serial-terminals` for richer monitors; `logic-analyzers` for bus validation;
  `cpp-engineering` for C++ standards and clang-tidy config.

## Traps and fixes

| Symptom | Cause / fix |
|---|---|
| Build changed overnight with no code change | Unpinned platform or `^` lib ranges; pin exact versions |
| `Arduino.h` missing in a library | Library is IDF/framework-agnostic or LDF missed it: `lib_compat_mode`, `lib_ldf_mode = deep+` |
| ESP32 code uses 3.x APIs but build is 2.0.17 | Official `espressif32` older than 8.0, or old cached platform: pin `@ 8.0.0` (3.3.x), `@ 9.0.0` (4.0.0) or pioarduino |
| Both pioarduino and PlatformIO extensions installed | Conflicting cores; keep one per VS Code profile |
| Upload works, monitor prints garbage | `monitor_speed` differs from `Serial.begin`; ESP32 boot ROM prints at 115200 |
| Windows "FileNotFoundError" extracting packages | Path length limit: enable long paths or shorter `PLATFORMIO_CORE_DIR` (`C:\pio`) |
| Slow builds in WSL2 | Project under `/mnt/c`; keep it in the Linux filesystem |
| WSL2 sees no serial port | `usbipd attach --wsl --busid X-Y`, or upload from Windows |
| Native test links app `main` | Guard with `#ifndef PIO_UNIT_TESTING` or `test_build_src = no` |

## High-value shortcuts (VS Code PlatformIO IDE)

Ctrl+Alt+B build · Ctrl+Alt+U upload · Ctrl+Alt+S serial monitor ·
F5 start debugging. The status bar env switcher picks the active env for IntelliSense.

## Licensing and platform notes

PlatformIO Core and IDE are Apache-2.0; PIO Remote and account features are a hosted service.
Windows + WSL2: building in WSL is fine; flashing needs the device passed through with
`usbipd`, and 1200-baud-touch bootloaders (native USB boards) re-enumerate, so re-attach or
upload from Windows. Linux: install `99-platformio-udev.rules`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Every env builds from a clean clone with platform and libraries pinned exactly.
- `pio test -e native` (and target tests when hardware matters) pass in CI.
- `pio check` is clean or each defect is justified.
- Uploading and monitoring work with the port and speed set in `platformio.ini`.
