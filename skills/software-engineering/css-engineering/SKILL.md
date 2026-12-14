---
name: css-engineering
description: Modern, maintainable CSS — cascade layers and specificity control, custom properties and design tokens, container queries, the :has() selector, native nesting, logical properties, Grid and Flexbox layout, oklch and color-mix color, view transitions and animations with prefers-reduced-motion, architecture choices (Tailwind utility-first vs CSS Modules vs BEM), Stylelint, Lightning CSS or PostCSS builds, and Baseline browser-support checks. Use when writing, reviewing, or refactoring stylesheets, fixing specificity wars or layout bugs, setting up CSS tooling or a styling architecture, building responsive components, theming or dark mode, or deciding whether a CSS feature is safe to ship. Mots-clés FR — feuilles de style CSS, mise en page, grille CSS, flexbox, design responsive, thème sombre, mode sombre, spécificité CSS, animations, variables CSS, architecture CSS, compatibilité navigateurs, intégration web
license: MIT
---

# CSS Engineering

Follow the repo's existing styling approach (Tailwind, CSS Modules, Sass, CSS-in-JS) first; for
new projects use the defaults below. Markup: `html-authoring`; contrast, focus, motion rules:
`web-accessibility`; components, bundles, Core Web Vitals: `frontend-engineering`.

## Setup and browser support

```bash
npm i -D stylelint stylelint-config-standard lightningcss-cli   # or tailwindcss @tailwindcss/vite
npx stylelint "src/**/*.css" --fix
npx lightningcss --minify --bundle --targets ">= 0.25%" src/app.css -o dist/app.css
npx browserslist                                                # show the resolved targets
```

- One `browserslist` (or Baseline target such as "baseline widely available") drives
  transpiling/prefixing: Lightning CSS (default; fast, does nesting, prefixes, color fallbacks)
  or PostCSS + `postcss-preset-env`/Autoprefixer when the repo already uses PostCSS.
  Tailwind v4 bundles Lightning CSS. No hand-written vendor prefixes.
- Before using a feature, check its **Baseline** status (web.dev/baseline, MDN header, `web-features`
  package). Widely available (safe): `@layer`, `:has()`, nesting, size container queries,
  `oklch`/`color-mix`, subgrid, logical properties, `light-dark()`, `text-wrap: balance`.
  Newly available (fallback or `@supports`): same-document view transitions, `@scope`,
  style container queries, `@starting-style`, `@property`, relative colors, scroll-driven
  animations. Not Baseline as of Nov 2026: anchor positioning, cross-document view transitions,
  `interpolate-size`, `if()`, customizable `select`: progressive enhancement only.

## Cascade and specificity

```css
@layer reset, base, tokens, components, utilities, overrides;   /* later layer wins */
@import url("vendor.css") layer(base);
@layer components { .card { padding: var(--space-3); } }
```

- Layer order beats specificity: put third-party CSS in an early layer instead of fighting it.
  Unlayered styles beat all layers (keep them rare). `!important` inverts layer order: avoid.
- Keep specificity flat: single classes; `:where()` for zero-specificity defaults, `:is()`
  takes its most specific argument. No IDs in selectors, no `.a .b .c .d` chains.
- Nesting: max ~3 levels; `&` for compound selectors (`&:hover`, `&.is-active`).

## Tokens, theming, color

- Custom properties for tokens (`--color-surface`, `--space-2`); components consume semantic
  tokens, not raw values. `@property` when a token must animate or needs a type.
- Colors in `oklch()` (perceptually uniform: change L for shades, keep hue); `color-mix(in oklch, …)`
  for tints; `color-scheme: light dark` + `light-dark()` or a `[data-theme]` swap for dark mode.
  Re-check contrast for every theme (`web-accessibility` numbers).

## Layout

