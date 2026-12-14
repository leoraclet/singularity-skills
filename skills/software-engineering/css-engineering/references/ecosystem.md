# CSS Engineering: ecosystem

Libraries and tools by domain. Follow the repo's existing stack first; defaults are FOSS unless marked (paid).

## Contents
- CSS frameworks and token libraries
- Component libraries and design systems
- Zero-runtime CSS-in-JS and type-safe styling
- Preprocessors and postprocessors
- Animation and motion
- Icons
- Fonts and typography
- Charts and data-visualization styling
- Design tokens and design-tool handoff
- Linting, testing, debugging

## CSS frameworks and token libraries
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Utility-first styling | [Tailwind CSS](https://tailwindcss.com/) v4 | UnoCSS | MIT; v4 is CSS-first config (`@theme`), Lightning CSS inside |
| Design tokens as custom properties, no framework | [Open Props](https://open-props.style/) | — | MIT; import only the props you use |
| Classless / semantic-HTML styling | [Pico CSS](https://picocss.com/) | Simple.css, Water.css | MIT; good for prototypes, docs, internal tools |
| Classic component framework | [Bootstrap](https://getbootstrap.com/) 5 | Bulma, Foundation (low activity) | MIT; Sass sources, large ecosystem |
| Tailwind component classes | [daisyUI](https://daisyui.com/) | Flowbite | MIT; semantic class names over Tailwind |

## Component libraries and design systems
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| React, own the code, Tailwind | [shadcn/ui](https://ui.shadcn.com/) | — | MIT; copies components into the repo; built on Radix or Base UI |
| Headless accessible primitives (React) | [Radix Primitives](https://www.radix-ui.com/primitives) | [Base UI](https://base-ui.com/), React Aria (Adobe), Headless UI, Ariakit | MIT/Apache-2.0; behavior + ARIA, you supply styles |
| Full React design system | [MUI](https://mui.com/) | Mantine, Chakra UI, Ant Design, Fluent UI | MIT core; MUI X advanced parts (paid) |
| Vue | [Vuetify](https://vuetifyjs.com/) | PrimeVue, Nuxt UI, Reka UI (headless) | MIT |
| Svelte | [shadcn-svelte](https://www.shadcn-svelte.com/) | Bits UI (headless), Skeleton | MIT |
| Angular | [Angular Material + CDK](https://material.angular.dev/) | PrimeNG, Spartan (shadcn-style) | MIT |
| Framework-agnostic | Web Awesome | Spectrum Web Components | See `html-authoring` ecosystem |

## Zero-runtime CSS-in-JS and type-safe styling
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Typed styles extracted at build | [vanilla-extract](https://vanilla-extract.style/) | Panda CSS, StyleX (Meta), Linaria | MIT; works with React Server Components |
| Variant APIs for class strings | [cva](https://cva.style/) + [tailwind-merge](https://github.com/dcastil/tailwind-merge) | tailwind-variants | Apache-2.0 / MIT; shadcn/ui pattern |
| Runtime CSS-in-JS (existing code) | Keep Emotion/styled-components | Migrate to the above | styled-components is in maintenance mode |

## Preprocessors and postprocessors
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Transpile/prefix/minify | [Lightning CSS](https://lightningcss.dev/) | PostCSS + postcss-preset-env + Autoprefixer, cssnano | MPL-2.0 |
| Preprocessor (legacy or Sass-based frameworks) | [Dart Sass](https://sass-lang.com/) | Less (low activity) | MIT; use `@use`, not deprecated `@import`; native nesting and custom properties replace much of it |
| Remove unused CSS (non-Tailwind) | [PurgeCSS](https://purgecss.com/) | — | MIT; safelist dynamic classes |

## Animation and motion
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| UI transitions | Native CSS transitions, `@starting-style`, View Transitions API | — | No dependency; respect `prefers-reduced-motion` |
| React/JS component animation, gestures, layout | [Motion](https://motion.dev/) (formerly Framer Motion) | React Spring, AutoAnimate | MIT; `useReducedMotion` hook |
| Timelines, scroll-triggered, SVG morph | [GSAP](https://gsap.com/) | Anime.js | Free incl. plugins since 2025 under GSAP's own license (not OSI); check terms |
| Designer-made vector animation | [Lottie](https://airbnb.io/lottie/) (lottie-web / dotLottie) | Rive | MIT; large JSON, lazy-load |

## Icons
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| General UI icon set | [Lucide](https://lucide.dev/) | Heroicons, Phosphor, Tabler, Material Symbols | ISC; tree-shakable components |
| Any icon set, one API | [Iconify](https://iconify.design/) | unplugin-icons | MIT; check each set's license |
| Delivery | Inline SVG or SVG sprite with `currentColor` | Icon fonts (avoid: a11y and rendering issues) | Decorative icons `aria-hidden="true"` |

## Fonts and typography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Self-hosted open fonts | [Fontsource](https://fontsource.org/) | Google Fonts download | OFL fonts as npm packages; self-host for privacy (GDPR) and speed |
| Size and subset | WOFF2 + `unicode-range`, variable fonts | glyphhanger, pyftsubset (fonttools) | Fewer files, less CLS |
| Fallback metrics to cut CLS | `size-adjust`/`ascent-override` on a local fallback | Fontaine, `next/font` (automatic) | Use `font-display: swap` or `optional` |
| System font stack | [Modern Font Stacks](https://modernfontstacks.com/) | — | CC0; zero download |

## Charts and data-visualization styling
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Theme charts with CSS variables | Library that reads CSS custom properties (Recharts via shadcn/ui charts, Observable Plot) | ECharts (themes), Chart.js (JS config) | Map series colors to tokens; check dark mode and contrast |
| Low-level, fully styleable SVG | [D3](https://d3js.org/) | visx | ISC; style with classes, not inline attrs |
| Pure-CSS small charts | [Charts.css](https://chartscss.org/) | — | MIT; tables styled as charts, accessible by default |

## Design tokens and design-tool handoff
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Token build to CSS/iOS/Android | [Style Dictionary](https://styledictionary.com/) | Terrazzo (DTCG format) | Apache-2.0; supports the W3C DTCG token format |
| Figma variables to code | Tokens Studio, Figma Dev Mode (paid) | Figma REST API export | Keep tokens in git as source of truth |

## Linting, testing, debugging
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Lint | Stylelint + stylelint-config-standard | Biome (CSS lint/format, fewer rules) | MIT |
| Class order (Tailwind) | prettier-plugin-tailwindcss | eslint-plugin-better-tailwindcss | MIT |
| Visual regression | Playwright `toHaveScreenshot` | Chromatic (paid), BackstopJS, Percy (paid) | Fix fonts and animations for stable diffs |
| Debug layout | Browser DevTools grid/flex/container overlays | Polypane (paid) | Firefox has the best grid inspector |
