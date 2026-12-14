---
name: patent-search
description: Searching and reading patents (brevets) for prior art, novelty checks, freedom to operate, invalidity, technology landscapes and technical inspiration, with Espacenet, Google Patents, Lens.org, WIPO PATENTSCOPE, INPI, USPTO and other free databases. Use when someone asks whether an idea is already patented, whether a product may infringe a patent, whether a patent is still in force or expired, how to find patents by keyword, CPC or IPC code, company or inventor, how to read claims or kind codes like A1 and B1, how to map who patents what in a field, or how to set alerts on competitors' patents. Mots-clés FR — recherche de brevets, brevet, antériorité, état de la technique, liberté d'exploitation, FTO, Espacenet, base brevets INPI, revendications, statut juridique d'un brevet, brevet expiré, cartographie brevets, veille brevets, classification CPC
license: MIT
---

# Patent Search

Information, not legal advice. A self-run search informs decisions; a freedom-to-operate (FTO)
opinion or an infringement/validity conclusion needs a **conseil en propriété industrielle
(CPI)** or an IP lawyer. Filing strategy, costs and disclosure rules: `intellectual-property-france`.

## Hard rules

1. **Never disclose your own unfiled invention**: no public search queries that describe it
   in detail on shared tools, no posts, preprints, talks or demos before filing. Europe has no
   general grace period (art. 54 EPC: anything public before the filing date is prior art,
   including your own disclosure); the US has a 1-year grace period for the inventor's own
   disclosure (35 U.S.C. 102(b)(1)). Use NDAs before discussing it with outsiders.
2. **Claims define the protection, not the title, abstract or drawings.** Never conclude
   "blocked" or "free" from an abstract.
3. **Status is per country and per date.** A patent is a bundle of national rights; check legal
   status in each target country on the official register, not only on Google Patents.
4. **Absence of hits proves nothing.** Applications stay secret about 18 months after priority;
   recent filings are invisible. Say so in every result.
5. Say what kind of search you ran (below) and its limits.

## Pick the search type

| Question | Search type | What counts | Output |
|---|---|---|---|
| Can I patent this? | Novelty / patentability | Anything public before your filing date, any country, any language, incl. papers, theses, products, videos | Closest 5-10 documents, feature-by-feature comparison |
| May I make/sell this in FR/EU/US? | FTO (clearance) | Only **claims** of patents **in force or pending** in the target countries | Shortlist of risky patents, claim charts, status per country, to a CPI |
| Is this patent valid? | Invalidity | Prior art dated before that patent's **priority date** | Best references per claim element |
| Who works on what? | Landscape / state of the art | Families, counts, trends | Charts by assignee, CPC, year, country |
| How was it solved before? | Technical knowledge search | Any patent; expired ones are free to use | Solutions and their sources |

## Databases (free, start here)

| Need | Tool |
|---|---|
| Default worldwide search, families, CPC browser, legal status (INPADOC) | **Espacenet** (EPO): Smart search box accepts field codes, e.g. `ti="heat pump" and cpc=F25B30/02`, then filter dates in the results panel |
| EP procedure, documents, oppositions; national status of EP patents post-grant | **European Patent Register** and its **Federated Register** |
| Full text, machine translation, "similar documents", non-patent literature | **Google Patents** (status shown is an estimate, verify) |
| Patents linked to scholarly works, free analytics, collections | **Lens.org** (free for public-good use; check terms for commercial use) |
| PCT applications, CLIR cross-lingual search | **WIPO PATENTSCOPE** |
| French patents and status, applicants | **INPI base brevets** (data.inpi.fr) |
| Prosecution file of one family at the IP5 offices (US, EP, JP, CN, KR) | **Global Dossier** (USPTO) |
| US full text and file wrappers | **USPTO Patent Public Search** and Patent Center |
| German patents, good older coverage | **DEPATISnet** (DPMA) |
| Japan, China | **J-PlatPat**; **CNIPA** patent search system (machine-translate, verify coverage) |

Paid tools (Orbit Intelligence, PatSnap, Derwent Innovation, PatBase) add cleaned assignee
names and analytics; use them through a CPI or library if the stakes justify it.

## Search workflow

1. **Write the invention as features**: problem solved, 3-8 essential technical features,
   alternatives that achieve the same effect. Done when each feature is one testable line.
2. **Keywords**: per feature, synonyms, broader and narrower terms, and patent jargon
   ("fastening means" for screw, "vehicle" for car). Search EN first (most full text), then
   FR and DE; use truncation (`heat*`) and proximity operators where supported.
3. **Classification**: find 2-5 relevant CPC/IPC codes by reading the codes on the best
   keyword hits, then confirm in the CPC browser. Search by code + a few keywords; codes catch
   documents with different vocabulary or another language.
4. **Citation chasing**: for each relevant hit, read backward citations (cited) and forward
   citations (cited by); examiners' "X" and "Y" citations in search reports flag the most
   relevant prior art.
5. **Assignee and inventor**: search the main players and the inventors of key hits;
   normalise name variants (subsidiaries, "Siemens AG" vs "Siemens Aktiengesellschaft").
