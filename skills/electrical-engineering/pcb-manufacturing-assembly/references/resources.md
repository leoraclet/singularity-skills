# PCB Manufacturing and Assembly: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IPC standards catalogue](https://www.electronics.org/ipc-standards) — IPC-A-610 (acceptability), J-STD-001 (soldering), IPC-6012 (rigid boards), IPC-7525 (stencils), IPC-7095 (BGA) (paid).
- [Ucamco Gerber format](https://www.ucamco.com/en/gerber) — free Gerber X2/X3 specification and reference viewer.
- [IPC-2581 consortium](https://www.ipc2581.com/) — open single-file fab/assembly data format.
- [ODB++](https://odbplusplus.com/) — Siemens fab/assembly data format, widely accepted by fabs.
- [JEDEC](https://www.jedec.org/) — J-STD-020 (reflow moisture classification) and J-STD-033 (MSL handling, baking); free registration (site may block scripts).
- [JLCPCB PCB capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) and [assembly capabilities](https://jlcpcb.com/capabilities/pcb-assembly-capabilities) — current limits; [assembly price](https://jlcpcb.com/help/article/pcb-assembly-price) explains basic/extended part fees.
- [PCBWay capabilities](https://www.pcbway.com/capabilities.html) and [PCBWay assembly](https://www.pcbway.com/pcb-assembly.html).
- [Eurocircuits design guidelines](https://www.eurocircuits.com/pcb-design-guidelines/) — EU fab classes, DFM and assembly rules.
- [Aisler assembly](https://aisler.net/en/products/assembly) — German prototype fab with assembly.
- [EU IOSS](https://vat-one-stop-shop.ec.europa.eu/index_en) and [EU flat duty on low-value parcels](https://taxation-customs.ec.europa.eu/news/guidance-and-legal-text-temporary-flat-fee-low-value-imports-which-will-apply-until-1-july-2028-2026-06-08_en) — VAT and duty on imported boards.
- [HSE INDG249: rosin-based solder flux fume](https://www.hse.gov.uk/pubns/indg249.htm) and [HSE INDG248: solder fume and you](https://www.hse.gov.uk/pubns/indg248.htm) — occupational asthma risk and extraction; French equivalent at [INRS](https://www.inrs.fr/).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Panelization from a script | [KiKit](https://github.com/yaqwsx/KiKit) | MIT; tabs, mouse bites, rails, fiducials, fab presets ([docs](https://yaqwsx.github.io/KiKit/latest/)) |
| JLCPCB BOM/CPL with rotation fixes | [kicad-jlcpcb-tools](https://github.com/Bouni/kicad-jlcpcb-tools) | MIT; LCSC part search, rotation offsets |
| Assembly / rework placement map | [InteractiveHtmlBom](https://github.com/openscopeproject/InteractiveHtmlBom) | MIT; clickable BOM for hand assembly and inspection |
| Scripted fab outputs | [KiBot](https://github.com/INTI-CMNB/KiBot) | AGPL-3.0; Gerbers, drill, BOM, CPL, panel in CI |
| Independent Gerber check | [gerbv](https://gerbv.github.io/) | GPL-2.0; also KiCad GerbView and each fab's online viewer |
| Parts and stock tracking | [InvenTree](https://github.com/inventree/InvenTree) | MIT; inventory, BOMs, build orders for small batches |
| Programming / test connector | [Tag-Connect](https://www.tag-connect.com/) | (paid) cables; free footprints; no connector on the board |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for fab ordering or quoting (JLCPCB/PCBWay servers are single-author, few users); for CAD-side DRC and outputs see the servers in `kicad`, or run `kicad-cli` and KiBot via shell.

## Learning (books, courses, guides)
- [Adafruit guide to excellent soldering](https://learn.adafruit.com/adafruit-guide-excellent-soldering) — good and bad joints with photos.
- [SparkFun: how to solder](https://learn.sparkfun.com/tutorials/how-to-solder-through-hole-soldering) — technique basics.
- [Indium Corporation blog](https://www.indium.com/blog/) — paste, voiding, reflow and stencil answers from a solder maker.
- [Eurocircuits design guidelines](https://www.eurocircuits.com/pcb-design-guidelines/) — DFM explained with drawings.

## Quick references and cheat sheets
- The paste datasheet (profile), the fab's capability page and the part's MSL label beat any generic table.
- [KiKit panelization docs](https://yaqwsx.github.io/KiKit/latest/) — worked panel recipes.

## Communities / where experts answer
- [EEVblog forum](https://www.eevblog.com/forum/) — reflow ovens, rework, fab experiences.
- [KiCad forum](https://forum.kicad.info/) — fab output and JLCPCB/PCBWay ordering threads.
- r/PrintedCircuitBoard (reddit) — design and DFM reviews before ordering (blocks scripts).
