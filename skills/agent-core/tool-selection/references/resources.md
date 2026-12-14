# Tool Selection: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

Per-domain tool defaults are in [catalog.md](catalog.md); this file lists where to check
license, health, and adoption before choosing.

## Official docs and standards
- [OSI approved licenses](https://opensource.org/licenses) — what counts as open source.
- [SPDX License List](https://spdx.org/licenses/) — canonical license identifiers for manifests.
- [choosealicense.com](https://choosealicense.com/) — plain-language license comparison and compatibility basics.
- [Blue Oak Council license list](https://blueoakcouncil.org/list) — permissive licenses ranked by quality.
- [FOSSi Foundation: Announcing the release of LibreLane](https://fossi-foundation.org/blog/2025-08-17-librelane) — OpenLane 2 successor; example of a renamed tool to re-check before recommending.
- [Spracklen et al., We Have a Package for You! (USENIX Security 2025)](https://arxiv.org/abs/2406.10279) — package hallucination rates (5.2% commercial, 21.7% open models).
- Catalog freshness check (2026-11-30): [GitHub GraphQL API](https://docs.github.com/en/graphql) `repository{isArchived pushedAt licenseInfo latestRelease}` over ~240 catalog repos. Findings: [Redpanda repo archived, Community Edition under the Redpanda Community Edition License](https://github.com/redpanda-data/redpanda); [RISCOF deprecated for ACT 4.x](https://github.com/riscv-software-src/riscof) ([riscv-arch-test](https://github.com/riscv/riscv-arch-test)); google/gf180mcu-pdk archived, maintained at [fossi-foundation/gf180mcu-pdk](https://github.com/fossi-foundation/gf180mcu-pdk), installed via [ciel](https://github.com/fossi-foundation/ciel); ScoutSuite, PMapper and wrk inactive. Entries hosted outside GitHub (e.g. Valgrind, Maxima, OpenVAS) were not checked; ngspice on SourceForge: release 47 current.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Project health score | [OpenSSF Scorecard](https://scorecard.dev/) | Apache-2.0; maintenance, CI, security practices |
| Versions, deps, licenses, advisories | [deps.dev](https://deps.dev/) | Free (Google); multi-ecosystem |
| Known vulnerabilities by version | [OSV](https://osv.dev/) | Apache-2.0; open database plus scanner |
| End-of-life dates | [endoflife.date](https://endoflife.date/) | MIT; runtimes, frameworks, databases |
| Supply-chain risk of a package | [Socket](https://socket.dev/) | Proprietary; free tier for open source |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Package supply-chain score | [socket-mcp](https://github.com/SocketDev/socket-mcp) | Official (Socket), MIT; remote or stdio; free tier |
| Known vulnerabilities by version | [osv-mcp](https://github.com/StacklokLabs/osv-mcp) | Community (Stacklok), Apache-2.0; small community project; queries the OSV API |

deps.dev, endoflife.date and Scorecard have no mature MCP server as of Nov 2026; call their HTTP APIs via `curl`.

## Learning (books, courses, guides)
- [ThoughtWorks Technology Radar](https://www.thoughtworks.com/radar) — adopt/trial/assess/hold, twice a year.
- [CNCF Landscape](https://landscape.cncf.io/) — cloud-native options with maturity (graduated/incubating).
- [Stack Overflow Developer Survey](https://survey.stackoverflow.co/) — adoption and "admired" data for industry-standard checks.
- [Dan McKinley: Choose Boring Technology](https://boringtechnology.club/) — innovation tokens and the cost of new tools.
- [Package hallucinations by code LLMs (Spracklen et al., 2024)](https://arxiv.org/abs/2406.10279) — invented package names and slopsquatting risk.
- [Redis licenses](https://redis.io/legal/licenses/) — example of relicensing history (RSALv2/SSPLv1, AGPLv3 option from Redis 8).

## Communities / where experts answer
- [Software Recommendations Stack Exchange](https://softwarerecs.stackexchange.com/) — requirement-driven tool recommendations.
- [Hacker News search (Algolia)](https://hn.algolia.com/) — field reports on relicensing, forks, and abandonment.
