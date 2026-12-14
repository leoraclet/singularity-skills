# PCB Layout: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [KiCad documentation](https://docs.kicad.org/) — PCB editor, DRC, stackup, and fab output reference.
- [Ucamco Gerber format](https://www.ucamco.com/en/gerber) — the Gerber X2/X3 specification and job-file format.
- [IPC standards](https://www.ipc.org/) — IPC-2221 (design), IPC-2152 (current capacity), IPC-7351 (land patterns), IPC-A-610 (acceptability) (paid).
- Your fab's capabilities page and stackup/impedance calculator — the rules DRC must use.
- [IPC-7352 table of contents](https://www.ipc.org/TOC/IPC-7352-TOC.pdf) — scope of the 2023 generic land-pattern guideline (the standard itself is paid).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Schematic + layout | [KiCad](https://www.kicad.org/) | GPL-3; full-featured, push-and-shove, 3D/STEP export |
| Schematic + layout | [Altium Designer](https://www.altium.com/) | Paid; industry standard for complex boards |
| Browser schematic + layout | [EasyEDA](https://easyeda.com/) | Free; tied to JLCPCB/LCSC |
| Trace current, impedance, via calcs | [Saturn PCB Toolkit](https://saturnpcb.com/saturn-pcb-toolkit/) | Free (Windows); IPC-2152 current, impedance, crosstalk |
| Controlled impedance | [JLCPCB impedance calculator](https://jlcpcb.com/pcb-impedance-calculator) | Free; matches that fab's stackups (use your own fab's calculator) |
| Gerber review | [Ucamco Reference Gerber Viewer](https://gerber-viewer.ucamco.com/) | Free; authoritative rendering of Gerbers |
| Fab output automation | [KiBot](https://github.com/INTI-CMNB/KiBot) | AGPL-3; Gerbers, BOM, PDFs from CI |
| Assembly aid | [Interactive HTML BOM](https://github.com/openscopeproject/InteractiveHtmlBom) | MIT; clickable placement BOM for KiCad and others |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| KiCad schematic/PCB edit, DRC, JLCPCB parts | [KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | Community, MIT; KiCad 9/10 via Python API (experimental IPC); stdio; writes your design files, use git |
| KiCad ERC/DRC, DFM and manufacturing review | [kicad-mcp-pro](https://github.com/oaslananka/kicad-mcp-pro) | Community, AGPL-3.0; schematic, PCB and review tools; stdio |

For fab outputs, `kicad-cli` and KiBot via shell are deterministic and need no server.

## Learning (books, courses, guides)
- [Henry Ott, Electromagnetic Compatibility Engineering](https://www.hottconsultants.com/) — grounding and return-path reasoning behind layout rules.
- [Eric Bogatin, Signal and Power Integrity, Simplified](https://www.signalintegrityjournal.com/) — return paths and planes; see `signal-integrity`.
- [Phil's Lab (YouTube)](https://www.youtube.com/@PhilsLab) — KiCad mixed-signal and high-speed layout walkthroughs.
- [Robert Feranec (YouTube)](https://www.youtube.com/@RobertFeranec) — layout interviews with experts (incl. Rick Hartley on return paths).
- [TI SLYT614: Five steps to a great PCB layout for a step-down converter](https://www.ti.com/lit/an/slyt614/slyt614.pdf) — hot-loop-first placement order with figures.
- [TI SLVA680: ESD Protection Layout Guide](https://www.ti.com/lit/an/slva680/slva680.pdf) — TVS placement, stubs, and via use on protected lines.
- [TI SZZA009: PCB Design Guidelines for Reduced EMI](https://www.ti.com/lit/an/szza009/szza009.pdf) — loop area, plane, and decoupling rules from first principles.

## Quick references and cheat sheets
- [TI Analog Engineer's Pocket Reference](https://www.ti.com/lit/slyw038) — trace resistance, capacitance, and inductance formulas.

## Communities / where experts answer
- [KiCad forum](https://forum.kicad.info/) — tool questions and layout reviews.
- [r/PrintedCircuitBoard](https://www.reddit.com/r/PrintedCircuitBoard/) — post a layout for community review.
- [EEVblog forum](https://www.eevblog.com/forum/) — PCB design and fab/assembly experiences.
