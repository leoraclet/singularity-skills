# UX/UI Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) — contrast, target size, focus.
- [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/) — W3C DTCG token format.
- [Nielsen Norman Group: 10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/).
- [Material Design 3](https://m3.material.io/), [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/), [Fluent 2](https://fluent2.microsoft.design/).
- [GOV.UK Design System](https://design-system.service.gov.uk/) — evidence-based form, error, and question patterns.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Interface design and prototyping | [Penpot](https://github.com/penpot/penpot) | MPL-2.0; self-hostable; native design tokens |
| Interface design (industry standard) | [Figma](https://www.figma.com/) | Free tier; paid seats for editing teams and Dev Mode |
| Low-fi sketches and flows | [Excalidraw](https://github.com/excalidraw/excalidraw) | MIT |
| Token transformation | [Style Dictionary](https://github.com/style-dictionary/style-dictionary), [Terrazzo](https://github.com/terrazzoapp/terrazzo) | Apache-2.0; MIT; DTCG support |
| Contrast checking | [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/), [Colour Contrast Analyser](https://github.com/ThePacielloGroup/CCAe) | Free / GPL-3.0 |
| Accessible color scales | [Leonardo](https://github.com/adobe/leonardo) | Apache-2.0; contrast-based palettes |
| Card sorting and tree testing | [Optimal Workshop](https://www.optimalworkshop.com/) | Paid; free trial |
| Component reference | [Storybook](https://storybook.js.org/docs) | MIT; living component docs for handoff |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read Figma frames, variables, components for code generation | [Figma Dev Mode MCP](https://help.figma.com/hc/en-us/articles/32132100833559) | Official (Figma); requires Dev or Full seat |
| Read and edit Penpot files | [Penpot MCP](https://help.penpot.app/mcp/) | Official (Penpot), MPL-2.0; lives in the main repo under `mcp/`; check maturity before relying on it |

## Learning (books, courses, guides)
- Steve Krug, *Don't Make Me Think* and *Rocket Surgery Made Easy* — usability and DIY testing.
- [NN/g: Why you only need to test with 5 users](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/).
- [Laws of UX](https://lawsofux.com/) — Fitts, Hick, Jakob's law with examples.
- Erika Hall, *Just Enough Research* — research lite for teams.

## Quick references and cheat sheets
- [Baymard Institute articles](https://baymard.com/blog) — e-commerce and form usability findings.
- [SUS calculator guidance (usability.gov archive at digital.gov)](https://digital.gov/topics/usability/) — usability resources.

## Communities
- [r/UXDesign](https://www.reddit.com/r/UXDesign/), [Penpot community](https://community.penpot.app/).