6. **Families**: deduplicate to one row per family (simple family on Espacenet); pick the
   member in a language you read and the most advanced status.
7. **Dates**: novelty and invalidity filter on **priority date**; FTO filters on in-force
   status (filing date within the last 20 years, fees paid, not revoked).
8. **Non-patent literature**: for novelty and invalidity, also search Google Scholar,
   OpenAlex, standards, product manuals, theses (HAL, theses.fr). See `literature-search`.
9. **Log every query** (database, string, date, hits, relevant hits). Stop when new queries
   return only documents already seen (saturation). Done when the log is reproducible.

## Reading a patent

- **Front page**: publication number with **kind code**, priority date (earliest), filing date,
  publication date, applicant, inventors, CPC/IPC codes, cited documents.
- **Kind codes** (WIPO ST.16; meaning differs per office, verify on the office's list):
  EP A1 application with search report, A2 without, A3 search report published later,
  B1 granted patent, B2 amended after opposition, B3 after limitation. US A1 pre-grant
  publication, B1 granted without prior publication, B2 granted after a published application.
  FR A1 application, B1 granted. An **A document is not a granted right**.
- **Claims**: claim 1 and other independent claims stand alone and set the broadest scope;
  dependent claims ("according to claim 1, wherein...") add features. Infringement (literal)
  needs **every** element of at least one claim; missing one element means no literal
  infringement of that claim (equivalents can still apply; CPI territory).
- **Description**: definitions, embodiments, the problem and prior art discussed. Use it to
  interpret claim terms and as a technical source.
- **Granted claims can differ from published claims**: always read the B publication or the
  register's latest claims, not the A1.

### Claim chart (element by element)

| Claim 1 element | Product / prior-art document | Where (page, figure, line) | Present? (yes / no / unclear) |
|---|---|---|---|
| 1a. A housing comprising... | | | |
| 1b. a sensor arranged to... | | | |

One chart per independent claim per document. "Unclear" items go to the CPI.

## Status and territory

| Check | How | Note |
|---|---|---|
| Granted or only pending? | Register (EP Register, INPI, USPTO Patent Center) | Pending claims can still change and be broadened within the original disclosure |
| Countries | Family list + register per country; EP: validated states or unitary effect, Federated Register | No patent in a country = free to exploit there (but beware export, import of products) |
| Lapsed | Annuities unpaid (INPADOC legal status, national register) | Restoration is sometimes possible within deadlines; verify |
| Expired | Max **20 years from filing date** (art. 63 EPC; same in FR, US) | Expired = free to use the claimed invention, subject to other live patents on improvements |
| Extended | **SPC** for medicines and plant protection products: up to 5 years (+6 months paediatric) | Check SPC registers; US uses patent term extension/adjustment |
| Challenged | EPO opposition: 9 months after grant mention (art. 99 EPC); INPI opposition: 9 months after BOPI grant mention; UPC revocation actions | Opposition outcomes change scope |

## Landscaping and analytics (free)

1. Build a broad query (keywords + CPC), export families (Lens.org exports CSV free; Espacenet
   exports limited lists).
2. Clean: one row per family, normalise assignee names, keep priority year and CPC.
3. Count families by assignee, priority year (note the last 18-24 months look falsely low),
   CPC group and first-filing country; chart with `data-visualization`.
4. Read the top 20 families by forward citations and the newest filings of top players.
5. Report scope, query, date, coverage limits. Follow WIPO's Guidelines for Preparing Patent
   Landscape Reports for larger studies.

## Alerts

Lens.org saved-query alerts (free account), PATENTSCOPE query RSS feeds, EP Register
Alert for specific EP files (status changes), INPI or paid tools for French and broader
watch (verify current features). Alert on: competitor assignees, 2-3 CPC groups, key families' legal status.
Feed them into `technology-watch`.

## Patents as a technical source

Patents often disclose more detail (parameters, examples, failures of prior approaches) than
papers. Expired patents and patents not in force in your country are free to use there;
check that no live improvement patent covers your exact implementation. Read the
description's "background" section for a quick state of the art.

## Traps

| Trap | Fix |
|---|---|
| Keyword-only search in English | Add CPC codes and FR/DE terms |
| Trusting Google Patents "Active"/"Expired" | Confirm in the national or EP register |
| Reading claims of the A1 for FTO | Use granted (B) or current pending claims |
| Counting publications, not families | Deduplicate by family |
| "No hits, so it's new" | State 18-month blind spot and NPL coverage |
| Using a public AI tool or forum with your unfiled invention | Describe it generically, or search offline with a CPI under confidentiality |
| Concluding infringement yourself | Claim chart, then CPI opinion |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Search type stated, with what it can and cannot conclude, plus the 18-month blind spot.
- Query log saved (database, string, date, hits) and saturation reached.
- Hits deduplicated by family; for each relevant one: number + kind code, priority date,
  status per target country checked on an official register, link.
- Relevant documents compared feature by feature or by claim chart.
- FTO or validity questions routed to a CPI; no public disclosure of the user's invention.
