# HTML Authoring: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [HTML Living Standard (WHATWG)](https://html.spec.whatwg.org/multipage/) — the normative spec; the "for web developers" edition is lighter.
- [HTML: developer edition](https://html.spec.whatwg.org/dev/) — spec without implementer details.
- [MDN HTML reference](https://developer.mozilla.org/en-US/docs/Web/HTML) — elements, attributes, compatibility tables.
- [MDN Content Security Policy guide](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) — directives, nonces, strict CSP.
- [Baseline](https://web.dev/baseline) — cross-browser support status per feature.
- [The Open Graph protocol](https://ogp.me/) — social-card metadata properties.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Spec conformance check | [Nu Html Checker](https://validator.w3.org/nu/) ([vnu.jar / source](https://github.com/validator/validator)) | MIT; the W3C/WHATWG validator, runs offline in CI |
| Rule-based HTML lint | [html-validate](https://html-validate.org/) | MIT; fast, configurable, works on templates and frameworks |
| Formatting | [Prettier](https://prettier.io/) | MIT |
| CSP authoring check | [CSP Evaluator](https://csp-evaluator.withgoogle.com/) | Free (Google); flags bypassable policies |
| Security headers scan | [MDN HTTP Observatory](https://developer.mozilla.org/en-US/observatory) | Free; CSP, HSTS, framing headers |
| HTML sanitizing | [DOMPurify](https://github.com/cure53/DOMPurify) | Apache-2.0 / MPL-2.0; when user HTML must be rendered |
| Feature support data | [web-features](https://github.com/web-platform-dx/web-features) | Apache-2.0; Baseline status as an npm package |
| Email client support | [Can I email](https://www.caniemail.com/) | Free; HTML/CSS support per email client |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Inspect rendered DOM, console, network, Lighthouse-style audits | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Official (Chrome DevTools), Apache-2.0; stdio |
| Drive pages, read the accessibility tree | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; stdio |
| Version-specific framework/library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |

No mature MCP server as of Nov 2026 for the Nu Html Checker or html-validate; run them via shell.

## Learning (books, courses, guides)
- [web.dev Learn HTML](https://web.dev/learn/html) — free course: semantics, forms, images, metadata.
- [web.dev Learn Forms](https://web.dev/learn/forms) — validation, autocomplete, UX.
- [OWASP XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) — output encoding by context.
- [OWASP CSP Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) — strict, nonce-based policies.

## Quick references and cheat sheets
- [MDN responsive images](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images) — srcset, sizes, picture.
- [MDN autocomplete values](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/autocomplete) — tokens for form fields.
- [Can I use](https://caniuse.com/) — browser support per feature.

## Communities / where experts answer
- [WHATWG HTML issues](https://github.com/whatwg/html/issues) — spec questions and proposals.
- [Stack Overflow `html` tag](https://stackoverflow.com/questions/tagged/html) — specific questions.
