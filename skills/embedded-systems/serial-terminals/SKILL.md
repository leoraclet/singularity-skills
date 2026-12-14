---
name: serial-terminals
description: Expert use of serial consoles and terminal tools - Tera Term (serial, SSH, telnet, TTL macros .ttl, timestamped logs, XMODEM/YMODEM/ZMODEM/Kermit transfer), tio, picocom, minicom, screen, PuTTY/plink, pyserial and miniterm scripting, usbipd-win to pass USB serial adapters into WSL2, baud/parity/flow-control debugging, DTR/RTS auto-reset behaviour, line endings and local echo, and timestamped logs for bug reports. Use when opening a COM port or /dev/ttyUSB* or /dev/ttyACM* device, getting garbage or no output on a UART console, writing a Tera Term macro or a pyserial/pexpect script to provision or test devices, transferring files over a serial line, attaching a USB-serial adapter to WSL2, or capturing a boot log to attach to a bug report. Mots-clés FR — terminal série, console série, port COM, Tera Term, minicom, picocom, adaptateur USB-série, vitesse de transmission, baud, sortie illisible, macro, transfert de fichier, journal de démarrage, WSL2, câble série
license: MIT
---

# Serial Terminals

UART electrical layer, framing and protocol design live in `embedded-protocols`; boot-chain
debugging on the console lives in `embedded-linux` and `mcu-bringup-debug`. This skill is how
to get a reliable, logged, scriptable console fast.

## 1. Version check (do first)

Ask for or run: `ttermpro` Help → About (Windows), `tio --version`, `picocom --help | head -1`,
`minicom --version`, `plink -V`, `python -c "import serial; print(serial.__version__)"`,
`usbipd --version` (Windows). Current as of Nov 2026 (check the project pages for newer):

| Tool | Current | Notes |
|---|---|---|
| Tera Term | 5.7.x (5.7.1, Oct 2026) | 5.x is Unicode-native; settings live in `%APPDATA%\teraterm5\TERATERM.INI` (4.x used the install folder) |
| tio | 3.9 | Lua scripting (`--script`), auto-reconnect, `--list` with topology IDs |
| picocom | 3.1 (2018, finished-stable) | Minimal, no config files; good in scripts and over SSH |
| minicom | 2.11.x | Menu-driven; ZMODEM via lrzsz |
| PuTTY / plink | 0.85 (Aug 2026) | Update for security fixes; plink for scripted serial on Windows |
| pyserial | 3.5 | Includes `serial.tools.miniterm` and `list_ports` |
| usbipd-win | 5.3.x | `usbipd bind` / `attach --wsl`; no Linux-side usbip tools needed |

## 2. Pick the tool

| Situation | Default | Why |
|---|---|---|
| Windows, interactive, GUI, macros, file transfer | Tera Term | TTL macros, all transfer protocols, per-line timestamps |
| Linux/WSL2/macOS interactive | tio | Reconnects on replug, timestamps, logs, hex mode, Lua scripts |
| Over SSH on a jump host, minimal box | picocom (or `screen`) | Tiny, usually packaged; no config |
| Automated test/provisioning in CI | pyserial (+ pexpect) | Real error handling, asserts, exit codes |
| Windows batch without GUI | plink `-serial` or Python on Windows | Pipes stdin/stdout |
| Legacy menu workflows, modem AT scripts | minicom | Runscript language, wide familiarity |

## 3. Setup for professional use

- Name ports stably. Linux: use `/dev/serial/by-id/...` or a udev symlink
  (`SUBSYSTEM=="tty", ATTRS{idVendor}=="0403", ATTRS{serial}=="FT1ABCDE", SYMLINK+="ttyDUT"`
  in `/etc/udev/rules.d/99-serial.rules`); never hard-code `ttyUSB0` in scripts. Windows: pin
  the COM number in Device Manager → Port Settings → Advanced.
- Linux permissions: add the user to `dialout` (Debian/Ubuntu) or `uucp` (Arch), log out and in.
  Never `chmod 666` the device as a fix.
- Commit per project: Tera Term macros (`*.ttl`) and a project `TERATERM.INI` copy (launch with
  `/F=`), tio profiles (`~/.config/tio/config` sections, copy into the repo as a template),
  pyserial scripts. Never commit passwords; use Tera Term `passwordbox` or its encrypted
  password file (`getpassword2`/`setpassword2`), or env vars in Python.
