# Physical Modeling: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure) — the definitive definition of SI units and their use.
- [NIST SP 811, Guide for the Use of the SI](https://www.nist.gov/pml/special-publication-811) — unit conversion factors and rules for writing quantities. Not yet updated for the 2019 SI redefinition; for definitions use [NIST SP 330 (2019)](https://www.nist.gov/pml/special-publication-330) and the BIPM brochure (9th ed.).
- [NIST Fundamental Physical Constants (CODATA)](https://physics.nist.gov/cuu/) — current constant values and unit conversion guidance.
- [NIST Chemistry WebBook](https://webbook.nist.gov/) — thermophysical properties of fluids and compounds.
- [JEDEC JESD51 thermal standards](https://www.jedec.org/) — how θ_JA/θ_JC are measured (search JESD51; free with registration).
- [TI, Semiconductor and IC Package Thermal Metrics (SPRA953)](https://www.ti.com/lit/an/spra953d/spra953d.pdf) — why datasheet θ_JA differs from your board; using Ψ_JT.
- [JCGM 100:2008 (GUM)](https://www.bipm.org/en/committees/jc/jcgm/publications) — law of propagation of uncertainty, expanded uncertainty and coverage factor; JCGM 101:2008 (Monte Carlo propagation); GUM-6:2020 (measurement models); Amendment 1:2026 on nonlinear models.
- [NIST TN 1297](https://www.nist.gov/pml/nist-technical-note-1297) — free short guide to evaluating and expressing uncertainty (GUM-consistent).
- [ASME V&V 20-2009](https://www.asme.org/codes-standards/publications-information/verification-validation-uncertainty) (paid; catalogue page) — validation comparison error E = S − D and validation uncertainty u_val; formulas paraphrased from the standard's structure and Sandia/OSTI summaries (e.g. [OSTI 1248856](https://www.osti.gov/servlets/purl/1248856)); check the standard text for the exact u_val cases.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Units in code | [Pint](https://pint.readthedocs.io/) | BSD-3; catches dimension errors at runtime |
| Symbolic derivation | [SymPy](https://docs.sympy.org/) | BSD-3; includes `sympy.physics.units` |
| Fluid properties | [CoolProp](https://coolprop.org/) | MIT; water, air, refrigerants vs. temperature/pressure |
| Multi-domain system models | [OpenModelica](https://openmodelica.org/) | OSMC-PL/GPL; thermal, mechanical, electrical lumped models |
| ODE models | [SciPy `solve_ivp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html) | BSD-3 |
| Engineering property tables | [The Engineering ToolBox](https://www.engineeringtoolbox.com/) | Free (ads); quick material and fluid data; verify critical values against a primary source |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Unit conversion and symbolic derivation | [sympy-mcp](https://github.com/sdiehl/sympy-mcp) | Community (small community project), Apache-2.0; SymPy algebra, calculus, ODE and unit tools; stdio |
| Physical constants, material data, unit checks | [Wolfram Cloud MCP](https://www.wolfram.com/artificial-intelligence/mcp-service/) | Official (Wolfram), proprietary; free for limited personal use; remote; Wolfram Language and Wolfram\|Alpha computation |
| Pint / CoolProp / solve_ivp in a notebook | [jupyter-mcp-server](https://github.com/datalayer/jupyter-mcp-server) | Community (Datalayer), BSD-3-Clause; edits and runs cells in a live Jupyter kernel; stdio or HTTP |

No mature MCP server as of Nov 2026 for OpenModelica or CoolProp; script them via OMPython and the CoolProp Python API.

## Learning (books, courses, guides)
- [The Feynman Lectures on Physics](https://www.feynmanlectures.caltech.edu/) — free online; physical intuition across mechanics, E&M, thermo.
- Mahajan, *Street-Fighting Mathematics* (MIT Press; free PDF from the publisher) — dimensional analysis, estimation, limiting cases.
- Weinstein and Adam, *Guesstimation* (Princeton) — Fermi estimation practice.
- Incropera et al., *Fundamentals of Heat and Mass Transfer* — Biot, Nusselt, convection correlations.
- Barenblatt, *Scaling* (Cambridge) — dimensional analysis and similarity in depth.

## Communities / where experts answer
- [Physics Stack Exchange](https://physics.stackexchange.com/) — physical principles and approximations.
- [Engineering Stack Exchange](https://engineering.stackexchange.com/) — applied mechanical, thermal, fluid problems.
