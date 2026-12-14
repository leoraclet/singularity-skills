# KiCad: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [KiCad 10 documentation](https://docs.kicad.org/10.0/en/kicad/kicad.html) — project manager, [Eeschema](https://docs.kicad.org/10.0/en/eeschema/eeschema.html) and [PCB editor](https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html) (custom rules, tuning profiles, DRC checks).
- [kicad-cli reference](https://docs.kicad.org/10.0/en/cli/cli.html) — every subcommand and flag for the installed major.
- [KiCad release blog](https://kicad.org/blog) — point releases and breaking changes per major.
- [IPC API developer docs](https://dev-docs.kicad.org/en/apis-and-binding/ipc-api/) and [legacy SWIG status](https://dev-docs.kicad.org/en/apis-and-binding/pcbnew/) — removal plan for SWIG.
- [kicad-python docs](https://docs.kicad.org/kicad-python-main/) / [PyPI](https://pypi.org/project/kicad-python/) / [source](https://gitlab.com/kicad/code/kicad-python) — official IPC bindings (`import kipy`), MIT examples.
- [File format specs](https://dev-docs.kicad.org/en/file-formats/) — S-expression formats for parsers and generators.
- [ngspice docs](https://ngspice.sourceforge.io/docs.html) — simulator manual behind Eeschema simulation.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| CI fab outputs, preflights, diffs | [KiBot](https://github.com/INTI-CMNB/KiBot) | AGPL-3.0; fab templates (JLCPCB, PCBWay), GitHub Action `v2_k10` |
| GUI automation for KiBot | [KiAuto](https://github.com/INTI-CMNB/KiAuto) | Apache-2.0; drives the GUI where kicad-cli lacks a feature |
| Visual schematic/PCB diff | [KiDiff](https://github.com/INTI-CMNB/KiDiff) / [KiRI](https://github.com/leoheck/kiri) | GPL-2.0 / MIT; per-commit visual review |
| Assembly BOM | [Interactive HTML BOM](https://github.com/openscopeproject/InteractiveHtmlBom) | MIT; also a KiBot output |
| Autorouter | [Freerouting](https://www.freerouting.app/) ([repo](https://github.com/freerouting/freerouting)) | GPL-3.0; PCM plugin, Specctra DSN/SES |
| MCAD link | [KiCad StepUp](https://github.com/easyw/kicadStepUpMod) | FreeCAD workbench; no license declared on GitHub, check before redistributing |
| JLCPCB parts, BOM/CPL | [kicad-jlcpcb-tools](https://github.com/Bouni/kicad-jlcpcb-tools) | MIT; LCSC lookup, rotation offsets |
| One-click fab ZIP | [Fabrication-Toolkit](https://github.com/bennymeg/Fabrication-Toolkit) | Apache-2.0; JLCPCB-style outputs |
| Panelization, stencils | [KiKit](https://github.com/yaqwsx/KiKit) ([docs](https://yaqwsx.github.io/KiKit/latest/)) | MIT; CLI panelize in CI |
| Layout replication (pre-9 boards) | [ReplicateLayout](https://github.com/MitjaNemec/ReplicateLayout) | GPL-2.0; KiCad 9+ has a built-in multichannel tool |
| Schematic as code | [SKiDL](https://github.com/devbisme/skidl) | MIT; Python netlists into KiCad |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Edit schematic/PCB, DRC, JLCPCB parts | [KiCAD-MCP-Server](https://github.com/mixelpixx/KiCAD-MCP-Server) | Community, MIT; KiCad 9/10; stdio; writes design files, commit first |
| ERC/DRC, DFM and manufacturing review | [kicad-mcp-pro](https://github.com/oaslananka/kicad-mcp-pro) | Community, AGPL-3.0; stdio |
| Live editor control (KiCad, Altium, EasyEDA Pro) | [eda-agent](https://github.com/salitronic/eda-agent) | Community, Apache-2.0; experimental |

For ERC/DRC and fab outputs, `kicad-cli` and KiBot via shell are deterministic and need no server.

## Learning (books, courses, guides)
- [KiCad learning resources](https://www.kicad.org/help/learning-resources/) — official list of tutorials and books.
- [Getting Started in KiCad 10](https://docs.kicad.org/10.0/en/getting_started_in_kicad/getting_started_in_kicad.html) — refresh after a major upgrade.
- [Phil's Lab (YouTube)](https://www.youtube.com/@PhilsLab) — KiCad high-speed, mixed-signal and JLCPCB assembly walkthroughs.
- [KiBot CI/CD usage guide](https://kibot.readthedocs.io/en/latest/) — containers, action tags, templates.

## Quick references and cheat sheets
- Hotkeys: `Ctrl+F1` in any editor lists current bindings; export from Preferences » Hotkeys.
- [JLCPCB: Gerber and drill from KiCad](https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-8) / [PCBWay KiCad guide](https://www.pcbway.com/blog/help_center/How_to_generate_Gerber_from_KiCad_7_0_af4ba79c.html) — fab-side settings (written for older majors; dialogs similar).

## Communities / where experts answer
- [KiCad forum](https://forum.kicad.info/) — developers answer; search before posting.
- r/KiCad on Reddit — layout reviews and plugin news (Reddit blocks automated link checks).
- [KiCad source on GitLab](https://gitlab.com/kicad/code/kicad) (Issues tab) — confirm a bug or regression in the current release.
