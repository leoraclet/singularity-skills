---
name: stm32cube-tools
description: Expert use of ST's STM32Cube toolchain — STM32CubeMX (.ioc pin/clock config, code generation, CMake output, headless scripts), STM32CubeIDE 2.x (no built-in CubeMX), STM32CubeIDE for Visual Studio Code extension, STM32CubeProgrammer and STM32_Programmer_CLI (flash, erase, option bytes, RDP, read-out, OTP, external loaders, SWD/JTAG/UART/USB DFU bootloader), STM32CubeCLT, ST-LINK GDB server, OpenOCD, SWV/ITM trace, Fault Analyzer, Live Expressions, HAL vs LL, and headless CI builds. Use when working with .ioc files, regenerating CubeMX code without losing USER CODE, flashing or protecting an STM32 from a script, setting option bytes or RDP, debugging an STM32 in CubeIDE or VS Code, or building an STM32 project in CI. Mots-clés FR — STM32, STM32CubeMX, STM32CubeIDE, STM32CubeProgrammer, fichier .ioc, génération de code, flasher un STM32, octets d'option, protection en lecture, débogage, intégration continue, micrologiciel, carte de développement
license: MIT
---

# STM32Cube tools

Domain rules (fault decoding, ISR safety, clock/boot pitfalls) live in `mcu-bringup-debug` and
`embedded-c-firmware`; this skill is how to drive ST's tools fast and safely.

## Version check (do first)

Read the installed versions first (`STM32_Programmer_CLI --version`, CubeIDE Help → About,
and the `MxCube.Version=` key in the `.ioc`, which records the CubeMX that last saved it).
Status as of Nov 2026 (check current on st.com / community.st.com):

| Tool | Latest seen | What changed that matters |
|---|---|---|
| STM32CubeMX | 6.19.0 (Nov 2026) | Standalone only; CMake project output; dark mode; "Compare projects" |
| STM32CubeIDE | 2.3.0 (Nov 2026) | **2.0 removed the embedded CubeMX**: `.ioc` opens the standalone CubeMX, then you import/refresh. 2.0 also dropped the login. 2.1 added CMake presets support and ST Arm Clang. 2.3 offers GCC 15.3 and CMake 4.4 |
| STM32CubeIDE for VS Code | 3.11 (Sep 2026) | 3.x is a breaking rewrite: Bundle Manager downloads CLI tools (replaces STM32CubeCLT), device support from CMSIS-Pack DFPs, new ST debug adapter (ST-LINK + J-Link), clangd indexing, `cube` CLI wrapper |
| STM32CubeProgrammer | 2.23 (Jun 2026) | Linux Arm64 CLI (Raspberry Pi as a flashing station); users report slower CLI connects on Windows vs 2.22 |
| STM32CubeCLT | 1.22 (Jun 2026) | GCC + CMake + Ninja + CubeProgrammer + ST-LINK GDB server + SVDs, aligned with CubeIDE releases |

Pin the CubeMX version per project: opening a `.ioc` in a newer CubeMX offers to migrate it, and
the migrated file and generated code no longer match teammates' older CubeMX.

## Professional setup

- **Generator settings (Project Manager)**: "Generate peripheral initialization as a pair of
  .c/.h files per peripheral" on; "Keep User Code when re-generating" on; "Delete previously
  generated files when not re-generated" on; copy only necessary library files. Pick the
  toolchain once: **CMake** for VS Code/CI/any editor, **STM32CubeIDE** for the Eclipse IDE.
- **CMake output layout**: top-level `CMakeLists.txt` and `CMakePresets.json` are yours (add
  sources, flags, tests); `cmake/stm32cubemx/CMakeLists.txt` is regenerated every time: never
  edit it. `cmake/gcc-arm-none-eabi.cmake` is the toolchain file.
- **Git**: commit the `.ioc`, generated `Core/`, `Drivers/` (or fetch HAL as a pinned submodule
  from the `STMicroelectronics/stm32<family>xx-hal-driver` repos), linker script, `.mxproject`
  is optional. Ignore `build/`, `Debug/`, `Release/`, `.settings/` personal files, `*.launch`
  only if they carry local paths. Treat a `.ioc` diff as a review item: regenerate in the same
  commit so code and config never drift.
