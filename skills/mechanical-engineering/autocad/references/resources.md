# AutoCAD: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [AutoCAD 2027 help: What's New](https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-WhatsNew/files/GUID-D52A51CA-BDA1-4A78-9E67-87B340C55490.htm) — features and removals per release.
- [AutoCAD 2027 release notes](https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-ReleaseNotes/files/AUTOCAD_2027_RELEASE_NOTES.html) — known issues, .NET 10, compatibility.
- [AutoCAD application compatibility (2027)](https://help.autodesk.com/cloudhelp/2027/ENU/AutoCAD-Customization/files/GUID-D54B0935-1638-4F97-8B37-1EC3635A1E71.htm) — binary breaks for add-ins.
- [AutoCAD developer center (APS)](https://aps.autodesk.com/developer/overview/autocad) — .NET, ObjectARX SDKs, Design Automation for AutoCAD.
- [DXF reference (Autodesk)](https://help.autodesk.com/view/OARX/2025/ENU/?guid=GUID-235B22E0-A567-4CF6-92D3-38A2306D73F3) — group codes per entity.
- ISO 13567 via [ISO](https://www.iso.org/) — layer naming for CAD (paid); [US National CAD Standard](https://www.nibs.org/ncs) (paid).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| DXF read/write in Python | [ezdxf](https://github.com/mozman/ezdxf) | MIT; generation, checks, DWG via ODA converter add-on |
| DWG version conversion | [ODA File Converter](https://www.opendesign.com/guestfiles/oda_file_converter) | Free, proprietary; batch DWG/DXF version conversion |
| LISP development | [AutoCAD AutoLISP Extension for VS Code](https://marketplace.visualstudio.com/items?itemName=Autodesk.autolispext) | Official (Autodesk); debug needs full AutoCAD on Windows |
| 2D FOSS CAD | [LibreCAD](https://librecad.org/) | GPL-2; DXF-native, light |
| 2D FOSS/commercial CAD | [QCAD](https://qcad.org/) | GPL-3 community; DWG in Pro (paid) |
| Parametric FOSS with drafting | [FreeCAD](https://www.freecad.org/) | LGPL-2.1; Draft and TechDraw workbenches; see `freecad` |
| LISP library | [Lee Mac programs](https://www.lee-mac.com/programs.html) | Free; high-quality routines and teaching code |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Query/analyze the open drawing from Autodesk Assistant | [Autodesk AutoCAD and Civil 3D MCP Server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-AutoCADCivil3DMcp/files/ADSKMCP_AutoCADCivil3DMcp_autodesk_autocad_civil_3d_mcp_html.html) | Official (Autodesk), proprietary; Windows; Autodesk Assistant client only; read-only in AutoCAD |
| Product help lookup | [Autodesk Product Help MCP Server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-ProductHelpMcp/files/ADSKMCP_ProductHelpMcp_autodesk_product_help_mcp_server_html.html) | Official (Autodesk); read-only docs, public endpoint |

No mature general-client MCP server for editing DWG as of Nov 2026; generate DXF with `ezdxf` or drive `accoreconsole.exe` via shell.

## Learning (books, courses, guides)
- [Autodesk AutoCAD learning](https://www.autodesk.com/learn) — free official courses.
- [AfraLISP](https://www.afralisp.net/) — AutoLISP, Visual LISP and DCL tutorials.
- [Through the Interface (Kean Walmsley)](https://www.keanw.com/) — AutoCAD .NET API archive, still the best worked examples.

## Quick references and cheat sheets
- [AutoCAD keyboard shortcuts](https://www.autodesk.com/shortcuts/autocad) — official commands and aliases.
- [AutoLISP reference (2027)](https://help.autodesk.com/view/OARX/2027/ENU/) — functions incl. LT availability notes (check current URL).

## Communities / where experts answer
- [Autodesk AutoCAD forums](https://forums.autodesk.com/t5/autocad/ct-p/8) — incl. Visual LISP, AutoLISP and General Customization and .NET boards.
- [CADTutor forum](https://www.cadtutor.net/forum/) — drafting and LISP help.
- [The Swamp](https://www.theswamp.org/) — advanced AutoCAD programming.
