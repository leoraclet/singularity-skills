# User Manuals and Procedures: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [IEC/IEEE 82079-1:2019 Preparation of information for use](https://webstore.iec.ch/en/publication/29075) — the general standard for instructions (paid)
- [ANSI Z535.6-2023 Product safety information in manuals](https://www.nema.org/standards/view/american-national-standard-for-product-safety-information-in-product-manuals-instructions-and-other-collateral-materials) — signal words and safety message format (paid; Z535.7 covers electronic media)
- [ISO 3864-2 Safety labels](https://www.iso.org/standard/57085.html) — label design for products (paid)
- [ISO 7010 Safety signs](https://www.iso.org/standard/72424.html) — registered safety symbols (paid; previews on ISO OBP)
- [EU Machinery Regulation (EU) 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) — instruction requirements for machinery, applies from January 2027 (digital instructions allowed)
- [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) — controlled language for procedures
- [EU General Product Safety Regulation (EU) 2023/988](https://eur-lex.europa.eu/eli/reg/2023/988/oj) — consumer-product instructions and safety information in the user's language
- [FDA Human Factors guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices) — usability validation for medical device instructions
- [WHO Surgical Safety Checklist](https://www.who.int/teams/integrated-health-services/patient-safety/research/safe-surgery) — model of a short critical-items checklist

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Topic-based, reusable content | [DITA Open Toolkit](https://www.dita-ot.org/) | Apache-2.0; tasks, conditional content, PDF/HTML |
| Industry authoring tools | [MadCap Flare](https://www.madcapsoftware.com/products/flare/) / [Adobe FrameMaker](https://www.adobe.com/products/framemaker.html) | (paid) industry standards for manuals |
| Docs-as-code manuals | [AsciiDoc + Asciidoctor](https://asciidoctor.org/) | MIT; admonitions, includes, PDF |
| Annotated illustrations | [Inkscape](https://inkscape.org/) | GPL; callouts and SVG line art |
| Screenshots with callouts | [Greenshot](https://getgreenshot.org/) / [Flameshot](https://flameshot.org/) | GPL |
| Controlled-language checking | [Vale](https://vale.sh/) with custom rules | MIT; enforce step length and banned words |
| Safety symbols | [ISO 7010 graphics via ISO OBP](https://www.iso.org/obp/ui) | Use official symbols only |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| UI screenshots for steps | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; accessibility-tree based; can save screenshots |
| Controlled-language checks | [Vale-MCP](https://github.com/ChrisChinchilla/Vale-MCP) | Community, MIT; small community project; runs your local `vale` with the repo `.vale.ini`; read-only |
| Convert manual formats | [mcp-pandoc](https://github.com/vivekVells/mcp-pandoc) | Community, MIT; Markdown, DOCX, HTML, PDF via pandoc; early development, plain `pandoc` CLI is often simpler |

No mature MCP server as of Nov 2026 for DITA-OT or Asciidoctor; run `dita` or `asciidoctor` from the shell.

## Learning (books, courses, guides)
- *The Checklist Manifesto* (Atul Gawande) — designing checklists that get used
- *Developing Quality Technical Information* (Carey et al., IBM) — task orientation and quality checks
- [Microsoft Style Guide: procedures and instructions](https://learn.microsoft.com/en-us/style-guide/procedures-instructions/) — step writing conventions
- [Google style guide: procedures](https://developers.google.com/style/procedures) — numbered steps and UI references
- [tekom](https://www.tekom.de/) — European technical communication association; 82079-1 guidance and certification

## Communities / where experts answer
- [Write the Docs](https://www.writethedocs.org/) — Slack and talks on manuals and procedures
- [r/technicalwriting](https://www.reddit.com/r/technicalwriting/) — practitioners in product documentation
