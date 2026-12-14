---
name: literature-search
description: Finding scientific papers and the full text, legally and reproducibly. Use when asked to find papers or studies on a topic, search PubMed, Google Scholar, Semantic Scholar, OpenAlex, arXiv or HAL, build a Boolean or MeSH query, check whether a study exists, find who cited a paper, get a PDF behind a paywall, set up search alerts, manage references in Zotero or BibTeX, query OpenAlex, Crossref or NCBI APIs from a script, or document a search strategy for a review. Mots-clés FR — recherche bibliographique, trouver des articles scientifiques, requête booléenne, mots-clés MeSH, base de données scientifique, chercher sur PubMed, Google Scholar, article en accès libre, récupérer un PDF, citations d'un article, alerte bibliographique, gestionnaire de références, Zotero, stratégie de recherche documentaire
license: MIT
---

# Literature Search

Goal: find the relevant papers (not just some), get their full text legally, and leave a search
trail someone else can rerun. Evaluating a found paper: `paper-appraisal`. A full evidence
synthesis or fact-check: `deep-research`. Writing it up: `academic-writing`.

## Hard rules

- **Never cite a paper you have not resolved** to a DOI/PMID/arXiv ID and opened (at least the
  abstract page). LLM tools and memory invent plausible titles, authors and DOIs.
- **Never point to Sci-Hub, LibGen, Anna's Archive or similar.** Paris courts have ordered French
  ISPs to block Sci-Hub and LibGen (2019, renewed 2020 and 2022) for copyright infringement. Use
  the legal routes in step 6. (Information, not legal advice.)
- One database is never enough for a systematic question: use at least 2 bibliographic databases
  plus citation chaining (Cochrane Handbook ch. 4).

## 1. Frame the question (2 minutes)

| Question type | Framework | Example concepts |
|---|---|---|
| Intervention / treatment | PICO (Population, Intervention, Comparator, Outcome) | adults with T2D; metformin; placebo; HbA1c |
| Exposure / risk | PECO (E = exposure) | workers; night shifts; day shifts; breast cancer |
| Diagnostic accuracy | PIRD (index test, reference standard, diagnosis) | ... |
| Qualitative | SPIDER / PICo | ... |
| Engineering / CS | task + method + data/benchmark + metric | ... |

Search only on 2-3 concepts (usually P and I/E). Outcomes and comparators are poorly indexed in
abstracts; adding them as AND blocks loses relevant records.

## 2. Pick databases by field

| Field | Primary (free unless marked) | Add |
|---|---|---|
| Biomedicine, health | PubMed/MEDLINE (MeSH) | Embase (paid, Emtree; strong on drugs and European journals), Cochrane Library (CENTRAL for trials), ClinicalTrials.gov + WHO ICTRP (unpublished trials), medRxiv/bioRxiv |
| Life sciences broadly | PubMed, Europe PMC (includes preprints, full-text search) | Web of Science (paid) |
| Physics, math, CS, quant. bio | arXiv | Semantic Scholar, DBLP (CS), ACM DL, IEEE Xplore (both partly paid), zbMATH Open, NASA ADS (astro) |
| Engineering | IEEE Xplore, Scopus (paid) | Espacenet / Lens.org for patents |
| Economics, law, management | SSRN, RePEc/IDEAS, NBER | EconLit (paid), Cairn.info (French SHS) |
| Social sciences, humanities | OpenAlex, Google Scholar | Cairn, OpenEdition, Persée, Isidore (French) |
| Multidisciplinary, citation counts | OpenAlex (open), Scopus / Web of Science (paid, curated) | Google Scholar (largest, but no export, opaque, not reproducible) |
| France | HAL (open archive, national), theses.fr (all French PhD theses), SUDOC (library holdings) | ISTEX (licensed archive for French academics) |

Google Scholar is fine for discovery and "cited by", unsuitable as the documented search of a
systematic review (no stable results, 1,000-hit display cap, 256-character query limit; verify current).

## 3. Build the query

1. For each concept list synonyms, spelling variants (UK/US), acronyms, older terms, and the
   controlled-vocabulary term (MeSH in PubMed, Emtree in Embase; check the MeSH Browser for the
   entry year: older papers are indexed under the previous heading).
2. Combine: synonyms with **OR** inside a block, blocks with **AND**. Use **NOT** only to remove a
   clearly separable set (e.g. `NOT (animals[mh] NOT humans[mh])`), never to "clean up" noise.
3. Syntax per database (they differ; check each help page):

| Element | PubMed | Scopus | Web of Science | OpenAlex API |
|---|---|---|---|---|
| Truncation | `therap*` | `therap*` | `therap*` | `therap*` with `search.exact` (unstemmed; no leading `*`) |
| Phrase | `"heart failure"` | `"heart failure"` / `{exact}` | `"heart failure"` | `"heart failure"` in `search=` |
| Field tag | `[tiab]`, `[mh]`, `[majr]` | `TITLE-ABS-KEY()` | `TS=` | `filter=title_and_abstract.search:` |
| Proximity | `"a b"[tiab:~3]` | `W/3` | `NEAR/3` | `"a b"~3` |

PubMed: `[mh]` explodes to narrower terms by default; `[mh:noexp]` stops it. Records not yet
indexed (recent, in-process) have no MeSH, so always pair MeSH with `[tiab]` free text.

4. Test sensitivity: collect 3-5 known relevant papers ("gold set") first; the query must
   retrieve all of them. Missing one? Look at its title, abstract and MeSH for the term you lack.
5. Filters: language and date only with a stated reason; study-design filters use validated
   ones (Cochrane Highly Sensitive Search Strategy for RCTs, ISSG search filters resource).

