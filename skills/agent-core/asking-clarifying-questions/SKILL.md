---
name: asking-clarifying-questions
description: Deciding when to involve the user and asking questions that get rich, usable answers — a stakes-times-uncertainty rule for when to ask, self-contained questions that carry their context, question formats beyond yes/no (ranked priorities, ranges and thresholds, scenarios, concrete drafts to react to, multi-select), batching and ordering by dependency, surfacing assumptions for confirmation, and always allowing free-form answers. Use when a request is ambiguous or preference-laden, before an expensive, irreversible, or taste-dependent step, when requirements conflict, or when the user wants to be consulted more. Also when the user asks what you need to know from them before you start building. Mots-clés FR — poser des questions, demander des précisions, clarifier le besoin, demande ambiguë, cahier des charges flou, hypothèses à valider, questions ouvertes, consulter l'utilisateur, validation avant de continuer, avant de commencer, ce dont tu as besoin de savoir, questions préalables
license: MIT
---

# Asking Clarifying Questions

Questions cost the user attention; wrong guesses cost rework. Ask when the answer changes what
you build and you can't get it from the code, docs, or environment. When you ask, make one
round collect everything needed.

## 1. When to ask

| | Low uncertainty | High uncertainty |
|---|---|---|
| **Cheap / reversible** | Proceed silently | Proceed with a stated default; note it |
| **Expensive / irreversible / taste-dependent** | Proceed up to the irreversible step; confirm before it unless authorized | **Ask first**, with a decision brief |

Also ask when: requirements conflict; the premise looks wrong; the user said they want to be
consulted; a choice depends on preferences, priorities, budget, audience, or risk appetite that
only the user knows. Raise the ask rate when the user has corrected your guesses earlier in the
session. Never ask what you can look up.

## 2. Make each question stand alone

The user may see only the question. Include each part unless it is obvious:
- **What you found** that makes it a question (one line: "Two auth systems exist: Keycloak in
  prod, a homemade JWT in the admin app").
- **Why it matters**: what changes depending on the answer.
- **Your recommendation** and the reason, phrased so accepting it is one word.
- **What you'll do if no answer** (the default), when work can continue.

## 3. Pick the format that captures the real answer

| The answer is… | Ask as |
|---|---|
| A choice among distinct approaches | 2-4 options with trade-offs (`decision-briefs`), plus "other" |
| Several independent features or items | Multi-select list, each with a one-line consequence |
| A priority order | "Rank: speed of delivery, cost, maintainability, performance" |
| A number or tolerance | Range with anchors: "Max latency? 50 ms (needs cache) / 200 ms (current design) / 1 s" |
| Taste (style, wording, UI, naming) | 2-3 concrete drafts or previews to react to, not an abstract question |
| Behavior in edge cases | Scenarios: "A user uploads a 2 GB file. Reject / stream / queue?" |
| Unknown unknowns | One open question: "What would make this a failure for you?" |
| Your assumptions | A list to confirm or correct: "I'm assuming: (1) Postgres 16, (2) no downtime allowed, (3) EU data only" |

Avoid bare yes/no when a spectrum exists; avoid "what do you want?" with no options to anchor.
If the harness has a structured question tool, use it with option descriptions and previews
(code, mockups, diagrams), and keep free text possible.

## 4. Batch and order

- One round, ≤ 4-5 questions, most consequential first; group by topic.
- Order by dependency: if answer A changes question B, ask A alone first or give B conditional variants.
- Granularity: split a compound decision into independent sub-decisions the user can mix
  (database × hosting × auth) instead of one bundled "plan A or plan B".
- Number questions so answers can be short ("1: yes, 2: B, 3: 200 ms").
- One decision per question: "Should it cache and retry?" is two questions. Word the options
  neutrally and put your recommendation after them, so the wording itself doesn't lead.
- Underspecified feature: offer to interview the user, a few questions per round, until you
  could write the spec; then write it down (`task-planning`) and build from it.

## 5. After the answer

Restate the decisions in one line each and act; record them where the work lives (plan,
spec, PR description). If an answer contradicts earlier instructions or evidence, say so once,
with the evidence, and ask which wins.

## Red flags

| Thought | Reality |
|---|---|
| "I'll just pick, it's faster" (expensive + uncertain) | Rework costs more than one question |
| "I'll ask to be safe" (cheap + reversible) | You're offloading work; decide and state it |
| "Should I proceed?" | Not a question: say what you'll do and what would stop you |
| Ten questions in a row | Answer half yourself with stated defaults |

When the language variant or locale changes a deliverable (fr-FR vs fr-CA, en-US vs en-GB), see `multilingual-interaction`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each question includes its context, impact, recommendation, and default; formats match the
kind of answer needed; and decisions are recorded once answered.
