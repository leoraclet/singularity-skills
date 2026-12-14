# Application Notes and Design Guides: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEEE Editorial Style Manual](https://journals.ieeeauthorcenter.ieee.org/your-role-in-article-production/ieee-editorial-style-manual/) — equations, units, references, and figure conventions engineers expect
- [NIST SP 811: Guide for the Use of the SI](https://www.nist.gov/pml/special-publication-811) — writing quantities, units, and symbols correctly in equations and tables
- [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure) — the primary definition of SI units and notation
- [JCGM GUM (measurement uncertainty)](https://www.bipm.org/en/committees/jc/jcgm/publications) — stating uncertainty of measured results

## Exemplary app notes to model (structure, worked examples, measured data)
- [Texas Instruments application notes](https://www.ti.com/reference-designs/index.html) — reference designs with schematic, BOM, layout, and test reports bundled together
- [Analog Devices technical articles and app notes](https://www.analog.com/en/resources/technical-articles.html) — theory-to-procedure notes with worked numbers
- [STMicroelectronics application notes](https://www.st.com/content/st_com/en/support/learning/stm32-education.html) — MCU app notes tied to a specific SDK/HAL version and example code
- [Linear Technology / ADI app note archive (Jim Williams era)](https://www.analog.com/en/resources/app-notes.html) — classic measurement-heavy notes; model for "results with conditions"

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Recompute equations, sweep values | [Jupyter](https://jupyter.org/) + [NumPy](https://numpy.org/) | BSD; ship the notebook with the note so readers reproduce numbers |
| Unit-safe calculations | [Pint](https://pint.readthedocs.io/) | BSD; catches unit errors in worked examples |
| Circuit simulation | [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) / [ngspice](https://ngspice.sourceforge.io/) | Free (proprietary) / BSD; label results as simulated |
| Schematic, layout, BOM files | [KiCad](https://www.kicad.org/) | GPL-3.0; open files readers can open without a license |
| Plots of measured data | [matplotlib](https://matplotlib.org/) | PSF-style license; script the plot from raw data |
| Versioned supporting files | [Git](https://git-scm.com/) + tagged releases | Tag schematic, BOM, code, and document together |
| Long-form technical documents | [LaTeX](https://www.latex-project.org/) / [Typst](https://typst.app/) | LPPL / Apache-2.0 (CLI); good equation typesetting |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Rerun notebook calculations | [Jupyter MCP Server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; runs cells in a live kernel; local stdio or hosted |
| Inspect schematic, BOM, layout | [KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | Community, MIT; drives KiCad through its Python/IPC API; review edits before saving |

No mature MCP server as of Nov 2026 for LTspice or ngspice; run `ngspice -b` netlists from the shell.

## Learning (books, courses, guides)
- [Google Technical Writing courses](https://developers.google.com/tech-writing) — free, short; clarity rules that apply to app notes
- *The Art of Electronics* (Horowitz and Hill, 3rd ed.) — model for explaining just enough theory to design
- [Write the Docs guide](https://www.writethedocs.org/guide/) — doc types, reviewing, and reader testing

## Communities / where experts answer
- [EEVblog forum](https://www.eevblog.com/forum/) — practical review of hardware design notes
- [Write the Docs Slack](https://www.writethedocs.org/slack/) — documentation craft questions
