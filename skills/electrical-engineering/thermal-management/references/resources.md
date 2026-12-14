# Thermal Management: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- Each part's datasheet thermal table (θ_JA, θ_JC(top/bot), ψ_JT, ψ_JB) and its layout section: recommended copper and via pattern under the thermal pad.
- [TI SPRA953: Semiconductor and IC Package Thermal Metrics](https://www.ti.com/lit/an/spra953d/spra953d.pdf): what θ and ψ metrics mean and when each applies.
- [TI AN-2020 (SNVA419): Thermal Design by Insight, Not Hindsight](https://www.ti.com/lit/snva419): resistor network method, PCB copper and via calculator spreadsheet.
- JEDEC JESD51 series (jedec.org, free registration): test boards and conditions behind datasheet θ values.
- IEC 62368-1 (IEC webstore, paid): touch-temperature (TS) limits for accessible surfaces.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Conduction FEM (board, heatsink) | [FreeCAD FEM Workbench](https://wiki.freecad.org/FEM_Workbench) | LGPL-2.1; CalculiX/Elmer solvers, thermal steady and transient |
| Multiphysics FEM | [Elmer FEM](https://github.com/ElmerCSC/elmerfem) | GPL-2.0/LGPL-2.1; heat transfer with radiation and convection BCs |
| Conjugate heat transfer CFD | [OpenFOAM](https://www.openfoam.com/documentation/) | GPL-3.0; chtMultiRegionFoam, steep learning curve |
| Cloud CFD | [SimScale](https://www.simscale.com/) | Paid (check current free tier); browser-based conjugate heat transfer |
| Electronics CFD | [Ansys Icepak](https://www.ansys.com/products/electronics/ansys-icepak) | Paid; industry standard, compact package models |
| Electronics CFD | [Simcenter Flotherm](https://plm.sw.siemens.com/en-US/simcenter/fluids-thermal-simulation/flotherm/) | Paid; industry standard for enclosures and boards |
| IR thermography | [Teledyne FLIR](https://www.flir.com/) | Paid hardware; check emissivity and spot-size ratio |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for thermal simulation (FreeCAD, Elmer, OpenFOAM) or IR cameras; script FreeCAD in Python and run Elmer/OpenFOAM cases from the shell. Thermocouple loggers on SCPI instruments can use the instrument servers in `sensors-instrumentation`.

## Learning (books, courses, guides)
- [Electronics Cooling magazine](https://www.electronics-cooling.com/): free articles on TIMs, fans, heat sinks, and calculation methods.
- [TI SLUA566: exposed-pad package thermal and PCB design](https://www.ti.com/lit/an/slua566a/slua566a.pdf): component thermal classes, exposed-pad packages, copper and via layout.
- Steinberg, Cooling Techniques for Electronic Equipment (Wiley): classic hand-calculation reference.
- Remsburg, Thermal Design of Electronic Equipment (CRC): network methods, convection correlations.

## Quick references
- T_j = T_A,local + P·(θ_JC + θ_CS + θ_SA); measured: T_j ≈ T_top + ψ_JT·P.
- Air rise ΔT ≈ 1.76·P[W]/Q[CFM] °C at sea level.
- Sealed box ΔT ≈ P/(h·A), h ≈ 6-10 W/m²·K.
- Thermal via (0.3 mm, 25 µm, 1.6 mm) ≈ 150-200 K/W each.
- Fan laws: Q ∝ n, p ∝ n², P ∝ n³.

## Communities / where experts answer
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/): heatsinking and junction temperature questions.
- [EEVblog forum](https://www.eevblog.com/forum/): IR camera practice and thermal debugging.
- [CFD Online forums](https://www.cfd-online.com/Forums/): OpenFOAM and conjugate heat transfer setup.
