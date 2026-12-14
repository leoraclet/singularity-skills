# Autodesk Fusion: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Fusion product help](https://help.autodesk.com/view/fusion360/ENU/) — workspaces, sheet metal, drawings, CAM, electronics.
- [Fusion API reference and user manual](https://help.autodesk.com/view/fusion360/ENU/?guid=GUID-A92A4B10-3781-4925-94C6-47DA85A4F65A) — Python/C++ objects; check per-object "introduced in" notes.
- [Autodesk Fusion API on APS](https://aps.autodesk.com/developer/overview/autodesk-fusion-api) and [Automation API for Fusion (TypeScript)](https://aps.autodesk.com/en/docs/design-automation/v3/developers_guide/fusion/typescript/) — headless cloud scripts (paid, Flex tokens).
- [Fusion blog: monthly product updates](https://www.autodesk.com/products/fusion-360/blog/) — what changed each release.
- [Fusion for personal use](https://www.autodesk.com/products/fusion-360/personal) and [Fusion for startups](https://www.autodesk.com/products/fusion-360/startups) — current eligibility and limits.
- [Autodesk: the 10-document limit for personal use explained](https://www.autodesk.com/products/fusion-360/blog/the-10-document-limit-for-personal-use-explained-in-7-steps/) — 10 editable documents at a time, unlimited read-only storage.
- [Fusion January 2026 product update](https://www.autodesk.com/products/fusion-360/blog/january-2026-product-update-whats-new/) — Intent-Driven Design (Part/Assembly/Hybrid) becomes the default.
- [Connecting to the Autodesk Fusion MCP Server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-FusionDesktopMcp/files/ADSKMCP_FusionDesktopMcp_connecting_to_the_fusion_mcp_server_html.html) — enable in Preferences > General > API; default `http://127.0.0.1:27182/mcp`.
- [Fusion Post Library](https://cam.autodesk.com/hsmposts) — official post processors (`.cps`).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| API samples | [AutodeskFusion360 GitHub org](https://github.com/AutodeskFusion360) | Official (licenses vary per repo); sample add-ins (ParameterIO, DXFSplineToPolyline), active 2026 |
| Script debugging | [Visual Studio Code](https://code.visualstudio.com/) | MIT (OSS core); launched from Scripts and Add-Ins |
| Open-source alternative | [FreeCAD](https://www.freecad.org/) | LGPL-2.1; parametric, FEM, CAM; see `freecad` |
| Electronics alternative | [KiCad](https://www.kicad.org/) | GPL-3; imports EAGLE projects; see `kicad` |
| Mesh repair before Form/convert | [Meshmixer](https://meshmixer.com/) | Free (proprietary, unmaintained but stable) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Model in the live desktop session | [Autodesk Fusion MCP Server](https://help.autodesk.com/view/fusion360/ENU/?guid=FMCP-OVERVIEW) | Official (Autodesk), proprietary; enable in Preferences > General > API; Streamable HTTP `http://127.0.0.1:27182/mcp`, no auth, acts on the open document |
| Cloud project data (hubs, projects, items) | [Autodesk Fusion Data MCP Server](https://help.autodesk.com/view/fusion360/ENU/?guid=FMCP-OVERVIEW) | Official (Autodesk), proprietary; OAuth, Streamable HTTP; no Fusion install needed |
| Product help lookup | [Autodesk Product Help MCP Server](https://help.autodesk.com/cloudhelp/ENU/ADSKMCP-ProductHelpMcp/files/ADSKMCP_ProductHelpMcp_autodesk_product_help_mcp_server_html.html) | Official (Autodesk); read-only docs search |

Community Fusion MCP servers exist but most run arbitrary Python inside Fusion; prefer the official server.

## Learning (books, courses, guides)
- [Autodesk Fusion learning and certification](https://www.autodesk.com/learn) — free official courses (design, CAM, electronics).
- [Product Design Online (YouTube)](https://www.youtube.com/@ProductDesignOnline) — workflow-focused Fusion tutorials.
- [NYC CNC (YouTube)](https://www.youtube.com/@nyccnc) — Fusion CAM on real machines.

## Quick references and cheat sheets
- [Fusion keyboard shortcuts](https://www.autodesk.com/shortcuts/fusion-360) — official list.
- [Python specific issues (API)](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/PythonSpecific_UM.htm) — environment, modules, debugging.

## Communities / where experts answer
- [Fusion forums](https://forums.autodesk.com/t5/fusion/ct-p/2000006) — official, incl. API and Scripts and CAM boards.
- [r/Fusion360](https://www.reddit.com/r/Fusion360/) — practical modeling questions.
