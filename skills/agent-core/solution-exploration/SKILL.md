---
name: solution-exploration
description: Generating and mapping genuinely different solution paths before committing — diverging on approach rather than detail, a path map with phases, decision points, and triggers, spikes and prototypes to retire unknowns, concrete artifacts for the user to react to (sketches, mockups, sample output, diffs), and converging with the user on a path or hybrid. Use when a costly or hard-to-reverse problem has several viable approaches with unclear trade-offs, the user asks for ideas, proposals, a roadmap, or "what are my options", when early commitment is risky, or when the best path depends on information not yet known. Also when asked for a few really different ways to tackle a problem before committing. Mots-clés FR — explorer des pistes, brainstorming, remue-méninges, idées, quelles sont mes options, feuille de route, prototype, preuve de concept (POC), maquette, plusieurs approches, choix d'architecture, avant de se décider, autres façons de faire, alternatives, autres approches
license: MIT
---

# Solution Exploration

Most bad outcomes come from committing to the first idea. Spend a little effort to see the
option space, then let the user steer with concrete material in front of them.

## 1. Diverge on shape, not detail

Generate approaches that differ in **kind**, using levers like:
- Build vs buy vs configure an existing tool (`tool-selection`).
- Where the work happens: client / server / batch / database / hardware / process change.
- Scope: full solution, minimal version, or removing the need entirely.
- Time profile: quick fix now + proper fix later vs one proper fix.
- Risk profile: proven/boring vs new/high-upside.

Write 3-5 one-line candidates, discard the clearly dominated ones with a reason, keep 2-4.
Set an **appetite** first (how much time the problem is worth) and shape each option to fit
it; an option that only works at 3× the appetite needs a smaller scope, not more time. Name the
rabbit holes (unknowns that could blow the budget) per option.

## 2. Map paths, not just endpoints

For each kept option, a short path:
```
Path B: Event queue
  Phase 1 (1 d): spike: queue + one consumer, measure throughput → decision point:
                 ≥ 5k msg/s? continue : fall back to Path A
  Phase 2 (4 d): migrate producers behind a flag
  Phase 3 (2 d): remove old sync calls
  Cheapest exit: after phase 1 (spike code discarded)
```
Mark **decision points** with the evidence that decides them, and **triggers** that would
switch paths later ("if traffic doubles, move to B"). Prefer orderings that keep options open:
reversible steps and spikes on the biggest unknown first (`task-planning`).

## 3. Make it concrete for the user

People judge better reacting to something real than to descriptions:
- UI/UX: ASCII or quick HTML mockups of 2-3 variants.
- APIs and data: sample request/response or schema for each option.
- Code: a short diff or skeleton showing how each approach touches the codebase.
- Writing: two openings in different tones.
- Hardware/mechanical: block diagram or rough sketch per architecture.
Keep prototypes cheap and label them as throwaway.

## 4. Converge together

Present with a decision brief (`decision-briefs`). Invite hybrids and edits: "pick one, combine
parts, or change a constraint". If the user picks something you think is worse, say why once,
with evidence, then do it their way well. Record the chosen path, the rejected ones, and why
(an ADR or plan note) so the reasoning survives.

## Red flags

| Symptom | Fix |
|---|---|
| All options are variants of your favorite | Force a different lever from §1 |
| Exploring forever | Time-box: options in one pass, spikes ≤ a day unless agreed |
| Abstract options the user can't picture | Add a concrete artifact per option |
| Exploring a trivial, reversible choice | Just decide and state it |

Not sure whether a standard answer exists? Triage first (`approach-triage`); for solved problems use `best-practice-first`, and when nothing exists use `exploratory-innovation` to find weak signals and invent options.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

2-4 different-in-kind options exist with paths, decision points, and cheapest exits; each has a
concrete artifact where taste or fit matters; and the chosen path and reasons are recorded.
