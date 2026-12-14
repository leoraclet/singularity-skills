# Automotive Electronics: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ISO 14229-1:2020](https://www.iso.org/standard/72439.html) — UDS application layer (paid; ISO bot-blocks scripted checks).
- [ISO/SAE 21434:2021](https://www.iso.org/standard/70918.html) — road vehicle cybersecurity engineering (paid).
- [ISO 16750-2:2023](https://www.iso.org/standard/76119.html) — electrical loads, load dump, cranking, reverse voltage (paid).
- [UNECE WP.29 regulations](https://unece.org/transport/vehicle-regulations-wp29/standards/addenda-1958-agreement-regulations-141-160) — UN R155 (cybersecurity) and R156 (software updates) texts (free).
- [Automotive Electronics Council documents](http://www.aecouncil.com/AECDocuments.html) — AEC-Q100/Q101/Q102/Q103/Q104/Q200 (free).
- [AUTOSAR](https://www.autosar.org/) — Classic and Adaptive Platform specifications (free download); [R25-11 release notice](https://www.autosar.org/news-events/detail/release-r25-11-is-now-available).
- [SAE J1979 (OBD services)](https://www.sae.org/standards/content/j1979_202104/) — OBD-II diagnostic services and PIDs (paid).
- [Code de la route, art. L318-3 (Légifrance)](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044944995) — emission-control tampering offence (free; bot-blocks scripted checks).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| CAN from Python (many adapters) | [python-can](https://python-can.readthedocs.io/) | LGPL-3.0; SocketCAN, PCAN, Kvaser, Vector, gs_usb |
| DBC/ARXML/KCD decode, plot, C codegen | [cantools](https://cantools.readthedocs.io/) | MIT |
| Linux CAN command line | [can-utils](https://github.com/linux-can/can-utils) | GPL-2.0/BSD; candump, cansend, cangen, isotp tools |
| Interactive reverse engineering | [SavvyCAN](https://www.savvycan.com/) | MIT; graphs, bit-flip analysis, DBC editing |
| UDS client | [udsoncan](https://udsoncan.readthedocs.io/) + [can-isotp](https://can-isotp.readthedocs.io/) | MIT |
| OBD-II via ELM327 | [python-OBD](https://python-obd.readthedocs.io/) | GPL-2.0; light maintenance, fine for hobby reads |
| Community DBCs | [opendbc](https://github.com/commaai/opendbc) | MIT; reverse-engineered, unverified |
| Packet analysis | [Wireshark](https://www.wireshark.org/) | GPL; CAN, SOME/IP, DoIP dissectors |
| Industry analysis/test | [Vector CANalyzer/CANoe](https://www.vector.com/en/) | Paid; the OEM standard |
| USB-CAN adapters | [CANable](https://canable.io/) / [PEAK PCAN-USB](https://www.peak-system.com/) / [Kvaser](https://www.kvaser.com/) | Cheap open hardware (candleLight) to professional; PEAK/Kvaser include free viewers |
| Reliable OBD adapter | [OBDLink](https://www.obdlink.com/) | Paid hardware; STN chips instead of ELM327 clones |
| Hobby connected-car platform | [Open Vehicles (OVMS)](https://docs.openvehicles.com/) | Open source; EV telemetry module |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for vehicle networks as of Nov 2026 (OBD MCP servers exist only as tiny experiments); use python-can, cantools and udsoncan via shell, read-only.

## Learning (books, courses, guides)
- [Kvaser CAN protocol tutorial](https://www.kvaser.com/can-protocol-tutorial/) — frames, arbitration, error handling.
- [Car Hacker's Handbook (Open Garages)](https://opengarages.org/handbook/) — CAN, UDS, reverse engineering (free, dated 2016).
- [OBD-II PIDs (Wikipedia)](https://en.wikipedia.org/wiki/OBD-II_PIDs) — PID formulas quick lookup.
- Zimmermann & Schmidgall, *Bussysteme in der Fahrzeugtechnik* / Vector e-learning — networks in depth.

## Quick references
- UDS services, NRCs, OBD pinout and PIDs, 12 V transient table: SKILL.md sections 3, 4 and 6.
- OBD request ID 0x7DF (functional), 0x7E0-0x7E7 physical, replies 0x7E8-0x7EF.

## Communities / where experts answer
- [r/CarHacking](https://www.reddit.com/r/CarHacking/) — CAN reverse engineering and tools.
- [EEVblog forum](https://www.eevblog.com/forum/) — ECU hardware and automotive power design.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — `can-bus` and `automotive` tags.
