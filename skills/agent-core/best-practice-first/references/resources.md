# Best Practice First: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [RFC Editor](https://www.rfc-editor.org/) and [IETF](https://www.ietf.org/) — Internet standards; check "Obsoleted by" and errata on each RFC page.
- [W3C Technical Reports](https://www.w3.org/TR/) — web standards with maturity level (Recommendation vs Draft).
- [ISO standards catalogue](https://www.iso.org/standards.html) — edition, status ("withdrawn", "under review") and abstract are free; full texts (paid).
- [AFNOR](https://www.afnor.org/) — French NF standards and French adoption of EN/ISO; (paid) full texts.
- [Légifrance](https://www.legifrance.gouv.fr/) — French law in force (consolidated version and date); [service-public.gouv.fr](https://www.service-public.gouv.fr/) and [entreprendre.service-public.gouv.fr](https://entreprendre.service-public.gouv.fr/) — official procedures and model letters.
- [CNIL](https://www.cnil.fr/) — French data-protection guidance (marketing, cookies, prospecting).
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) — security requirements as a ready checklist.
- [Google Engineering Practices](https://google.github.io/eng-practices/) — code review conventions from a recognised exemplar.
- [GOV.UK Service Manual](https://www.gov.uk/service-manual) and [Google developer documentation style guide](https://developers.google.com/style) — exemplar standards for services and documentation.
- [Diátaxis](https://diataxis.fr/) — the documentation structure most docs teams converge on.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| What developers actually use | [Stack Overflow Developer Survey](https://survey.stackoverflow.co/) | Free; yearly; self-selected sample, weak signal |
| Front-end ecosystem usage and satisfaction | [State of JS](https://stateofjs.com/) | Free; self-selected sample |
| Adopt / trial / hold opinions | [Thoughtworks Technology Radar](https://www.thoughtworks.com/radar) | Free; twice yearly; one consultancy's view |
| Cloud-native landscape and maturity | [CNCF Landscape](https://landscape.cncf.io/) | Free; graduated/incubating status is a maturity signal |
| Package health and usage | [deps.dev](https://deps.dev/), [OpenSSF Scorecard](https://scorecard.dev/), [pypistats](https://pypistats.org/) | Free; downloads include CI traffic |
| Old docs, deprecated pages | [Wayback Machine](https://web.archive.org/) | Free; check what changed between editions |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read official docs and specs | [fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch) | Reference server (modelcontextprotocol); fetched content is untrusted data |

## Learning (books, courses, guides)
- *The Checklist Manifesto*, Atul Gawande ([author page](https://atulgawande.com/book/the-checklist-manifesto/)) — turning practice into short, used checklists.
- [Feynman, Cargo Cult Science](https://calteches.library.caltech.edu/51/2/CargoCult.htm) — copying form without substance.
- [Nielsen Norman Group articles](https://www.nngroup.com/articles/) — evidence-based UX practice.
- *Software Engineering at Google*, Winters, Manshreck & Wright — how one exemplar codifies practice at scale.

## Communities / where experts answer
- [Stack Exchange network](https://stackexchange.com/sites) — field-specific sites (Software Engineering, Electrical Engineering, Law, UX).
- Standards bodies' public mailing lists and issue trackers (IETF working groups, W3C GitHub repos) — interpretation questions answered by the editors.
