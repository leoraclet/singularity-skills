# OpenSCAD: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OpenSCAD documentation](https://openscad.org/documentation.html) — entry point to the manual and language reference.
- [OpenSCAD User Manual (Wikibooks)](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual) — full language and GUI manual.
- [Command-line usage](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Using_OpenSCAD_in_a_command_line_environment) — export, `-D`, `-p/-P`, PNG options; confirm against `openscad --help` of your build.
- [Customizer](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Customizer) — annotation syntax and JSON parameter sets.
- [List comprehensions](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/List_Comprehensions) — `for`, `let`, `each`, `if`.
- [Downloads](https://openscad.org/downloads.html) and [development snapshots](https://files.openscad.org/snapshots/) — stable, RC, nightly builds.
- [3MF specification](https://3mf.io/) — consortium spec for the print exchange format.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| CAD | [OpenSCAD](https://github.com/openscad/openscad) | GPL-2.0; prefer 2026.11+ or snapshots for Manifold |
| Geometry kernel | [Manifold](https://github.com/elalish/manifold) | Apache-2.0; the fast mesh boolean engine behind the new backend |
| General library | [BOSL2](https://github.com/BelfrySCAD/BOSL2) | BSD-2-Clause; attachments, rounding, threads, sweeps; [wiki](https://github.com/BelfrySCAD/BOSL2/wiki) |
| Project library | [NopSCADlib](https://github.com/nophead/NopSCADlib) | GPL-3.0; vitamins, BOMs, assembly docs |
| Threads | [threads-scad](https://github.com/rcolyer/threads-scad) | CC0-1.0; small and stable (little recent activity) |
| Maker helpers | [UB.scad](https://github.com/UBaer21/UB.scad) | CC0-1.0 |
| Browser OpenSCAD | [OpenSCAD Playground](https://github.com/openscad/openscad-playground) | GPL-2.0-or-later (no SPDX in API); WebAssembly build with Manifold, [live](https://ochafik.com/openscad2/) |
| B-rep alternative | [build123d](https://github.com/gumyr/build123d) / [CadQuery](https://github.com/CadQuery/cadquery) | Apache-2.0; STEP output, real fillets |
| Library index | [OpenSCAD libraries](https://openscad.org/libraries.html) | Official list of maintained libraries |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Compile .scad to STL and PNG previews | [OpenSCAD-MCP-Server](https://github.com/jhacksman/OpenSCAD-MCP-Server) | Community, MIT; needs local `openscad`; stdio |

The `openscad` CLI (export, `--summary`, PNG) usually does the job without any server.

## Learning (books, courses, guides)
- [Manifold backend background](https://ochafik.com/jekyll/update/2022/02/09/openscad-fast-csg-contibution.html) — why rendering got fast and what changed.
- [BOSL2 tutorials](https://github.com/BelfrySCAD/BOSL2/wiki) — attachments and rounding in depth.

## Quick references and cheat sheets
- [OpenSCAD cheat sheet](https://openscad.org/cheatsheet/) — every builtin on one page, linked to the manual.

## Communities / where experts answer
- [OpenSCAD community page](https://openscad.org/community.html) — mailing list, IRC/Matrix, forum links.
- [OpenSCAD issues](https://github.com/openscad/openscad/issues) — bugs and backend regressions.
- [r/openscad](https://www.reddit.com/r/openscad/) — quick help (blocks bots).
