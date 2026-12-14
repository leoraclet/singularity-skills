# STM32_Programmer_CLI cookbook

Options are stable across 2.x releases, but confirm each against `STM32_Programmer_CLI --help`
of the installed version (and UM2237) before putting it in a production script. Long forms
exist for most (`--connect`, `--write`, `--erase`, `--optionbytes`).

## Contents
- Connect strings
- Flash, verify, run
- Read-out and memory access
- Option bytes, RDP, write protection
- OTP
- External loaders (QSPI/OSPI flash)
- Bootloader (UART, USB DFU)
- Production scripting pattern

## Connect strings

| Link | Example | Notes |
|---|---|---|
| SWD via ST-LINK | `-c port=SWD freq=4000 mode=UR reset=HWrst` | `mode`: NORMAL, UR (connect under reset, needs NRST wired), HOTPLUG (attach without reset), POWERDOWN |
| Specific probe | `-c port=SWD sn=<serial>` | Serials from `-l`; required when more than one probe is plugged in |
| JTAG | `-c port=JTAG` | Few ST boards route JTAG; SWD is the norm |
| Multi-core / AP | `-c port=SWD ap=1` | Second core on H7/MP/WL dual-core parts |
| UART bootloader | `-c port=COM5 br=115200 P=EVEN` (Linux `/dev/ttyUSB0`) | System bootloader uses 8E1; BOOT0 high (or option-byte boot) and reset first |
| USB DFU | `-c port=USB1` | Device must enumerate as "STM32 BOOTLOADER"; Windows needs the DFU driver from CubeProgrammer |

Reduce `freq` (e.g. 1000 or 480 kHz) for long wires, flying leads, or flaky connections.

## Flash, verify, run

```bash
STM32_Programmer_CLI -c port=SWD mode=UR -w build/app.elf -v -rst      # ELF/HEX carry addresses
STM32_Programmer_CLI -c port=SWD -w app.bin 0x08000000 -v -rst         # BIN needs the address
STM32_Programmer_CLI -c port=SWD -e all                                # mass erase
STM32_Programmer_CLI -c port=SWD -w boot.hex -w app.hex -v -s           # chain ops; -s starts at reset vector
```

Operations run left to right in one connection; put `-ob` changes last when they trigger a reset.
`-hardRst` toggles NRST, `-rst` is a software reset. `-q` quiet, `-vb 3` verbose,
`-log file.log` keeps a trace for CI artifacts. Check the exit code and also scan the output for
"Error" in CI wrappers.

## Read-out and memory access

```bash
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x20000 dump.bin   # upload (read back) 128 KiB
STM32_Programmer_CLI -c port=SWD -r32 0x1FFF7A10 12                # read 96-bit UID (F4 address: check RM)
STM32_Programmer_CLI -c port=SWD -w32 0x20000000 0xDEADBEEF
```

Read-out fails with RDP level 1 active from a debug connection: that is protection working.

## Option bytes, RDP, write protection

```bash
STM32_Programmer_CLI -c port=SWD -ob displ                        # always first; save the output
STM32_Programmer_CLI -c port=SWD mode=UR -ob RDP=0xBB             # level 1 (read protection)
STM32_Programmer_CLI -c port=SWD mode=UR -ob RDP=0xAA             # back to 0: MASS ERASE of flash
```

- Option-byte names differ per family (`nBOOT0`, `nSWBOOT0`, `BOR_LEV`, `IWDG_SW`, `WRP1A_STRT`,
  `SECWM1_PSTRT`...). Copy them from the `-ob displ` output of the same part, never from another
  family.
- RDP level 2 (`0xCC`) is permanent on most families; newer parts with password-based
  regression (some U5/H5/U3 class) need a provisioned key. Require explicit user confirmation.
- `-rdu` performs read-unprotect (regression to level 0 with mass erase) on parts that support
  it; TrustZone parts also need `TZEN` handling (`-tzenreg`, see AN5347) before full regression.
- Locked out after a bad option byte (boot from empty bank, SWD disabled by firmware): connect
  under reset, or use the system bootloader over UART/USB, then fix the option bytes.

## OTP

On most STM32 MCUs the OTP area is a flash region (address and size per reference manual, e.g.
0x1FFF7800 on F4) written with `-w`/`-w32` and **never erasable**; some families also have
lock bytes. Write to a scratch board first; verify with `-r32`. STM32MP parts use the separate
`-otp` command family.

## External loaders (QSPI/OSPI flash)

```bash
STM32_Programmer_CLI -c port=SWD -el "<CubeProgrammer>/bin/ExternalLoader/MX25LM51245G_STM32H7B3I-DISCO.stldr" \
  -w ext_assets.hex -v
```

The loader is board-specific (pins, flash part). For custom boards, build your own loader from
ST's external-loader templates; a wrong loader fails silently on verify or bricks the ext flash
content. CubeIDE debug configs take the same `.stldr` under "External loaders".

## Bootloader (UART, USB DFU)

AN2606 lists for each part the bootloader pins, interfaces, and entry conditions. Typical path:
BOOT0 high (or the `nSWBOOT0`/`nBOOT0` option bytes), reset, `-c port=USB1` or UART with
`P=EVEN`. On parts with an empty-flash check, a blank chip boots the bootloader by itself.

## Production scripting pattern

```bash
#!/usr/bin/env bash
set -euo pipefail
CLI=STM32_Programmer_CLI
SN="$1"; FW="$2"
$CLI -c port=SWD sn="$SN" mode=UR -ob displ | tee "ob_before_$SN.txt"
$CLI -c port=SWD sn="$SN" mode=UR -e all -w "$FW" -v -log "flash_$SN.log"
$CLI -c port=SWD sn="$SN" -u 0x1FFF7A10 12 "uid_$SN.bin"        # traceability (address per RM)
# protection step only after a passing functional test, and only with sign-off:
# $CLI -c port=SWD sn="$SN" mode=UR -ob RDP=0xBB
```

Run one process per probe for gang programming, each with its own `sn=`. For many boards,
compare `-l` output against a known probe list so a missing probe fails loudly.
