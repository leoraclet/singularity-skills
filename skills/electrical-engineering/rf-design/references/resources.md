# RF Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- Chip/module vendor reference layout and antenna application notes — follow exactly (Nordic, Espressif, Semtech, TI, Silicon Labs).
- [47 CFR Part 15 (eCFR)](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15) — US intentional radiator limits (Subpart C).
- [FCC KDB](https://apps.fcc.gov/oetcf/kdb/) — module integration and test-procedure guidance.
- [ETSI standards search](https://www.etsi.org/standards) — EN 300 328 (2.4 GHz), EN 300 220 (SRD sub-GHz), free downloads.
- [Commission Implementing Decision (EU) 2025/138](https://eur-lex.europa.eu/eli/dec_impl/2025/138/oj/eng) — EN 18031-1/-2/-3 cited for RED cybersecurity, with restrictions.
- [Touchstone format (IBIS Open Forum)](https://ibis.org/touchstone_ver2.1/) — S-parameter file format spec.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| S-parameter analysis, de-embedding | [scikit-rf](https://scikit-rf.org/) | BSD-3; Python networks, calibration, Smith charts |
| EM field simulation | [openEMS](https://www.openems.de/) | GPL-3; FDTD for antennas and PCB structures |
| Circuit + RF simulation | [Qucs-S](https://ra3xdh.github.io/) | GPL; S-parameter and harmonic-balance-lite sims |
| Matching on a Smith chart | [SimSmith](https://www.ae6ty.com/smith_charts/) | Free; interactive matching with real components |
| Low-cost VNA | [NanoVNA](https://nanovna.com/) | Cheap hardware; antenna S11 tuning |
| Open-source VNA | [LibreVNA](https://github.com/jankae/LibreVNA) | GPL-3 hardware/software, 2-port to 6 GHz |
| RF/EM design suite | [Keysight ADS](https://www.keysight.com/us/en/products/software/pathwave-design-software/pathwave-advanced-design-system.html) | Paid; industry standard |
| Antenna 3D EM | [Ansys HFSS](https://www.ansys.com/products/electronics/ansys-hfss) | Paid; industry standard |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Keysight scopes, PSUs, SMUs, VNAs, analyzers | [Keysight MCP Server for Instrument Control](https://www.keysight.com/us/en/lib/resources/software-releases/keysight-mcp-server-for-instrument-control.html) | Official (Keysight); local, drives instruments it can reach; check write actions before enabling |
| R&S instruments (receivers, SAs, scopes) | [RsInstrument MCP](https://github.com/Rohde-Schwarz/RsInstrument) | Official (Rohde & Schwarz), MIT; `python -m RsInstrument.mcp`; writes gated by elicitation, file paths pinned |

No mature MCP server for scikit-rf, openEMS or NanoVNA; drive them from Python.

## Learning (books, courses, guides)
- [Microwaves101](https://www.microwaves101.com/) — free encyclopedia of RF concepts and rules of thumb.
- [ARRL Handbook](https://www.arrl.org/arrl-handbook-reference) — practical RF circuits, antennas, and measurements.
- David Pozar, Microwave Engineering (Wiley) — standard text on transmission lines and matching.
- [PySDR](https://pysdr.org/) — free; link budgets, noise, and SDR signal chains in Python.
- [TI AN058 (SWRA161): Antenna Selection Guide](https://www.ti.com/lit/an/swra161b/swra161b.pdf) — antenna parameters, efficiency, ground-plane effects, and chamber measurements.
- [Keysight AN150: Spectrum Analysis Basics](https://www.keysight.com/us/en/assets/7018-06714/application-notes/5952-0292.pdf) — RBW/VBW, detectors, noise floor, and dynamic range for spur and harmonic tests.

## Communities / where experts answer
- [r/rfelectronics](https://www.reddit.com/r/rfelectronics/) — RF design and measurement questions.
- [EEVblog RF/microwave forum](https://www.eevblog.com/forum/) — VNA, SA, and antenna threads.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — matching and layout questions.
