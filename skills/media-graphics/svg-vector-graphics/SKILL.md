---
name: svg-vector-graphics
description: Tool-agnostic SVG authoring and engineering — viewBox, preserveAspectRatio and coordinate systems, path d syntax, transforms, symbol/use, defs, gradients, patterns, masks and clipPaths, markers, text and fonts, accessibility (title, desc, role), CSS styling and currentColor theming, animation (SMIL vs CSS vs JS), optimization with SVGO, security of untrusted SVG (scripts, external references, sanitizing with DOMPurify), generating SVG from code (Python drawsvg, D3, templates), and converting or rasterizing with rsvg-convert, resvg, or CairoSVG. Use when writing or hand-editing .svg files or inline svg markup, building icons or icon sprites, generating charts or diagrams as SVG from code, an SVG renders wrong, scales badly, or is too large, accepting user-uploaded SVG, or converting SVG to PNG/PDF in a pipeline. Mots-clés FR — image vectorielle, fichier SVG, icône, sprite d'icônes, dégradé, masque, animation SVG, optimiser un SVG, SVG trop lourd, accessibilité, convertir SVG en PNG.
license: MIT
---

# SVG Vector Graphics

SVG is an XML document with its own coordinate system, rendered by browsers and by libraries
that each support a different subset. Write for the weakest renderer the file will meet.

## Version and renderer check

- The spec in practice is SVG 1.1 plus widely supported SVG 2 pieces (plain `href` without
  `xlink:`, `paint-order`, `vector-effect`, CSS transforms and properties like `d` in CSS only
  in some browsers). SVG 2 is a W3C Candidate Recommendation; do not assume all of it works.
- Know your renderers: browsers (full CSS, SMIL, scripts when inline), resvg (static, strict,
  very complete), librsvg/rsvg-convert (static, good CSS), CairoSVG (static, smaller subset),
  Inkscape, design tools, Manim, Blender (geometry only). Filters, masks, `foreignObject`, and
  SVG 2 text are the usual gaps. Test in the actual target.
- Tool versions as of Nov 2026: SVGO 4.x (Node 16+), resvg 0.50.x, DOMPurify 3.x,
  drawsvg 2.x, CairoSVG 2.9.x. svgwrite is archived (read-only); do not start new code on it.

## Coordinate system (most bugs live here)

- `viewBox="minX minY width height"` defines user units; `width`/`height` define the displayed
  size. Keep the `viewBox`, and omit `width`/`height` (or set them via CSS) for responsive
  scaling. Without `viewBox` the graphic cannot scale.
- `preserveAspectRatio` (default `xMidYMid meet`) decides letterboxing; `none` stretches.
- y grows downward. Each `transform` creates a new user space; order is right to left
  (`translate(50 50) rotate(45)` rotates first, then translates). Prefer one group transform to
  transforming every child.
- Units: user units by default; `mm`, `pt` only on the outer `width`/`height` for print
  (`width="100mm" height="50mm" viewBox="0 0 100 50"` gives 1 unit = 1 mm).
- Stroke is centered on the path: half the stroke lies outside, so a 1-unit stroke on integer
  coordinates blurs; place on .5 for crisp 1 px lines. `vector-effect="non-scaling-stroke"`
  keeps stroke width constant under scaling (diagrams, maps, plotter hairlines).

## Path syntax

`d` commands: `M/m` move, `L/l` line, `H/h` `V/v` axis lines, `C/c` cubic, `S/s` smooth cubic,
`Q/q` quadratic, `T/t` smooth quadratic, `A/a` arc, `Z` close. Uppercase absolute, lowercase
relative. Arc: `A rx ry x-axis-rotation large-arc-flag sweep-flag x y`; the two flags pick one
of four arcs (sweep 1 = clockwise in screen coordinates). Fill rule: `fill-rule="evenodd"` for
holes regardless of direction; `nonzero` (default) needs inner paths drawn the opposite way.
Prefer basic shapes (`rect` with `rx`, `circle`, `line`, `polyline`) when they say it: more
readable and easy to edit by hand.

## Structure and reuse

- `<defs>` holds things referenced by id: gradients, patterns, markers, clipPaths, masks,
  filters, symbols. Ids are document-global: two inline SVGs in one HTML page with `id="a"`
  collide (gradients from one show up in the other). Prefix ids per file (SVGO `prefixIds`).
