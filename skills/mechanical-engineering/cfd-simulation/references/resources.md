# CFD Simulation: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OpenFOAM (ESI/Keysight, openfoam.com) user guide](https://www.openfoam.com/documentation/user-guide) — vYYMM line; `simpleFoam`, `chtMultiRegionFoam`, snappyHexMesh.
- [OpenFOAM Foundation user guide (CFD Direct)](https://cfd.direct/openfoam/user-guide/) — numbered line; `foamRun` solver modules.
- [CfdOF](https://github.com/jaheyns/CfdOF) — FreeCAD CFD addon docs and examples.
- [SU2 documentation](https://su2code.github.io/) — compressible solver, adjoint optimization.
- [ASME V&V 20](https://www.asme.org/codes-standards/find-codes-standards/v-v-20-standard-verification-validation-computational-fluid-dynamics-heat-transfer) (paid) — V&V for CFD and heat transfer.
- NASA Turbulence Modeling Resource (turbmodels.larc.nasa.gov) — verification cases and exact model definitions (site sometimes unreachable from scripts).
- Celik et al. 2008, "Procedure for Estimation and Reporting of Uncertainty Due to Discretization in CFD Applications", ASME J. Fluids Eng. 130(7) — the GCI procedure.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| General CFD solver | [OpenFOAM](https://www.openfoam.com/) / [openfoam.org](https://openfoam.org/) | GPL-3; two forks, match tutorials to yours |
| GUI in CAD | [CfdOF](https://github.com/jaheyns/CfdOF) | LGPL-3; FreeCAD addon driving OpenFOAM |
| Compressible aero | [SU2](https://github.com/su2code/SU2) | LGPL-2.1; adjoint shape optimization |
| Meshing | [Gmsh](https://gmsh.info/), [SALOME](https://www.salome-platform.org/) | GPL-2+ / LGPL; scriptable meshes |
| Post-processing | [ParaView](https://www.paraview.org/) | BSD-3; reads OpenFOAM natively |
| Cloud CFD | [SimScale](https://www.simscale.com/) | Free Community plan (public projects, limited core hours; check current) |
| Electronics cooling | [Ansys Icepak](https://www.ansys.com/products/electronics/ansys-icepak) | Paid; industry standard, compact package models |
| Commercial CFD | [Ansys Student](https://www.ansys.com/academic/students) | Free with cell limits (check current); Fluent paid |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for CFD as of this writing. Drive OpenFOAM from the shell (`blockMesh`, `snappyHexMesh`, `checkMesh`, solver, `foamLog`) and post-process with `pvpython`.

## Learning (books, courses, guides)
- Versteeg and Malalasekera, An Introduction to Computational Fluid Dynamics: The Finite Volume Method — the standard intro.
- [Fluid Mechanics 101 (YouTube)](https://www.youtube.com/@fluidmechanics101) — turbulence models, y+, BCs explained clearly.
- [Wolf Dynamics OpenFOAM tutorials](https://www.wolfdynamics.com/tutorials.html) — free training slides and cases.
- [Chalmers OpenFOAM course (Nilsson)](https://www.tfd.chalmers.se/~hani/kurser/OS_CFD/) — solver internals and programming.
- [SimScale docs](https://www.simscale.com/docs/) — readable validation cases and setup guides.

## Quick references
- y+ ~1 for resolved walls (SST), 30-300 for wall functions, avoid 5-30.
- Converged = residuals down 3-4 orders and target monitors flat and mass/energy balance under ~0.1-1%.
- Mesh independence: three meshes, ratio at least ~1.3, GCI.

## Communities / where experts answer
- [r/CFD](https://www.reddit.com/r/CFD/) — general CFD questions.
- CFD Online forums (cfd-online.com) — largest OpenFOAM/Fluent forum (blocks scripts; open in a browser).
- [FreeCAD forum](https://forum.freecad.org/) — CfdOF subforum.
- [OpenFOAM wiki](https://www.openfoamwiki.net/) — community how-tos.
