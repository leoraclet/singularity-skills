# Debug and task recipes (VS Code launch.json / tasks.json, Zed debug.json)

All snippets are `configurations` entries in `.vscode/launch.json` (`"version": "0.2.0"`) unless
noted. Field names checked against the extension docs; check the current docs for new fields.

## Contents
- Python (debugpy)
- Node / TypeScript
- C and C++ (cppdbg, CodeLLDB, MSVC)
- Embedded ARM (cortex-debug)
- Tasks with problem matchers
- Zed debug.json equivalents

## Python (debugpy, Python Debugger extension)

```json
{ "name": "Python: module", "type": "debugpy", "request": "launch",
  "module": "myapp", "args": ["--verbose"], "cwd": "${workspaceFolder}",
  "envFile": "${workspaceFolder}/.env", "justMyCode": false, "console": "integratedTerminal" }
```

- Tests: prefer the Testing view's "Debug Test" (uses the configured pytest) over a hand-written config.
- Attach to a process in a container or remote host: start it with
  `python -m debugpy --listen 0.0.0.0:5678 --wait-for-client -m myapp`, then
  `{ "type": "debugpy", "request": "attach", "connect": { "host": "localhost", "port": 5678 },
  "pathMappings": [{ "localRoot": "${workspaceFolder}", "remoteRoot": "/app" }] }`.
  Missing `pathMappings` = breakpoints never bind.

## Node / TypeScript (built-in js-debug)

```json
{ "name": "Node: app", "type": "node", "request": "launch",
  "program": "${workspaceFolder}/src/index.ts", "preLaunchTask": "tsc: build - tsconfig.json",
  "outFiles": ["${workspaceFolder}/dist/**/*.js"], "skipFiles": ["<node_internals>/**"] }
```

- Fastest path for scripts: **JavaScript Debug Terminal** (command palette); every `node`/`npm`
  run in it is debugged with no config.
- Source maps must be emitted (`"sourceMap": true`) and `outFiles` must cover them.

## C and C++

```json
{ "name": "gdb: app", "type": "cppdbg", "request": "launch",
  "program": "${workspaceFolder}/build/app", "cwd": "${workspaceFolder}",
  "MIMode": "gdb", "preLaunchTask": "cmake build",
  "setupCommands": [{ "text": "-enable-pretty-printing", "ignoreFailures": true }] }
```

- `cppdbg` (C/C++ extension) drives gdb or lldb; `cppvsdbg` drives the MSVC debugger on Windows;
  CodeLLDB uses `"type": "lldb"` and has better Rust and STL formatters.
- With the CMake Tools extension, its "Debug" command needs no launch.json at all.
- Core dump: add `"coreDumpPath": "${workspaceFolder}/core"` to the cppdbg config.

## Embedded ARM (cortex-debug)

```json
{ "name": "STM32 (OpenOCD)", "type": "cortex-debug", "request": "launch",
  "servertype": "openocd", "cwd": "${workspaceFolder}",
  "executable": "${workspaceFolder}/build/firmware.elf",
  "configFiles": ["interface/stlink.cfg", "target/stm32f4x.cfg"],
  "svdFile": "${workspaceFolder}/svd/STM32F407.svd",
  "runToEntryPoint": "main", "preLaunchTask": "build firmware" }
```

- `servertype`: `openocd`, `jlink` (needs `device`, e.g. the exact J-Link device name),
  `stlink`, `pyocd`, `bmp`, `qemu`, `external` (server already running: set `gdbTarget`).
- `"request": "attach"` connects without flashing or resetting: use it for a running board.
- The GDB used is `arm-none-eabi-gdb` from PATH unless `armToolchainPath`/`gdbPath` is set.
- SWO and RTT need `swoConfig` / `rttConfig` and the right core clock; check the extension docs.
- RTOS thread awareness: `"rtos": "FreeRTOS"` (OpenOCD/J-Link support varies).
- WSL: attach the probe with `usbipd attach --wsl --busid X-Y` first, or run the GDB server on
  Windows and use `servertype: external` with `gdbTarget: "localhost:3333"` (WSL mirrored
  networking) or the Windows host IP (default NAT mode).
- PlatformIO projects generate their own configs (`platformio`); do not hand-maintain both.

## Tasks with problem matchers

```json
{ "version": "2.0.0", "tasks": [
  { "label": "cmake build", "type": "shell", "command": "cmake --build build",
    "group": { "kind": "build", "isDefault": true }, "problemMatcher": "$gcc" },
  { "label": "watch", "type": "shell", "command": "npm run watch", "isBackground": true,
    "problemMatcher": { "owner": "watch", "fileLocation": ["relative", "${workspaceFolder}"],
      "pattern": { "regexp": "^(.*):(\\d+):(\\d+): (error|warning): (.*)$",
        "file": 1, "line": 2, "column": 3, "severity": 4, "message": 5 },
      "background": { "activeBegins": true,
        "beginsPattern": "Build started", "endsPattern": "Build finished" } } } ] }
```

- `fileLocation` matters: compilers print relative or absolute paths; wrong value = unclickable errors.
- Built-in matchers include `$gcc`, `$tsc`, `$tsc-watch`, `$eslint-stylish`, `$msCompile`.
- Per-OS commands: `"windows": { "command": "..." }` inside the task.
- Inputs: `"${input:board}"` with an `inputs` array (`pickString`) for board/target selection.

## Zed debug.json equivalents

`.zed/debug.json` is an array; `adapter` + `label` required, `build` is a command or a task label:

```json
[
  { "label": "app (CodeLLDB)", "adapter": "CodeLLDB", "request": "launch",
    "program": "$ZED_WORKTREE_ROOT/build/app",
    "build": { "command": "cmake", "args": ["--build", "build"] } },
  { "label": "pytest file", "adapter": "Debugpy", "request": "launch",
    "module": "pytest", "args": ["$ZED_FILE"] }
]
```

Without `.zed/debug.json`, Zed reads `.vscode/launch.json`, so one committed launch.json can
serve both editors for common adapters. Attach with a process picker works only for Node.