- `<symbol id="i-home" viewBox="0 0 24 24">` plus `<use href="#i-home" width="24" height="24"/>`
  for icons and repeated parts; a sprite file of symbols serves a whole icon set
  (`<use href="sprite.svg#i-home">` works same-origin only).
- `clipPath` = hard geometric cut; `mask` = luminance or alpha, soft edges. `clipPathUnits` /
  `maskUnits` / `gradientUnits="objectBoundingBox"` make coordinates 0-1 of the target's bbox:
  this fails on zero-width or zero-height bboxes (horizontal lines with a gradient stroke vanish;
  use `userSpaceOnUse`).
- Markers (`marker` with `orient="auto-start-reverse"`) for arrowheads; set `markerUnits` so
  they scale with stroke or not as intended.
- Patterns: `patternUnits="userSpaceOnUse"` for fixed-size tiles (hatching, grids).

## Text and fonts

- Text renders with whatever fonts the viewer has. For logos, icons, and files sent to other
  tools: convert text to paths at export time (keep the text source). For web: system font
  stacks or web fonts loaded by the page (inline SVG inherits page fonts; SVG in `<img>` cannot
  load external fonts).
- Positioning: `text-anchor` (start/middle/end) and `dominant-baseline` (support varies; test, or
  compute `dy` offsets). No automatic wrapping in SVG 1.1: break lines with `tspan x dy`.
- `textPath` puts text along a path; `textLength` + `lengthAdjust` force a width.

## Styling and theming

- Precedence: presentation attributes (`fill="red"`) lose to any CSS rule; inline `style` beats
  stylesheet rules. Use attributes for defaults, CSS for themes.
- `fill="currentColor"` makes icons follow the surrounding text color (inline or `use`), and dark
  mode then just works. Expose more colors through CSS custom properties
  (`fill: var(--accent, #0af)`), which inherit into `use` shadow trees.
- CSS does not reach inside an SVG loaded via `<img>` or `background-image`; inline or `use` it
  to style it.
- Hover and focus effects on inline SVG via CSS; respect `prefers-reduced-motion`.

## Accessibility

- Meaningful standalone SVG: `role="img"`, `<title>` as first child (short name) and `<desc>`
  when needed, referenced with `aria-labelledby="t d"` for robust screen-reader support.
- Decorative inline icons: `aria-hidden="true"` and `focusable="false"`; label the button, not the icon.
- `<img src="x.svg" alt="...">` takes its name from `alt`, as for any image.
- Charts: provide the data as a table or text too (`technical-diagrams`). Do not rely on color alone.

## Animation: pick one

| Need | Use |
|---|---|
| Hover/state transitions, spinners, simple loops on inline SVG | CSS animations/transitions on `transform`, `opacity`, `stroke-dashoffset` (set `transform-box: fill-box; transform-origin: center`) |
| Self-contained animated file (works in `<img>`, no JS), path morphing | SMIL (`animate`, `animateTransform`, `animateMotion`); supported in current browsers, ignored by static renderers |
| Data-driven, interactive, sequenced, scrubbable | JS: Web Animations API, GSAP, or D3 transitions |
| Video output | Render frames or use `manim` instead of animating SVG |

Line drawing effect: `stroke-dasharray` and `stroke-dashoffset` equal to `getTotalLength()`,
animate offset to 0. Animate `transform` and `opacity` for smoothness; animating filters and
large masks is expensive.

## Generating SVG from code

- Python: drawsvg 2 (`import drawsvg as dw; d = dw.Drawing(400, 200, origin="center");
  d.append(dw.Circle(0, 0, 40, fill="tomato")); d.save_svg("out.svg")`; `save_png` needs
  CairoSVG). For plots, matplotlib `savefig("x.svg")` (set `svg.fonttype: "none"` to keep text
  editable). For full control, write the XML with a template or `xml.etree` and escape text.
- JS: D3 (`d3.create("svg").attr("viewBox", ...)`) in the browser or with jsdom in Node;
  framework components (React/Vue/Svelte) emit inline SVG.
- Rules: emit a `viewBox`, round coordinates (2-3 decimals), stable ids with a prefix, escape user
  text (`&`, `<`), and validate the output by rendering it (resvg) in a test.

## Optimization (SVGO)

