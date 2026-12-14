---
name: autocad
description: Expert AutoCAD and AutoCAD LT drafting and automation — layer standards, blocks, dynamic blocks and attributes, xrefs, annotative scaling, model vs paper space and viewports, dimension styles, CTB/STB plot styles, sheet sets, DWT templates, data extraction, AutoLISP/Visual LISP, .scr scripts, the Core Console (accoreconsole) for batch work, the .NET API, AutoCAD Web, DWG version compatibility, and DXF exchange with KiCad, FreeCAD and laser cutters. Use when drafting or cleaning up .dwg/.dxf/.dwt files, setting up CAD standards or templates, plotting to PDF, writing LISP, scripts or .NET add-ins, batch-processing drawings, or preparing DXF for fabrication or import into other tools. Mots-clés FR — AutoCAD, dessin assisté par ordinateur, DAO, CAO, fichier DWG, fichier DXF, calques, blocs, mise en page, espace papier, cotation, traçage en PDF, script AutoLISP, gabarit, mise en plan
license: MIT
---

# AutoCAD

What a correct drawing must contain (views, dimensioning, tolerances, title block) is in
`technical-drawing`; this skill is how to produce it efficiently and in a reusable,
standards-driven way in AutoCAD.

## 1. Version check

- Current release: **AutoCAD 2027** (March 2026; updates such as 2027.1 follow). Check
  `_VERNUM` / About. Releases are annual and named one year ahead.
- **DWG format**: still the **2018 format** (AC1032) in 2027; files are interchangeable
  across 2018-2027. SAVEAS/`DWGCONVERT` can write back to R14 for old receivers.
- **.NET**: AutoCAD 2025 moved to .NET 8, **2027 to .NET 10**; ObjectARX and .NET add-ins
  must be rebuilt for 2027 (binary break with 2026). AutoLISP is unaffected.
- 2027 adds DWG checkout-based co-editing in Autodesk cloud storage, an AI assistant
  preview that checks drawings against a standards file, and drops MrSID image attach.
- LT, Mac, Web differ (section 9). Check `PROGRAM` sysvar (`acadlt` in LT) in LISP.

## 2. Setup for professional use

- **Templates (.dwt)**: one per discipline/sheet standard holding units (`INSUNITS`, mm),
  layers, text styles, dimension styles, multileader styles, table styles, layouts with
  title block, page setups, and plot style mode. Point Options > Files > Template Settings
  and `QNEW` to it. Never start from `acad.dwt`.
- **Layer standard**: names encode discipline/element/state (e.g. ISO 13567 or AIA
  `A-WALL-FULL`, or a short company scheme `M-OUTL`, `M-HIDN`, `M-CNTR`, `M-DIMS`, `M-TEXT`).
  Objects ByLayer for color, linetype, lineweight. Layer 0 only inside block definitions.
  Defpoints never holds geometry. Enforce with Layer States, `LAYTRANS` and the
  CAD Standards checker (`STANDARDS`/`CHECKSTANDARDS`, `.dws` files; full AutoCAD).
- **Support files**: keep LISP, `.cuix` partial menus, tool palettes, blocks, `.ctb`/`.stb`
  and fonts in a shared versioned folder added to the support and trusted paths
  (`TRUSTEDPATHS`; `SECURELOAD` 1). Profile exported as `.arg` for new machines.
- **Version control**: DWG is binary: git LFS or a PDM/cloud store; commit LISP, scripts,
  `.dws`, `.dwt`, `.ctb`, `.cuix` and exported PDF/DXF in plain git. Use `DWGCOMPARE` to
  review revisions. Avoid two people saving the same DWG: the `.dwl` lock is advisory.

## 3. Core drafting workflow

1. `QNEW` from the template; draw in **model space at 1:1 real units**, never scaled.
2. Geometry on correct layers with OSNAP/OTRACK and polar tracking; use `PLINE` for closed
   outlines that will be exported or measured (`AREA`, `MASSPROP` on regions).
3. Repeating items as **blocks** (insertion point at a meaningful point, contents on layer
   0 or ByBlock where they should inherit); parts libraries via DesignCenter/Tool Palettes
   or the Blocks palette.
