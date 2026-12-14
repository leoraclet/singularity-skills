# CSS Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [W3C CSS current work](https://www.w3.org/Style/CSS/current-work) — status of every CSS module.
- [CSSWG editor's drafts](https://drafts.csswg.org/) — latest spec text (cascade-6, color-5, etc.).
- [MDN CSS reference](https://developer.mozilla.org/en-US/docs/Web/CSS) — properties, selectors, compatibility.
- [Baseline](https://web.dev/baseline) — which features are widely or newly available.
- [Interop dashboard](https://wpt.fyi/interop) — yearly cross-browser focus areas and scores.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Lint | [Stylelint](https://stylelint.io/) + [stylelint-config-standard](https://github.com/stylelint/stylelint-config-standard) | MIT; errors, conventions, unknown properties |
| Transpile, prefix, minify, bundle | [Lightning CSS](https://lightningcss.dev/) | MPL-2.0; Rust, fast; used by Tailwind v4 and Vite option |
| Plugin pipeline | [PostCSS](https://postcss.org/) + [postcss-preset-env](https://github.com/csstools/postcss-plugins) | MIT / MIT-0; when the repo depends on PostCSS plugins |
| Browser targets | [Browserslist](https://browsersl.ist/) | MIT; one target list for every tool |
| Utility-first framework | [Tailwind CSS](https://tailwindcss.com/docs) | MIT; v4 configures in CSS (`@theme`) |
| Format | [Prettier](https://prettier.io/) | MIT |
| Feature support data | [web-features](https://github.com/web-platform-dx/web-features) | Apache-2.0; Baseline status per feature |
| Color picking and conversion | [OKLCH picker](https://oklch.com/) | Free (Evil Martians); shows gamut and fallbacks |
| Visual regression | [Playwright screenshots](https://playwright.dev/docs/test-snapshots) | Apache-2.0 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Inspect computed styles, layout, performance traces | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Official (Chrome DevTools), Apache-2.0; stdio |
| Screenshots across viewports | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; stdio |
| Version-specific Tailwind/framework docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |

No mature MCP server as of Nov 2026 for Stylelint or Lightning CSS; run them via shell.

## Learning (books, courses, guides)
- [web.dev Learn CSS](https://web.dev/learn/css) — free course: cascade, layout, color, animation.
- [Every Layout](https://every-layout.dev/) — intrinsic layout primitives (paid book, free articles).
- [Modern CSS Solutions](https://moderncss.dev/) — free articles replacing old hacks with modern CSS.
- *CSS: The Definitive Guide*, 5th ed. (Meyer, Weyl) — comprehensive reference.

## Quick references and cheat sheets
- [CSS-Tricks Flexbox guide](https://css-tricks.com/snippets/css/a-guide-to-flexbox/) and [Grid guide](https://css-tricks.com/snippets/css/complete-guide-grid/).
- [Specificity calculator (Polypane)](https://polypane.app/css-specificity-calculator/) — explains a selector's weight.
- [Can I use](https://caniuse.com/) — browser support per feature.

## Communities / where experts answer
- [CSSWG GitHub issues](https://github.com/w3c/csswg-drafts/issues) — spec discussions.
- [Stack Overflow `css` tag](https://stackoverflow.com/questions/tagged/css) — specific questions.