```bash
npx svgo@4 in.svg -o out.svg            # single file
npx svgo@4 -rf icons/ -o dist/icons/     # folder
```

- SVGO 4 no longer removes `viewBox` or `<title>` by default (it did in v3; never re-enable
  `removeViewBox`). Config in `svgo.config.mjs` with `preset-default` overrides; add
  `prefixIds` for inline use; `multipass: true` for extra savings.
- Before SVGO: export plain SVG (strip editor metadata), remove hidden layers, flatten needless
  groups. After: diff rendering (resvg to PNG before and after, compare).
- Typical wins: editor metadata, excessive precision, unused defs. If a file is still large, it
  probably embeds a raster (`data:image/png`) or thousands of paths; fix the source.

## Security of untrusted SVG

SVG is active content: `<script>`, `on*` handlers, `javascript:` hrefs, `foreignObject` with
HTML, external references (`href` to remote or `file:` URLs, CSS `@import`, XML entities).

- Serve user uploads from a separate origin or with
  `Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'` and
  `Content-Disposition: attachment` when not displaying; never inline them unsanitized.
- Display via `<img>` when possible: browsers block scripts and external loads there.
- To inline: sanitize with DOMPurify
  `DOMPurify.sanitize(svg, { USE_PROFILES: { svg: true, svgFilters: true } })` (server-side with
  jsdom), and also strip external `href`s if you cannot allow network fetches.
- Server-side rendering: use a parser with entities disabled (Python `defusedxml`), CairoSVG's
  default safe mode (no `--unsafe`), resvg `--resources-dir` pointing to an empty directory, and
  time/size limits (billion-laughs and huge-path DoS). See `secure-code-review`.

## Converting and rasterizing

```bash
resvg in.svg out.png -w 1024                      # most accurate static renderer
rsvg-convert -w 1024 -o out.png in.svg            # librsvg; -f pdf for vector PDF
rsvg-convert -f pdf -o out.pdf in.svg
cairosvg in.svg -o out.pdf                        # Python; cairosvg.svg2png(url=..., write_to=...)
inkscape in.svg -o out.pdf                        # best for Inkscape-made files and PDF+LaTeX
```

Fonts must be installed where the converter runs (resvg: `--use-fonts-dir`, `--skip-system-fonts`
for reproducible CI). For browser-exact output (CSS, web fonts), render with a headless browser
(Playwright screenshot or `page.pdf`).

## Traps and fixes

| Symptom | Fix |
|---|---|
| SVG does not scale, or is cropped | Missing or wrong `viewBox`; fixed `width`/`height` overriding CSS |
| Gradient or clip from one inline SVG appears in another | Duplicate ids across the page; prefix ids |
| Gradient stroke on a straight line disappears | `objectBoundingBox` on zero-height bbox; `gradientUnits="userSpaceOnUse"` |
| Icon ignores CSS color | Hard-coded `fill`; use `currentColor`, or it is loaded via `<img>` |
| Text in wrong font or position elsewhere | Font missing or `dominant-baseline` unsupported; outline or use `dy` |
| Rotates around the wrong point | SVG rotates about the origin; `rotate(a cx cy)` or CSS `transform-box: fill-box` |
| Blurry 1 px lines | Align strokes to half units; `shape-rendering="crispEdges"` for axis-aligned lines |
| Renders in browser, broken in converter or tool | Unsupported feature (filters, masks, SVG 2 text, CSS vars); simplify or test with resvg |
| SVGO broke the file | Old SVGO removing `viewBox`/ids, or `cleanupIds` with external references; adjust config |
| XSS from an uploaded logo | Unsanitized inline SVG; sanitize, serve from another origin, use `<img>` |

Diagram design, captions and alt text: `technical-diagrams`. Explanatory figures:
`explaining-concepts`. HTML embedding rules: `html-authoring`. Editing by hand in a GUI:
`inkscape`. Animated explainers: `manim`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Every SVG has a `viewBox`, renders identically in each target renderer you ship to (checked by
  rasterizing), and scales without cropping.
- Ids are unique (prefixed) for inline use; icons use `currentColor`; meaningful images have a
  title or alt and decorative ones are hidden from assistive tech.
- Files are optimized (SVGO 4, viewBox and title kept) and untrusted SVG is sanitized or isolated.
