# Frontend Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [MDN Web Docs](https://developer.mozilla.org/) — the reference for HTML, CSS, DOM, and web APIs.
- [web.dev: Core Web Vitals](https://web.dev/articles/vitals) — LCP, INP, CLS definitions, thresholds, and fixes.
- [web.dev: Optimize LCP](https://web.dev/articles/optimize-lcp) and [Optimize INP](https://web.dev/articles/optimize-inp) — LCP subpart targets, INP phases and fixes.
- [React Compiler v1.0 announcement](https://react.dev/blog/2025/10/07/react-compiler-1) — automatic memoization, guidance on `useMemo`/`useCallback`, lint preset.
- [MDN: Scheduler.yield()](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/yield) — yielding to the main thread; check browser support.
- [React docs](https://react.dev/) — especially "You Might Not Need an Effect" and state structure guides.
- [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) and [HTML5 Security](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html) cheat sheets — dangerous sinks, sanitizing, no session tokens in `localStorage`.
- [Vue](https://vuejs.org/guide/), [Svelte](https://svelte.dev/docs), [Angular](https://angular.dev/) — framework idioms per repo.
- [Baseline (web-platform-dx)](https://web.dev/baseline) — which platform features are safe to use across browsers.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Server-state cache | [TanStack Query](https://tanstack.com/query/latest), [SWR](https://swr.vercel.app/) | MIT |
| Forms | [React Hook Form](https://react-hook-form.com/) | MIT; pair with a shared schema ([Zod](https://zod.dev/), MIT) |
| Small global store | [Zustand](https://github.com/pmndrs/zustand), [Pinia](https://pinia.vuejs.org/) | MIT |
| List virtualization | [TanStack Virtual](https://tanstack.com/virtual/latest) | MIT |
| Component tests | [Testing Library](https://testing-library.com/) | MIT; query by role/label |
| HTTP-level mocking | [MSW](https://mswjs.io/) | MIT; same mocks in tests and dev |
| E2E tests | [Playwright](https://playwright.dev/) | Apache-2.0; auto-waiting web-first assertions |
| Unit test runner | [Vitest](https://vitest.dev/) | MIT; Vite-native |
| Lab performance | [Lighthouse](https://developer.chrome.com/docs/lighthouse), [WebPageTest](https://www.webpagetest.org/) | Apache-2.0 / free tier |
| Field (RUM) vitals | [web-vitals](https://github.com/GoogleChrome/web-vitals), [CrUX](https://developer.chrome.com/docs/crux) | Apache-2.0 / free dataset |
| Bundle analysis | [rollup-plugin-visualizer](https://github.com/btd/rollup-plugin-visualizer) (works in Vite), [source-map-explorer](https://github.com/danvk/source-map-explorer) | MIT; source-map-explorer stable, low activity |
| Islands / content sites | [Astro](https://docs.astro.build/) | MIT |
| Component workshop and visual tests | [Storybook](https://storybook.js.org/docs) | MIT; Chromatic visual testing is paid |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive the app, E2E and accessibility checks | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; accessibility-tree based; stdio |
| Performance traces, console, network | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Official (Chrome DevTools), Apache-2.0; records traces, reads LCP/CLS insights |
| Component stories and docs | [Storybook MCP](https://storybook.js.org/docs/ai/mcp/overview) | Official (Storybook), MIT; addon, in the main repo since v10.6 |
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; still check the version it returns |

## Learning (books, courses, guides)
- [web.dev Learn](https://web.dev/learn) — free courses on performance, CSS, forms, images.
- [Chrome DevTools Performance panel](https://developer.chrome.com/docs/devtools/performance) — finding long tasks behind poor INP.
- [Testing Library guiding principles](https://testing-library.com/docs/guiding-principles) — test like a user.

## Quick references and cheat sheets
- [Can I use](https://caniuse.com/) — browser support per feature.
- [Bundlephobia](https://bundlephobia.com/) — size cost of an npm package before adding it.
