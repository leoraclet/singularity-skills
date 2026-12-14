# Functional Safety: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEC Webstore](https://webstore.iec.ch/) — IEC 61508, IEC 62061, IEC 61511, IEC 62304, IEC 60730 (paid); check edition status (61508 Ed 3, 62304 Ed 2 pending).
- [ISO 26262-1:2018](https://www.iso.org/standard/68383.html) — road vehicles functional safety, parts 1-12 (paid; 3rd edition in progress).
- [ISO 13849-1:2023](https://www.iso.org/standard/73481.html) — safety-related parts of machine control systems (paid).
- [Regulation (EU) 2023/1230 on machinery](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) — applies from 20 January 2027.
- [European Commission machinery page](https://single-market-economy.ec.europa.eu/sectors/mechanical-engineering/machinery_en) — guidance and harmonised standards lists.
- [RTCA](https://www.rtca.org/) — DO-178C, DO-254, DO-330 (paid).
- [MISRA](https://misra.org.uk/) — MISRA C:2025, MISRA C++:2023 (paid PDFs, low cost).
- [INRS](https://www.inrs.fr/) — French machinery safety guidance (free, French).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| PL calculation per ISO 13849 | [SISTEMA (IFA/DGUV)](https://www.dguv.de/ifa/praxishilfen/practical-solutions-machine-safety/software-sistema/index.jsp) | Free; vendor component libraries |
| MISRA checking (open) | [Cppcheck + MISRA addon](https://cppcheck.sourceforge.io/) | GPL-3.0; partial rule coverage, needs rule texts |
| Deductive proof / value analysis for C | [Frama-C](https://frama-c.com/) | LGPL; CEA (France); used in nuclear and avionics |
| Abstract interpretation, MISRA | [Polyspace](https://www.mathworks.com/products/polyspace.html) | Paid; qualification kits |
| Certified test/coverage, MISRA | [LDRA](https://www.ldra.com/) / [Parasoft](https://www.parasoft.com/) | Paid; tool qualification support |
| HARA, FMEDA, FTA, safety case | [Ansys medini analyze](https://www.ansys.com/products/safety-analysis/ansys-medini-analyze) | Paid; ISO 26262 workflow |
| Safety-certified languages/toolchains | [AdaCore (SPARK, GNAT Pro)](https://www.adacore.com/) | SPARK open source; certified toolchains paid |
| Safety case notation | [GSN Community Standard (SCSC)](https://scsc.uk/gsn) | Free standard for argument structure |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for functional-safety work as of Nov 2026; use the static-analysis CLIs above via shell.

## Learning (books, courses, guides)
- [exida](https://www.exida.com/) — FMEDA data, webinars, certification courses (some free articles).
- [University of York, safety-critical systems](https://www.cs.york.ac.uk/) — postgraduate safety engineering, GSN origin.
- [NASA NEPP](https://nepp.nasa.gov/) — parts reliability and assurance documents.
- Smith & Simpson, *Safety Critical Systems Handbook* (IEC 61508/61511 practice).
- Ross, *Functional Safety for Road Vehicles* (ISO 26262 practice).

## Quick references
- SIL PFH/PFD bands, ISO 26262 SPFM/LFM/PMHF targets, ISO 13849 MTTFd/DC bands: SKILL.md section 4.
- Tool classification TCL/T1-T3/TQL: SKILL.md section 7.

## Communities / where experts answer
- [EEVblog forum](https://www.eevblog.com/forum/) — hardware design including safety circuits.
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — `functional-safety` and `iso26262` tags.