- Tera Term defaults worth changing once (Setup → Save setup afterwards): Terminal → New-line
  Receive/Transmit to match the device, scroll buffer to 100000+ lines, Additional settings →
  Log: auto-start logging with a strftime default name and a timestamp per line.
- FTDI latency: default 16 ms timer slows request/response protocols. Linux:
  `echo 1 > /sys/bus/usb-serial/devices/ttyUSB0/latency_timer`; Windows: Device Manager →
  Port Settings → Advanced → Latency Timer.

## 4. Core workflow: bring up an unknown console

1. Identify the port: `tio --list` (shows driver and description) or
   `python -m serial.tools.list_ports -v`; Windows Device Manager or `mode`. Note VID:PID.
2. Wire check before blaming software: GND shared, TX to RX, logic level matches (3.3 V TTL vs
   1.8 V vs RS-232 +/-12 V; RS-232 into a 3.3 V pin damages it). Loopback the adapter (TX-RX
   jumper) and type: echo proves the host side.
3. Open at 8N1, no flow control: `tio -b 115200 /dev/ttyDUT` /
   `picocom -b 115200 /dev/ttyDUT` / `ttermpro /C=5 /BAUD=115200 /CFLOWCTRL=none`.
4. Start the log **before** powering the target, with timestamps (section 7).
5. Diagnose with the table below, change one parameter at a time.

| Symptom | Likely cause | Check |
|---|---|---|
| Garbage characters | Baud mismatch, wrong MCU clock | Try 115200, 9600, 921600, 1500000 (Rockchip), 74880 (ESP8266 ROM) |
| Mostly right, some wrong chars, framing errors | Parity/stop bits, clock drift over 2-3 % | Datasheet UART config; scope the bit time |
| Nothing at all | TX/RX swapped, no GND, wrong port, console on another UART | Loopback test; `console=` bootarg |
| Output fine, typing ignored | Hardware flow control on with CTS not wired, or RX not connected | Set flow none; minicom enables hardware flow by default |
| Commands not accepted | Device wants CR, terminal sends LF (or vice versa) | Section 5 |
| Pasted text loses characters | No flow control, small device buffer | Per-char delay: Tera Term `/CDELAYPERCHAR=2`, tio `-o 2` |
| Board resets when port opens | DTR/RTS wired to reset/boot pins | Section 6 |
| Port busy / access denied | Another program or WSL attach holds it; ModemManager probing ttyACM | `fuser /dev/ttyACM0`; close Arduino IDE/serial monitor |

## 5. Line endings and local echo

- Receive side: a device sending bare LF shows a staircase; set Tera Term Receive to "AUTO" or
  LF, tio `--map INLCRNL`, picocom `--imap lfcrlf`.
- Transmit side: most bootloaders and shells accept CR (Enter); AT-command modems want CR;
  some MCU parsers want LF or CRLF. Set Tera Term Transmit, tio `--map ONLCRNL`/`OCRNL`,
  picocom `--omap crlf`, miniterm `--eol CR|LF|CRLF`.
- Local echo only when the device does not echo (raw protocol, many AT parsers); double
  letters mean both sides echo. Toggle: tio `ctrl-t e`, picocom `--echo`, minicom `ctrl-A E`.

## 6. DTR/RTS reset behaviour

Many dev boards wire DTR/RTS to reset and boot-mode pins: Arduino (DTR through a cap to RESET:
every open resets), ESP32/ESP8266 (RTS to EN, DTR to IO0: wrong levels hold the chip in reset
or the ROM bootloader), STM32 boards with DTR on BOOT0 adapters.

- Open without toggling: pyserial set `ser.dtr = False; ser.rts = False` **before**
  `ser.open()` (construct with no port, set attributes, then open); miniterm `--dtr 0 --rts 0`;
  picocom `--noreset` plus `--lower-dtr --lower-rts`; Linux `stty -F /dev/ttyDUT -hupcl` stops
  the DTR drop on close.
- Deliberate reset from a script: tio `--script "tio.set{DTR=low}; tio.msleep(100);
  tio.set{DTR=high}"`; Tera Term `setdtr 0` / `setdtr 1` (only with flow control none);
  pyserial toggle `ser.dtr` with a 50-100 ms pause.
- Line states: tio `ctrl-t L`; Tera Term `getmodemstatus`.

## 7. Logs for bug reports

