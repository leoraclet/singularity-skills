# FEA Simulation: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CalculiX (Guido Dhondt)](https://www.dhondt.de/) — `ccx` manual: element types (C3D10, C3D8I, S8R, B32), keywords, nonlinear and contact options.
- [FreeCAD FEM Workbench](https://wiki.freecad.org/FEM_Workbench) — analysis container, constraints, Gmsh/Netgen meshing, solver setup.
- [code_aster](https://code-aster.org/) — EDF solver: validation test cases, operator docs (French primary, English partial).
- [SALOME platform](https://www.salome-platform.org/) — geometry, SMESH meshing; Salome-Meca bundles code_aster.
- [ASME V&V 10](https://www.asme.org/codes-standards/find-codes-standards/v-v-10-standard-verification-validation-computational-solid-mechanics) (paid) — verification and validation in computational solid mechanics.
- [NAFEMS publications](https://www.nafems.org/publications/) — benchmarks and "how to" guides on meshing, BCs, nonlinear, V&V (many for members).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Structural/thermal solver | [CalculiX](https://github.com/Dhondtguido/CalculiX) | GPL-2.0; Abaqus-like input, linear and nonlinear |
| GUI pre/post for CalculiX | [PrePoMax](https://prepomax.fs.um.si/) | GPL-3, Windows; contact, nonlinear, STEP import |
| CAD-integrated FEA | [FreeCAD](https://github.com/FreeCAD/FreeCAD) | LGPL-2.1; FEM workbench with CalculiX/Elmer |
| Industrial nonlinear FEA | [code_aster / Salome-Meca](https://code-aster.org/) | GPL; EDF, fatigue, dynamics, contact |
| Multiphysics | [Elmer FEM](https://github.com/ElmerCSC/elmerfem) | GPL-2.0/LGPL-2.1; thermal, electromagnetic, coupled |
| Meshing | [Gmsh](https://gmsh.info/) | GPL-2+; scriptable, local size fields |
| Post-processing | [ParaView](https://www.paraview.org/) | BSD-3; reads VTK/MED/FRD (via converters) |
| Commercial FEA | [Ansys Student](https://www.ansys.com/academic/students) | Free with model-size limits (check current); full Ansys paid |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for FEA as of this writing. Drive CalculiX by writing `.inp` decks and running `ccx` from the shell, or FreeCAD FEM via `freecadcmd` Python scripts (`freecad`).

## Learning (books, courses, guides)
- Roark's Formulas for Stress and Strain (Young, Budynas) — hand-calc cases to check FEA against.
- Peterson's Stress Concentration Factors (Pilkey) — K_t for fillets, holes, grooves.
- Cook et al., Concepts and Applications of Finite Element Analysis — element behavior, why tet4 locks.
- NAFEMS "How to" booklets (via publications) — practical modeling guidance.
- [PrePoMax manual and tutorials](https://prepomax.fs.um.si/downloads/) — step-by-step CalculiX workflows.

## Quick references
- Units mm-N-t-s: stress MPa, steel E 210000, density 7.85e-9 t/mm³, g 9810 mm/s².
- Converged = under ~5% change between last two meshes at the location of interest.
- Von Mises for ductile yield; max principal for brittle and FDM cross-layer.

## Communities / where experts answer
- [r/fea](https://www.reddit.com/r/fea/) — modeling and result-interpretation questions.
- [FreeCAD forum, FEM board](https://forum.freecad.org/) — FreeCAD FEM and CalculiX issues.
- [PrePoMax Discourse](https://prepomax.discourse.group/) — PrePoMax/CalculiX help.
- code_aster forum (via code-aster.org) — French and English.
