---
name: frontend-engineering
description: Building maintainable, fast web frontends — component design, choosing where state lives (server cache, URL, local, global), data fetching and caching, forms, rendering strategies (SSR, SSG, SPA, islands), Core Web Vitals and bundle size, error and loading states, and testing with Testing Library and Playwright. Use when building or reviewing React, Vue, Svelte, Angular, or similar frontend code, deciding on state management or rendering strategy, fixing slow pages or janky interactions, or setting up frontend tests. Mots-clés FR — développement front-end, interface web, composants, gestion d'état, rendu côté serveur, performances web, application monopage, formulaires, tests front-end, React, Vue, page lente, chargement des données
license: MIT
---

# Frontend Engineering

Framework-neutral rules; follow the repo's framework idioms. Accessibility: `web-accessibility`.
SEO and Core Web Vitals for search: `seo-optimization`.
Security: never pass untrusted strings to HTML sinks (`innerHTML`, `dangerouslySetInnerHTML`,
`v-html`) without a sanitizer (DOMPurify); set a strict CSP; keep auth tokens out of
`localStorage` (HttpOnly cookies): `secure-code-review`.

## 1. Where state lives (most frontend bugs are state in the wrong place)

| State | Home |
|---|---|
| Server data (lists, records) | A server-cache library (TanStack Query, SWR, RTK Query, Apollo) or framework loaders. Not copied into global state |
| Shareable UI state (filters, tab, page) | The **URL** (query params): back button, reload, and sharing work |
| Form input | The form (native form + library like React Hook Form / framework forms); validate with the same schema as the server |
| Local UI (open, hover) | Component state |
| Truly global client state (auth user, theme) | Context / small store (Zustand, Pinia, signals). Keep it small |

Derive values instead of syncing copies (no `useEffect` to mirror props into state).
React: with React Compiler (1.0 stable, React 17+) enabled, don't add new `useMemo`/`useCallback`
by hand except as effect-dependency escape hatches, and don't strip existing ones untested;
enable `eslint-plugin-react-hooks` `recommended` (it includes the compiler-based rules).

## 2. Components

- Small, single-purpose; props in, events out. Separate data-fetching containers from presentational pieces when it helps testing.
- Every async view handles **loading, empty, error, and success** states explicitly.
- Lists: stable keys (IDs, never index for reorderable lists). Virtualize long lists (TanStack Virtual).
- Use the design system / component library already in the repo before writing a new widget.

## 3. Rendering strategy

SSG for content that rarely changes; SSR (or streaming SSR / server components) for
SEO + personalized data; SPA for app-like screens behind login; islands (Astro) for mostly
static pages with a few interactive parts. Hydration costs JavaScript: ship less of it.

## 4. Performance (measure, then fix)

- Core Web Vitals at the 75th percentile of real users: **LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1**.
  Lab: Lighthouse, WebPageTest; field: CrUX or a RUM library (`web-vitals`).
- LCP: split it into subparts (TTFB ~40%, resource load delay <10%, load duration ~40%, render
  delay <10%) and fix the biggest. The LCP resource must be discoverable in the initial HTML (not
  injected by JS or a CSS background); `fetchpriority="high"` on that one image only; modern
  formats (AVIF/WebP), responsive `srcset`; never lazy-load it; fast TTFB (CDN, few redirects,
  no cache-busting query params).
- INP = input delay + processing + presentation delay. In handlers do the visual update first,
  then yield (`scheduler.yield()` where supported: Chromium, Firefox 142+, not Safari; feature-detect
  and fall back to `setTimeout`) before analytics/saves. Avoid layout thrashing (write styles then
  read layout in one task), shrink the DOM, `content-visibility: auto` for off-screen sections,
  avoid re-rendering large trees on input (move state down, transitions).
- CLS: width/height or `aspect-ratio` on media, reserved space for ads/embeds, `font-display` with metric-compatible fallbacks.
- Bundle: route-level code splitting, analyze (`vite-bundle-visualizer`, `source-map-explorer`),
  drop heavy deps for platform features (`Intl` instead of moment).

## 5. Testing

- Components: Testing Library, query by role/label like a user (`getByRole('button', {name: 'Save'})`); no testing implementation details.
- Network: mock at the HTTP layer (MSW), not by mocking fetch internals.
- E2E: Playwright for critical flows, with web-first assertions (auto-waiting), no fixed sleeps.
- Visual regression only for stable, high-value screens.

For research, flows, design systems, tokens, and usability testing before code, see `ux-ui-design`.

Multilingual apps (Intl APIs, message formats, RTL with logical CSS, locale negotiation): see `software-internationalization`.

Turning speed and form fixes into measured conversion gains: `conversion-optimization`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each async view has all four states, state lives in the home above, Core Web Vitals meet the
thresholds at p75 in field data (CrUX/RUM; lab only when no field data, said so), and critical flows have Playwright tests passing in CI.
