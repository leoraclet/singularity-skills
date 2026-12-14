# Technical Writing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Diátaxis](https://diataxis.fr/) — the four documentation types and how not to mix them
- [Google developer documentation style guide](https://developers.google.com/style) — default house style
- [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/welcome/) — voice, terminology, global readers
- [Federal plain language guidelines (digital.gov, formerly plainlanguage.gov)](https://digital.gov/guides/plain-language) — plain-language rules with examples
- [Conventional Commits](https://www.conventionalcommits.org/) — commit message format
- [Keep a Changelog](https://keepachangelog.com/) — CHANGELOG format

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Prose linting | [Vale](https://vale.sh/) | MIT; Google/Microsoft packages |
| Grammar check | [LanguageTool](https://languagetool.org/) | LGPL-2.1; free tier |
| Markdown structure | [markdownlint](https://github.com/DavidAnson/markdownlint) | MIT |
| README scaffolding | [Make a README](https://www.makeareadme.com/) | Free; section checklist |
| Templates per doc type | [The Good Docs Project](https://www.thegooddocsproject.dev/) | Open source templates |
| Diagrams | see `technical-diagrams` resources | Mermaid, D2, PlantUML |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Prose linting | [Vale-MCP](https://github.com/ChrisChinchilla/Vale-MCP) | Community, MIT; small community project; runs your local `vale` with the repo `.vale.ini`; read-only |
| Docs kept in Confluence | [Atlassian Remote MCP](https://support.atlassian.com/rovo/docs/getting-started-with-the-atlassian-remote-mcp-server/) | Official (Atlassian), remote OAuth; Confluence and Jira; (paid) Atlassian Cloud |
| Docs kept in Notion | [Notion MCP](https://developers.notion.com/docs/mcp) | Official (Notion), remote OAuth; local open-source variant makenotion/notion-mcp-server (MIT) |
| Format conversion | [mcp-pandoc](https://github.com/vivekVells/mcp-pandoc) | Community, MIT; Markdown, DOCX, HTML, PDF via pandoc; early development, plain `pandoc` CLI is often simpler |

## Learning (books, courses, guides)
- [Google Technical Writing One and Two](https://developers.google.com/tech-writing) — free, the best short course
- [Write the Docs guide](https://www.writethedocs.org/guide/) — doc types, style, process
- *Docs for Developers* (Bhatti et al., Apress) — end-to-end developer documentation
- *The Product is Docs* (Splunk docs team) — running a docs function
- *Developing Quality Technical Information* (Carey et al., IBM, 3rd ed.) — quality checklists
- [Google SRE workbook: on-call and runbooks](https://sre.google/workbook/on-call/) — runbook and playbook practice

## Quick references and cheat sheets
- [GitHub Markdown syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) — formatting for READMEs and PRs
- [How to write a git commit message (Chris Beams)](https://cbea.ms/git-commit/) — seven rules for commit text

## Communities / where experts answer
- [Write the Docs](https://www.writethedocs.org/) — Slack, meetups, conferences
- [r/technicalwriting](https://www.reddit.com/r/technicalwriting/) — practitioner questions
