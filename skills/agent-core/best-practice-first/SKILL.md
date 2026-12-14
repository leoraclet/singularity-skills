---
name: best-practice-first
description: Getting the best result on a standard, already-solved problem by finding and applying what the best practitioners already do — canonical sources in order (standards, maintaining bodies, reference implementations, mature tools, usage surveys, exemplars, canonical checklists), triangulation, adopting defaults, documented deviations, benchmarking against an exemplar, and currency checks. Use when asking what is the best way to do X, is there a standard way, what do professionals do, industry best practices, the right or proper way, the recommended approach, a template or convention to follow, or how the leaders do it, in software, hardware, documents, admin and law, or marketing. Mots-clés FR — meilleures pratiques, bonnes pratiques, règles de l'art, norme, standard, état de l'art, méthode reconnue, comment font les meilleurs, référence du métier, convention, modèle à suivre, ne pas réinventer la roue, recommandations officielles
license: MIT
---

# Best Practice First

On a standard problem (class (a) in `approach-triage`), the best answer is usually not clever:
it is the one the best practitioners converged on, applied correctly to this context. Your job
is to find it fast, verify it is current, and apply it without drift.

## 1. Find the canonical sources, in this order

Stop descending once 2-3 independent sources agree; go deeper when they conflict or the stakes
are high.

| # | Source type | Why it ranks here | Examples |
|---|---|---|---|
| 1 | Formal standards, specs, laws | Normative; others derive from them | IETF RFCs, W3C/WHATWG, ISO/IEC, IEC, IPC, ASME, NF/AFNOR, Code (Légifrance), EU regulations |
| 2 | The body or vendor that maintains it | Interpretation, errata, guidance, FAQs | OWASP, NIST, ANSSI, CNIL, URSSAF, service-public, chip vendor app notes, language foundations |
| 3 | Reference implementations, official examples | The spec authors' own reading, runnable | Reference libraries, conformance test suites, official templates (`cerfa`, model letters), vendor eval-board designs |
| 4 | Most-used mature tools and their defaults | Defaults encode years of bug reports | The dominant framework's conventions, linters' default rule sets, KiCad/IPC footprints, `cookiecutter` templates |
| 5 | Surveys and usage data | What practitioners actually do (weak signal) | Stack Overflow Developer Survey, State of JS/CSS, Thoughtworks Radar, CNCF landscape, download counts, GitHub stars |
| 6 | Recognised exemplars and leaders | What "excellent" looks like in practice | Market leaders' public docs, design systems (GOV.UK, Material), engineering blogs with postmortems, award winners |
| 7 | Canonical books, checklists, handbooks | Distilled practice, slower to update | Field textbooks, professional-body checklists, *The Checklist Manifesto* style lists |

Rules:
- **Primary over summary**: a blog that paraphrases RFC 9110 leads you to RFC 9110; cite that.
- **Independence**: three posts quoting the same vendor page are one source. Triangulate across
  types (spec + tool default + exemplar), not across copies.
- **Usage data is a weak signal**: stars measure attention, downloads include CI bots, surveys
  over-sample their own audience. Use it to break ties, never to override a standard.
- Use `source-driven-development` for library/API specifics and `deep-research` when sources
  conflict and the answer needs a cited synthesis.

## 1b. When good sources disagree

| Conflict | Resolve by |
|---|---|
| Standard vs popular practice | Standard wins for conformance, safety, law, interoperability; popular practice may win for developer ergonomics where no rule applies; say which and why |
| Two standards (e.g. ISO vs national, old vs new edition) | The one that is legally or contractually binding here; else the newest edition; note the other |
| Vendor guidance vs independent measurement | Measurement with method beats a vendor claim; vendor wins on its own undocumented internals |
| Exemplars do it differently | Look for the constraint that explains the difference; copy the exemplar whose constraints match yours |
| No resolution within budget | Pick the more conservative, reversible option; flag it as a choice for `decision-briefs` |

## 2. Check currency before applying

- Latest edition or version? Standards are revised (ISO ~5-year review), laws are amended,
  frameworks deprecate. Find the edition date and any "superseded by", errata or deprecation.
