# Analog IC Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- Your foundry PDK documentation (design manual, device model guide, matching/WPE/LOD notes) — the only source for real device behavior and layout rules.
- [SkyWater SKY130 PDK docs](https://skywater-pdk.readthedocs.io/) — open 130 nm PDK; device and rule documentation.
- [GF180MCU PDK](https://gf180mcu-pdk.readthedocs.io/) — open 180 nm PDK.
- [IHP SG13G2 Open PDK](https://github.com/IHP-GmbH/IHP-Open-PDK) — open 130 nm SiGe BiCMOS PDK, actively maintained.
- [ngspice manual](https://ngspice.sourceforge.io/docs.html) — analyses, OSDI/Verilog-A model loading, control scripts.
- [Accellera Verilog-AMS](https://www.accellera.org/downloads/standards/v-ams) — Verilog-A/AMS behavioral modeling standard.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Schematic capture | [Xschem](https://xschem.sourceforge.io/stefan/index.html) | GPL-2.0; standard in open analog flows |
| SPICE simulation | [ngspice](https://ngspice.sourceforge.io/) | BSD-3/mixed; PSS, noise, Monte Carlo |
| SPICE (fast, open) | [Xyce](https://xyce.sandia.gov/) | GPL-3.0; parallel, harmonic balance |
| Verilog-A compiling | [OpenVAF-reloaded](https://github.com/OpenVAF/OpenVAF-Reloaded) | GPL-3.0; compiles Verilog-A to OSDI for ngspice (original OpenVAF unmaintained) |
| Layout | [KLayout](https://www.klayout.de/), [Magic](http://opencircuitdesign.com/magic/) | GPL; DRC/extraction |
| LVS | [Netgen](http://opencircuitdesign.com/netgen/), KLayout LVS | GPL |
| Ready-made open toolchain | [IIC-OSIC-TOOLS](https://github.com/iic-jku/IIC-OSIC-TOOLS) | Apache-2.0; Docker image with all open analog/digital tools and PDKs |
| gm/ID lookup | [Murmann gm/ID book and scripts](https://github.com/bmurmann/Book-on-gm-ID-design), [pygmid](https://github.com/dreoilin/pygmid) | Free; lookup-table generation and inversion |
| Commercial flow | Cadence Virtuoso + Spectre, Siemens Calibre (paid) | Industry standard for foundry sign-off (PEX, DRC/LVS) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Run SPICE analyses (ngspice) | [spicelib-mcp](https://github.com/lucasgerads/spicelib-mcp) | Small community project, GPL-3.0; wraps spicelib to run ngspice/LTspice/Qspice AC, transient, DC op and sweeps; stdio |

No mature MCP server as of Nov 2026 for Xschem, Magic or KLayout; drive them via Xschem Tcl/batch netlisting, `ngspice -b` control scripts, and KLayout Python (`klayout -b -r`, `pip install klayout`).

## Learning (books, courses, guides)
- Design of Analog CMOS Integrated Circuits, 2nd ed. (Behzad Razavi) — the core textbook.
- [Systematic Design of Analog CMOS Circuits Using Pre-Computed Lookup Tables (Jespers, Murmann, CUP 2017, doi:10.1017/9781108125840)](https://doi.org/10.1017/9781108125840) — gm/ID methodology and ranges used in SKILL.md (book; checked against publisher listing, text paywalled).
- Analysis and Design of Analog Integrated Circuits (Gray, Hurst, Lewis, Meyer) — bipolar/CMOS, feedback, noise, stability.
- The Art of Analog Layout (Alan Hastings) — matching, common centroid, guard rings.
- [Boris Murmann's EE214/EE315 material and open-source analog work](https://github.com/bmurmann) — gm/ID notebooks and course labs.

## Quick references and cheat sheets
- [Pelgrom et al., "Matching properties of MOS transistors", IEEE JSSC 24(5), 1989, doi:10.1109/JSSC.1989.572629](https://doi.org/10.1109/JSSC.1989.572629) — the mismatch model behind σ(ΔV_T) = A_VT/√(WL).
- [NIST/SEMATECH e-Handbook 7.2.3.1: confidence interval for a standard deviation](https://itl.nist.gov/div898/handbook/prc/section2/prc231.htm) — basis of the Monte Carlo σ-precision rule (chi-square, N−1 dof).
- [Hanley & Lippman-Hand, "If nothing goes wrong, is everything all right?", JAMA 1983, doi:10.1001/jama.1983.03330370053031](https://doi.org/10.1001/jama.1983.03330370053031) — the "rule of three" (0 events in N → 95% upper bound ≈ 3/N) used to size yield MC runs.
- Middlebrook / Tian loop-gain methods (ngspice and Spectre `stb` docs) — stability measurement without breaking the loop.

## Communities / where experts answer
- [r/chipdesign](https://www.reddit.com/r/chipdesign/) — analog and mixed-signal practitioner questions.
- [Open-source silicon Slack (open-source-silicon.dev)](https://open-source-silicon.dev/) — SKY130/GF180 analog channels.
- [IHP Open PDK GitHub discussions](https://github.com/IHP-GmbH/IHP-Open-PDK/discussions) — SG13G2 questions.
- [EE Stack Exchange](https://electronics.stackexchange.com/) — circuit-level questions.
