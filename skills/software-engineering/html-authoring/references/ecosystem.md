# HTML Authoring: ecosystem

Libraries and tools by domain. Follow the repo's existing stack first; defaults are FOSS unless marked (paid).
Front-end frameworks, state, and rendering strategy: `frontend-engineering`. Styling frameworks: `css-engineering`.

## Contents
- Templating engines
- Static site generators and content sites
- HTML-first interactivity and web components
- Component and UI libraries (markup-level)
- Email HTML
- Documentation sites
- Images and media pipelines
- Validation, linting, testing
- Security helpers

## Templating engines
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| JS/Node server templates | [Nunjucks](https://mozilla.github.io/nunjucks/) | Eta, Handlebars, Liquid (LiquidJS) | BSD-2; autoescape on by default; Eta is small and fast |
| Python | [Jinja](https://jinja.palletsprojects.com/) | Django templates | BSD-3; turn on `autoescape` (Flask does by default) |
| Go | `html/template` (stdlib) | [templ](https://templ.guide/) | Contextual autoescaping; templ is typed, MIT |
| Ruby / PHP / Java | ERB / [Twig](https://twig.symfony.com/) / [Thymeleaf](https://www.thymeleaf.org/) | Blade (Laravel), Slim | Escaped by default; avoid raw output helpers on user data |
| JSX without a framework runtime | JSX via Preact/Hono `jsx` | [Kita Html](https://github.com/kitajs/html) | Escapes children; check `dangerouslySetInnerHTML`-style escape hatches |

## Static site generators and content sites
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Content site with islands of JS | [Astro](https://astro.build/) | [Eleventy](https://www.11ty.dev/) | MIT; ships zero JS by default; Eleventy is template-agnostic and minimal |
| Very large sites, fast builds | [Hugo](https://gohugo.io/) | Zola (Rust) | Apache-2.0; single binary, Go templates |
| React-based content/app hybrid | Next.js static export | Gatsby (low activity) | MIT; heavier JS cost |
| CMS-backed content | Headless CMS + SSG ([Decap](https://decapcms.org/), Strapi) | WordPress | Decap is MIT and git-based |

## HTML-first interactivity and web components
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Server-driven partial updates via attributes | [htmx](https://htmx.org/) | Hotwire Turbo, Unpoly | BSD-2; keeps logic on the server; plays well with any backend |
| Sprinkles of client state in markup | [Alpine.js](https://alpinejs.dev/) | Stimulus, petite-vue | MIT; needs `unsafe-eval` unless using the CSP build |
| Reusable custom elements | [Lit](https://lit.dev/) | Plain Custom Elements, Stencil | BSD-3; small, standards-based; use Declarative Shadow DOM for SSR |

## Component and UI libraries (markup-level)
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Framework-agnostic web components | [Web Awesome](https://webawesome.com/) (Shoelace successor) | Adobe Spectrum Web Components, Microsoft Fluent UI web components | MIT core, some Pro parts (paid) |
| Government/public-sector patterns | [GOV.UK Frontend](https://frontend.design-system.service.gov.uk/) | USWDS, DSFR (France) | MIT; well-tested accessible markup patterns |
| Copy-paste accessible patterns | [ARIA APG patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) | Inclusive Components | W3C; reference markup for custom widgets |

React/Vue component libraries (shadcn/ui, Radix, MUI): `css-engineering` ecosystem.

## Email HTML
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Responsive email markup | [MJML](https://mjml.io/) | [React Email](https://react.email/), Maizzle (Tailwind) | MIT; compiles to table layout with inlined CSS |
| CSS inlining | [Juice](https://github.com/Automattic/juice) | Premailer | MIT; MJML/React Email do it already |
| Client rendering tests | Litmus (paid) | Email on Acid (paid), Mailpit for local capture | Real Outlook/Gmail renders differ widely |
| Support lookup | [Can I email](https://www.caniemail.com/) | — | Check every CSS property against target clients |

Rules: tables for layout, inline styles, `role="presentation"` on layout tables, `alt` on every image, no JS, no forms, keep under ~100 KB (Gmail clips).

## Documentation sites
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Docs from Markdown | [Starlight](https://starlight.astro.build/) (Astro) | Docusaurus, VitePress, MkDocs Material | MIT; search, i18n, accessible defaults |
| API reference from code | Language tool (TypeDoc, Sphinx, rustdoc) | Redocly/Scalar for OpenAPI | See `docs-as-code` |

## Images and media pipelines
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Build-time resize/convert (AVIF/WebP) | [sharp](https://sharp.pixelplumbing.com/) | Squoosh CLI (unmaintained), `@11ty/eleventy-img`, `astro:assets` | Apache-2.0; libvips, fast |
| Image CDN with on-the-fly `srcset` | Framework image component (`next/image`, Astro `Image`) | Cloudinary, imgix (paid) | Generates widths and `sizes` correctly |
| SVG optimization | [SVGO](https://github.com/svg/svgo) | — | MIT; keep `viewBox`, strip metadata |
| Video | `<video>` + HLS via hls.js | Mux, Cloudflare Stream (paid) | Self-host short clips; stream long ones |

## Validation, linting, testing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Conformance | Nu Html Checker (`vnu.jar`) | W3C online validator | MIT |
| Lint | html-validate | HTMLHint, `eslint-plugin-html`/framework lint rules | MIT |
| Accessibility automation | axe-core (`@axe-core/playwright`) | pa11y | See `web-accessibility` |
| Link checking | [lychee](https://github.com/lycheeverse/lychee) | linkinator | MIT/Apache-2.0; fast, CI action |

## Security helpers
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Sanitize user HTML | DOMPurify | sanitize-html (Node), Bleach is deprecated: use nh3 (Python) | Allow-list tags; never regex |
| CSP nonces in frameworks | Framework middleware (Next.js, Helmet for Express) | — | Generate a fresh nonce per response |

Poor fit: HTML itself is not a programming language; logic belongs in JS/TS (`typescript-engineering`) or the server.