- Is the practice still recommended by its source, or only repeated by old tutorials?
  (e.g. password composition rules and forced rotation were dropped by NIST SP 800-63B.)
- Jurisdiction and market: a US best practice may be illegal or irrelevant in France/EU.
- If you cannot confirm currency, say "verify current" and name the official source.

## 3. Popular is not the same as best-for-this-context

Before adopting, check the practice's assumptions against the real context:

| Assumption the practice makes | Check |
|---|---|
| Scale (users, data, team size) | Microservices, Kubernetes, enterprise processes assume a scale you may not have |
| Constraints (budget, power, latency, regulation) | A cloud pattern on a microcontroller; a US contract clause under French law |
| Audience and skills | A B2C funnel for a B2B sale; an expert-only tool for novices |
| Era | Pre-HTTPS, pre-GDPR, pre-LLM practice |

If an assumption fails, the problem is partly class (b): keep the practice for the parts that
fit and send the gap to `exploratory-innovation`.

## 4. Adopt the defaults; deviate only in writing

- Use the standard's terms, structure, file layout, naming and defaults as-is. Consistency with
  the ecosystem is itself a benefit (tooling, hiring, review, interoperability).
- Every deviation gets a one-line written reason tied to a real constraint ("deviates from
  RFC 9457 field names because the client SDK is frozen"). No reason, no deviation.
- Do not mix conventions from incompatible schools (two style guides, two state-management
  patterns, two citation styles). Pick one and finish with it.
- Turn the standard into a checklist (its MUST/SHALL clauses, mandatory sections or fields) and
  tick it against the deliverable. Required items first; SHOULD items when cheap.

## 5. Benchmark against an exemplar

Ask "what would the best team in this field ship?" and find one concrete exemplar (a leader's
public artifact, a reference design, an award-winning document, the official template). Compare
side by side: structure, completeness, edge cases handled, quality bar. Close the gaps that
matter to the user; note the ones deliberately left out. Exceeding the exemplar on things the
user did not ask for is gold-plating.

## 6. Cite what you followed

State briefly which standard/source (with edition or version) the result follows and every
deliberate deviation. This lets a reviewer check conformance and makes the next update cheap.

## Domain examples

| Field | Task | Canonical chain (short) |
|---|---|---|
| Software | REST API error format | RFC 9457 (Problem Details) → framework's built-in support → a leader's public API docs (Stripe, GitHub) as exemplar |
| Software | Web authentication | OWASP ASVS + NIST SP 800-63B → framework's auth module defaults → never hand-rolled crypto |
| Hardware | PCB trace width, footprints | IPC-2152 and IPC-7351 → KiCad library conventions → vendor reference design for the part |
| Documents | User manual, technical docs | ISO/IEC/IEEE 26514 or IEC/IEEE 82079-1 → Diátaxis → a well-regarded product's docs |
| Admin/law (France) | Mise en demeure, devis, CGV | Code civil / Code de la consommation (Légifrance) → service-public model letters → DGCCRF guidance; information, not legal advice |
| Marketing | B2B email campaign | GDPR/CNIL rules on prospecting → ESP's deliverability guide (authentication, list hygiene) → a leader's teardown as exemplar |

## Anti-patterns

| Anti-pattern | Symptom | Fix |
|---|---|---|
| Cargo cult | Copying a leader's ritual without its reason (Feynman) | Write why each adopted practice works here |
| Outdated best practice | Following a tutorial that contradicts the current edition | §2 currency check, cite the edition |
| Appeal to popularity | "Everyone uses it" as the only argument | Rank by §1 order; usage only breaks ties |
| Mixed conventions | Two styles, two patterns, two naming schemes | One school per concern, documented |
| Gold-plating | Implementing every SHOULD and every exemplar feature | Scope to the user's need; list what was skipped |
| Standard as excuse | Forcing a practice whose assumptions fail | §3 assumptions check, re-triage to (b) |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The result follows a named, current source (edition or version stated), corroborated by ≥2
independent source types; the practice's assumptions were checked against the context; every
deviation has a written reason; the standard's mandatory items are ticked; and the result was
compared with one concrete exemplar.
