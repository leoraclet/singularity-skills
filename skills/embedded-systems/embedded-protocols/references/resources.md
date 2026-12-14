# Embedded Communication Protocols: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- NXP UM10204 I2C-bus specification and user manual (Rev 7.0, search "UM10204" on [nxp.com](https://www.nxp.com/)) — rise times, pull-up sizing, clock stretching, bus recovery.
- [CAN in Automation (CiA)](https://www.can-cia.org/) — CAN/CAN FD/CAN XL, CANopen, bit-timing recommendations.
- ISO 11898-1/-2 (paid, [iso.org](https://www.iso.org/)) — normative CAN data link and physical layer.
- [SAE J1939](https://www.sae.org/standards/) (paid) — heavy-vehicle CAN higher layer.
- [USB-IF Document Library](https://www.usb.org/documents) — USB 2.0 spec, class specs (CDC, HID, MSC), Type-C spec (CC resistors).
- [Modbus specifications](https://www.modbus.org/specs.php) — Modbus application protocol and serial-line (RTU timing, CRC) guides.
- TIA/EIA-485 and [TI RS-485 design guide (SLLA272)](https://www.ti.com/lit/an/slla272d/slla272d.pdf) — termination, fail-safe biasing, cabling.
- Device datasheets and the MCU reference manual — SPI mode/timing, UART error flags, DE timing (TC vs TXE).
- [TI SLVA689: I2C bus pull-up resistor calculation](https://www.ti.com/lit/an/slva689/slva689.pdf) — rise-time and sink-current formulas for R_min/R_max.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Logic analysis + decoders | [sigrok / PulseView](https://sigrok.org/) | GPL-3.0; 100+ protocol decoders, cheap FX2 analyzers |
| Logic analysis (pro) | [Saleae Logic 2](https://www.saleae.com/) (paid hardware, free software) | Fast, reliable decoders, Python automation API |
| USB stack | [TinyUSB](https://docs.tinyusb.org/) | MIT; device/host stack for most MCUs |
| USB analysis | [Wireshark + usbmon/USBPcap](https://www.wireshark.org/) | GPL-2.0; descriptor and transfer decoding |
| CAN on Linux | [SocketCAN + can-utils](https://docs.kernel.org/networking/can.html) | GPL; `candump`, `cansend`, `cangen` |
| CAN scripting | [python-can](https://python-can.readthedocs.io/) | LGPL-3.0; interfaces for most adapters |
| CAN (pro) | Vector CANoe/CANalyzer (paid) | Automotive industry standard for analysis and simulation |
| TCP/IP stack | [lwIP](https://savannah.nongnu.org/projects/lwip/) | BSD-3; standard embedded IP stack |
| Framing | [COBS reference (Cheshire & Baker)](https://www.stuartcheshire.org/papers/COBSforToN.pdf) | Paper describing consistent-overhead byte stuffing |
| Modbus | [pymodbus](https://pymodbus.readthedocs.io/) | BSD-3; test masters/slaves from a PC |
| 1-Wire | Analog Devices (ex-Maxim) app note AN126 "1-Wire Communication Through Software" on [analog.com](https://www.analog.com/) | Reference bit-bang timing |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| UART / USB serial console | [serial-mcp](https://github.com/qarnet/serial-mcp) | Community, MIT, small community project; list/open ports, read/write; stdio |
| Logic capture + protocol decode | [sigrok-mcp-server](https://github.com/KenosInc/sigrok-mcp-server) | Community, MIT, small community project; wraps `sigrok-cli` |
| Modbus TCP/RTU read/write | [lab-instrument-mcps (labmcp-modbus)](https://github.com/K-Dense-AI/lab-instrument-mcps) | Community, Apache-2.0, small community project; register map with safe state; writes move real equipment |

No mature MCP server as of Nov 2026 for CAN or USB analysis; use can-utils, python-can, Wireshark/tshark via shell.

## Learning (books, courses, guides)
- [Analog Devices / TI application notes](https://www.ti.com/interface/overview.html) — interface transceiver selection, RS-485/CAN layout.
- USB Complete, 5th ed. (Jan Axelson) — USB device design, descriptors, classes.
- [CSS Electronics CAN guides](https://www.csselectronics.com/pages/can-bus-simple-intro-tutorial) — free intros to CAN, CAN FD, J1939, UDS, ISO-TP.
- [Memfault Interrupt blog](https://interrupt.memfault.com/) — practical posts on serial protocols and drivers.

## Quick references and cheat sheets
- [CRC catalogue (reveng)](https://reveng.sourceforge.io/crc-catalogue/) — exact CRC parameters (poly, init, reflect, xorout) for every named CRC.
- [CAN bit-timing calculator (bittiming.can-wiki.info)](http://www.bittiming.can-wiki.info/) — prescaler/segment options for common CAN controllers.
- [USB descriptor and class codes](https://www.usb.org/defined-class-codes) — class/subclass/protocol values.

## Communities / where experts answer
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — bus electrical and timing problems.
- [r/embedded](https://www.reddit.com/r/embedded/) — driver and protocol design discussions.
- [TinyUSB GitHub discussions](https://github.com/hathach/tinyusb/discussions) — USB stack questions.