| Need | Use |
|---|---|
| 2-D page/component layout | Grid: `grid-template-areas`, `repeat(auto-fit, minmax(16rem, 1fr))`, `subgrid` to align nested cards |
| 1-D row/column, wrapping toolbars | Flexbox with `gap` (never margins for gutters) |
| Component adapts to its slot | `container-type: inline-size` + `@container (width > 30rem)`; `cqi` units |
| Page-level breakpoints, user prefs | `@media (width >= 48rem)` range syntax, `prefers-color-scheme`, `prefers-reduced-motion` |
| Parent styles from children / state | `:has()` (e.g. `.field:has(:user-invalid)`, `form:has(:checked)`) |
| RTL and vertical writing | Logical properties: `margin-inline`, `padding-block`, `inset-inline-start`, `inline-size` |
| Fluid type and spacing | `clamp(1rem, 0.9rem + 0.5vi, 1.25rem)`; keep a rem term so zoom works |
| Media ratio | `aspect-ratio` + `object-fit` |

## Correctness traps

| Trap | Fix |
|---|---|
| `100vh` on mobile hides content under browser UI | `100dvh` (or `svh`/`lvh` deliberately) |
| `outline: none` on focus | Restyle with `:focus-visible`; never remove |
| `z-index` arms race | Fewer stacking contexts; `isolation: isolate` on components; a small z-index token scale; `popover`/`dialog` top layer for overlays |
| Fixed `px` font sizes | `rem` for type; user zoom and settings must scale it |
| Animating `width`, `top`, `box-shadow` (layout/paint each frame) | Animate `transform` and `opacity`; `will-change` only briefly |
| Motion for everyone | Wrap non-essential motion in `@media (prefers-reduced-motion: no-preference)` |
| Overflow from long words/URLs | `overflow-wrap: anywhere`; `min-width: 0` on flex/grid children |
| Hiding content with `display:none` that should be read | Visually-hidden utility class (clip pattern) |
| Unsupported feature breaks the page | `@supports (selector(:has(a)))` / feature queries; layered fallbacks first |
| Huge unused CSS | Tailwind's source scanning / CSS Modules per component; measure with DevTools Coverage |

## Motion and view transitions

- CSS transitions/animations for UI state; `@starting-style` + `transition-behavior: allow-discrete`
  animate `display`/popover entry. Durations 150-300 ms for UI; respect reduced motion.
- Same-document: `document.startViewTransition(update)` with `view-transition-name` on morphing
  elements (names unique per page). Cross-document: `@view-transition { navigation: auto; }`
  (not Baseline: harmless where unsupported). Animation libraries: see ecosystem.

## Architecture (pick one per codebase)

| Approach | Choose when | Watch out |
|---|---|---|
| Utility-first (Tailwind v4, config in CSS via `@theme`) | Component frameworks, fast iteration, design tokens enforced | Long class lists: extract components, not `@apply` everywhere; `prettier-plugin-tailwindcss` sorts classes |
| CSS Modules (`.module.css`) | React/Vue apps wanting scoped plain CSS | Global tokens still via custom properties; `composes` sparingly |
| BEM (`block__elem--mod`) + layers | Server-rendered/multi-framework sites, no build scoping | Naming discipline; pair with `@layer` |
| `@scope` | Proximity-scoped styles without a build step | Newly available: check targets |

CSS-in-JS with runtime injection (styled-components, Emotion) costs render time and is a poor fit
for React Server Components: prefer zero-runtime options (vanilla-extract, Panda, StyleX, Linaria) or the above.

## Testing

Stylelint in CI (`stylelint-config-standard`, plus `stylelint-config-recess-order` or
similar for property order if wanted); visual regression (Playwright `toHaveScreenshot`) on
key components in light/dark and at narrow/wide widths; check 200% zoom and forced-colors mode.

Frameworks, component libraries, animation, icons, fonts, charts, and preprocessors by domain: [references/ecosystem.md](references/ecosystem.md).

For design tokens in DTCG format and design-system structure, see `ux-ui-design`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Stylelint passes in CI; the build transpiles to the declared browserslist/Baseline target;
every newly-available or non-Baseline feature has a fallback or `@supports` guard; no
`!important` outside a utilities/overrides layer; layouts hold at 320 px width and 200% zoom;
dark mode and reduced-motion are checked; visual regression tests pass.
