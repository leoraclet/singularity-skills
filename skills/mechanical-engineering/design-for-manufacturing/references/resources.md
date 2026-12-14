# Design for Manufacturing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- ISO 2768-1 — general tolerances for linear and angular dimensions (paid, iso.org); ISO 22081 replaces 2768-2 for geometric general tolerances.
- ISO 286 — fits and limits; ISO 1302 / ISO 21920 — surface texture indication on drawings (paid).
- ISO 10303 (STEP) AP214 / AP242 — exchange formats suppliers expect.
- [Protolabs design tips](https://www.protolabs.com/resources/design-tips/) — molding, CNC, sheet metal and printing rules from a production bureau.
- [Xometry resources](https://www.xometry.com/resources/) and [capabilities](https://www.xometry.com/capabilities/) — process guides and standard tolerances.
- [Hubs knowledge base](https://www.hubs.com/knowledge-base/) — CNC, molding and sheet metal design guides.
- [SendCutSend guidelines](https://www.sendcutsend.com/guidelines/) — concrete laser-cut and bending limits per material.
- [PEM (PennEngineering)](https://www.pemnet.com/) — self-clinching fastener tables (sheet thickness, edge distance).
- Resin supplier snap-fit and design guides (e.g. [Covestro](https://www.covestro.com/en), BASF, DuPont) — allowable strain per resin.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| CAD with sheet metal and drawings | [FreeCAD](https://github.com/FreeCAD/FreeCAD) | LGPL-2.1; SheetMetal addon unfolds with K-factor (`freecad`) |
| Instant quotes + DFM check | [Xometry](https://www.xometry.com/), [Protolabs](https://www.protolabs.com/) | Free quoting; automated DFM feedback; EU sites exist |
| Low-cost CNC/sheet/molding | [JLCCNC](https://jlccnc.com/), [PCBWay](https://www.pcbway.com/rapid-prototyping/CNC-machining/) | Free quoting; add shipping, duty, VAT |
| DFA/DFM costing | [DFMA (Boothroyd Dewhurst)](https://www.dfma.com/) | Paid; industry reference for part-count and cost analysis |
| Draft and thickness analysis | Built into Fusion, SolidWorks, Onshape (paid/free tiers) | Check draft and wall before quoting |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for manufacturing quoting as of this writing; use the suppliers' web quoting and attach STEP + PDF drawing.

## Learning (books, courses, guides)
- Boothroyd, Dewhurst and Knight, Product Design for Manufacture and Assembly — DFA method and cost models.
- Malloy, Plastic Part Design for Injection Molding — walls, ribs, bosses, snap fits.
- Protolabs "Design Cube" and design guides ([guides and reports](https://www.protolabs.com/resources/guides-and-trend-reports/)) — molding features visualized.
- [CNC Kitchen (YouTube)](https://www.youtube.com/@CNCKitchen) — measured tests of heat-set inserts and printed joints.

## Quick references
- CNC: internal radius ≥ ~1/3 pocket depth; depth ≤ ~4x tool diameter; threads 1.5x D.
- Molding: uniform wall, draft ≥ 0.5-1°, ribs 40-60% of wall, bosses ≤ 60% of wall.
- Sheet metal: inside radius ≥ t; flange ≥ 4t; hole ≥ 2.5t + R from bends.

## Communities / where experts answer
- r/Machinists and r/AskEngineers (reddit.com) — manufacturability questions (block scripts).
- Practical Machinist forum (practicalmachinist.com) — machining questions (blocks scripts).
- [FreeCAD forum](https://forum.freecad.org/) — sheet metal and drawing export.
