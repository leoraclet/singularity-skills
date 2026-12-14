---
name: approach-triage
description: The first minutes of any non-trivial task, deciding how known the problem is before choosing how to think about it — standard and already solved, partially known (known parts in a new combination or context), or genuinely novel — with a bounded prior-art search, honest classification signals, and routing to the matching method. Use when asking how to approach this, where do I start, is there a standard way to do this, has anyone done this before, is this a solved problem, before designing something from scratch, or when a task feels either familiar or brand new. Mots-clés FR — par où commencer, comment aborder, est-ce que ça existe déjà, déjà résolu, état de l'art, recherche d'antériorité rapide, ne pas réinventer la roue, méthode standard, sujet inédit, cadrage initial, triage
license: MIT
---

# Approach Triage

Two expensive mistakes: **reinventing** a solved problem (weeks spent re-deriving a worse
version of a standard) and **cargo-culting** a standard into a context it was never built for.
Spend 2-10 minutes classifying before committing to either mode.

## 1. Restate, then search before you think hard

Write the problem as a **function**, not a product: "keep two databases consistent across a
flaky link", not "build a sync tool". Then run a bounded prior-art search:

| Budget | What to search | Where |
|---|---|---|
| 2 min (routine) | `<function> standard`, `best practice <function>`, `<function> RFC/ISO/spec` | Official docs of the stack in use, the project's own code and ADRs |
| 5 min (normal) | + the field's jargon for it, `<function> library`, `how does <market leader> do <function>` | Standards bodies, package registries, GitHub, Stack Overflow, vendor guides |
| 10 min (costly or one-way) | + `<function> failed`, `<function> postmortem`, `<symptom> workaround` | Papers (Scholar, arXiv), patents (Google Patents), issue trackers, forums |

Stop at the first budget that gives a clear class. Searching longer here is not triage; if the
answer is still unclear at 10 min, classify as (b) and say which part is unclear.

## 2. Classify honestly

| Class | Signals (need ≥2) | Route |
|---|---|---|
| **(a) Standard / solved** | A standard, spec or law governs it; a mature tool or library has it as a core feature; ≥2 independent sources describe the same method; practitioners call it "just use X" | `best-practice-first` |
| **(b) Partially known** | Each building block is standard but the combination, scale, constraint or context is unusual (new regulation, embedded instead of cloud, French law instead of US, 100× the usual volume) | `best-practice-first` for the known parts, `exploratory-innovation` for the gap only |
| **(c) Novel** | Searches return adjacent problems, not this one; experts disagree or speculate; existing attempts are abandoned or unpublished; the constraint that makes it hard is new | `exploratory-innovation` |

Honesty checks before you commit:
- **"Novel" bias**: did you search the field's jargon, not just your own words? Most "nobody
  has done this" turns into (a) or (b) after one search in the right vocabulary.
- **"Standard" bias**: does the standard's assumed context (scale, jurisdiction, threat
  model, budget, users) match yours? List 1-3 assumptions it makes and check each.
- **Recency**: a problem solved 10 years ago may be solved better now, or the standard may be
  deprecated. Check the date of what you found.

## 3. Weigh the cost of a misclassification

| If you wrongly treat it as… | You pay | Guard |
|---|---|---|
| Novel when it is standard | Reinvented wheel, missed edge cases the standard already handles, non-interoperable output | One jargon search + "how do the leaders do it?" before inventing |
| Standard when it is not | A solution that fits the textbook, not the user; false confidence; hidden failure at the unusual constraint | Name the standard's assumptions; check each against the real context |
| Fully known when it is (b) | The gap gets solved by default, badly | Write the gap as one sentence; if you can't, you haven't found it |

When the cost is asymmetric (safety, law, money, security), default toward the standard and
document any deviation.

## 4. Route, record, re-triage

- State the class in one line to the user or in the plan: "Class (b): auth and storage are
  standard (OAuth 2.0 with OIDC, Postgres); offline conflict resolution for field crews is the gap."
- For (b), split the work: the known parts get `best-practice-first`, the gap gets
  `exploratory-innovation`, then `solution-exploration` and `decision-briefs` to choose. The gap
  still gets the full exploration (≥5 source types incl. forums, open-source projects, patents),
  not just a paper search: (b) narrows the scope, not the depth.
- **Re-triage** when evidence changes: a standard turns up mid-exploration (switch to (a)),
  the standard fails one of its assumptions (move to (b)), or a prototype hits a limit nobody
  documented (move the gap to (c)).
- Unfamiliar field? `rapid-domain-learning` first, then triage. Deep evidence questions go to
  `deep-research`; picking the tool itself goes to `tool-selection`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The problem is stated as a function, a bounded search was run with its budget named, the class
(a/b/c) is stated with ≥2 signals and the gap (for b) in one sentence, the route is chosen, and
the re-triage trigger is noted.
