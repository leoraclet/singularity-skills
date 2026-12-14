# FreeCAD: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [FreeCAD Wiki](https://wiki.freecad.org/) — workbench manuals, release notes; bot-protected, a static [HTML mirror](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/Main_Page.html) helps agents.
- [Power users hub](https://wiki.freecad.org/Power_users_hub) — Python scripting, macros, API, headless use.
- [SourceDoc API reference](https://freecad.github.io/SourceDoc/) — generated C++/Python API docs.
- [Topological naming problem](https://wiki.freecad.org/Topological_naming_problem) — what 1.0+ protects and modeling around the rest.
- [Expressions](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/Expressions.html) — syntax, units, label references, functions.
- [Assembly](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/Assembly_Workbench.html), [TechDraw](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/TechDraw_Workbench.html), [FEM](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/FEM_Workbench.html), [CAM](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/CAM_Workbench.html) workbench pages.
- [GitHub releases](https://github.com/FreeCAD/FreeCAD/releases) — stable, RC and weekly builds with notes.
- [CalculiX](https://www.calculix.de/) — FEM solver manual (ccx keywords).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| CAD | [FreeCAD](https://www.freecad.org/) | LGPL-2.1; pin the version per project |
| Fasteners | [Fasteners workbench](https://github.com/shaise/FreeCAD_FastenersWB) | LGPL-2.1; ISO/DIN screws, nuts, washers, BOM-friendly |
| Sheet metal | [SheetMetal](https://github.com/shaise/FreeCAD_SheetMetal) | LGPL-2.1; bends, unfold, K-factor tables |
| ECAD-MCAD | [KiCad StepUp](https://github.com/easyw/kicadStepUpMod) | no SPDX in repo (GPL/LGPL per README); board/outline sync with KiCad |
| Surfaces | [Curves workbench](https://github.com/tomate44/CurvesWB) | LGPL-2.1; Gordon surfaces, sweeps, blends |
| Legacy assembly | [A2plus](https://github.com/kbwbe/A2plus), [Assembly3](https://github.com/realthunder/FreeCAD_assembly3) | LGPL-2.1 / GPL-3.0; for old projects only, new work in built-in Assembly |
| Macros | [FreeCAD-macros](https://github.com/FreeCAD/FreeCAD-macros) | Curated macro repo, installable from Addon Manager |
| Parts library | [FreeCAD-library](https://github.com/FreeCAD/FreeCAD-library) | Community parts (STEP/FCStd) |
| Addon index | [FreeCAD-addons](https://github.com/FreeCAD/FreeCAD-addons) | Addon Manager catalog; check addon status there |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive a running FreeCAD (create objects, run Python, screenshots) | [freecad-mcp](https://github.com/neka-nat/freecad-mcp) | Community, MIT; addon RPC server inside FreeCAD; executes arbitrary Python: back up files |

For batch work `freecadcmd` with a script is simpler and more reproducible than any MCP server.

## Learning (books, courses, guides)
- [FreeCAD tutorials](https://wiki.freecad.org/Tutorials) — official, filterable by workbench and version.
- [FreeCAD blog](https://blog.freecad.org/) — release posts, feature talks, versioning policy.

## Quick references and cheat sheets
- [Python scripting tutorial](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/Python_scripting_tutorial.html) — document, objects, shapes, recompute.

## Communities / where experts answer
- [FreeCAD forum](https://forum.freecad.org/) — developers answer; post version info (Help > About > copy).
- [FreeCAD issues](https://github.com/FreeCAD/FreeCAD/issues) — search before reporting regressions.
- [r/FreeCAD](https://www.reddit.com/r/FreeCAD/) — quick help (blocks bots).
