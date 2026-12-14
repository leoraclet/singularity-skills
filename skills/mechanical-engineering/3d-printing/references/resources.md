# 3D Printing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [3MF Consortium](https://3mf.io/) — 3MF format spec; why to prefer it over STL.
- [Klipper documentation](https://www.klipper3d.org/) — pressure advance, input shaping, and config reference.
- [Prusa Knowledge Base](https://help.prusa3d.com/) — material guides, calibration, and troubleshooting (applies beyond Prusa printers).
- Filament/resin manufacturer technical and safety data sheets — print temperatures, drying, and resin SDS hazards.
- [OrcaSlicer calibration wiki](https://github.com/SoftFever/OrcaSlicer/wiki/Calibration) — built-in calibration prints and the recommended order.
- [Klipper resonance compensation](https://www.klipper3d.org/Resonance_Compensation.html) and [pressure advance](https://www.klipper3d.org/Pressure_Advance.html) — input shaping and PA tuning procedures.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Slicing | [PrusaSlicer](https://github.com/prusa3d/PrusaSlicer) | AGPL-3; mature, profiles for many printers |
| Slicing + calibration tests | [OrcaSlicer](https://github.com/SoftFever/OrcaSlicer) | AGPL-3; built-in flow, PA, retraction, temp calibrations |
| Slicing | [UltiMaker Cura](https://ultimaker.com/software/ultimaker-cura/) | LGPL-3; large plugin ecosystem |
| Slicing (Bambu printers) | [Bambu Studio](https://github.com/bambulab/BambuStudio) | AGPL-3 |
| Printer firmware | [Klipper](https://www.klipper3d.org/) | GPL-3; input shaping, pressure advance |
| Printer firmware | [Marlin](https://marlinfw.org/) | GPL-3; most common firmware on hobby printers |
| Resin slicing | [UVtools](https://github.com/sn4k3/UVtools) | AGPL-3; inspect/repair MSLA layer files, exposure tests |
| Test models | [Printables](https://www.printables.com/) | Free; tolerance coupons and calibration prints |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Printer control: OctoPrint, Klipper (Moonraker), Prusa, Bambu, Duet | [mcp-3D-printer-server](https://github.com/DMontgomery40/mcp-3D-printer-server) | Community, GPL-2.0; status, upload, start/cancel, STL edits, slicer call; supervise any print it starts |
| Bambu Lab printers + AMS | [bambu-printer-mcp](https://github.com/DMontgomery40/bambu-printer-mcp) | Community, GPL-2.0; LAN/cloud control, slicing, filament; same author as above |
| Drive OrcaSlicer (load, tune, slice) | [orcaslicer-mcp](https://github.com/MaxEllis/orcaslicer-mcp) | Community, AGPL-3.0; works against a running OrcaSlicer |

PrusaSlicer, OrcaSlicer and Bambu Studio also slice headless from their CLIs, which is often simpler than an MCP server.

## Learning (books, courses, guides)
- [Ellis' Print Tuning Guide](https://ellis3dp.com/Print-Tuning-Guide/) — step-by-step calibration order and checks.
- [Teaching Tech calibration site](https://teachingtechyt.github.io/calibration.html) — generates calibration G-code for your printer.
- [CNC Kitchen (YouTube)](https://www.youtube.com/@CNCKitchen) — measured strength tests (walls vs infill, orientation, inserts).
- [Simplify3D print quality troubleshooting](https://www.simplify3d.com/resources/print-quality-troubleshooting/) — photo-indexed defect guide.
- [Protolabs design tips](https://www.protolabs.com/resources/design-tips/) — SLS/MJF and SLA design rules from a service bureau.

## Verification sources (adversarial review 2026-11-30)
- [Duet3D: Fire safety](https://docs.duet3d.com/User_manual/Overview/Fire_safety) — thermal-runaway protection, unattended printing not recommended.
- [LBNL EHS: 3D printer fire prevention](https://ehs.lbl.gov/service/3d-printing-equipment/3d-printer-hazards/fire-prevention-and-thermal-control/) — firmware thermal protection as a required control, smoke detector.

## Communities / where experts answer
- [r/FixMyPrint](https://www.reddit.com/r/FixMyPrint/) — post a photo plus slicer settings for diagnosis.
- [r/3Dprinting](https://www.reddit.com/r/3Dprinting/) — general questions.
- [Klipper Discourse](https://klipper.discourse.group/) — firmware tuning help.
- [Prusa forum](https://forum.prusa3d.com/) — material and slicer questions.