A useful console log has: host timestamps with milliseconds on each line, the port settings,
the firmware/build ID, the log started before power-on, and nothing stripped that matters.

- tio: `tio -t --timestamp-format iso8601 -L --log-file boot_$(date +%Y%m%d-%H%M%S).log /dev/ttyDUT`
  (`--log-strip` removes escape sequences; keep a raw log when colors or cursor codes matter).
- Tera Term: `ttermpro /C=5 /BAUD=115200 /L=C:\logs\dut_%Y%m%d_%H%M%S.log` plus the Log
  dialog/INI timestamp option; in macros `logopen name 0 0 0 1 1` (section 8).
- picocom: `--logfile boot.log` (no timestamps; pipe through `ts '%.T'` from moreutils or use tio).
- Python: prefix each line with `datetime.now().isoformat(timespec="milliseconds")`.
- Attach the whole log, quote the 20-50 relevant lines in the report, state the time zone.
  Record DUT time vs host time if the firmware prints its own uptime.

## 8. Tera Term TTL automation

TTL is line-based: `wait`/`waitln`/`waitregex` block until a match or `timeout` (seconds;
`mtimeout` ms) and set `result` (0 = timeout, n = nth pattern matched); `waitregex` fills
`matchstr`, `inputstr`, `groupmatchstr1..9`. `sendln` sends the string plus the configured
Transmit new-line. `connect` result 2 means linked and connected. `end` stops the macro;
`setexitcode` sets the exit status of `ttpmacro.exe` for batch use.

```
; minimal guarded session: connect, wait for prompt, run a command, check output
timeout = 10
connect '/C=5 /BAUD=115200 /CFLOWCTRL=none'
if result <> 2 then
  messagebox 'COM5 did not open' 'macro'
  setexitcode 2
  end
endif
sendln ''
wait '=> ' 'login:'
if result = 0 then
  setexitcode 3
  end
endif
sendln 'version'
waitregex 'v([0-9]+\.[0-9]+\.[0-9]+)'
if result = 0 then
  setexitcode 4
  end
endif
messagebox groupmatchstr1 'firmware version'
```

Full patterns (serial-number provisioning loop over a CSV, timestamped per-unit logs, U-Boot
interrupt and env setup, retries, YMODEM upload, running from a `.bat` with exit codes): read
[references/ttl-cookbook.md](references/ttl-cookbook.md) when writing any macro longer than
the one above.

## 9. Python automation (pyserial)

```python
import serial, time
ser = serial.Serial()                       # configure before open: no DTR/RTS glitch
ser.port, ser.baudrate, ser.timeout = "/dev/ttyDUT", 115200, 1
ser.dtr = ser.rts = False
ser.open()
ser.reset_input_buffer()
ser.write(b"version\r")
line = ser.read_until(b"\n", 4096)          # returns partial data on timeout: check it
assert line.endswith(b"\n"), f"timeout, got {line!r}"
```

- Always set `timeout`; `readline()` without one blocks forever. Check returned length.
- Expect-style flows on Linux: `pexpect.fdpexpect.fdspawn(ser.fileno())` with
  `expect([...], timeout=...)`. Windows: stay with `read_until` loops.
- URL handlers: `serial.serial_for_url("socket://host:4000")` for ser2net/tio `--socket`,
  `rfc2217://host:port` for remote ports with control lines, `loop://` for unit tests.
- Quick interactive: `python -m serial.tools.miniterm /dev/ttyDUT 115200 --eol CR` (exit `ctrl-]`).
- Share one physical port with several tools: tio `--socket inet:4242` or ser2net, then connect
  clients to the socket (only one process can own the tty).

## 10. File transfer over serial

| Protocol | Use when | Commands |
|---|---|---|
| XMODEM (1K) | Bootloaders, MCU ROMs (128-byte or 1K blocks, no file name) | Tera Term `xmodemsend 'f.bin' 3`; tio `ctrl-t x`; U-Boot `loadx` |
| YMODEM | U-Boot `loady`, many MCU bootloaders; carries name and size | Tera Term `ymodemsend`; tio `ctrl-t y`; `sb` from lrzsz |
| ZMODEM | Linux shell on the target with `rz`/`sz` (lrzsz), resumable | Tera Term auto-detects `rz`; minicom `ctrl-A S`; `zmodemsend 'f' 1` (binary) |
| Kermit | Legacy systems, very noisy lines | Tera Term `kmtsend`; C-Kermit/`gkermit` |

