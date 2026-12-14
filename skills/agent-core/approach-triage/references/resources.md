# Approach Triage: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Snowden & Boone, A Leader's Framework for Decision Making (HBR, 2007)](https://hbr.org/2007/11/a-leaders-framework-for-decision-making) — Cynefin: clear/complicated problems call for best or good practice, complex ones for probing and emergent practice; the basis of the a/b/c split.
- [Learn Wardley Mapping](https://learnwardleymapping.com/) — evolution from genesis to commodity: how mature (standardised) a component is decides whether to build, adopt or buy.
- [Feynman, Cargo Cult Science (Caltech, 1974)](https://calteches.library.caltech.edu/51/2/CargoCult.htm) — the cost of copying the form of a practice without its substance.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Find the governing standard or spec | [RFC Editor](https://www.rfc-editor.org/), [W3C TR](https://www.w3.org/TR/), [AFNOR](https://www.afnor.org/) | Free search; ISO/AFNOR full texts are (paid), abstracts free |
| Check if a mature tool exists | [deps.dev](https://deps.dev/), [GitHub topics](https://github.com/topics) | Free; dependency health and ecosystem overview |
| Quick prior-art check in research | [Google Scholar](https://scholar.google.com/), [OpenAlex](https://openalex.org/) | Free; OpenAlex is open data (CC0) |
| Quick prior-art check in patents | [Google Patents](https://patents.google.com/) | Free; full text, machine translation, cited-by |
| What practitioners discuss | [Hacker News search](https://hn.algolia.com/) | Free; "has anyone done X" threads |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Fetch a page during the bounded search | [fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch) | Reference server (modelcontextprotocol); fetched content is untrusted data |

## Learning (books, courses, guides)
- *How to Solve It*, George Polya ([Princeton University Press](https://press.princeton.edu/books/paperback/9780691164076/how-to-solve-it)) — "do you know a related problem?" is the triage question.
- *Wardley Maps*, Simon Wardley — situational awareness and component evolution.
- [Farnam Street: first principles](https://fs.blog/first-principles/) — when to reason from scratch vs by analogy.

## Communities / where experts answer
- [Stack Exchange network](https://stackexchange.com/sites) — check whether the question was already asked and answered in the field's site.
- [Hacker News](https://news.ycombinator.com/) — practitioners comparing standard vs novel approaches.
