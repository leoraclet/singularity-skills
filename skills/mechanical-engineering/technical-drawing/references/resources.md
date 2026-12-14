# Technical Drawing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ISO 128-1:2020](https://www.iso.org/standard/65296.html) — general principles of representation; parts -2 (lines) and -3 (views, sections) (paid).
- [ISO 129-1:2018](https://www.iso.org/standard/64007.html) — presentation of dimensions and tolerances (paid).
- ISO 8015 (via [ISO](https://www.iso.org/)) — GPS fundamentals, independency principle (paid).
- ISO 2768-1, ISO 22081:2021, ISO 7200 (title blocks), ISO 5455 (scales), ISO 13715 (edges), ISO 21920-1 (surface texture) — via [ISO](https://www.iso.org/) (paid).
- [ASME Y14.5 Dimensioning and Tolerancing](https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing) — US GD&T (paid).
- [ASME Y14.35 Revision of engineering drawings](https://www.asme.org/codes-standards/find-codes-standards/revision-of-engineering-drawings-and-associated-documents) — revision letters, ECO practice (paid).
- ASME Y14.100 (drawing practices), Y14.3 (views), Y14.41 (model-based definition) — via [ASME](https://www.asme.org/codes-standards) (paid; check current editions).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Drawings from 3D (FOSS) | [FreeCAD TechDraw](https://wiki.freecad.org/TechDraw_Workbench) | LGPL-2.1; ISO/ASME templates, projection setting; see `freecad` |
| 2D drafting (FOSS) | [LibreCAD](https://librecad.org/) | GPL-2; DXF-native |
| 2D drafting (industry) | AutoCAD (paid) | see `autocad` |
| Drawings from 3D (paid) | Fusion, SolidWorks, Onshape | see `fusion-360` |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No MCP server checks drawings as of Nov 2026; review the exported PDF directly and use the CAD tool's own server (`fusion-360`, `autocad`) only to query the model.

## Learning (books, courses, guides)
- *Technical Drawing with Engineering Graphics* (Giesecke et al.) — the standard textbook, ASME-based.
- *Manual of Engineering Drawing* (Simmons, Maguire, Phelps) — ISO/BS 8888-based practice.
- [GD&T Basics](https://www.gdandtbasics.com/) — free symbol and concept explanations (ASME).

## Quick references and cheat sheets
- [ISO 128 overview (Wikipedia)](https://en.wikipedia.org/wiki/ISO_128) — part structure and history.
- [Engineering drawing abbreviations and symbols (Wikipedia)](https://en.wikipedia.org/wiki/Engineering_drawing_abbreviations_and_symbols) — callout symbols.

## Communities / where experts answer
- [Eng-Tips Engineering Drawing Standards forum](https://www.eng-tips.com/threadminder.cfm?pid=1103) — standards interpretation by practitioners.
- [r/MechanicalEngineering](https://www.reddit.com/r/MechanicalEngineering/) — drawing reviews.
