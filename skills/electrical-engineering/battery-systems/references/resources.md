# Battery Systems: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [UN Manual of Tests and Criteria (UN 38.3, section 38.3)](https://unece.org/transport/dangerous-goods) — lithium cell/pack transport tests; get the current revision from UNECE.
- [IATA lithium battery guidance](https://www.iata.org/en/programs/cargo/dgr/lithium-batteries/) — air shipping rules and packing instructions.
- [IEC Webstore](https://webstore.iec.ch/) — buy IEC 62133-2 (portable Li safety) and IEC 62619 (industrial Li) (paid).
- [UL Standards](https://www.shopulstandards.com/) — UL 2054, UL 1642, UL 2271 for the US market (paid).
- [EU Batteries Regulation (EU) 2023/1542](https://eur-lex.europa.eu/eli/reg/2023/1542/oj) — labelling, removability, and battery passport duties phasing in for EU products.
- [IATA Lithium Battery Guidance Document](https://www.iata.org/contentassets/05e6d8742b0047259bf3a700bc9d42b9/lithium-battery-guidance-document.pdf) — current PI 965-970 rules incl. state-of-charge limits; check the edition year.
- [IATA DGR 66 significant changes](https://www.iata.org/contentassets/b08040a138dc4442a4f066e6fb99fe2a/dgr-66-en-significant-changes.pdf) — 30% SoC in PI 966 recommended in 2025, mandatory from 2026 above 2.7 Wh.
- [Commission guidelines on battery removability (C/2025/214)](https://eur-lex.europa.eu/eli/C/2025/214/oj/eng) — how Article 11 of Regulation 2023/1542 is interpreted (tools, derogations).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Cell/pack modelling | [PyBaMM](https://pybamm.org/) | BSD-3; physics-based (DFN/SPM) and equivalent-circuit models |
| Open BMS reference | [foxBMS](https://foxbms.org/) | Fraunhofer IISB open BMS hardware and firmware for large packs |
| Charger/gauge selection | [TI battery management](https://www.ti.com/power-management/battery-management/overview.html) | Parametric search, BQ gauge tools (bqStudio) |
| Charger/BMS selection | [ADI battery management](https://www.analog.com/en/product-category/battery-management.html) | Multicell monitors, chargers, reference designs |
| Load-profile current measurement | [Nordic PPK2](https://www.nordicsemi.com/Products/Development-hardware/Power-Profiler-Kit-2) | Low-cost µA-to-A profiler with free software |
| Load-profile current measurement | [Joulescope](https://www.joulescope.com/) | Paid hardware; high dynamic range, open-source UI |
| Load-profile current measurement | [Qoitech Otii](https://www.qoitech.com/) | Paid hardware; also emulates batteries |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Bench supply, Rigol scope, generic SCPI over VISA | [LabMCP](https://github.com/K-Dense-AI/lab-instrument-mcps) | Small community project, Apache-2.0; SCPI allow/deny lists and query-only path; stdio, runs on the instrument PC |

No mature MCP server as of Nov 2026 for PyBaMM or BMS tools (bqStudio, foxBMS); drive PyBaMM from Python.

## Learning (books, courses, guides)
- [Battery University](https://batteryuniversity.com/) — free primer on chemistries, charging, aging, and storage.
- [Algorithms for Battery Management Systems (Coursera, Plett)](https://www.coursera.org/specializations/algorithms-for-battery-management-systems) — SOC/SOH estimation, balancing, power limits.
- [TI fuel gauging app notes](https://www.ti.com/power-management/battery-management/fuel-gauges/overview.html) — Impedance Track and coulomb counting explained by the vendor.
- [Battery University BU-410: Charging at High and Low Temperatures](https://batteryuniversity.com/article/bu-410-charging-at-high-and-low-temperatures) — why cold charging plates lithium and how to derate.

## Verification sources (adversarial review 2026-11-30)
- [EUR-Lex: Regulation (EU) 2023/1542 summary](https://eur-lex.europa.eu/summary/EN/LEGISSUM:4704179) — labelling 18 Aug 2026, QR code and passport 18 Feb 2027.
- [IATA DGR 66 significant changes](https://www.iata.org/contentassets/b08040a138dc4442a4f066e6fb99fe2a/dgr-66-en-significant-changes.pdf) — 30% SoC in PI 966 mandatory from 2026 above 2.7 Wh.

## Communities / where experts answer
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — charger/protection circuit questions.
- [TI E2E battery management forum](https://e2e.ti.com/) — BQ-series chargers and gauges, answered by TI engineers.
- [DIY Solar Power Forum](https://diysolarforum.com/) — large LFP packs, BMS and precharge in practice.
