# Mechanical Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ISO 286-1 / -2 (limits and fits)](https://www.iso.org/standard/45975.html) — tolerance grades and fit tables (paid).
- [ISO 2768](https://www.iso.org/) — general tolerances for untoleranced dimensions (paid).
- [ASME Y14.5](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing) — GD&T; ISO GPS (ISO 1101 etc.) for ISO drawings (paid).
- Fastener standards: ISO 898-1 (bolt property classes), ISO 4762/4014 (screw dimensions); torque values from the fastener supplier.
- [NASA-STD-5020: Threaded fastening systems](https://standards.nasa.gov/standard/NASA/NASA-STD-5020) — free preload, separation, and fatigue analysis method for bolted joints.
- [NASA-STD-5001: Structural design and test factors of safety](https://standards.nasa.gov/standard/NASA/NASA-STD-5001) — free; how to state and pick yield/ultimate/buckling factors.
- ISO 22081:2021 (general geometrical specifications, replaces ISO 2768-2) and ISO 2768-1 (general size tolerances) — via [ISO](https://www.iso.org/) (paid).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Material properties | [MatWeb](https://www.matweb.com/) | Free tier; datasheet-grade property lookup |
| Quick formulas and data | [Engineering ToolBox](https://www.engineeringtoolbox.com/) | Free; expansion coefficients, fits, section properties (verify against standards) |
| FEA (GUI + CalculiX) | [FreeCAD FEM](https://wiki.freecad.org/FEM_Workbench) | LGPL; integrated with CAD |
| FEA (CalculiX GUI) | [PrePoMax](https://prepomax.fs.um.si/) | GPL-3; Windows, approachable static/modal analysis |
| FEA solver | [CalculiX](http://www.calculix.de/) | GPL-2; Abaqus-like input |
| Multiphysics FEA | [Elmer](https://www.elmerfem.org/) | GPL/LGPL; thermal, structural, EM |
| Advanced FEA | [code_aster](https://code-aster.org/) | GPL-3; nonlinear, fatigue |
| Bearing selection and life | [SKF Bearing Select](https://www.skf.com/group/support/engineering-tools/bearing-select) | Free; rating life with real loads |
| Industry-standard FEA | [Ansys Mechanical](https://www.ansys.com/products/structures/ansys-mechanical) | Paid |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive FreeCAD (Part Design, FEM, export) | [freecad-mcp](https://github.com/neka-nat/freecad-mcp) | Community, MIT; addon RPC inside a running FreeCAD; can run arbitrary Python, keep backups |

No mature MCP server as of Nov 2026 for standalone FEA (CalculiX, Elmer, code_aster) or material data; script FreeCAD FEM in Python or write solver input decks and run them via shell.

## Learning (books, courses, guides)
- Shigley's Mechanical Engineering Design (McGraw-Hill) — standard text for stress, fatigue, fasteners, shafts, bearings.
- Roark's Formulas for Stress and Strain (McGraw-Hill) — closed-form solutions for hand calculations.
- [Machinery's Handbook (Industrial Press)](https://industrialpress.com/) — threads, fits, materials, machining data.
- [Bolt Science](https://www.boltscience.com/) — preload, torque–tension, and vibration loosening explained.
- [Protolabs design tips](https://www.protolabs.com/resources/design-tips/) — DFM for CNC, sheet metal, and injection molding.
- [MIT OpenCourseWare](https://ocw.mit.edu/) — free mechanics of materials and machine design courses (e.g. 2.001, 2.72).
- [MIT OCW 2.72 Elements of Mechanical Design](https://ocw.mit.edu/courses/2-72-elements-of-mechanical-design-spring-2009/) — free lecture notes on fatigue, bolted joints, bearings, precision design (CC BY-NC-SA).

## Communities / where experts answer
- [Eng-Tips forums](https://www.eng-tips.com/) — practising engineers on fasteners, GD&T, FEA.
- [r/MechanicalEngineering](https://www.reddit.com/r/MechanicalEngineering/) — general questions.
- [Engineering Stack Exchange](https://engineering.stackexchange.com/) — specific calculation questions.
