# Datasheet Reading and Component Selection: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [JEDEC J-STD-020 / J-STD-033](https://www.jedec.org/) — moisture sensitivity level (MSL) classification and handling.
- [IPC-7351 / IPC standards](https://www.ipc.org/) — land-pattern and assembly standards behind footprints (paid).
- Vendor errata and product change notices (PCN) — always on the part's product page; subscribe to PCNs for chosen parts.
- [AEC qualification documents (Q100/Q101/Q200)](http://www.aecouncil.com/AECDocuments.html) — free automotive stress-test qualification specs for ICs, discretes, and passives.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Parametric search, stock | [Digi-Key](https://www.digikey.com/) | Free; best filters, lifecycle status shown |
| Parametric search, stock | [Mouser](https://www.mouser.com/) | Free; second distributor check |
| Cross-distributor stock and price | [Octopart](https://octopart.com/) | Free; lifecycle, alternates, BOM tool |
| Cross-distributor stock | [FindChips](https://www.findchips.com/) | Free; quick availability check |
| Asian sourcing / JLC assembly parts | [LCSC](https://www.lcsc.com/) | Free; basic/extended parts for JLCPCB assembly |
| MLCC DC-bias and temperature curves | [Murata SimSurfing](https://ds.murata.co.jp/simsurfing/) | Free; real effective capacitance |
| MLCC / capacitor curves | [KEMET K-SIM](https://ksim3.kemet.com/) | Free; ESR/impedance vs frequency and bias |
| Inductor/cap selection and losses | [Würth REDEXPERT](https://redexpert.we-online.com/) | Free; inductor losses at your operating point |
| Symbols, footprints, 3D models | [SnapMagic Search](https://www.snapeda.com/) | Free tier; verify against the datasheet before use |
| Symbols, footprints, 3D models | [Ultra Librarian](https://www.ultralibrarian.com/) | Free; vendor-supplied CAD models |

## MCP servers
No mature MCP server as of Nov 2026 for part search or datasheets (DigiKey, Mouser, Octopart/Nexar, LCSC servers are all small, unmaintained or unlicensed); use the [DigiKey API](https://developer.digikey.com/), [Mouser API](https://www.mouser.com/api-hub/) or [Nexar API](https://nexar.com/api) directly, and read the datasheet PDF itself.

## Learning (books, courses, guides)
- [TI Precision Labs](https://www.ti.com/precisionlabs) — how op-amp and ADC datasheet specs are defined and tested.
- [ADI Op Amp Applications Handbook, ch. 1](https://www.analog.com/en/resources/technical-books/op-amp-applications-handbook.html) — free; datasheet spec meanings and test conditions.
- [TI SPRA953: Semiconductor and IC Package Thermal Metrics](https://www.ti.com/lit/an/spra953c/spra953c.pdf) — what θ_JA, θ_JC, Ψ_JT, and Ψ_JB really mean and which to use for T_J estimates.

## Communities / where experts answer
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — "what does this datasheet parameter mean" and part-equivalence questions.
- [TI E2E](https://e2e.ti.com/), [ADI EngineerZone](https://ez.analog.com/), [ST Community](https://community.st.com/) — ask the vendor about unclear specs and errata.
