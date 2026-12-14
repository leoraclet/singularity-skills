# Tera Term TTL cookbook

Patterns for Tera Term 5.x macros. Syntax per the official macro manual (check current at
teratermproject.github.io/manual/5/en/macro/). Strings take single or double quotes; `#13`
is CR, `#10` LF; `;` starts a comment; `<>` and `!=` both mean not-equal.

## Contents
- [Rules that prevent flaky macros](#rules-that-prevent-flaky-macros)
- [Provisioning loop over a serial-number list](#provisioning-loop-over-a-serial-number-list)
- [Interrupt U-Boot and set the environment](#interrupt-u-boot-and-set-the-environment)
- [Retry a step](#retry-a-step)
- [Upload a file with YMODEM and verify](#upload-a-file-with-ymodem-and-verify)
- [Run from a batch file or CI](#run-from-a-batch-file-or-ci)
- [SSH instead of serial](#ssh-instead-of-serial)

## Rules that prevent flaky macros

- Set `timeout` (seconds) or `mtimeout` (ms) before every wait and test `result` after it;
  `result = 0` is a timeout.
- Wait for the prompt before each `sendln`; never chain sends with `pause`.
- `flushrecv` before a send whose reply you will match, so old buffered text does not match.
- Prefer `waitregex` with a capture group to scraping `inputstr`; groups land in
  `groupmatchstr1..9`.
- One log per unit, opened before power-on; close it on every exit path.
- Exit with `setexitcode n` + `end` so a caller can tell pass from fail.

## Provisioning loop over a serial-number list

`serials.txt` holds one serial number per line (end the file with a new-line: `filereadln` sets
`result = 1` at end of file). Each board is plugged in, flashed with its
number, and verified; each gets its own timestamped log.

```
timeout = 15
connect '/C=5 /BAUD=115200 /CFLOWCTRL=none /WAITCOM'
if result <> 2 then
  setexitcode 2
  end
endif

fileopen fh 'serials.txt' 0
while 1
  filereadln fh sn
  if result = 1 then
    break                      ; end of file
  endif
  sprintf2 msg 'Connect board for %s, then press Yes (No stops)' sn
  yesnobox msg 'provision'
  if result = 0 then
    break
  endif

  gettime ts '%Y%m%d-%H%M%S'
  sprintf2 logname 'logs\prov_%s_%s.log' sn ts
  logopen logname 0 0 0 1 1    ; text, overwrite, keep ctrl chars, timestamp, no dialog

  flushrecv
  sendln ''
  wait '> '
  if result = 0 then
    logclose
    messagebox 'No prompt' sn
    continue
  endif

  sprintf2 cmd 'set_serial %s' sn
  sendln cmd
  waitregex 'OK serial=([A-Z0-9]+)' 'ERR'
  if result <> 1 then
    logclose
    messagebox 'Device refused serial' sn
    continue
  endif
  strcompare groupmatchstr1 sn
  if result <> 0 then
    logclose
    messagebox 'Read-back mismatch' sn
    continue
  endif

  logwrite 'PROVISION PASS'#13#10
  logclose
endwhile
fileclose fh
setexitcode 0
```

Notes: `/WAITCOM` makes Tera Term wait until the COM port exists (useful when the adapter is
on the board itself). For USB-CDC boards that re-enumerate per unit, `disconnect` before the
prompt and `connect` again after it.

## Interrupt U-Boot and set the environment

```
timeout = 30
wait 'Hit any key to stop autoboot'
if result = 0 then
  setexitcode 3
  end
endif
send ' '                       ; any key, no new-line
timeout = 5
wait '=> '
sendln 'setenv bootargs console=ttyS0,115200 earlycon'
wait '=> '
sendln 'saveenv'
wait 'OK' 'done'
```

If autoboot delay is 0, power-cycle while a tight loop sends a key:
`do ... send ' ' ... mpause 50 ... loop` until `=> ` is seen (use `waitn`/short `mtimeout`).

## Retry a step

```
retries = 3
while retries > 0
  flushrecv
  sendln 'selftest'
  timeout = 20
  wait 'SELFTEST PASS' 'SELFTEST FAIL'
  if result = 1 then
    break
  endif
  retries = retries - 1
endwhile
if retries = 0 then
  setexitcode 5
  end
endif
```

## Upload a file with YMODEM and verify

```
sendln 'loady 0x82000000'
wait 'Ready for binary'        ; or the C characters of the receiver
ymodemsend 'fw\image.itb'
if result <> 1 then
  setexitcode 6
  end
endif
wait '=> '
sendln 'crc32 0x82000000 ${filesize}'
waitregex '==> ([0-9a-f]{8})'
messagebox groupmatchstr1 'CRC32 on target'
```

Compute the host CRC with `crc32file` in the macro and compare with `strcompare` to make the
check automatic. XMODEM: `xmodemsend 'f.bin' 3` (1K blocks); ZMODEM: `zmodemsend 'f' 1`
(binary flag); Kermit: `kmtsend 'f'`. All set `result = 1` on success.

## Run from a batch file or CI

```bat
"C:\Program Files (x86)\teraterm5\ttpmacro.exe" provision.ttl
if errorlevel 1 echo PROVISION FAILED & exit /b 1
```

The install path varies by version and installer: check where `ttpmacro.exe` lives. Macro
arguments are available as `param1..param9`, `params` and `paramcnt`; check the manual for the exact
command-line form of the installed version. Keep the runner on a Windows host with the
adapter attached locally (not attached to WSL via usbipd).

## SSH instead of serial

`connect 'host.example /ssh2 /auth=publickey /user=admin /keyfile=C:\keys\id_ed25519'`
uses the bundled TTSSH (parameter names: TTSSH command-line page of the manual). Avoid
`/passwd=` in committed macros; use `getpassword2` with an encrypted password file or
`passwordbox`. For automation that only needs SSH, Python (`paramiko`/`asyncssh`) or plain
`ssh` is easier to test and run in CI than TTL.
