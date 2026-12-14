# Serial Terminals: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Tera Term 5 manual](https://teratermproject.github.io/manual/5/en/) — command line, TTSSH options, full TTL macro reference.
- [Tera Term releases](https://github.com/TeraTermProject/teraterm/releases) — current version and change log.
- [tio README and man page](https://github.com/tio/tio) — options, config profiles, Lua script API.
- [picocom manual](https://github.com/npat-efault/picocom/blob/master/picocom.1.md) — keys, mapping, DTR/RTS options.
- [PuTTY documentation](https://www.chiark.greenend.org.uk/~sgtatham/putty/docs.html) — serial config and `plink -serial`.
- [PuTTY official download mirror, `latest/`](https://the.earth.li/~sgtatham/putty/latest/) — redirects to 0.85 (files dated 2026-08-14), verified 2026-11-30 when chiark.greenend.org.uk was unreachable.
- [pySerial documentation](https://pyserial.readthedocs.io/en/latest/) — API, URL handlers, miniterm, list_ports.
- [Microsoft: Connect USB devices to WSL](https://learn.microsoft.com/en-us/windows/wsl/connect-usb) — usbipd-win workflow.
- [usbipd-win wiki](https://github.com/dorssel/usbipd-win/wiki) — WSL support, custom kernel drivers, troubleshooting.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Windows terminal + macros | [Tera Term](https://github.com/TeraTermProject/teraterm) | BSD-3-Clause; TTL macros, X/Y/ZMODEM, Kermit, SSH |
| Linux/macOS terminal | [tio](https://github.com/tio/tio) | GPL-2.0; auto-reconnect, timestamps, Lua scripts, socket sharing |
| Minimal terminal | [picocom](https://github.com/npat-efault/picocom) | GPL-2.0; finished-stable since 3.1 |
| Menu terminal | [minicom](https://salsa.debian.org/minicom-team/minicom) | GPL-2.0; runscripts, lrzsz transfers |
| SSH/serial client, scripting | [PuTTY / plink](https://www.chiark.greenend.org.uk/~sgtatham/putty/) | MIT |
| Python serial I/O | [pySerial](https://github.com/pyserial/pyserial) | BSD-3-Clause; plus `pexpect` for expect flows on Linux |
| USB into WSL2 | [usbipd-win](https://github.com/dorssel/usbipd-win) | GPL-3.0 |
| Share a port over the network | [ser2net](https://github.com/cminyard/ser2net) | GPL-2.0; RFC 2217 and raw TCP |
| ZMODEM/YMODEM on Linux | [lrzsz](https://ohse.de/uwe/software/lrzsz.html) | GPL-2.0; `sz`/`rz`/`sb`/`rb` |
| Line timestamps for any tool | `ts` from [moreutils](https://joeyh.name/code/moreutils/) | GPL-2.0 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Open, read, write a serial port from an agent | [serial-mcp-server](https://github.com/Adancurusul/serial-mcp-server) | Community, MIT; Rust, stdio plus a CLI; check activity before use |

No vendor-maintained MCP server for Tera Term, tio or minicom as of Nov 2026; a pyserial script
run via shell is usually simpler and easier to audit than a serial MCP server.

## Learning (books, courses, guides)
- [Serial Programming (Wikibooks)](https://en.wikibooks.org/wiki/Serial_Programming) — RS-232, UART framing, termios, flow control.
- [Linux Serial HOWTO](https://tldp.org/HOWTO/Serial-HOWTO.html) — old but accurate on termios, flow control and line states.
- [SparkFun: Serial Communication](https://learn.sparkfun.com/tutorials/serial-communication/all) — baud, framing, levels, wiring.

## Quick references and cheat sheets
- [Tera Term macro command list](https://teratermproject.github.io/manual/5/en/macro/command/index.html) — every TTL command by category.
- [Tera Term command line](https://teratermproject.github.io/manual/5/en/commandline/teraterm.html) — `/C`, `/BAUD`, `/M`, `/L`, `/F` and serial options.

## Communities / where experts answer
- [Tera Term GitHub issues](https://github.com/TeraTermProject/teraterm/issues) — bugs and behaviour questions (search closed issues for macro answers).
- [Unix & Linux Stack Exchange `serial-port` tag](https://unix.stackexchange.com/questions/tagged/serial-port) — termios, udev, adapters.
- [r/embedded](https://www.reddit.com/r/embedded/) — console and bring-up practice.