- **CubeIDE workspace**: one workspace per product, not per project; in CubeIDE 2.x press F5
  (refresh) after CubeMX regenerates, since the project tree does not auto-refresh.
- Firmware package (`STM32Cube FW_xx Vx.y.z` in the `.ioc`) is part of the build: record it,
  and update it deliberately (read its release notes; HAL changes behavior across versions).

## Core workflow: config to running code

1. CubeMX: pinout, clock tree (resolve every red box; enter the real HSE/LSE frequency),
   middleware, NVIC priorities (see `embedded-c-firmware`), DMA. Set unused pins to analog.
2. Generate. Write code only between `/* USER CODE BEGIN x */` and `/* USER CODE END x */`.
   Anything else is overwritten. Better: keep application code in your own files and call it
   from one line in a USER CODE block of `main.c`.
3. Build (CubeIDE, `cmake --preset Debug && cmake --build --preset Debug`, or VS Code).
4. Flash and debug with the ST-LINK GDB server (default in CubeIDE) or OpenOCD.
5. Before release: `STM32_Programmer_CLI` script for flash + verify + option bytes (below).

**Regeneration safety rules**
- Before regenerating: commit. After: `git diff` and look for deleted USER CODE (blocks
  renamed between CubeMX versions or removed when a peripheral is disabled lose their contents).
- Never move or rename USER CODE markers; CubeMX matches them by name.
- Changes to HAL MSP callbacks, `stm32xxxx_it.c`, and linker scripts are regenerated too; put
  custom linker sections in a copy of the linker script you reference from CMake/IDE settings.
- Disabling "Generate code in main for peripheral init" is how to own init order yourself.

## HAL vs LL

| Use | When |
|---|---|
| HAL | Default; portable across families; required by most middleware (USB, FatFs, LwIP) |
| LL | ISR-hot paths, tight size/latency budgets, peripherals HAL wraps poorly (simple GPIO/timer/UART polling) |
| Mixed | Per peripheral in Project Manager → Advanced Settings; don't drive one peripheral with both |

HAL callbacks (`HAL_UART_RxCpltCallback`) run in interrupt context: same ISR rules apply.
`HAL_Delay` and HAL timeouts depend on SysTick (or the timebase timer chosen when an RTOS owns
SysTick; CubeMX warns: pick TIM6/TIM7 as HAL timebase with FreeRTOS/ThreadX).

## STM32_Programmer_CLI essentials

Read [references/programmer-cli.md](references/programmer-cli.md) when scripting flashing,
option bytes, RDP, OTP, external loaders, or bootloader (UART/USB DFU) connections.

```bash
STM32_Programmer_CLI -l                                     # list probes / serial / DFU ports
STM32_Programmer_CLI -c port=SWD freq=4000 mode=UR -w build/app.elf -v -rst
STM32_Programmer_CLI -c port=SWD -ob displ                  # read option bytes before changing any
```

Hard rules: read option bytes before writing them; never script RDP level 2 (permanent on most
families) or a production lock without the user confirming the exact command; RDP 1 to 0
mass-erases flash, which is a feature for recovery and data loss if unintended.

## Debugging in the tools

- **ST-LINK GDB server** (CubeIDE, CubeCLT): supports Live Expressions and SWV. OpenOCD is the
  choice for non-ST probes, multi-target, or `program ... verify reset exit` one-liners. SEGGER
  J-Link GDB server works in both IDEs.
- **Live Expressions**: sampled in the background while running; global/static variables only.
- **SWV/ITM** (Cortex-M3/M4/M7/M33; not M0/M0+): SWO pin wired (often PB3), core clock in the
  SWV settings = actual HCLK, enable ITM port 0, start trace before resuming. Route `printf`
  via `_write()` to `ITM_SendChar()`. Garbage output means a clock mismatch.
- **Fault Analyzer** (CubeIDE): decodes CFSR/HFSR and the stacked PC on a HardFault; verify
  its conclusion with the register method in `mcu-bringup-debug`.
