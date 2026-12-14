# Reliability and FMEA: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [AIAG](https://www.aiag.org/) / [VDA QMC](https://vda-qmc.de/) — AIAG-VDA FMEA Handbook (2019), FMEA-MSR, action priority tables (paid).
- [IEC Webstore](https://webstore.iec.ch/) — IEC 60812 (FMEA), IEC 61025 (FTA), IEC 61709 (failure rates), IEC 61649 (Weibull), IEC 62506 (accelerated tests) (paid).
- [FIDES](https://www.fides-reliability.org/) — FIDES 2022 Edition A guide, French and English (free registration).
- [MIL-HDBK-217F Notice 2 (EverySpec)](https://everyspec.com/MIL-HDBK/MIL-HDBK-0200-0299/MIL-HDBK-217F_NOTICE-2_14590/) — legacy prediction handbook, free.
- [JEDEC](https://www.jedec.org/) — JESD47 (IC qualification), JEP122 (failure mechanisms and models), free registration.
- [ECSS](https://ecss.nl/) — ECSS-Q-ST-30-11C derating rules for space parts (free).
- [NASA NEPP](https://nepp.nasa.gov/) — EEE-INST-002 derating and parts assurance.
- [IPC](https://www.ipc.org/) — IPC-9701 solder joint reliability testing (paid).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Weibull, ALT, censored data (Python) | [SurPyval](https://surpyval.readthedocs.io/) | MIT; MLE with censoring and truncation, active |
| Survival/Kaplan-Meier (Python) | [lifelines](https://lifelines.readthedocs.io/) | MIT; non-parametric checks, Weibull fitter |
| Reliability engineering toolkit (Python) | [reliability](https://reliability.readthedocs.io/) | LGPL-3.0; broad (ALT, repairable systems), slow maintenance since 2025 |
| Commercial reliability suite | [Ansys medini analyze](https://www.ansys.com/products/safety-analysis/ansys-medini-analyze) | Paid; FMEA, FTA, FMEDA, IEC 61709/SN 29500 libraries |
| Reliability data and handbooks | [Quanterion](https://quanterion.com/) | Paid; 217Plus, NPRD/EPRD field data |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for reliability or FMEA work as of Nov 2026; use the Python libraries above via shell.

## Learning (books, courses, guides)
- O'Connor & Kleyner, *Practical Reliability Engineering* — the standard text.
- Abernethy, *The New Weibull Handbook* — field data, Weibayes, suspensions.
- McLean, *HALT, HASS and HASA Explained* — accelerated stress testing practice.
- [NASA NEPP](https://nepp.nasa.gov/) — physics-of-failure papers on parts.

## Quick references
- Derating table, Arrhenius/Peck/Coffin-Manson, success-run formula: SKILL.md sections 4-6.
- FIT = failures per 1e9 h; MTBF = 1e9/FIT hours.

## Communities / where experts answer
- [EEVblog forum](https://www.eevblog.com/forum/) — component failures and teardown analysis.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — `reliability` tag.
