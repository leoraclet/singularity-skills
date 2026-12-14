# Inkscape: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Inkscape releases](https://inkscape.org/release/) — current version and downloads.
- [Release notes (wiki)](https://wiki.inkscape.org/wiki/Release_notes/1.4) — per-version features, CLI and action changes.
- [Command-line man page source](https://gitlab.com/inkscape/inkscape/-/blob/1.4.x/man/inkscape.pod.in) — every option, action examples, shell mode.
- [Inkscape Beginners' Guide](https://inkscape-manuals.readthedocs.io/en/latest/) — official manual for tools and dialogs.
- [Extensions developer docs (inkex)](https://inkscape.gitlab.io/extensions/documentation/) — API reference, INX format, units, tests.
- [Inkscape extensions repo](https://gitlab.com/inkscape/extensions) — bundled extensions as worked examples.
- [SVG 2 (W3C)](https://www.w3.org/TR/SVG2/) — the format underneath.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Editor | [Inkscape](https://inkscape.org/) | GPL-2.0+; the FOSS vector editor |
| Optimize SVG | [SVGO](https://github.com/svg/svgo) | MIT; replaces the unmaintained Scour behind "Optimized SVG" |
| LaTeX inclusion | [svg package (CTAN)](https://ctan.org/pkg/svg) | LPPL; `\includesvg` calls Inkscape |
| Pen plotter | [AxiDraw Inkscape software](https://wiki.evilmadscientist.com/Axidraw_Software_Installation) | GPL; plot directly from Inkscape |
| Plotter optimization | [vpype](https://github.com/abey79/vpype) | MIT; sort, merge, and dedupe paths before plotting |
| Laser control | [LightBurn](https://lightburnsoftware.com/) (paid) | Industry standard laser software; imports SVG/PDF/DXF |
| Scripting library | [inkex on PyPI](https://pypi.org/project/inkex/) | GPL-2.0+; same API outside Inkscape |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive Inkscape GUI or CLI | [aravindev/inkscape_mcp](https://github.com/aravindev/inkscape_mcp) | Community, MIT; created May 2026, young; review tools before use |
| Headless SVG operations via Inkscape | [sandraschi/inkscape-mcp](https://github.com/sandraschi/inkscape-mcp) | Community, MIT; broad tool surface, pin a version |

Both are young community projects; `inkscape --actions` / `--shell` via the shell covers most automation without them.

## Learning (books, courses, guides)
- [Inkscape tutorials (official)](https://inkscape.org/learn/tutorials/) — basic to advanced, incl. Help, Tutorials inside the app.
- [Logos By Nick](https://logosbynick.com/) — current Inkscape 1.x tutorials, many technical.
- [Inkscape extension tutorial](https://inkscape.gitlab.io/extensions/documentation/tutorial/index.html) — writing a first effect extension.

## Quick references and cheat sheets
- Help, Keys and Mouse Reference (in the app) and Preferences, Keyboard — default and customized shortcuts, searchable.
- [Man page source](https://gitlab.com/inkscape/inkscape/-/blob/1.4.x/man/inkscape.pod.in) — CLI quick reference with examples.

## Communities / where experts answer
- [Inkscape forum](https://inkscape.org/forums/) — official help forum.
- [Inkscape chat](https://chat.inkscape.org/) — developers and users.
- [r/Inkscape](https://www.reddit.com/r/Inkscape/) — help and showcase.
