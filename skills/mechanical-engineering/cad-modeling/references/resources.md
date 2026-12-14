# CAD Modeling: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [FreeCAD Wiki](https://wiki.freecad.org/) — Part Design, Sketcher constraints, TechDraw, topological naming notes.
- [build123d documentation](https://build123d.readthedocs.io/) — code CAD API, selectors, and export.
- [CadQuery documentation](https://cadquery.readthedocs.io/) — fluent API, assemblies, STEP export.
- [OpenSCAD documentation](https://openscad.org/documentation.html) — language reference and cheat sheet.
- [ASME Y14.5](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing) — drawing dimensioning and GD&T (paid); ISO GPS equivalent via [ISO](https://www.iso.org/).
- [FreeCAD: Topological naming problem](https://wiki.freecad.org/Topological_naming_problem) — what breaks references on edit and how to model around it.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Parametric GUI CAD | [FreeCAD](https://www.freecad.org/) | LGPL-2; Part Design, FEM, TechDraw, Python scripting |
| Code CAD (Python, B-rep) | [build123d](https://github.com/gumyr/build123d) | Apache-2.0; OpenCascade kernel, STEP/3MF export |
| Code CAD (Python, B-rep) | [CadQuery](https://github.com/CadQuery/cadquery) | Apache-2.0; OpenCascade kernel |
| Code CAD (CSG, mesh) | [OpenSCAD](https://openscad.org/) | GPL-2; simple parametric parts, STL/3MF |
| Code CAD viewer | [OCP CAD Viewer](https://github.com/bernhard-42/vscode-ocp-cad-viewer) | Apache-2.0; live view of build123d/CadQuery in VS Code |
| Cloud parametric CAD | [Onshape](https://www.onshape.com/) | Free plan (public documents); built-in versioning |
| Desktop CAD/CAM | [Autodesk Fusion](https://www.autodesk.com/products/fusion-360/) | Free personal-use licence with limits; paid commercial |
| Industry standard | [SolidWorks](https://www.solidworks.com/) | Paid |
| ECAD-MCAD | [KiCad StepUp](https://github.com/easyw/kicadStepUpMod) | GPL/LGPL; FreeCAD workbench to sync KiCad board outlines and STEP |
| Standard parts | [McMaster-Carr](https://www.mcmaster.com/), [TraceParts](https://www.traceparts.com/) | Free CAD downloads of fasteners and bearings |
| Binary CAD versioning | [Git LFS](https://git-lfs.com/) | MIT; large files in git |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive FreeCAD (Part Design, FEM, export) | [freecad-mcp](https://github.com/neka-nat/freecad-mcp) | Community, MIT; addon RPC inside a running FreeCAD; can run arbitrary Python, keep backups |
| Code CAD with build123d (run, render, measure, export) | [build123d-mcp](https://github.com/pzfreo/build123d-mcp) | Community, Apache-2.0; stdio; also covers OCC-kernel work done in CadQuery |
| OpenSCAD compile to STL + PNG previews | [OpenSCAD-MCP-Server](https://github.com/jhacksman/OpenSCAD-MCP-Server) | Community, MIT; needs local `openscad`; stdio |
| Autodesk Fusion geometry | [Autodesk Fusion MCP](https://github.com/Autodesk/ai-integrations/tree/main/fusion/local-mcp-server) | Official (Autodesk), MIT; local HTTP at 127.0.0.1, Fusion must be running; Fusion licence terms apply |

No mature MCP server as of Nov 2026 for Onshape or SolidWorks; use the Onshape REST API or the SolidWorks API. For OpenSCAD, the `openscad` CLI alone is often enough.

## Learning (books, courses, guides)
- [FreeCAD Part Design tutorials](https://wiki.freecad.org/Tutorials) — robust-model workflow in FreeCAD.
- [build123d tutorials](https://build123d.readthedocs.io/) — design-intent code CAD examples.
- [Onshape Learning Center](https://learn.onshape.com/) — free courses on design intent, sketches, assemblies, drawings.

## Communities / where experts answer
- [FreeCAD forum](https://forum.freecad.org/) — modelling and workbench questions.
- [r/cad](https://www.reddit.com/r/cad/) and [r/openscad](https://www.reddit.com/r/openscad/) — general and OpenSCAD help.
- [build123d discussions](https://github.com/gumyr/build123d/discussions) — code CAD questions.
