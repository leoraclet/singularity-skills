# Power Supply Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- The converter IC datasheet application section and EVM user guide — the primary design reference.
- [TI Power Supply Design Seminar](https://www.ti.com/psds) — free papers on topologies, compensation, and EMI.
- [IEC 62368-1 (IEC Webstore)](https://webstore.iec.ch/) — safety for AV/ICT equipment incl. isolated supplies (paid).
- [Ecodesign Regulation (EU) 2019/1782 for external power supplies](https://eur-lex.europa.eu/eli/reg/2019/1782/oj) — average-efficiency and no-load power limits for EU external PSUs.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Integrated converter design | [TI WEBENCH Power Designer](https://webench.ti.com/power-designer/) | Free; BOM, efficiency, Bode, thermal |
| Converter design, compensation | [LTpowerCAD](https://www.analog.com/en/resources/design-tools-and-calculators/ltpowercad.html) | Free (Windows); loop and loss analysis for ADI parts |
| Switching simulation | [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) | Freeware; fast switching models of ADI regulators |
| Average/AC analysis of switchers | [SIMetrix/SIMPLIS](https://www.simetrix.co.uk/) | Paid (free Elements edition); Bode plots of switching models |
| Inductor losses at your operating point | [Würth REDEXPERT](https://redexpert.we-online.com/) | Free; core + AC losses |
| Inductor selection | [Coilcraft tools](https://www.coilcraft.com/en-us/tools/) | Free; loss and saturation analysis |
| Loop gain measurement | [OMICRON Lab Bode 100](https://www.omicron-lab.com/) | Paid; standard injection-transformer Bode analyzer |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| LTspice/ngspice sims, sweeps, Monte Carlo | [ltspice-mcp](https://github.com/cognitohazard/ltspice-mcp) | Small community project, GPL-3.0; built on spicelib; returns named results (phase margin etc.); work in progress, optional sandbox folder |
| Bench supply, Rigol scope, generic SCPI over VISA | [LabMCP](https://github.com/K-Dense-AI/lab-instrument-mcps) | Small community project, Apache-2.0; SCPI allow/deny lists and query-only path; stdio, runs on the instrument PC |
| Keysight scopes, PSUs, SMUs, VNAs, analyzers | [Keysight MCP Server for Instrument Control](https://www.keysight.com/us/en/lib/resources/software-releases/keysight-mcp-server-for-instrument-control.html) | Official (Keysight); local, drives instruments it can reach; check write actions before enabling |

## Learning (books, courses, guides)
- [Erickson & Maksimović, Fundamentals of Power Electronics](https://link.springer.com/book/10.1007/978-3-030-43881-4) — the reference for converter modelling and control.
- [Ridley Engineering](https://ridleyengineering.com/) — compensation design and loop-measurement articles.
- [ADI Analog Dialogue](https://www.analog.com/en/resources/analog-dialogue.html) — practical LDO, PSRR, and switcher articles.
- [Power Electronics specialization (Coursera, Erickson)](https://www.coursera.org/specializations/power-electronics) — converter analysis and control course from CU Boulder.
- [TI SLVA477: Basic Calculation of a Buck Converter's Power Stage](https://www.ti.com/lit/an/slva477b/slva477b.pdf) — inductor, capacitor, and diode sizing equations with worked numbers.
- [TI SNVA538: Input Filter Design for Switching Power Supplies](https://www.ti.com/lit/an/snva538/snva538.pdf) — Middlebrook stability and damped input-filter design.
- [TI SLUAAL8: How to Solve Voltage Overshoot While Hot Plugging](https://www.ti.com/lit/pdf/sluaal8) — LC ringing mechanism and damping, RC snubber, and TVS fixes.
- [TI SLVA289: Optimizing Transient Response of Internally Compensated DC-DC Converters With Feedforward Capacitor](https://www.ti.com/lit/an/slva289b/slva289b.pdf) — sizing the feedforward capacitor.

## Communities / where experts answer
- [TI E2E power management forum](https://e2e.ti.com/) — part-specific design reviews by TI engineers.
- [ADI EngineerZone](https://ez.analog.com/) — LTspice and Power by Linear parts.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — converter debugging with schematics and scope captures.
