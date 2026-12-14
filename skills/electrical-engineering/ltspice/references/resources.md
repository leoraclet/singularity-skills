# LTspice: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [LTspice download page](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) — installers per platform, model library, demo circuits.
- [LTspice release notes (updates.txt)](https://ltspice.analog.com/download/updates.txt) — per-version changes; read before upgrading a project.
- Built-in help (F1) — the authoritative syntax for every directive, `.options`, B-source functions and command-line switches; 26.0.2 adds an "Improving Convergence" FAQ under Help.
- [ADI technical article: .MEAS and .STEP for efficiency](https://www.analog.com/en/resources/technical-articles/ltspice-using-meas-and-step-commands-to-calculate-efficiency.html) — worked `.meas` pattern for power stages.
- [ngspice manual](https://ngspice.sourceforge.io/docs.html) — for porting decks; chapter on LTspice compatibility (`ngbehavior`).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Python automation | [spicelib](https://github.com/nunobrum/spicelib) ([docs](https://spicelib.readthedocs.io/)) | GPL-3.0; SimRunner, RawRead, SpiceEditor/AscEditor, Monte Carlo/WCA toolkit; LTspice, ngspice, Qspice, Xyce |
| Python automation (legacy name) | [PyLTSpice](https://github.com/nunobrum/PyLTSpice) | GPL-3.0; now a wrapper on spicelib; prefer spicelib for new code |
| FOSS simulator | [ngspice](https://ngspice.sourceforge.io/) | BSD-3; runs LTspice decks with `set ngbehavior=ltpsa` |
| GUI over ngspice | [KiCad](https://docs.kicad.org/) | GPL-3.0; schematic simulator uses ngspice |
| Community library and tips | [LTwiki](https://ltwiki.org/) | Free; undocumented options, model collections |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive the LTspice GUI, run sims, read results | Built-in LTspice MCP server (26.1+) | Official (ADI), bundled with LTspice; Windows; setup in LTspice help; new, check capabilities in your build |
| Netlists, runs, sweeps from an agent | [ltspice-mcp](https://github.com/Cognitohazard/ltspice-mcp) | Community, GPL-3.0; built on spicelib; work in progress |

For batch runs and parsing, spicelib or `LTspice.exe -b` via shell is simpler than any MCP server.

## Learning
- *The LTspice IV Simulator: Manual, Methods and Applications* (Gilles Brocard, Würth Elektronik) — the most complete book; older UI but the directives are unchanged.
- ADI LTspice video series and technical articles (search "LTspice" on analog.com) — vendor walkthroughs of `.step`, `.meas`, noise, Monte Carlo.

## Quick references
- [spicelib documentation](https://spicelib.readthedocs.io/) — API reference for SimRunner, RawRead and the editors.
- [LTwiki](https://ltwiki.org/) — command and option reference collected by users.

## Communities
- [LTspice group on groups.io](https://groups.io/g/LTspice) — long-running expert user group, large file archive.
- [ADI EngineerZone LTspice forum](https://ez.analog.com/design-tools-and-calculators/ltspice/) — ADI staff answer; report bugs here.