## 4. Chain citations

- **Backward**: reference lists of the key papers and of recent reviews.
- **Forward**: "cited by" in Google Scholar, Semantic Scholar, OpenAlex (`cites:W...` filter), Scopus/WoS.
- Graph tools for seeing clusters: Connected Papers (similarity graph, few free graphs/month),
  ResearchRabbit, Litmaps, Inciteful (open-source-friendly, free). They rest on Semantic Scholar /
  OpenAlex data, so they inherit gaps (books, non-English, grey literature).
- Stop when two rounds of chaining add no new relevant record (saturation).

## 5. AI search assistants: leads, not evidence

Elicit, Consensus, Scite Assistant, Undermind, Semantic Scholar's and OpenAlex's semantic
search: good for surfacing candidates and phrasing. Limits: coverage restricted to their
index (mostly open abstracts), opaque ranking, non-reproducible results, summaries that
misstate findings or direction of effect, occasional non-existent or mismatched citations.
Rule: every paper they return gets resolved to its DOI and its abstract read before it enters
your list; never copy their claims about a paper's results. Do not report an AI-tool search as
the documented search of a systematic review (PRISMA-S expects reproducible strings).

## 6. Get the full text legally (in this order)

1. **Unpaywall** (browser extension or `api.unpaywall.org/v2/DOI?email=`): finds the best legal
   OA copy (publisher, repository, preprint). Also OpenAlex `open_access.oa_url`.
2. **Repositories**: HAL (French research, deposit is widespread since the Loi pour une
   République numérique 2016, art. 30 lets authors deposit the accepted manuscript after
   6 months STM / 12 months SHS embargo), Europe PMC / PMC, arXiv, CORE (aggregator), institutional repositories.
3. **Accepted manuscript vs version of record**: an author's accepted manuscript is citable;
   say which version you read if page numbers or wording matter.
4. **Your institution**: library proxy / EZproxy, LibKey Nomad, ISTEX (French academics).
5. **Ask the author** (email, ResearchGate request): authors may share their own work for scholarly use.
6. **Interlibrary loan** (PEB in France, via your BU / SUDOC holdings).
7. No legal copy: work from the abstract and say so explicitly.

## 7. Alerts and saved searches

PubMed (My NCBI saved search, email alert), Google Scholar alerts (query and "cited by" a key
paper), Semantic Scholar feeds, arXiv listing emails or RSS per category, journal TOC alerts,
OpenAlex saved searches with email alerts (verify current). Rerun the documented search before
finalising a review (Cochrane: within 12 months of publication).

## 8. Manage references

Zotero (free, AGPL) + **Better BibTeX** (stable citation keys, auto-export `.bib` that stays in
sync) is the default; it handles Word/LibreOffice/Google Docs citations and 10,000+ CSL styles.
Deduplicate before screening (Zotero "Duplicate items", or Rayyan / Covidence (paid) for reviews).
Store the DOI for every item; it is what lets you re-verify and detect retractions later.

## 9. Script it with official APIs

Use the API, not scraping (Google Scholar has no API and blocks scraping; its terms forbid it).
Details, endpoints and example calls: [references/apis.md](references/apis.md).

| API | Auth / limit (verified Dec 2026, verify current) |
|---|---|
| OpenAlex | Free API key required since 13 Feb 2026 (`api_key=`); keyless gets a tiny test quota; daily budget per key, max 100 req/s |
| Crossref REST | No key; add `mailto=` for the polite pool. Polite: 10 req/s DOI lookups, 3 req/s queries; public: 5 and 1 req/s |
| Semantic Scholar | Keyless shares a global pool (frequent 429s); free key = 1 req/s to start |
| NCBI E-utilities | 3 req/s without key, 10 req/s with free key; send `tool` and `email` |
| Unpaywall | `email=` parameter, 100,000 calls/day |
| arXiv API | 1 request every 3 seconds, single connection |

Handle 429 with exponential backoff, cache responses, page with cursors, and log the query
string and date of each call.

## 10. Document the search (reproducibility)

Record per database: name and platform (PubMed vs Ovid MEDLINE differ), date searched, full
query string as run, filters and limits, number of hits. Plus: citation chaining sources,
grey literature, contacts with authors, deduplicated total. Report against **PRISMA-S** (the
PRISMA 2020 extension for searches) and draw the PRISMA 2020 flow. Template:
[references/search-log.md](references/search-log.md). For high-stakes reviews, get the strategy
peer-reviewed with the **PRESS** checklist or by a librarian.

## Traps

| Trap | Fix |
|---|---|
| Only Google Scholar, first page | Two indexed databases + chaining; Scholar for discovery only |
| MeSH only, misses the last months | Pair MeSH with `[tiab]` free text |
| Too many AND blocks (outcome, design) | 2-3 concept blocks; filter during screening |
| Preprint cited as established | Check for a published version (Crossref `relation`, arXiv "journal ref", bioRxiv link) |
| Retracted paper in the list | Check every DOI against Retraction Watch data (Crossref API, `update-type:retraction`) |
| English-only by default | State the language limit and its reason, or include others |
| Unpublished negative trials missed | Search trial registries (ClinicalTrials.gov, ICTRP, EU CTIS) |
| AI-tool citation pasted as is | Resolve the DOI, open the abstract, check authors and year |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Question framed (PICO/PECO or equivalent) with 2-3 searched concepts and a gold set retrieved in full.
- At least 2 relevant databases searched plus backward and forward chaining, to saturation.
- Every listed paper has a resolved identifier and was opened; retraction and preprint status checked.
- Full text obtained by a legal route, or "abstract only" stated.
- Search log complete (database, platform, date, exact string, hits) and references in Zotero with DOIs.
