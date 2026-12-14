# Rapid Domain Learning: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards (primary sources to reach first)
- [RFC Editor](https://www.rfc-editor.org/) — internet protocol specs; check "Updated by" and errata
- [W3C standards](https://www.w3.org/TR/) and [WHATWG](https://spec.whatwg.org/) — web platform specs
- [MDN Web Docs](https://developer.mozilla.org/) — web APIs with browser compatibility tables
- [ISO Online Browsing Platform](https://www.iso.org/obp/ui) — free scope, terms, and definitions of ISO standards
- [IEEE Xplore](https://ieeexplore.ieee.org/) — IEEE standards and papers (many paid)
- [DevDocs](https://devdocs.io/) — offline, searchable official docs for many languages and libraries, by version
- [endoflife.date](https://endoflife.date/) — current and supported versions of tools and runtimes

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Find installed version | `--version`, `pip show`, `npm ls`, `cargo tree`, lockfiles | Built in; docs must match this version |
| Command-line usage at a glance | [tldr pages](https://tldr.sh/) | CC-BY-4.0; examples, then confirm with `--help`/`man` |
| Explain a shell command | [explainshell](https://explainshell.com/) | Free; maps flags to man page text |
| Search code for real usage | [GitHub code search](https://github.com/search) / [Sourcegraph](https://sourcegraph.com/search) | Free; canonical working examples |
| Package health and versions | [deps.dev](https://deps.dev/) | Free; releases, dependents, advisories |
| Scratch experiments | REPLs, [Compiler Explorer](https://godbolt.org/) | BSD-2; test predictions cheaply |
| Notes for reuse | Plain Markdown in the task notes file | Survives across agents and sessions |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Upstash, MIT; version-specific docs; still check the version it returns |
| Real usage in code, issues, releases | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`, `--toolsets`; remote or local |

`--help`, `man` and a REPL stay the first check; MCP output does not replace the installed version.

## Learning (books, courses, guides)
- [Learning How to Learn (Coursera)](https://www.coursera.org/learn/learning-how-to-learn) — free; chunking, self-testing, illusions of competence
- [Dunlosky et al. 2013, Improving Students' Learning With Effective Learning Techniques (Psychological Science in the Public Interest)](https://doi.org/10.1177/1529100612453266) — review: practice testing and distributed practice rate high utility; rereading and highlighting rate low
- *Make It Stick* (Brown, Roediger, McDaniel) — why self-testing beats rereading
- *Ultralearning* (Scott Young) — mapping a field fast and drilling the weak parts
- [Diátaxis](https://diataxis.fr/) — know whether a page is a tutorial, how-to, reference, or explanation before reading it

## Quick references and cheat sheets
- [Learn X in Y minutes](https://learnxinyminutes.com/) — syntax tour of a language in one page
- [Awesome lists](https://github.com/sindresorhus/awesome) — curated entry points per domain (check dates)

## Communities / where experts answer
- [Stack Exchange network](https://stackexchange.com/sites) — domain sites with expert answers; check answer dates and versions
- Project issue trackers and discussion forums — known issues and gotchas for the exact version
