# Slicers (OrcaSlicer, Cura): resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OrcaSlicer wiki](https://www.orcaslicer.com/wiki) — every setting, prepare tools, plugins, release notes.
- [OrcaSlicer Calibration Guide](https://www.orcaslicer.com/wiki/guides/calibration_guide.html) — test order and how to read each print.
- [OrcaSlicer CLI](https://www.orcaslicer.com/wiki/cli/cli_mode.html) — syntax; Actions, Transform and Misc pages list every flag.
- [OrcaSlicer user profiles](https://www.orcaslicer.com/wiki/user_profiles/user_profiles.html) and [creating profiles](https://www.orcaslicer.com/wiki/developer_reference/how_to_create_profiles.html) — storage paths, `inherits`, vendor bundles, `check_profile` script.
- [OrcaSlicer releases](https://github.com/OrcaSlicer/OrcaSlicer/releases) — detailed notes per version; read before upgrading mid-project.
- [Cura releases](https://github.com/Ultimaker/Cura/releases) and [Cura wiki](https://github.com/Ultimaker/Cura/wiki) — changes, profiles, plugin and definition docs.
- [CuraEngine](https://github.com/Ultimaker/CuraEngine) — engine source and command-line arguments.
- [PrusaSlicer CLI](https://github.com/prusa3d/PrusaSlicer/wiki/Command-Line-Interface) — flags shared in spirit with Orca's CLI.
- [3MF Consortium](https://3mf.io/) — format spec; slicer project 3MFs add vendor metadata on top.

## Claims verified against source code (2026-11-30)
- OrcaSlicer CLI flags (`--load-settings`/`--load-filaments` `;`-separated lists, `--arrange`, `--slice 0|N`, `--outputdir`, `--export-3mf`, `--export-statistics`, `--debug 0-5`, `--info`, `--uptodate`, `--datadir`, `--export-settings`, `--allow-newer-file`): `CLIActionsConfigDef`/`CLITransformConfigDef`/`CLIMiscConfigDef` in [PrintConfig.cpp @ v2.5.3](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.3/src/libslic3r/PrintConfig.cpp).
- OrcaSlicer 2.5 default shortcuts: [Shortcuts.cpp @ v2.5.3](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.3/src/slic3r/GUI/Shortcuts.cpp).
- OrcaSlicer data dir (`user/default`, XDG config dir on Linux, portable `data_dir` override): [PresetBundle.hpp](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.3/src/libslic3r/PresetBundle.hpp), [GUI_App.cpp](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.3/src/slic3r/GUI/GUI_App.cpp), [utils.cpp](https://github.com/OrcaSlicer/OrcaSlicer/blob/v2.5.3/src/libslic3r/utils.cpp).
- Cura config/data paths per OS: [Uranium `UM/Resources.py`](https://github.com/Ultimaker/Uranium/blob/main/UM/Resources.py); Cura 5.14.0 released 2026-11-05 ([releases](https://github.com/Ultimaker/Cura/releases)).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Slicer | [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer) | AGPL-3.0; calibration suite, plates, wide print-host support |
| Slicer | [UltiMaker Cura](https://github.com/Ultimaker/Cura) | LGPL-3.0; per-mesh types, Marketplace |
| Slicer | [PrusaSlicer](https://github.com/prusa3d/PrusaSlicer) | AGPL-3.0; upstream of Bambu Studio and Orca |
| Slicer | [Bambu Studio](https://github.com/bambulab/BambuStudio) | AGPL-3.0; first support for new Bambu hardware |
| Cura plugins | [UltiMaker Marketplace](https://marketplace.ultimaker.com/app/cura/plugins) | Free plugins and material profiles; check Cura version compatibility |
| Cura scripts | [Built-in post-processing scripts](https://github.com/Ultimaker/Cura/tree/main/plugins/PostProcessingPlugin/scripts) | Templates for your own scripts |
| Fleet / cloud | [UltiMaker Digital Factory](https://digitalfactory.ultimaker.com/) | UltiMaker account; cloud printing and library for UltiMaker printers; team features in paid tiers (check current) |
| Klipper host API | [Moonraker](https://moonraker.readthedocs.io/) | GPL-3.0; upload/print over HTTP from scripts |
| OctoPrint | [OctoPrint docs](https://docs.octoprint.org/) | AGPL-3.0; REST API for upload/print |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive a running OrcaSlicer (load, tune, slice) | [orcaslicer-mcp](https://github.com/MaxEllis/orcaslicer-mcp) | Community, AGPL-3.0; active Nov 2026 |
| Printer control (OctoPrint, Moonraker, Prusa, Bambu, Duet) | [mcp-3D-printer-server](https://github.com/DMontgomery40/mcp-3D-printer-server) | Community, GPL-2.0; can start prints: supervise |

No mature MCP server for Cura or CuraEngine as of Nov 2026; script CuraEngine via shell.

## Learning (books, courses, guides)
- [Ellis' Print Tuning Guide](https://ellis3dp.com/Print-Tuning-Guide/) — calibration method that maps onto Orca's tests.
- [Teaching Tech calibration site](https://teachingtechyt.github.io/calibration.html) — G-code generators for printers without Orca profiles.
- [CNC Kitchen (YouTube)](https://www.youtube.com/@CNCKitchen) — measured effect of slicer settings on strength.

## Quick references and cheat sheets
- [Bambu Studio wiki](https://wiki.bambulab.com/en/software/bambu-studio) — explains many settings Orca shares with Bambu Studio.
- [Cura plugin directory (wiki)](https://github.com/Ultimaker/Cura/wiki/Plugin-Directory) — where plugins and scripts load from.

## Communities / where experts answer
- [OrcaSlicer GitHub Discussions](https://github.com/OrcaSlicer/OrcaSlicer/discussions) — profile and setting questions, with maintainers.
- [Cura GitHub Discussions](https://github.com/Ultimaker/Cura/discussions) — profile, definition and plugin questions.
- [r/OrcaSlicer](https://www.reddit.com/r/OrcaSlicer/) and [UltiMaker Community](https://community.ultimaker.com/) — user help (bot-blocked to curl, open in a browser).
