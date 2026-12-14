# Industrial Automation and PLCs: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [PLCopen](https://plcopen.org/) — IEC 61131-3 guidance, motion control FBs, coding guidelines, XML exchange (free).
- [IEC Webstore](https://webstore.iec.ch/) — IEC 61131-3:2025, IEC 60204-1, IEC 62443 series, IEC 62682 (paid); [IEC 61131-3:2025 page](https://webstore.iec.ch/en/publication/68533) lists the edition 4 changes (UTF-8 strings, Annex B added/removed features).
- [Siemens TIA Portal press releases](https://press.siemens.com/global/en/pressrelease/tia-portal-v21-combines-engineering-efficiency-higher-plant-availability) — V21 (Nov 2025); V21.1 announced 19 Nov 2026.
- [OPC Foundation](https://opcfoundation.org/) — OPC UA specifications and companion specs (free registration).
- [Modbus Organization](https://www.modbus.org/) — Modbus application protocol and TCP specs (free).
- [PROFIBUS & PROFINET International](https://www.profibus.com/) — Profinet guidelines and installation rules.
- [EtherCAT Technology Group](https://www.ethercat.org/) — EtherCAT and FSoE docs.
- [ODVA](https://www.odva.org/) — EtherNet/IP and CIP Safety.
- [CAN in Automation](https://www.can-cia.org/) — CANopen (CiA 301 and profiles).
- [ISA/IEC 62443 overview](https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards) — OT security series.
- [ISA-88 standards](https://www.isa.org/standards-and-publications/isa-standards/isa-88-standards) and [OMAC PackML](https://www.omac.org/packml) — batch and packaging state models.
- [ANSSI, cybersecurity of industrial systems](https://cyber.gouv.fr/publications/la-cybersecurite-des-systemes-industriels) — French ICS classification method and measures (free).
- [CISA ICS](https://www.cisa.gov/topics/industrial-control-systems) — ICS advisories and recommended practices.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Siemens engineering | [TIA Portal](https://www.siemens.com/tia-portal) / [SIMATIC AX](https://www.siemens.com/simatic-ax) | Paid; trial licenses; V21 adds git-friendly export |
| Multi-vendor IEC 61131-3 IDE | [CODESYS](https://www.codesys.com/) | IDE free; runtime licenses paid; bot-blocks scripted checks |
| PC-based control | [Beckhoff TwinCAT 3](https://www.beckhoff.com/en-en/products/automation/twincat/) | Engineering free; 7-day renewable trial runtime |
| Open PLC for learning | [OpenPLC runtime](https://github.com/Autonomy-Logic/openplc-runtime) / [editor](https://github.com/Autonomy-Logic/openplc-editor) | GPL-3.0; replaces archived OpenPLC_v3; not for safety |
| IEC 61499 | [Eclipse 4diac](https://www.eclipse.org/4diac/) | EPL-2.0 |
| OPC UA (C stack) | [open62541](https://github.com/open62541/open62541) | MPL-2.0; embeddable server/client |
| OPC UA (Python) | [opcua-asyncio](https://github.com/FreeOpcUa/opcua-asyncio) | LGPL-3.0; `asyncua` package |
| Modbus (Python) | [pymodbus](https://github.com/pymodbus-dev/pymodbus) | BSD-style; client, server, simulator |
| S7 comms (Python) | [python-snap7](https://github.com/gijzelaerr/python-snap7) | MIT; needs PUT/GET on S7-1200/1500 |
| EtherCAT master | [SOEM](https://github.com/OpenEtherCATsociety/SOEM) | Open-source plus commercial license (custom terms, check before shipping) |
| SCADA/HMI (open) | [FUXA](https://github.com/frangoteam/FUXA) | MIT; web HMI, Modbus/OPC UA/S7 |
| Flow-based integration | [Node-RED](https://nodered.org/) | Apache-2.0; gateways and dashboards |
| SCADA (commercial) | [Ignition](https://inductiveautomation.com/) | Paid; free maker edition for home use |
| PLC unit testing | [TcUnit](https://tcunit.org/) | MIT; TwinCAT |
| Virtual commissioning practice | [Factory I/O](https://factoryio.com/) | Paid; 3D plant simulator for PLC training |
| Electrical schematics | [QElectroTech](https://qelectrotech.org/) / [EPLAN](https://www.eplan.com/) | GPL-2.0 / paid industry standard |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job. Never grant write access to a live process.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read OPC UA tags from PLCs/SCADA | [OPCUA-MCP](https://github.com/IndustriAgents/OPCUA-MCP) | Small community project, MIT; read-only by default, local simulator; keep it read-only |
| Read/write Modbus registers | [modbus-mcp](https://github.com/ezhuk/modbus-mcp) | Small community project, MIT; exposes writes, use on a simulator or test bench only |

## Learning (books, courses, guides)
- [PLCopen coding guidelines](https://plcopen.org/) — naming, structure and static-analysis rules for IEC 61131-3.
- Hans Berger, *Automating with SIMATIC S7-1500* — TIA Portal reference.
- [PLCnext Community](https://www.plcnext-community.net/) — open PLC ecosystem tutorials (Phoenix Contact).
- [CISA recommended practices](https://www.cisa.gov/topics/industrial-control-systems) — defense-in-depth for ICS.

## Quick references
- IEC 60204-1 wire colours, NAMUR NE43 limits, fieldbus traps: SKILL.md sections 4-5.
- Modbus TCP port 502; OPC UA default port 4840.

## Communities / where experts answer
- [PLCtalk forum](https://www.plctalk.net/) — vendor-agnostic PLC Q&A (bot-blocks scripted checks).
- [r/PLC](https://www.reddit.com/r/PLC/) — practitioners, career and platform questions.
- [Siemens Industry Online Support forum](https://support.industry.siemens.com/forum/) — S7/TIA Portal specifics (bot-blocks scripted checks).
