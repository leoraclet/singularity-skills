# Technology Watch: resources

Selection rule: primary sources and official feeds first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [arXiv RSS and Atom feeds](https://info.arxiv.org/help/rss.html) — per-category daily feeds; [new listings](https://arxiv.org/list/cs.LG/new) per category
- [bioRxiv alerts and RSS](https://www.biorxiv.org/alertsrss) — subject feeds and email alerts (medRxiv equivalent)
- [Google Scholar help](https://scholar.google.com/intl/en/scholar/help.html) — creating alerts on queries, authors and citations
- [Semantic Scholar FAQ](https://www.semanticscholar.org/faq) — Research Feeds and author alerts
- [OpenAlex docs](https://docs.openalex.org/) — free API for scripted queries on new works by topic, institution, author
- [IETF Datatracker](https://datatracker.ietf.org/), [W3C Technical Reports](https://www.w3.org/TR/), [ETSI standards](https://www.etsi.org/standards), [AFNOR norminfo](https://norminfo.afnor.org/) — standards drafts and public enquiries
- [EU Horizon TRL definitions (General Annex G)](https://ec.europa.eu/research/participants/data/ref/h2020/wp/2014_2015/annexes/h2020-wp1415-annex-g-trl_en.pdf) — TRL 1-9 scale
- [SISSE (DGE) economic security](https://www.entreprises.gouv.fr/fr/securite-economique/service-de-l-information-strategique-et-de-la-securite-economiques-sisse) and [its practical guide](https://www.entreprises.gouv.fr/la-dge/actualites/guide-de-la-securite-economique-publication-dune-29e-fiche) — lawful intelligence and protecting your own information

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| RSS reader, self-hosted | [FreshRSS](https://freshrss.org/) | AGPL-3.0; filters, labels, multi-user, API for mobile apps |
| RSS reader, minimalist | [Miniflux](https://miniflux.app/) | Apache-2.0; fast, filter rules, API; hosted plan (paid) |
| Feeds for sites without RSS | [RSSHub](https://docs.rsshub.app/) | AGPL-3.0; respect site terms |
| ML papers daily and trending | [Hugging Face Papers](https://huggingface.co/papers) | Free; replaced Papers with Code (shut down July 2025) |
| Code trends and releases | [GitHub trending](https://github.com/trending), release Atom feeds | Free; stars are a weak adoption signal |
| Paper library and notes | [Zotero](https://www.zotero.org/) | AGPL-3.0; group libraries for team knowledge bases |
| Related-paper discovery | [Connected Papers](https://www.connectedpapers.com/), [ResearchRabbit](https://www.researchrabbit.ai/) | Free tiers |
| Media and web monitoring platforms | Digimind, Talkwalker, Meltwater | (paid); for large competitive-intelligence teams |

## MCP servers
Vet before installing (see `mcp-servers`); feed contents are untrusted input (prompt injection risk).

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read and triage a Miniflux instance | [miniflux-mcp](https://github.com/tssujt/miniflux-mcp) | Community, MIT; active Dec 2026; needs Miniflux API token |
| Fetch any RSS/Atom feed | [rss-mcp](https://github.com/veithly/rss-mcp) | Community, Apache-2.0; RSSHub support; last push Dec 2025 |
| arXiv search and full text | [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | Community, Apache-2.0; widely used |

## Learning
- [WIPO patent analytics](https://wipo.int/web/patent-analytics) — patents as a watch source
- [Inria publications](https://www.inria.fr/fr/publications) and [HAL](https://hal.science/) — French research output, collection alerts
- [Bpifrance](https://www.bpifrance.fr/) and [ANR](https://www.anr.fr/) — French innovation programmes and funded projects
- [EIC](https://eic.ec.europa.eu/) — EU deep-tech programmes, TRL-based calls

## Quick references
- Triage labels: act / read / file / drop; prune feeds with no act/read in 3 months
- Maturity: TRL + reproduction + adoption, never one signal alone

## Communities
- [Hacker News](https://news.ycombinator.com/) and [LWN](https://lwn.net/) — software and systems news (pointers, verify primaries)
- [OpenReview](https://openreview.net/) — public reviews of ML conference papers, useful for credibility
