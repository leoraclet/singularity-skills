# Laser Cutting and CNC: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [LightBurn documentation](https://docs.lightburnsoftware.com/) — cut settings, kerf offset, material test, licensing FAQ.
- [INRS: rayonnement laser](https://www.inrs.fr/risques/rayonnements-optiques/rayonnement-laser.html) — French workplace laser risks, classes, Code du travail R.4452 duties.
- [Directive 2006/25/EC (EU-OSHA)](https://osha.europa.eu/en/legislation/directives/directive-2006-25-ec) — artificial optical radiation at work.
- [Machinery Regulation (EU) 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) — replaces the Machinery Directive from 20 Jan 2027.
- IEC/EN 60825-1 (laser product classes) and EN 207 / EN ISO 19818-1 (laser eyewear) — buy from the standards body; check current editions.
- [GRBL wiki](https://github.com/gnea/grbl/wiki) — settings (`$$`), laser mode, alarms; applies broadly to grblHAL.
- [FluidNC wiki](http://wiki.fluidnc.com/) — YAML machine config, ESP32 boards.
- [LinuxCNC G-code reference](https://linuxcnc.org/docs/html/gcode.html) — clear per-code definitions.
- [INRS: poussières de bois](https://www.inrs.fr/risques/poussieres-bois/ce-qu-il-faut-retenir.html) — wood dust as carcinogen, extraction duties.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Laser control + layout | [LightBurn](https://docs.lightburnsoftware.com/2.0/) | (paid) Core for G-code lasers, Pro adds DSP/galvo |
| Laser control (GRBL, Windows) | [LaserGRBL](https://github.com/arkypita/LaserGRBL) | GPL-3; free; slow release pace |
| xTool lasers | [xTool Studio](https://www.xtool.com/pages/xtool-studio-software-download) | Free, vendor software; successor of XCS |
| Box/joint generator | [boxes.py](https://www.festi.info/boxes.py/) | GPL-3; finger joints, hinges, parametric |
| Box generator (simple) | [MakerCase](https://www.makercase.com/) | Free web tool |
| CNC firmware | [grblHAL](https://github.com/grblHAL/core), [FluidNC](https://github.com/bdring/FluidNC) | GPL; 32-bit GRBL-compatible |
| CNC controller (PC) | [LinuxCNC](https://linuxcnc.org/docs/) | GPL-2; mills, lathes, retrofits |
| G-code sender | [gSender](https://github.com/Sienci-Labs/gsender), [UGS](https://github.com/winder/Universal-G-Code-Sender), [CNCjs](https://github.com/cncjs/cncjs) | GPL-3 / GPL-3 / MIT |
| CAM (FOSS) | [FreeCAD CAM](https://wiki.freecad.org/CAM_Workbench) | LGPL-2.1; see `freecad` |
| CAM (browser) | [Kiri:Moto](https://grid.space/kiri/) | MIT; CNC, laser and FDM |
| CAM (simple 2.5D) | [Estlcam](https://www.estlcam.de/) | (paid, low cost); free version with limits |
| CAM (Carbide 3D) | [Carbide Create](https://carbide3d.com/carbidecreate/) | Core free with Carbide machines; Pro (paid) |
| CAM (sign/router standard) | [Vectric VCarve](https://www.vectric.com/) | (paid) |
| Toolpath simulation | [CAMotics](https://github.com/CauldronDevelopmentLLC/CAMotics) | GPL-2; 3-axis material removal sim |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature as of late 2026: the GRBL MCP servers found are single-author experiments with no users. Never let an agent stream G-code or fire a laser unattended; generate files, then a human runs them.

## Learning (books, courses, guides)
- [Harvey Performance "In the Loupe"](https://www.harveyperformance.com/in-the-loupe/) — chip thinning, chip load, tool geometry explained by a tool maker.
- [Carbide 3D docs](https://docs.carbide3d.com/) — feeds and speeds charts, workholding and router setup for hobby machines.
- [NYC CNC (YouTube)](https://www.youtube.com/@NYCCNC) — Fusion CAM, workholding, small-shop machining.

## Quick references and cheat sheets
- [LinuxCNC G-code quick reference](https://linuxcnc.org/docs/html/gcode.html) — table of G/M codes at the top.
- [RP Photonics: laser safety](https://www.rp-photonics.com/laser_safety.html) — classes, eyewear, OD basics.

## Communities / where experts answer
- [LightBurn forum](https://forum.lightburnsoftware.com/) — laser settings, controllers, staff answers.
- [LinuxCNC forum](https://forum.linuxcnc.org/) — retrofits, configs, HAL.
- [r/hobbycnc](https://www.reddit.com/r/hobbycnc/) and [r/lasercutting](https://www.reddit.com/r/lasercutting/) — hobby help (block bots).
- [CNCzone](https://www.cnczone.com/forums/) — long-running machining forum (blocks bots).
