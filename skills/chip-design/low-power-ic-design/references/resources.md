# Low-Power IC Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEEE 1801 Unified Power Format (UPF)](https://standards.ieee.org/ieee/1801/) — power intent standard; check which revision each tool supports.
- [Accellera UPF resources](https://www.accellera.org/) — UPF background and tutorials from the originating committee.
- Foundry/library documentation — multi-Vt libraries, retention flops, isolation cells, level shifters, power switches, characterization corners.
- Tool user guides (Synopsys, Cadence, Siemens) (paid) — the supported UPF subset and low-power flow for each tool.
- [DVCon: IEEE 1801-2024 (UPF 4.0) improvements](https://dvcon-proceedings.org/document/introduction-of-ieee-1801-2024-upf4-0-improvements-for-the-specification-and-verification-of-low-power-intent/) — what UPF 4.0 changes (value conversion, virtual supplies, precedence clarifications).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Static low-power checks | Synopsys VC LP, Cadence Conformal Low Power (paid) | Industry standard for isolation/level-shifter/supply checks |
| Power-aware simulation | Questa, VCS, Xcelium with UPF (paid) | Corrupts off-domain outputs; checks sequences |
| Power estimation | Synopsys PrimePower, Cadence Joules/Voltus, Ansys PowerArtist (paid) | Activity-based RTL/gate power |
| Open power analysis | [OpenROAD `report_power` / OpenSTA](https://openroad.readthedocs.io/) | BSD-3/GPL-3.0; VCD/SAIF-based estimates |
| Open IR drop | [OpenROAD PDNSim](https://openroad.readthedocs.io/) | BSD-3; static IR drop on open PDKs |
| Activity capture | Verilator / Icarus VCD, simulator SAIF export | Free; feed real workloads to power tools |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| `report_power`, PDNSim IR drop (OpenROAD) | [OpenROAD MCP](https://github.com/The-OpenROAD-Project/OpenROAD-MCP) | Official (The OpenROAD Project), BSD-3-Clause; interactive OpenROAD/OpenSTA sessions plus ORFS report images; executes arbitrary Tcl, so sandbox it; young project; stdio |
| Check activity VCDs before power analysis | [waveform-mcp](https://github.com/jiegec/waveform-mcp) | Small community project, MIT; reads VCD/FST (wellen): hierarchy, values at time, change events; read-only; stdio or HTTP (keep HTTP on localhost) |

No MCP server as of Nov 2026 for UPF static checkers or commercial power tools; use their Tcl batch modes.

## Learning (books, courses, guides)
- Low Power Methodology Manual for System-on-Chip Design (Keating, Flynn, Aitken, Gibbons, Shi; Springer) — clock gating, power gating, retention, multi-voltage; the standard reference.
- [Verification Academy power-aware verification courses](https://verificationacademy.com/) — free (registration) UPF and power-aware simulation.
- CMOS VLSI Design (Weste, Harris) — power chapter: dynamic, leakage, DVFS fundamentals.
- [Synopsys and Cadence low-power whitepapers](https://www.synopsys.com/glossary/what-is-low-power-design.html) — vendor overviews of UPF flows.

## Quick references and cheat sheets
- IEEE 1801 command summary (annex of the standard) — `create_power_domain`, `set_isolation`, `set_retention`, `add_power_state`.
- Dynamic power `P = α·C·V²·f` and leakage-vs-temperature curves from your library datasheet — first-order budgeting.

## Communities / where experts answer
- [r/chipdesign](https://www.reddit.com/r/chipdesign/) — implementation and low-power practice.
- [Verification Academy forums](https://verificationacademy.com/forums) — UPF and power-aware sim questions.
- [OpenROAD GitHub discussions](https://github.com/The-OpenROAD-Project/OpenROAD/discussions) — power analysis in open flows.
