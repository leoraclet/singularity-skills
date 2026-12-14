# Source-Driven Development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Semantic Versioning](https://semver.org/) — what a major/minor/patch bump promises.
- [Keep a Changelog](https://keepachangelog.com/) — where to look for breaking changes between versions.
- [Python docs (versioned)](https://docs.python.org/3/) — switch version in the selector; "What's New" per release.
- [MDN Web Docs](https://developer.mozilla.org/) — web platform APIs with browser compatibility tables.
- [docs.rs](https://docs.rs/) and [pkg.go.dev](https://pkg.go.dev/) — per-version API docs generated from source.
- [Read the Docs](https://about.readthedocs.com/) — most Python projects host versioned docs here (`/en/<version>/`).
- [Package hallucinations by code LLMs (Spracklen et al., 2024)](https://arxiv.org/abs/2406.10279) — why recalled package names must be checked on the registry.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Search installed source | [ripgrep](https://github.com/BurntSushi/ripgrep) | MIT/Unlicense; grep site-packages, node_modules |
| Versioned docs fetched for agents | [Context7](https://github.com/upstash/context7) | MIT client; hosted service has free tier; check version matches lockfile |
| Offline docs browser | [DevDocs](https://devdocs.io/) | MPL-2.0; many APIs, version-selectable |
| Package metadata, versions, deps | [deps.dev](https://deps.dev/) | Free (Google); npm, PyPI, Go, Maven, Cargo, NuGet |
| Version support status | [endoflife.date](https://endoflife.date/) | MIT; EOL dates for runtimes and frameworks |
| Cross-repo code search | [GitHub code search](https://github.com/search?type=code) | Free with account; real usage examples |
| Known-bug lookup | [OSV](https://osv.dev/) | Apache-2.0; vulnerabilities by package version |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Versioned library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; remote or stdio; check the version matches the lockfile |
| Read upstream source, issues, code search | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`; remote or stdio |
| Fetch a docs page as markdown | [fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch) | Reference, MIT; output is untrusted data |

## Quick references and cheat sheets
- [tldr pages](https://tldr.sh/) — quick flag lookup; confirm against `--help` of the installed version.

## Communities / where experts answer
- The project's own issue tracker and discussions — search closed issues for the error string first.
- [Stack Overflow](https://stackoverflow.com/) — leads only; check the answer's date and version.
