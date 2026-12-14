# Blender: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Blender Manual](https://docs.blender.org/manual/en/latest/) — modeling, Geometry Nodes, Cycles/EEVEE, asset libraries.
- [Python API reference](https://docs.blender.org/api/current/) — version-specific; read [Gotchas](https://docs.blender.org/api/current/info_gotcha.html) before writing add-ons.
- [Release notes](https://developer.blender.org/docs/release_notes/) — Compatibility and Python API sections per version; e.g. [5.0 Python API](https://developer.blender.org/docs/release_notes/5.0/python_api/).
- [Command line arguments](https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html) and [rendering from the command line](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html).
- [Extensions](https://docs.blender.org/manual/en/latest/advanced/extensions/index.html) and [extension CLI](https://docs.blender.org/manual/en/latest/advanced/command_line/extension_arguments.html) — manifest, build, validate, wheels, permissions.
- [5.2 LTS Python API notes](https://developer.blender.org/docs/release_notes/5.2/python_api/) — Geometry Nodes modifier `properties.inputs`, `gpu.init()`; [5.3 release notes](https://developer.blender.org/docs/release_notes/5.3/) — Vulkan default, macOS 13.
- [Reducing noise (Cycles)](https://docs.blender.org/manual/en/latest/render/cycles/optimizations/reducing_noise.html) — samples, clamping, denoisers.
- [Asset libraries](https://docs.blender.org/manual/en/latest/files/asset_libraries/index.html) and [linked libraries](https://docs.blender.org/manual/en/latest/files/linked_libraries/index.html).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Extensions catalog | [extensions.blender.org](https://extensions.blender.org/) | Reviewed add-ons; install from Preferences > Get Extensions |
| Print checks | [3D-Print Toolbox](https://extensions.blender.org/add-ons/print3d-toolbox/) | GPL; manifold, thickness, overhang checks |
| 3MF I/O | [threemf-io](https://extensions.blender.org/add-ons/threemf-io/) | Extension; 3MF import/export for slicers |
| STEP import | [STEP Importer](https://extensions.blender.org/add-ons/step-importer/) / [Stepper Reborn](https://extensions.blender.org/add-ons/stepper-reborn/) | OpenCascade-based, tessellates to mesh |
| CAD assembly cleanup | [CAD Helper](https://extensions.blender.org/add-ons/cad-helper/) | Extension; manage imported CAD hierarchies |
| VRML/X3D import | [Web3D X3D/VRML2](https://extensions.blender.org/add-ons/web3d-x3d-vrml2-format/) | GPL-3.0-or-later; for KiCad VRML |
| KiCad PCB renders | [pcb2blender](https://github.com/30350n/pcb2blender) | GPL-3.0; KiCad exporter plugin + Blender importer |
| Precision sketching | [CAD Sketcher](https://github.com/hlorus/CAD_Sketcher) | GPL-3.0; constraint-based sketches inside Blender |
| Render farm | [Flamenco](https://flamenco.blender.org/) | GPL-3.0; Blender Studio's self-hosted farm |
| Community farm | [SheepIt](https://www.sheepit-renderfarm.com/) | Free, contribute-to-earn render time |
| IDE integration | [Blender Development for VS Code](https://github.com/JacquesLucke/blender_vscode) | MIT; run/reload/debug add-ons |
| Autocomplete stubs | [fake-bpy-module](https://github.com/nutti/fake-bpy-module) | MIT; bpy type stubs per Blender version |
| Assets | [Poly Haven](https://polyhaven.com/) / [ambientCG](https://ambientcg.com/) | CC0 HDRIs, textures, models |
| Asset browser service | [BlenderKit](https://github.com/BlenderKit/BlenderKit) | GPL-2.0 add-on; free and paid assets |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive a running Blender (API docs, scene summary, screenshots, run code) | [Blender Lab MCP server](https://www.blender.org/lab/mcp-server/) | Official (Blender Lab); needs Blender 5.1+ and its add-on; runs model-generated code unguarded: back up files |
| Same, community | [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | Community (formerly blender-mcp), MIT; arbitrary code execution in Blender: supervise |

For batch work, `blender -b -P script.py` is simpler and reproducible.

## Learning (books, courses, guides)
- [Blender Studio](https://studio.blender.org/) — production files and courses from the Blender team (some paid).
- [Blender Studio pipeline tools](https://studio.blender.org/tools/) — how the studio runs Flamenco, asset pipelines, version control.
- [Blender Guru (YouTube)](https://www.youtube.com/@blenderguru) — modeling, lighting, and materials fundamentals.
- [Blender (official YouTube)](https://www.youtube.com/@BlenderOfficial) — release feature overviews and conference talks.

## Quick references and cheat sheets
- [Python API Gotchas](https://docs.blender.org/api/current/info_gotcha.html) — context, references, undo pitfalls.
- In-app: F3 search, Edit > Preferences > Keymap to look up any binding.

## Communities / where experts answer
- [Blender Stack Exchange](https://blender.stackexchange.com/) — scripting and technique Q&A.
- [Blender Artists](https://blenderartists.org/) — workflows, add-on threads.
- [Blender Developer Forum](https://devtalk.blender.org/) and [blender.chat](https://blender.chat/) — API changes, add-on development.
