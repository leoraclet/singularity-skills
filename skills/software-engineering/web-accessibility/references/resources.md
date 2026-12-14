# Web Accessibility: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) — the normative success criteria.
- [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) — intent and examples per criterion; cite these in findings.
- [How to Meet WCAG (Quick Reference)](https://www.w3.org/WAI/WCAG22/quickref/) — filterable checklist with techniques.
- [ARIA Authoring Practices Guide (APG)](https://www.w3.org/WAI/ARIA/apg/) — keyboard models and patterns for custom widgets.
- [WAI-ARIA 1.2](https://www.w3.org/TR/wai-aria-1.2/) — roles, states, properties.
- [EN 301 549 (ETSI standards search)](https://www.etsi.org/standards/get-standards) — free download; search "301 549"; harmonized EU standard behind the European Accessibility Act.
- [European Accessibility Act (Directive (EU) 2019/882)](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — scope, exemptions, transition periods; applies since 28 June 2025.
- [European Commission: EU accessibility standards](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation) — which EN 301 549 version is harmonised (cited in the Official Journal).
- [RGAA (DINUM)](https://accessibilite.numerique.gouv.fr/) — French accessibility reference framework, test methodology, and accessibility statement model.
- [ADA Title II web rule (ADA.gov)](https://www.ada.gov/resources/2024-03-08-web-rule/) — WCAG 2.1 AA for state and local governments; compliance dates extended by the [April 2026 interim final rule](https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web).
- [Section 508 (GSA)](https://www.section508.gov/) — US federal requirements and testing guidance.
- [W3C ACT rules](https://www.w3.org/WAI/standards-guidelines/act/rules/) — test rules that automated tools (axe-core) implement, mapped to WCAG criteria.
- [MDN Accessibility](https://developer.mozilla.org/en-US/docs/Web/Accessibility) — per-element semantics and ARIA reference.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Automated checks in tests | [axe-core](https://github.com/dequelabs/axe-core) (+ `@axe-core/playwright`, jest-axe) | MPL-2.0; low false positives |
| Browser extension audit | [axe DevTools](https://www.deque.com/axe/devtools/) / [WAVE](https://wave.webaim.org/) | Free tiers; axe Pro paid |
| Page audits | [Lighthouse](https://developer.chrome.com/docs/lighthouse/) | Apache-2.0; uses axe rules |
| CI crawling | [pa11y](https://pa11y.org/) | LGPL-3.0 |
| Editor lint (React) | [eslint-plugin-jsx-a11y](https://github.com/jsx-eslint/eslint-plugin-jsx-a11y) | MIT |
| Contrast | [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) / [Colour Contrast Analyser](https://www.tpgi.com/color-contrast-checker/) | Free |
| Screen reader (Windows) | [NVDA](https://www.nvaccess.org/) | GPL-2.0, free; JAWS is the paid alternative (paid) |
| Screen readers (other) | VoiceOver (Apple), TalkBack (Android), [Orca](https://orca.gnome.org/) (Linux) | Built-in / free |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Inspect the accessibility tree, keyboard flows | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; snapshot shows roles and names; pair with axe-core in tests; stdio |
| Automated WCAG scan and fixes | [axe MCP Server](https://www.deque.com/axe/mcp-server/) | Official (Deque), proprietary (paid); axe-core rules |

No MCP server replaces a manual screen reader pass (NVDA, VoiceOver).

## Learning (books, courses, guides)
- [W3C WAI tutorials](https://www.w3.org/WAI/tutorials/) — forms, images, tables, menus, carousels.
- [web.dev Learn Accessibility](https://web.dev/learn/accessibility) — free structured course.
- [WebAIM articles](https://webaim.org/articles/) — screen reader testing, keyboard, forms.
- [The A11Y Project checklist](https://www.a11yproject.com/checklist/) — WCAG-mapped practical checklist.
- *Inclusive Components* (Heydon Pickering) — accessible patterns for common widgets.

## Quick references and cheat sheets
- [WebAIM WCAG 2 checklist](https://webaim.org/standards/wcag/checklist) — plain-language criterion summaries.
- [Deque screen reader keyboard shortcuts](https://dequeuniversity.com/screenreaders/) — NVDA/JAWS/VoiceOver commands.

## Communities / where experts answer
- [WebAIM mailing list](https://webaim.org/discussion/) — long-running expert Q&A.
- [W3C WAI interest group (IG) list](https://www.w3.org/WAI/IG/) — standards discussion.
