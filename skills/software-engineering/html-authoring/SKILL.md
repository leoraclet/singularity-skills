---
name: html-authoring
description: Writing correct, semantic, secure HTML to the WHATWG HTML Living Standard — document skeleton and metadata (charset, viewport, title, Open Graph), sectioning and element choice, forms with native constraint validation, responsive images (srcset, sizes, picture, lazy loading), native dialog, popover, and details widgets, and security (Content-Security-Policy, sandboxed iframes, rel noopener, Trusted Types), checked with the Nu Html Checker and html-validate. Use when writing or reviewing HTML pages, templates, or component markup, building forms or embeds, choosing between native elements and custom widgets, adding page metadata or social cards, or hardening markup against XSS. Mots-clés FR — écriture HTML, balises sémantiques, intégration web, formulaires HTML, balises meta, SEO, images responsives, sécurité XSS, validation HTML, accessibilité, page web, modèle de page
license: MIT
---

# HTML Authoring

Follow the repo's existing templating, framework, and lint setup first. Accessibility depth:
`web-accessibility`; ranking, structured data, canonical URLs: `seo-optimization`; styling:
`css-engineering`; state, rendering strategy, Core Web Vitals: `frontend-engineering`.

## Standard and tooling

HTML is the WHATWG **Living Standard** (no version numbers; "HTML5" is a marketing name).
Check a feature's support with **Baseline** (web.dev/baseline, or the `web-features` npm
package) before relying on it: "Widely available" = safe everywhere; "Newly available" = needs a
fallback for older browsers in your support matrix.

```bash
npx html-validate "src/**/*.html"                     # fast rule-based lint, CI-friendly
java -jar vnu.jar --skip-non-html --errors-only dist/  # Nu Html Checker (spec conformance)
npx prettier --check "**/*.html"                       # formatting
```

Validate the **rendered output** (`dist/`, SSR HTML), not only source templates.

## Document skeleton

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">                                        <!-- first 1024 bytes -->
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Specific page title – Site</title>
  <meta name="description" content="One-sentence summary for result snippets.">
  <link rel="canonical" href="https://example.com/page">
  <meta property="og:title" content="…"><meta property="og:image" content="https://…/1200x630.png">
  <meta property="og:url" content="https://example.com/page"><meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/app.css">
  <script type="module" src="/app.js"></script>               <!-- modules are deferred -->
</head>
```

- No `user-scalable=no` / `maximum-scale=1` (blocks zoom). Open Graph URLs must be absolute.
- Classic scripts: `defer` (ordered, after parse) or `async` (independent, e.g. analytics).
- `preload` only the LCP image/critical font; `fetchpriority="high"` on the hero image.

## Element choice (structure carries meaning)

| Need | Use | Not |
|---|---|---|
| Action | `<button type="button">` | `<a href="#">`, `<div onclick>` |
| Navigation | `<a href="/path">` | `<button>` with `location=` |
| Page regions | `<header> <nav> <main> <aside> <footer>`, one `<main>` | `<div id="header">` |
| Self-contained item (post, card) | `<article>` with its own heading | `<section>` without a heading |
| Disclosure / accordion | `<details><summary>`; `name="g"` groups exclusive ones | JS toggles |
| Modal | `<dialog>` + `showModal()`; `<form method="dialog">` closes it | `div` overlay |
| Non-modal overlay (menu, tooltip-ish) | `popover` attribute + `popovertarget` | z-index hacks + click-outside JS |
| Tabular data | `<table>` + `<caption>`, `<th scope>` | grid of `div`s |
| Dates, numbers, quotes | `<time datetime>`, `<data value>`, `<blockquote cite>` | bare text |

Headings form an outline (`h1`→`h2`→…, no skipped levels for styling). Inline `<svg>` icons
need `aria-hidden="true"` when decorative. SVG authoring, `currentColor` icons, SVGO, and
sanitizing uploaded SVG: `svg-vector-graphics`.

## Forms

- Every control: `<label for>` (or wrapping label), `name`, the right `type` (`email`, `tel`,
  `url`, `number`, `date`) and `autocomplete` token; `inputmode` for keyboard hints.
- Native validation first: `required`, `minlength`, `pattern`, `min/max/step`; style with
  `:user-invalid` (after interaction) rather than `:invalid` (on load). Custom messages via
  `setCustomValidity()`. **Always re-validate on the server**: client checks are UX only.
- `<button>` defaults to `type="submit"` inside a form: set `type="button"` for other actions.
- Group radios/checkboxes in `<fieldset><legend>`. Use `<form>` + `submit` event, not click handlers
  on buttons (Enter key, password managers, and progressive enhancement work).

## Images and media

```html
<img src="hero-800.avif" srcset="hero-400.avif 400w, hero-800.avif 800w, hero-1600.avif 1600w"
     sizes="(min-width: 60rem) 50vw, 100vw" width="1600" height="900" alt="…" fetchpriority="high">
<picture><source type="image/avif" srcset="a.avif"><source type="image/webp" srcset="a.webp">
  <img src="a.jpg" width="800" height="600" alt="…" loading="lazy" decoding="async"></picture>
```

- Always `width`/`height` (prevents CLS); `loading="lazy"` only below the fold, never on the LCP image.
- `<picture>` + `media` for art direction; `type` for format fallback; `srcset` + `sizes` for resolution.
- `<video>`: `playsinline`, `muted` for autoplay, `preload="none"` or `metadata`, `<track kind="captions">`.

## Security traps

| Trap | Fix |
|---|---|
| Injecting user strings with `innerHTML` / template "raw" filters | Auto-escaping templates; `textContent`; sanitize with DOMPurify if HTML is required |
| No CSP | `Content-Security-Policy` header: nonce- or hash-based `script-src` + `'strict-dynamic'`, `object-src 'none'`, `base-uri 'none'`; roll out with `-Report-Only` first |
| Inline `onclick=` / `javascript:` URLs | `addEventListener`; blocked by a strict CSP anyway |
| Third-party embed with full privileges | `<iframe sandbox="allow-scripts">` (add tokens minimally; never `allow-scripts allow-same-origin` together for same-origin content), `allow=` for features, `referrerpolicy` |
| `target="_blank"` to untrusted sites | Modern browsers imply `noopener`; still add `rel="noopener noreferrer"` for old engines and user-generated links (`ugc`, `nofollow`) |
| Clickjacking | `frame-ancestors 'none'` (CSP) or `X-Frame-Options: DENY` |
| Mixed content, missing SRI on CDN scripts | HTTPS everywhere; `integrity` + `crossorigin` on third-party `<script>`/`<link>` |
| DOM XSS sinks in large apps | `require-trusted-types-for 'script'` (Trusted Types; Baseline newly available 2026, tinyfill for older browsers) |
| Secrets or internal URLs in HTML comments / `data-*` | Strip in the build; HTML is public |

Deeper review: `secure-code-review`.

## Email HTML

Different platform: table layouts, inline styles, no JS, limited CSS; build with MJML or React
Email and test in real clients. See [references/ecosystem.md](references/ecosystem.md).

Templating, static site generators, UI libraries, email, and docs tools by domain: [references/ecosystem.md](references/ecosystem.md).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The rendered HTML passes the Nu Html Checker with zero errors and html-validate in CI; every
page has `lang`, charset, viewport, a unique `<title>` and description; every form control has
a label and server-side validation; images have dimensions and `alt`; a CSP is deployed (at
least Report-Only) and embeds are sandboxed; an axe run (see `web-accessibility`) is clean.
