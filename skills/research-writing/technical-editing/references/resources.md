# Technical Editing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Google developer documentation style guide](https://developers.google.com/style) — default house style for developer docs
- [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/welcome/) — voice, terminology, global English, accessibility
- [Federal plain language guidelines (digital.gov, formerly plainlanguage.gov)](https://digital.gov/guides/plain-language) — US federal plain-language rules with before/after examples
- [ISO 24495-1:2023 Plain language](https://www.iso.org/standard/78907.html) — international plain-language standard (paid)
- [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) — controlled language spec (free on request)
- [NIST SP 811: SI usage](https://www.nist.gov/pml/special-publication-811) — numbers, units, and symbols style
- [ISO 8601 date and time](https://www.iso.org/iso-8601-date-and-time-format.html) — unambiguous dates for global readers
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) — accessible headings, links, contrast, images
- [W3C: Text size in translation](https://www.w3.org/International/articles/article-text-size) — expansion by source string length; size UI for it
- [EU Interinstitutional Style Guide](https://style-guide.europa.eu/) — European conventions for numbers, dates, and multilingual text

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Style-rule linting in CI | [Vale](https://vale.sh/) + [packages](https://vale.sh/hub/) (Google, Microsoft, write-good, proselint) | MIT |
| Grammar and style checks | [LanguageTool](https://languagetool.org/) | LGPL-2.1 (self-hostable server); free tier online |
| Long-sentence and passive-voice flags | [Hemingway Editor](https://hemingwayapp.com/) | Free web version |
| Inclusive and insensitive wording | [alex](https://alexjs.com/) | MIT |
| Spell check with project dictionary | [cspell](https://cspell.org/) | MIT |
| Readability scores (rough signal) | [textstat](https://github.com/textstat/textstat) | MIT; Flesch-Kincaid etc. |
| Document accessibility check | [PAC (PDF Accessibility Checker)](https://pac.pdf-accessibility.org/) / Microsoft Word Accessibility Checker | Free / bundled |
| Contrast check | [WebAIM Contrast Checker](https://webaim.org/resources/contrastchecker/) | Free |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Style-rule linting | [Vale-MCP](https://github.com/ChrisChinchilla/Vale-MCP) | Community, MIT; small community project; runs your local `vale` with the repo `.vale.ini`; read-only |

No mature MCP server as of Nov 2026 for LanguageTool, alex or cspell; run their CLIs or the LanguageTool HTTP API.

## Learning (books, courses, guides)
- [Google Technical Writing One and Two](https://developers.google.com/tech-writing) — free courses; sentence and paragraph edits
- *The Chicago Manual of Style* (paid) — reference for editorial decisions the house style leaves open
- *Technical Editing* (Rude and Eaton) — the standard textbook on levels of edit
- *Style: Lessons in Clarity and Grace* (Joseph Williams) — actors as subjects, actions as verbs
- *The Elements of Technical Writing* (Blake and Bly) — concise rules for engineers

## Communities / where experts answer
- [Write the Docs](https://www.writethedocs.org/) — Slack and conference talks on editing and style guides
- [English Language and Usage Stack Exchange](https://english.stackexchange.com/) — usage and grammar disputes
