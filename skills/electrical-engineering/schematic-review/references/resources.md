# Schematic Review: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

Itemized sign-off checklist for this skill: [checklist.md](checklist.md).

## Official docs and standards
- [KiCad Schematic Editor docs](https://docs.kicad.org/) — ERC rules, pin types, and netlist export.
- [NXP I2C-bus specification (UM10204)](https://www.nxp.com/docs/en/user-guide/UM10204.pdf) — pull-up sizing, rise time, bus capacitance.
- [USB-IF documents](https://www.usb.org/documents) — USB 2.0 / Type-C specs (CC resistors, ESD, VBUS).
- Each IC's datasheet, errata, and the vendor's reference design — the evidence for every finding.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Schematic capture + ERC | [KiCad](https://www.kicad.org/) | GPL-3; ERC, netlist, BOM, Python API |
| Schematic capture | [Altium Designer](https://www.altium.com/) | Paid; industry standard |
| Automated review outputs | [KiBot](https://github.com/INTI-CMNB/KiBot) | AGPL-3; PDFs, BOMs, ERC in CI |
| BOM lifecycle/stock check | [Octopart](https://octopart.com/) | Free; flag EOL/NRND parts |
| Cap DC-bias derating | [Murata SimSurfing](https://ds.murata.co.jp/simsurfing/) | Free; effective capacitance at bias |
| Reference designs | [TI reference designs](https://www.ti.com/reference-designs/index.html) | Free; tested schematics and test reports |
| Reference designs | [ADI reference designs](https://www.analog.com/en/resources/reference-designs.html) | Free; Circuits from the Lab |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| KiCad ERC/DRC, DFM and manufacturing review | [kicad-mcp-pro](https://github.com/oaslananka/kicad-mcp-pro) | Community, AGPL-3.0; schematic, PCB and review tools; stdio |
| KiCad schematic/PCB edit, DRC, JLCPCB parts | [KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | Community, MIT; KiCad 9/10 via Python API (experimental IPC); stdio; writes your design files, use git |

No mature MCP server for BOM lifecycle checks; use the Nexar/Octopart, DigiKey or Mouser APIs.

## Learning (books, courses, guides)
- [azonenberg/pcb-checklist](https://github.com/azonenberg/pcb-checklist) — open schematic and layout review checklist (BSD-3; stable, low activity).
- [Memfault Interrupt: schematic review for firmware engineers](https://interrupt.memfault.com/) — firmware-facing review items (debug, boot, GPIO).
- [TI SLVA680: ESD Protection Layout Guide](https://www.ti.com/lit/an/slva680/slva680.pdf) — where TVS parts must sit relative to connector and IC, so the schematic places them right.

## Communities / where experts answer
- [r/PrintedCircuitBoard](https://www.reddit.com/r/PrintedCircuitBoard/) — post schematics for review (follow their review-request rules).
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — specific circuit-block questions.