- **Connect under reset** (`mode=UR` / debug config "Connect under reset") when firmware
  disables SWD pins, enters low power, or crashes early. Enable `DBGMCU` low-power debug bits
  in debug builds only.
- VS Code 3.x: debug configs use the ST debug adapter type; peripheral registers via SVD
  in the peripheral inspector; RTOS-aware views for FreeRTOS and ThreadX.

## Automation and CI

Read [references/headless-ci.md](references/headless-ci.md) for CubeMX scripts, CubeIDE
headless builds, CubeCLT Docker images, and a CI job.

- Prefer the CMake toolchain output + CubeCLT (or a pinned `arm-none-eabi-gcc`) in CI over
  headless CubeIDE: faster, no Eclipse workspace, same commands locally.
- Regenerate-in-CI check: run CubeMX headless on the `.ioc` and fail if `git diff` is not empty.
- Size gate: `arm-none-eabi-size build/app.elf`; compare against the previous build.

## Integration

- `platformio` can build STM32 with `framework = stm32cube` (HAL only, no CubeMX `.ioc`
  awareness); generate with CubeMX and point PlatformIO at the sources only if you accept
  maintaining that glue.
- `vscode-and-zed`: clangd + CMake Tools on the CubeMX CMake output works without ST's extension.
- `serial-terminals` for the ST-LINK virtual COM port; `logic-analyzers` to confirm buses and
  SWO timing on the wire; `firmware-testing` for host tests and HIL flashing via the CLI.
- `cpp-engineering` for C++ in CubeMX projects: keep the generated `main.c` and call into C++
  through an `extern "C"` entry point, so regeneration keeps working.

## Traps and fixes

| Symptom | Cause / fix |
|---|---|
| User code gone after Generate | Written outside USER CODE blocks or marker renamed; restore from git, move code to own files |
| `.ioc` opens in wrong tool or old CubeIDE | 2.x needs standalone CubeMX; set file association to CubeMX |
| Project tree stale after regenerate (CubeIDE 2.x) | Refresh (F5); known limitation |
| "No ST-LINK detected" / target not found | Driver (Windows ST-LINK USB driver), old probe firmware (update via CubeProgrammer or IDE), SWD pins reused: connect under reset |
| WSL2 cannot see ST-LINK | Pass it through with `usbipd attach --wsl --busid X-Y` or run the CLI on Windows |
| Flash write fails at some address | Write-protected sectors or RDP: `-ob displ`, then clear WRP |
| SWV shows nothing | Wrong core clock, SWO not routed, M0+ core, trace not started |
| CubeMX HAL timebase warning with RTOS | Choose a basic timer as HAL timebase, leave SysTick to the RTOS |
| Build differs between CubeIDE and CI | Different GCC versions; pin via CubeCLT version or a Docker image |

## High-value shortcuts (CubeIDE)

Ctrl+B build all · F11 debug · Ctrl+F2 terminate · F5/F6/F7 step into/over/return · F8 resume ·
Ctrl+Shift+R open resource · Ctrl+Space content assist · Alt+/ word completion · Ctrl+H search.

## Licensing and alternatives

All ST tools are free (proprietary ST license); HAL/LL drivers are BSD-3-Clause.
FOSS route: CubeMX output + CMake + `arm-none-eabi-gcc` + OpenOCD or pyOCD + VS Code/clangd.

## Platform notes

- Windows: install ST-LINK drivers with CubeProgrammer/CubeIDE; CLI is
  `STM32_Programmer_CLI.exe` under the CubeProgrammer `bin` folder (add to PATH).
- Linux: install the udev rules shipped with CubeProgrammer/ST-LINK server, then replug.
- WSL2: build in WSL, flash either from Windows or after `usbipd` attach; DFU and probes
  re-enumerate, so re-attach after reset to bootloader.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `.ioc` and generated code are committed together and a regenerate leaves `git diff` empty.
- The build runs headless from the CLI with a pinned toolchain version.
- Flashing, verify, and option-byte steps are a script that reads option bytes first.
- Debug works with connect-under-reset; SWV/Live Expressions confirmed on the actual clock.
