---
name: technology-watch
description: Setting up and running a technology and scientific watch (veille technologique et scientifique) to track new methods, papers, discoveries, open-source releases, standards and patents in a field, with alerts, RSS feeds, triage and digests. Use when someone wants to stay up to date in a field, set up a watch for an R&D team on a technology, follow new papers on arXiv or bioRxiv, set Google Scholar or journal alerts, monitor competitors or GitHub releases, build an RSS pipeline with FreshRSS or Miniflux, decide whether a hyped technology is mature enough to adopt, or share a weekly digest with a team. Mots-clés FR — veille technologique, mettre en place une veille, veille R&D, veille scientifique, se tenir à jour, alertes Google Scholar, flux RSS, état de l'art, intelligence économique, veille concurrentielle, newsletter de veille, maturité technologique, TRL, signaux faibles, curation
license: MIT
---

# Technology Watch

A watch is a running system, not a one-off search. One-off questions ("what is the best X
today?"): `deep-research`. Learning a new field fast: `rapid-domain-learning`. Searching the literature in depth:
`literature-search`. Patent
alerts and reading patents: `patent-search`.

## 1. Scope (one page, before any feed)

- **Decisions it feeds**: what will change because of the watch (roadmap, method choice,
  purchase, R&D direction, standard compliance). No decision, no watch.
- **Axes** (3-7): topics, methods, competitors/labs, standards, regulation, tools.
- **Keywords** per axis in EN and FR, synonyms, acronyms, key authors, venues, CPC codes.
- **Budget**: time per week (typical solo watch: 1-3 h/week; verify against your load) and
  maximum feeds (start under 50; add only when a source proves useful).
- **Owner and cadence**: who triages daily/weekly, who reads the digest.
Done when the scope fits one page and each axis names at least 3 sources.

## 2. Sources by type

| Type | Sources | How to follow |
|---|---|---|
| Preprints | arXiv categories (e.g. cs.LG, eess.SP, q-bio), bioRxiv, medRxiv, ChemRxiv, HAL | arXiv RSS per category (`rss.arxiv.org/rss/cs.LG`), "new" listings daily; bioRxiv subject RSS and email alerts |
| Journals | Journal tables of contents, publisher alerts | TOC RSS or email per journal; JournalTOCs aggregator (check availability) |
| Literature search alerts | Google Scholar alerts (query, author, "cited by"), Semantic Scholar Research Feeds, OpenAlex API queries, PubMed saved searches | Alert per query; "cited by" alerts on 3-5 seminal papers catch follow-ups |
| Conferences | Top venues per field, proceedings, OpenReview (ML) | Calendar of deadlines and proceedings dates; skim accepted-paper lists |
| ML papers with code | Hugging Face Papers (daily, trending) | Papers with Code shut down in July 2025 and redirects to Hugging Face trending; leaderboards were not carried over (verify current) |
| Code and tools | GitHub releases (watch "Releases only"), GitHub trending, changelogs, package registries | Release Atom feeds (`github.com/OWNER/REPO/releases.atom`) |
| Standards | IETF Datatracker drafts, W3C TR, ISO/IEC committees, ETSI, IEEE, AFNOR norminfo (enquêtes publiques) | Working-group mailing lists, draft status changes |
| Patents | Lens.org, PATENTSCOPE, EP Register alerts | See `patent-search` |
| Industry | Company engineering blogs, product release notes, investor and funding news | RSS; RSSHub for sites without feeds |
| Curated | Newsletters, podcasts, mailing lists, expert accounts | Keep only those whose picks you would have missed |
| France and EU | INPI (patent and IP news), Bpifrance (innovation programmes, studies), CNRS and Inria news and HAL collections, ANR funded projects, AFNOR, EIC and CORDIS (EU-funded projects) | Newsletters, RSS, HAL collection alerts |

Prefer primary sources (paper, repo, standard draft, release notes) to commentary. Social
media and newsletters are pointers; open the primary before reporting.

## 3. Pipeline

1. **Collect** in one place: an RSS reader (self-hosted **FreshRSS** AGPL-3.0, or **Miniflux**
   Apache-2.0; hosted options exist). Convert email alerts to feeds or a dedicated mailbox
   folder. Tag feeds by axis.
2. **Filter** automatically: keyword rules, exclusion terms, deduplication (same paper in
   arXiv, Scholar, newsletter). An LLM pre-sort is fine for ranking; never let it be the
   only reader of an item you report.
3. **Triage** (daily 10-15 min or weekly batch): each item gets one label:
   `act` (affects a decision now), `read` (deep read this week), `file` (archive with tags),
   `drop`. Target: drop most items; if more than ~20 % land in `act`/`read`, the scope or
   filters are too wide.
4. **Assess** each `act`/`read` item (section 4) and write a 3-line note: what is new,
   evidence and maturity, so what for us.
5. **Store** notes in a knowledge base with tags and links (Zotero for papers; wiki,
   Obsidian, Notion or a shared doc for notes). One note per item, dated.
6. **Share**: a digest on a fixed cadence (template below).
7. **Review quarterly**: remove feeds that produced no `act`/`read` in 3 months, add sources
   cited by your best items, update keywords.

## 4. Triage and maturity assessment

| Criterion | Ask | Signals |
|---|---|---|
| Relevance | Does it touch one of our axes and decisions? | Matches axis keywords and a current question |
| Credibility | Who, where, what evidence? | Peer review status, venue, authors' track record, data and code available, no retraction (see `deep-research`) |
| Novelty | Really new, or a rename? | Compared with strong baselines; prior art checked |
| Reproduction | Has anyone else reproduced it? | Independent replication, open implementation, benchmarks by third parties |
| Maturity | How far from use? | TRL (below), releases, documentation, licence, maintainers |
| Adoption | Is anyone using it? | Downloads, dependents, production case studies, standard inclusion, job ads |

**TRL scale** (EU Horizon definitions): 1 basic principles observed; 2 technology concept
formulated; 3 experimental proof of concept; 4 validated in lab; 5 validated in relevant
environment; 6 demonstrated in relevant environment; 7 prototype demonstrated in operational
environment; 8 system complete and qualified; 9 actual system proven in operational
environment. A paper is usually TRL 2-4; a maintained open-source library with production
users is 6-9 for its use case.

**Hype caution**: Gartner's Hype Cycle is a vendor framework, not evidence. Discount claims
that rest on one demo, a press release, a benchmark chosen by the authors, or star counts
alone. Label every item with a confidence word: established, promising, speculative.

## 5. Digest template

```
Veille <field> — week <n>, <date>  (scope: <axes>; sources scanned: <n>)
Top 3 (act):
1. <title> — <source link> — What's new: ... Evidence/maturity: <TRL, reproduced?> — So what: ...
Worth reading: <3-7 one-liners with links>
Signals to watch: <weak signals, standards drafts, competitor moves>
Dropped/hyped: <notable items judged not credible, one line why>
```

Keep it under one screen; link the knowledge base for details. Long reports: `technical-reports`.

## 6. Legal and ethical limits (France/EU)

Information, not legal advice.
- **Competitive intelligence is legal when sources are lawful**: public publications,
  patents, trade shows, product teardown of a legitimately acquired product, independent
  discovery. Code de commerce art. L151-3 lists lawful obtaining, including observation,
  study, disassembly or test of a product lawfully available, unless a contract forbids it.
- **Trade secrets** (secret des affaires, Code de commerce L151-1 and following, from
  directive (EU) 2016/943): obtaining, using or disclosing a secret without consent through
  unauthorised access, copying or breach of a confidentiality duty is unlawful.
- **Never**: access systems without authorisation (Code pénal art. 323-1), pose as someone
  else to extract information, use leaked confidential documents, push a competitor's
  employee to breach an NDA, scrape against terms or technical blocks without checking law
  and terms. Personal data in the watch (names, profiles) falls under GDPR (`gdpr-compliance`).
- Protect your own side: the state's economic-security service (SISSE, DGE) publishes a guide
  and the DIAGSECO self-assessment; do not disclose your unfiled inventions in watch
  discussions (`intellectual-property-france`).
- Respect copyright when sharing: link and summarise; do not redistribute full paywalled
  articles in digests.

## Traps

| Trap | Fix |
|---|---|
| 300 feeds, nothing read | Start under 50; quarterly pruning rule |
| Only social media and newsletters | Add primary feeds per axis |
| Reporting a preprint as established | State peer-review and reproduction status |
| Digest with no "so what" | Every top item ends with an implication or action |
| Watch drifts from decisions | Re-check scope quarterly with the digest readers |
| Dead source unnoticed (site shut down, feed moved) | Reader's error feed list reviewed monthly |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- One-page scope with decisions, axes, EN/FR keywords, owner, cadence.
- Feeds and alerts set for each axis, including at least one primary source type per axis.
- Triage labels applied; each reported item has a 3-line note with evidence and TRL/maturity.
- First digest sent in the template; quarterly review date scheduled.
- Sources are lawful; no confidential or leaked material; personal data handled per GDPR.