At 115200 baud expect about 10 KB/s: a 1 MB image takes roughly 2 minutes; use network
(TFTP, `scp`) when the target has it. Verify after transfer (U-Boot `crc32`, `sha256sum`).

## 11. WSL2 and Windows

- WSL2 does not map COM ports (WSL1 did, as `/dev/ttySn`). Either run the terminal on Windows
  (Tera Term, PuTTY, Windows Python) or pass the USB adapter in with usbipd-win:

```powershell
usbipd list                                   # find BUSID, e.g. 2-3
usbipd bind --busid 2-3                       # once, admin shell; persists
usbipd attach --wsl --busid 2-3 --auto-attach # re-attaches after replug/reset
```

  Then `/dev/ttyUSB0` or `/dev/ttyACM0` appears in WSL (`dmesg | tail`). Common drivers
  (ftdi_sio, cp210x, ch341, cdc_acm) are in the WSL kernel after `wsl --update`; others need a
  custom kernel (usbipd wiki).
- Attached devices disappear from Windows: Tera Term cannot open that COM port until
  `usbipd detach --busid 2-3`. A board that re-enumerates (DFU, bootloader mode) gets a new
  device: keep `--auto-attach` running.
- Ubuntu on bare metal: `brltty` claims CH340/CH341 adapters (port vanishes right after plug):
  remove the package or its udev rule. ModemManager probes new ttyACM ports with AT commands:
  set `ENV{ID_MM_DEVICE_IGNORE}="1"` in a udev rule.

## 12. Traps

| Trap | Fix |
|---|---|
| Two programs on one port (IDE serial monitor + terminal) | Close the other; on Windows only one opener succeeds |
| Script hangs forever on `readline()`/`wait` | Always set `timeout`; check `result`/length and fail loudly |
| Log has no timestamps or starts after the crash | Auto-start logging with per-line timestamps before power-on |
| `screen` session left detached holds the port | `screen -ls`, then `screen -X -S name quit` |
| minicom ignores typing | Disable Hardware Flow Control in `ctrl-A O` → Serial port setup |
| Baud above 115200 silently wrong on cheap adapters | Check the adapter's supported divisors; measure with a logic analyzer |
| CR/LF wrong in macro `send` vs `sendln` | `send 'cmd' #13` sends exactly CR; `sendln` uses the configured new-line |
| Tera Term macro edits ignored | You edited a different `TERATERM.INI`; 5.x reads `%APPDATA%\teraterm5` unless `/F=` |

## 13. High-value shortcuts

| Tool | Keys |
|---|---|
| tio | `ctrl-t ?` help, `ctrl-t q` quit, `ctrl-t t` timestamps, `ctrl-t f` log toggle, `ctrl-t b` break, `ctrl-t o` hex output |
| picocom | `ctrl-a ctrl-x` exit, `ctrl-a ctrl-c` local echo, `ctrl-a ctrl-u`/`ctrl-d` baud up/down, `ctrl-a ctrl-\` break |
| minicom | `ctrl-A Z` help, `ctrl-A X` exit, `ctrl-A N` timestamps, `ctrl-A L` capture |
| screen | `ctrl-a k` kill, `ctrl-a H` log toggle |
| Tera Term | `Alt+N` new connection, `Alt+D` duplicate session, `Alt+I` disconnect, `Alt+B` send break, `Alt+R` paste with CR |
| miniterm | `ctrl-]` exit, `ctrl-t ctrl-h` help |

## 14. Licensing and platform notes

All tools here are free: Tera Term BSD-3-Clause, PuTTY MIT, tio GPL-2.0, picocom GPL-2.0,
minicom GPL-2.0, pyserial BSD-3-Clause, usbipd-win GPL-3.0. Commercial alternatives
(SecureCRT, RealTerm for raw hex) add nothing required here. macOS: use `/dev/cu.*` (not
`tty.*`, which waits for carrier). Network capture belongs to `wireshark`; Lua scripting for
tio uses the Lua dialect notes in `lua-engineering`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The port opens by a stable name (by-id, udev symlink, or pinned COM number) with the settings
  written down (baud, data bits, parity, stop bits, flow control, new-line mapping).
- Typing reaches the target and output is clean; DTR/RTS behaviour on open is known and intended.
- A timestamped log covering power-on to the failure exists and is attached to the report.
- Any automation exits non-zero on timeout or unexpected output, and was run once end to end
  against a real device.
