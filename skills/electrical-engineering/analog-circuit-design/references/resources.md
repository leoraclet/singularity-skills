# Analog Circuit Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ngspice manual](https://ngspice.sourceforge.io/docs.html) — reference for `.op/.ac/.tran/.noise`, Monte Carlo, and convergence options.
- [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) — ADI's free simulator; help files cover `.step`, `.meas`, and noise analysis.
- [Analog Devices Analog Dialogue](https://www.analog.com/en/resources/analog-dialogue.html) — vendor engineers' articles on precision, noise, and ADC driving.
- [TI Precision Labs](https://www.ti.com/precisionlabs) — free video course with worked examples on op-amp noise, stability, offset, and ADC drive.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| SPICE simulation | [ngspice](https://ngspice.sourceforge.io/) | BSD-3; scriptable, used by KiCad and Qucs-S |
| SPICE with vendor models | [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) | Freeware; huge ADI model library, fast switching sims |
| SPICE GUI front-end | [Qucs-S](https://ra3xdh.github.io/) | GPL; schematic GUI over ngspice/Xyce |
| TI-model simulation | [TINA-TI](https://www.ti.com/tool/TINA-TI) | Free; preloaded TI op-amp models |
| Active filter design | [Analog Filter Wizard](https://tools.analog.com/en/filterwizard/) | Free web tool; gives parts and op-amp choices |
| Active filter design | [TI Filter Designer](https://webench.ti.com/filter-design-tool/) | Free web tool; Sallen-Key/MFB with sensitivity |
| Python circuit sims | [PySpice](https://github.com/PySpice-org/PySpice) | GPL-3; drive ngspice from Python for sweeps and post-processing |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| LTspice/ngspice sims, sweeps, Monte Carlo | [ltspice-mcp](https://github.com/cognitohazard/ltspice-mcp) | Small community project, GPL-3.0; built on spicelib; returns named results (phase margin etc.); work in progress, optional sandbox folder |

For scripted sweeps, PySpice or ngspice batch mode (`ngspice -b`) via shell is often simpler than an MCP server.

## Learning (books, courses, guides)
- [The Art of Electronics, 3rd ed. (Horowitz & Hill)](https://artofelectronics.net/) — the practical reference for op-amps, noise, and precision design.
- [ADI Op Amp Applications Handbook (Jung)](https://www.analog.com/en/resources/technical-books/op-amp-applications-handbook.html) — free; op-amp specs, error budgets, sensor interfaces.
- [ADI Linear Circuit Design Handbook](https://www.analog.com/en/resources/technical-books/linear-circuit-design-handbook.html) — free; filters, references, data converters.
- [TI Analog Engineer's Circuit Cookbooks](https://www.ti.com/lit/slyy137) — tested op-amp and data-converter circuits with design equations.
- [TI SBOA128: EMI Rejection Ratio of Operational Amplifiers](https://www.ti.com/lit/pdf/sboa128) — what EMIRR means and how RF rectification shows up as offset.

## Quick references and cheat sheets
- [TI Analog Engineer's Pocket Reference](https://www.ti.com/lit/slyw038) — noise, filter, PCB, and conversion formulas on a few pages.

## Communities / where experts answer
- [Electrical Engineering Stack Exchange](https://electronics.stackexchange.com/) — design questions with a reproducible schematic.
- [EEVblog forum](https://www.eevblog.com/forum/) — bench-oriented analog and test-equipment discussions.
- [TI E2E forums](https://e2e.ti.com/) — TI applications engineers answer part-specific questions.
- [ADI EngineerZone](https://ez.analog.com/) — ADI applications engineers, LTspice support.
