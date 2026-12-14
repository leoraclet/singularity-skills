# 3D Scanning and Photogrammetry: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Meshroom manual](https://meshroom-manual.readthedocs.io/) and [AliceVision](https://alicevision.org/) — pipeline nodes, capture advice, requirements.
- [COLMAP documentation](https://colmap.github.io/) — SfM/MVS tutorial, CLI, camera models; GLOMAP now ships inside as the global mapper.
- [RealityScan](https://www.realityscan.com/) — desktop and mobile docs, licence terms (free below a revenue threshold).
- [MeshLab](https://www.meshlab.net/) and [PyMeshLab docs](https://pymeshlab.readthedocs.io/) — filters, scripted batch cleanup.
- [FreeCAD Mesh workbench](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/Mesh_Workbench.html) and [Reverse Engineering workbench](https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/Reverse_Engineering_Workbench.html) — mesh import, sections, primitive fitting.
- [Autodesk Fusion help](https://help.autodesk.com/view/fusion360/ENU/) — Mesh workspace, section sketch, Convert Mesh.
- [Creaform HandySCAN 3D technical specifications](https://www.creaform3d.com/en/products/portable-3d-scanners/portable-3d-scanner-handyscan-3d/technical-specifications) — example pro blue-laser accuracy and volumetric accuracy terms.
- [Revopoint MINI 2 specifications](https://www.revopoint3d.com/pages/industry-3d-scanner-mini2) — example hobby scanner: single-frame accuracy vs precision (vendor claims, not VDI/VDE tests).
- [ZEISS Quality Forum: VDI acceptance](https://qualityforum.zeiss.com/topic/24947-vdi-acceptance/) — ATOS limits are per sensor and measuring volume, in the delivery acceptance report.
- VDI/VDE 2634 Part 2 and Part 3 — acceptance tests for optical 3D scanners; ask vendors for results against it.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Photogrammetry (FOSS) | [Meshroom](https://github.com/alicevision/Meshroom) | MPL-2.0; node graph, CUDA for dense step |
| SfM/MVS reference | [COLMAP](https://github.com/colmap/colmap) | BSD-3; CLI, feeds splat trainers |
| Photogrammetry (desktop) | [RealityScan](https://www.realityscan.com/) | Free below US$1M revenue (past 12 months), else ~US$1,250/seat/year ([license](https://www.realityscan.com/license)); fastest high-quality |
| Photogrammetry (survey/GIS) | [Agisoft Metashape](https://www.agisoft.com/) | (paid) industry standard for drones and survey |
| Gaussian splatting (FOSS) | [Brush](https://github.com/ArthurBrussee/brush) | Apache-2.0; cross-platform trainer and viewer |
| Splatting library | [gsplat](https://github.com/nerfstudio-project/gsplat) | Apache-2.0; research and pipelines |
| Splatting (desktop app) | [Postshot](https://www.jawset.com/) | Freemium; easy training from video |
| Phone capture | [Polycam](https://poly.cam/), [Scaniverse](https://scaniverse.com/), [KIRI Engine](https://www.kiriengine.app/) | Freemium apps; LiDAR, photos, splats; cloud upload |
| Mesh cleanup | [MeshLab](https://github.com/cnr-isti-vclab/meshlab) | GPL-3; decimation, holes, alignment |
| Point cloud / deviation | [CloudCompare](https://www.cloudcompare.org/) | GPL-2; cloud-to-mesh distance, registration |
| DIY scanner rig | [OpenScan](https://openscan.eu/) | Open hardware (GPL-3 software), Raspberry Pi turntable |
| Hobby scanners | [Revopoint](https://www.revopoint3d.com/), [Creality](https://www.creality.com/), [Shining3D](https://www.shining3d.com/) | Hardware; compare VDI/VDE accuracy, not marketing |
| Scanning spray | [AESUB](https://www.aesub.com/en/) | Self-vanishing sprays for shiny/dark parts |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature for scanning or photogrammetry as of late 2026; script COLMAP, Meshroom (`meshroom_batch`) or PyMeshLab from the shell. For mesh edits through an agent, see the Blender MCP options in `blender`.

## Learning (books, courses, guides)
- [COLMAP tutorial](https://colmap.github.io/) — capture and reconstruction principles that apply to every tool.
- [Meshroom manual: capture](https://meshroom-manual.readthedocs.io/) — photo set requirements and troubleshooting.

## Quick references and cheat sheets
- Capture checklist: fixed focal, manual exposure, f/8-f/11, 60-80% overlap, diffuse light, scale bar (see SKILL.md section 2).

## Communities / where experts answer
- [r/photogrammetry](https://www.reddit.com/r/photogrammetry/) and [r/3DScanning](https://www.reddit.com/r/3DScanning/) — capture and software help (block bots).
- [Revopoint forum](https://forum.revopoint3d.com/) — hobby structured-light scanning in practice.
- [Meshroom issues](https://github.com/alicevision/Meshroom/issues) — pipeline failures, search first.