4. Separate disciplines/large backgrounds as **xrefs** (`XREF`, overlay for references you
   don't want nested, attach for components); relative paths; bind (`-XREF`/`ETRANSMIT`)
   only when issuing.
5. **Layouts** (paper space) at 1:1 paper size with the title block; viewports on a
   no-plot layer, scale set from the viewport scale list and **locked**; per-viewport layer
   overrides (`VP Freeze`) instead of copying geometry.
6. **Annotation**: annotative text, dimensions, hatches and multileaders sized for paper
   (e.g. 3.5 mm text) so they scale per viewport; or put dimensions in paper space
   (`DIMASSOC` 2 associative to model geometry). Pick one method per project.
7. **Dimension styles**: a parent style per standard (ISO-25 based for ISO, ASME for US)
   with child styles for linear/radial/angular; set tolerance format, precision, and
   `DIMLFAC` only for detail viewports drawn at scale (prefer annotative instead).
8. **Plot**: named page setups (paper, `.ctb` or `.stb`, scale 1:1 on layouts) and
   `PUBLISH`/sheet set publish to multi-sheet PDF. Use `PDF` export settings with layers
   and hyperlinks when the receiver needs them.
9. Clean before issue: `AUDIT`, `-PURGE` all (incl. regapps), `OVERKILL`, check `LAYISO`
   for stray objects, then `ETRANSMIT` for a self-contained package.

## 4. Advanced techniques

- **Dynamic blocks**: parameters + actions (linear/stretch, flip, visibility, lookup
  tables, arrays) to replace families of static blocks; constrain with block properties
  table for standard sizes. Test every grip and visibility state before publishing.
- **Attributes**: title blocks and tags as attribute blocks; `ATTSYNC` after redefinition,
  `BATTMAN` order, fields (`FIELD`) for sheet number, scale, date, file name.
- **Sheet Set Manager** (`.dst`): sheet numbering, title block fields, sheet lists and
  publish from one place; keep the `.dst` with the project and never edit it on two
  machines at once.
- **Data extraction** (`DATAEXTRACTION`, `.dxe`): attribute/BOM tables linked to blocks,
  exported to CSV/XLSX; or LISP/.NET for exact control.
- **Parametric constraints** (geometric + dimensional) for 2D layouts that must update.
- `QSELECT`, `SELECTSIMILAR`, `FILTER` for bulk edits; `CHSPACE` moves objects between model
  and paper; `BEDIT` and `REFEDIT` for in-place edits.

## 5. Automation and scripting

- **AutoLISP/Visual LISP** (full AutoCAD and LT 2024+): load from a trusted path, auto-load
  via `acaddoc.lsp` (per drawing) or the Startup Suite. Develop in VS Code with the
  AutoCAD AutoLISP Extension (`LISPSYS` 1, Unicode); compile to `.vlx`/`.fas` in full
  AutoCAD only.

```lisp
(defun c:LAYSTD (/ ss i e)            ; move all TEXT/MTEXT to layer M-TEXT
  (if (not (tblsearch "LAYER" "M-TEXT"))
    (command "_.-LAYER" "_M" "M-TEXT" "_C" "7" "" ""))
  (if (setq ss (ssget "_X" '((0 . "TEXT,MTEXT"))))
    (repeat (setq i (sslength ss))
      (setq e (entget (ssname ss (setq i (1- i)))))
      (entmod (subst '(8 . "M-TEXT") (assoc 8 e) e))))
  (princ))
```

- **Scripts (.scr)**: command sequences, one token per line/space; use the
  `_.`-prefixed, hyphenated command-line versions (`-LAYER`, `-PLOT`, `-PURGE`) so no dialog
  opens; set `FILEDIA` 0 / `CMDDIA` 0 inside and restore them at the end.
- **Core Console** (`accoreconsole.exe` in the install folder): headless AutoCAD for batch
  work, no UI, loads scripts and LISP (no .NET UI or ActiveX/`vla-*` COM calls).
  `accoreconsole.exe /i "C:\dwg\a.dwg" /s "C:\jobs\clean.scr" /l en-US`; run `/?` for the
  current switch list. Loop over files from PowerShell; it is far faster than `SCRIPTPRO`-style
  GUI batches. Licensed per installed AutoCAD seat.
- **.NET API** (C#, `AcMgd`/`AcDbMgd`/`AcCoreMgd` references, target the .NET version of
  the release, Copy Local false): commands via `[CommandMethod]`, transactions for every
  database edit, `Database.ReadDwgFile` for side-database batch edits without opening
  drawings. Load with `NETLOAD` or autoload `.bundle` with `PackageContents.xml`.
  Cloud batch: APS **Design Automation for AutoCAD** runs Core Console in the cloud.
- **DXF scripting outside AutoCAD**: Python `ezdxf` reads/writes DXF (and converts DWG via
  ODA File Converter) for generation, checks and fabrication prep in CI.
- **MCP**: the official Autodesk AutoCAD and Civil 3D MCP server runs inside Autodesk
  Assistant (Windows) and is read/analyze-only for AutoCAD; it does not serve external
  clients. For agents, prefer generating DXF with `ezdxf` or batch scripts via Core Console.

## 6. DXF and integration

| Target | Prepare |
|---|---|
| Laser/waterjet/plasma | mm, 1:1, only closed `LWPOLYLINE`s and circles (`PEDIT` Join, `OVERKILL`), no splines (convert: `SPLINEDIT`/`PLINE` approx or `FLATTEN`), no blocks/hatches/text unless engraved, layers per operation (cut/engrave/score), save as DXF R2000-2013 or R12 if the CAM asks |
| KiCad board outline / graphics | Closed outline on one layer, mm, R2000+; KiCad PCB Editor > File > Import > Graphics; arcs import better than splines (`kicad`) |
| FreeCAD | DXF import (legacy importer handles more entity types); or sketches from DXF for parametric rebuild (`freecad`) |
| From 3D CAD | Export DXF of flat patterns/sections from Fusion (`fusion-360`)/FreeCAD; check units on import (`INSUNITS`, `INSUNITSDEFSOURCE`) |

Check after export: re-open the DXF, `ZOOM E`, measure a known dimension, `LIST` an
outline to confirm it is a closed polyline.

## 7. Traps and fixes

| Trap | Fix |
|---|---|
| Geometry drawn at plot scale in model space | Redraw/scale 1:1, annotate with annotative objects |
| Dimensions show wrong value | `DIMLFAC` or exploded/overridden dims; regenerate from a clean style; never type over measured text |
| Object colors override layer, plot wrong | `SETBYLAYER`; plot style ByLayer; check `PSTYLEMODE` (CTB vs STB) per drawing via `CONVERTPSTYLES` |
| Xref missing after moving project | Relative paths; `REFPATH`/Reference Manager to repath |
| Bloated, slow DWG | `-PURGE` regapps, `AUDIT`, `-SCALELISTEDIT` reset, remove unused annotative scales, detach unloaded xrefs |
| Text in wrong font on other PCs | SHX fonts or TrueType shipped with `ETRANSMIT`; avoid custom fonts |
| DXF arrives 25.4× too big/small | Units mismatch: set `INSUNITS` before export; scale with reference on import |
| Script stops at a dialog | Use hyphen command versions and `FILEDIA` 0 |
| LISP works in AutoCAD, fails in LT | ActiveX/third-party libraries, 3D solid creation and ObjectARX calls are not available in LT |
| .NET add-in fails to load on new release | Rebuild against the release's SDK and .NET version |

## 8. High-value shortcuts and commands

`Ctrl+1` properties, `MA` match properties, `LAYISO`/`LAYUNISO`, `QSELECT`,
`SELECTSIMILAR`, `F3` osnap, `F8` ortho, `F10` polar, `Ctrl+Shift+V` paste as block, `-PURGE`,
`OVERKILL`, `ATTSYNC`, `CHSPACE`.

## 9. Licensing and variants

| Variant | Limits that matter |
|---|---|
| AutoCAD (incl. toolsets: Mechanical, Electrical, Architecture...) | Full; .NET/ObjectARX/VBA, 3D solids, CAD Standards |
| AutoCAD LT | 2D only (no solid creation), AutoLISP since 2024 but no ActiveX/third-party automation libraries, no .NET/ObjectARX/VBA, check current for Express Tools and data extraction |
| AutoCAD for Mac | No .NET/VBA; LISP yes; some palettes missing |
| AutoCAD Web / mobile | Browser/app editing and viewing with core 2D tools; no LISP/scripts |

FOSS alternatives: **LibreCAD** (GPL-2, 2D, DXF-native), **QCAD** (GPL-3 community;
DWG via paid Pro), **FreeCAD Draft/TechDraw** (LGPL, DWG via ODA converter). Free DWG
version converter: ODA File Converter (proprietary, free).

## 10. Platform notes

AutoCAD and LT run on Windows (Core Console and .NET only there); Mac version exists with
reduced API. In WSL2, call `accoreconsole.exe` through its Windows path with `wslpath -w`
for file arguments; use `ezdxf` on the Linux side for DXF work.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Drawing starts from the company DWT; all objects ByLayer on standard layers; model space 1:1.
- Viewports locked at standard scales; annotation readable at the plotted size.
- `AUDIT` reports no errors, `-PURGE` leaves nothing, xrefs resolve with relative paths.
- PDF set published from page setups/sheet set; DXF deliverables re-open with correct
  units and closed outlines.
- Scripts/LISP run unattended on a copy of a real drawing set before use on the project.
