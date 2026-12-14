# SVG Vector Graphics: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [SVG 2 (W3C Candidate Recommendation)](https://www.w3.org/TR/SVG2/) — current spec; check browser support per feature.
- [SVG 1.1 Second Edition](https://www.w3.org/TR/SVG11/) — the baseline every renderer implements.
- [MDN SVG reference](https://developer.mozilla.org/en-US/docs/Web/SVG) — elements, attributes, tutorials, compatibility tables.
- [SVG Accessibility API Mappings](https://www.w3.org/TR/svg-aam-1.0/) — how roles, title and desc reach assistive tech.
- [OWASP XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) — context for sanitizing SVG.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Optimize | [SVGO](https://github.com/svg/svgo) | MIT; CLI and Node API, v4 keeps viewBox and title |
| Optimize (GUI) | [SVGOMG](https://jakearchibald.github.io/svgomg/) | MIT; SVGO in the browser with live preview |
| Sanitize | [DOMPurify](https://github.com/cure53/DOMPurify) | Apache-2.0 or MPL-2.0; use the svg profiles |
| Render (Rust) | [resvg](https://github.com/linebender/resvg) | Apache-2.0 or MIT; accurate static renderer, CLI and library, JS bindings resvg-js |
| Render (C/GNOME) | [librsvg / rsvg-convert](https://gitlab.gnome.org/GNOME/librsvg) | LGPL-2.1+; PNG, PDF, PS output |
| Render (Python) | [CairoSVG](https://github.com/Kozea/CairoSVG) | LGPL-3.0; PNG/PDF/PS from Python |
| Generate (Python) | [drawsvg](https://github.com/cduck/drawsvg) | MIT; drawing API, Jupyter display, animation frames |
| Generate (JS) | [D3](https://github.com/d3/d3) | ISC; data-driven SVG |
| React icons | [SVGR](https://github.com/gregberge/svgr) | MIT; SVG to React components (runs SVGO) |
| Edit | [Inkscape](https://inkscape.org/) | GPL; see `inkscape` |
| Safe XML parsing | [defusedxml](https://github.com/tiran/defusedxml) | PSF-2.0; blocks entity attacks in Python; stable, low activity |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No MCP server needed or mature as of Nov 2026 for SVG authoring: SVG is text the agent edits directly; render with `resvg` and optimize with `svgo` via shell.

## Learning (books, courses, guides)
- [MDN SVG tutorial](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch) — coordinate system, paths, gradients, from scratch.
- *Using SVG with CSS3 and HTML5* (Amelia Bellamy-Royds, Kurt Cagle, Dudley Storey) — the thorough book on SVG in the web platform.
- [A Guide to SVG Animations (SMIL), CSS-Tricks](https://css-tricks.com/guide-svg-animations-smil/) — SMIL in depth.
- [Accessible SVGs, CSS-Tricks](https://css-tricks.com/accessible-svgs/) — patterns tested with screen readers.

## Quick references and cheat sheets
- [MDN path `d` attribute](https://developer.mozilla.org/en-US/docs/Web/SVG/Attribute/d) — every command with diagrams.
- [SVG Path Visualizer](https://svg-path-visualizer.netlify.app/) — explains a path string step by step.
- [Can I use: SVG](https://caniuse.com/?search=svg) — feature support per browser.

## Communities / where experts answer
- [Stack Overflow `svg` tag](https://stackoverflow.com/questions/tagged/svg) — specific questions.
- [SVGO issues](https://github.com/svg/svgo/issues) — optimization questions and bug reports.
