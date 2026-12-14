# Hardware Debugging and Bring-Up: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Tektronix ABCs of Probes primer](https://www.tek.com/en/documents/primer/abcs-probes) — probe loading, grounding, bandwidth, and compensation.
- [SEGGER RTT](https://www.segger.com/products/debug-probes/j-link/technology/about-real-time-transfer/) — low-overhead target logging over the debug probe.
- [OpenOCD documentation](https://openocd.org/pages/documentation.html) — SWD/JTAG setup and scripting.
- [Keysight: Evaluating Oscilloscope Bandwidths for Your Application](https://www.keysight.com/us/en/assets/7018-01273/application-notes/5989-5733.pdf) — bandwidth vs rise-time accuracy, Gaussian vs flat response.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Logic analysis + decoders | [sigrok / PulseView](https://sigrok.org/) | GPL-3; supports many cheap analyzers, 100+ decoders |
| Logic analysis | [Saleae Logic 2](https://www.saleae.com/) | Free software, paid hardware; best UX, analyzer extensions |
| Scope + LA + AWG in one | [Digilent Analog Discovery 3](https://digilent.com/shop/analog-discovery-3/) | Paid hardware, free WaveForms software |
| Debug probe software | [OpenOCD](https://openocd.org/) | GPL-2; works with ST-Link, CMSIS-DAP, J-Link |
| Debug probe software | [pyOCD](https://pyocd.io/) | Apache-2.0; Python CMSIS-DAP debugging |
| Debug probe | [SEGGER J-Link](https://www.segger.com/products/debug-probes/j-link/) | Paid (EDU versions cheaper); RTT, fast flash |
| Bus poking (I2C/SPI/UART) | [Bus Pirate](https://buspirate.com/) | Open hardware; interactive bus access |
| µA sleep current | [Nordic PPK2](https://www.nordicsemi.com/Products/Development-hardware/Power-Profiler-Kit-2) | Low-cost; source or ammeter mode |
| µA-A current profiling | [Joulescope](https://www.joulescope.com/) | Paid; high dynamic range |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Saleae captures, protocol decode, export | [Logic 2 MCP server](https://docs.saleae.com/mcp/guides/getting-started) | Official (Saleae), experimental; built into Logic 2 (Settings, Automation); local HTTP on 127.0.0.1:10530 |
| sigrok capture and protocol decode | [sigrok-mcp-server](https://github.com/KenosInc/sigrok-mcp-server) | Small community project, MIT; wraps `sigrok-cli`; stdio or Docker |
| Bench supply, Rigol scope, generic SCPI over VISA | [LabMCP](https://github.com/K-Dense-AI/lab-instrument-mcps) | Small community project, Apache-2.0; SCPI allow/deny lists and query-only path; stdio, runs on the instrument PC |
| Keysight scopes, PSUs, SMUs, VNAs, analyzers | [Keysight MCP Server for Instrument Control](https://www.keysight.com/us/en/lib/resources/software-releases/keysight-mcp-server-for-instrument-control.html) | Official (Keysight); local, drives instruments it can reach; check write actions before enabling |

No mature MCP server for OpenOCD/pyOCD/J-Link; drive them via GDB, `openocd` telnet, or pyOCD Python.

## Learning (books, courses, guides)
- [David Agans, Debugging: The 9 Indispensable Rules](https://debuggingrules.com/) — the method: reproduce, divide, change one thing.
- [The Art of Electronics (Horowitz & Hill)](https://artofelectronics.net/) — practical chapters on measurement and circuit failures.
- [Memfault Interrupt blog](https://interrupt.memfault.com/) — firmware-hardware debugging (fault registers, SWO, RTT).

## Communities / where experts answer
- [EEVblog forum](https://www.eevblog.com/forum/) — bench technique and test equipment.
- [r/AskElectronics](https://www.reddit.com/r/AskElectronics/) — quick troubleshooting help (post photos and measurements).
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — specific fault questions with schematic and captures.
