# EMC Compliance: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [47 CFR Part 15 (eCFR)](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15) — current US rules for unintentional and intentional radiators.
- [FCC Equipment Authorization](https://www.fcc.gov/engineering-technology/laboratory-division/general/equipment-authorization) — SDoC vs certification procedures.
- [FCC KDB](https://apps.fcc.gov/oetcf/kdb/) — FCC test guidance and interpretations (modules, test procedures).
- [EU EMC Directive 2014/30/EU](https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/electromagnetic-compatibility-emc-directive_en) — CE requirements and the list of harmonised standards.
- [EU Radio Equipment Directive](https://single-market-economy.ec.europa.eu/sectors/electrical-and-electronic-engineering-industries-eei/radio-equipment-directive-red_en) — radios: RED plus harmonised ETSI standards.
- [UKCA marking guidance](https://www.gov.uk/guidance/using-the-ukca-marking) — UK market rules.
- [IEC Webstore](https://webstore.iec.ch/) — CISPR 32/35/25 and IEC 61000-4-x texts (paid).
- [ETSI standards search](https://www.etsi.org/standards) — free ETSI EN 300 328 / 301 489 downloads.
- [47 CFR 15.33: frequency range of radiated measurements](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-A/section-15.33) — upper scan frequency from the highest internal frequency.
- [Spanish Ministry guide to applying EN 18031 (RED cybersecurity)](https://digital.gob.es/content/dam/portal-mtdfp/avance-digital/telecomunicacion-e-infraestructuras-digitales/areas_interes/equipos-telecomunicacion/documents/Guia-aplicacion-EN-18031.pdf) — official, Spanish; scope of Delegated Regulation 2022/30 and the OJ restrictions on EN 18031.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Low-cost pre-compliance SA | [tinySA](https://tinysa.org/) | Cheap hardware; relative before/after scans |
| USB spectrum analyzer + EMI software | [Signal Hound](https://signalhound.com/) | Paid hardware, free Spike software with EMI presets |
| Near-field probe sets | [Tekbox](https://www.tekbox.com/) | Affordable probes, LISNs, TEM cells |
| Bench EMI receiver / SA | [Rohde & Schwarz](https://www.rohde-schwarz.com/) | Paid; lab-grade EMI receivers |
| Ferrite impedance vs bias | [Würth REDEXPERT](https://redexpert.we-online.com/) | Free; ferrite and choke curves incl. DC bias |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| R&S instruments (receivers, SAs, scopes) | [RsInstrument MCP](https://github.com/Rohde-Schwarz/RsInstrument) | Official (Rohde & Schwarz), MIT; `python -m RsInstrument.mcp`; writes gated by elicitation, file paths pinned |
| Keysight scopes, PSUs, SMUs, VNAs, analyzers | [Keysight MCP Server for Instrument Control](https://www.keysight.com/us/en/lib/resources/software-releases/keysight-mcp-server-for-instrument-control.html) | Official (Keysight); local, drives instruments it can reach; check write actions before enabling |

No MCP server for tinySA or Signal Hound Spike; export scans as CSV and analyse in Python.

## Learning (books, courses, guides)
- [Henry Ott, Electromagnetic Compatibility Engineering](https://www.hottconsultants.com/) — the standard text on grounding, shielding, and cable radiation.
- [In Compliance Magazine](https://incompliancemag.com/) — free articles on test setups and fixes.
- [Interference Technology](https://interferencetechnology.com/) — EMC guides and standards updates.
- [TI SZZA009: PCB Design Guidelines for Reduced EMI](https://www.ti.com/lit/an/szza009/szza009.pdf) — classic loop-area, decoupling, and cable-filtering rules with the physics.
- [TI: Time-Saving and Cost-Effective Innovations for EMI Reduction in Power Supplies](https://www.ti.com/lit/slyy200) — spread spectrum, active EMI filters, and edge control in switchers.

## Communities / where experts answer
- [IEEE EMC Society](https://www.emcs.org/) — chapters, conferences, and the EMC Society newsletter.
- [EEVblog forum](https://www.eevblog.com/forum/) — pre-compliance setups and DIY LISN/probe threads.
- Your accredited test lab — confirm standards, editions, and product category before testing.
