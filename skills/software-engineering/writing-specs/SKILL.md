---
name: writing-specs
description: Turn a feature idea or vague request into a short, testable spec before building — interviewing for intent, goals and non-goals, requirements with acceptance criteria, edge and error cases, constraints, rollout, and open questions. Use when asked to build a feature whose behavior is not fully specified, write a PRD, product spec, or feature brief, scope a ticket or epic, or when implementation keeps stalling on undecided behavior. Also to pin down exactly what a feature should do before coding it. Mots-clés FR — rédaction de spécifications, cahier des charges, expression de besoin, spécifications fonctionnelles, user stories, critères d'acceptation, document d'exigences, PRD, cadrage d'une fonctionnalité, périmètre, cas limites, cas d'erreur, définir précisément le comportement, ce que doit faire la fonctionnalité
license: MIT
---

# Writing Specs

A spec is the contract that lets you (or another agent) build without re-asking and lets anyone
check the result. Short and testable beats complete and vague. Architecture choices go in a
design doc (`software-architecture`); the spec says **what** and **why**, not how.

## 1. Interview, then draft (not the other way around)

- Read the code and existing docs first. Never ask what the repo can answer.
- Walk the decision tree one branch at a time: who is it for → what problem → what does success
  look like → what happens on each edge. Resolve dependencies between decisions in order.
- Batch questions (≤ 5 per round), each with your **recommended answer** so "yes" accepts it.
- Stop interviewing when the remaining unknowns don't change what gets built; list them as open
  questions with a default.

## 2. Spec template (one page; cut empty sections)

```markdown
# <Feature>
Problem: who hurts, how, evidence (ticket, metric, quote).
Goal: outcome + measure (e.g. "export finishes < 30 s for 100k rows").
Non-goals: what this deliberately does not do (the most useful section for scope control).
Users / scenarios: 2-4 concrete stories.
Requirements:
  R1. <observable behavior>
      Accept: Given <state>, when <action>, then <result>.
Edge and error cases: empty, huge, duplicate, concurrent, unauthorized, offline, partial failure.
Constraints: compatibility, performance, accessibility, deadlines.
Security and privacy: assets, who can do what, abuse cases, data collected/retained.
Rollout: flag, migration, metrics to watch, rollback.
Open questions: question → proposed default → owner.
```

## 3. Quality bar for each requirement

- **Observable**: describes behavior at a boundary (UI, API, file, message), not internals.
- **Testable**: has an acceptance check that could fail. "Fast", "intuitive", "robust" get a number
  or a concrete scenario, or they get cut.
- **Atomic and numbered** (R1, R2…) so plans, tests, and PRs can cite them.
- **Error paths stated**: what the user sees and what state remains after each failure.
- No solution smuggling ("use Redis") unless it is a real constraint; say why if so.
- Behavior-heavy requirements: Given/When/Then. System or interface rules: an **EARS** sentence
  (`When <trigger>, the <system> shall <response>`; for error paths `If <unwanted condition>,
  then the <system> shall <response>`; `While <state>, ...`). One pattern per requirement.

## Interface and protocol specs (APIs, file formats, wire protocols)

- Normative language per BCP 14 (RFC 2119 + RFC 8174): MUST/SHOULD/MAY have special meaning
  **only in uppercase**, and the spec says so in one line. Every SHOULD states when deviating
  is acceptable; if there is no such case, it is a MUST.
- Mark examples and rationale as informative; only normative text defines conformance. Specify
  the receiver's behavior on invalid or unknown input (reject, ignore, error code).
- Say how it evolves: versioning, extension points, what a client must do with unknown fields.
- Include Security Considerations (threats, mitigations, what is out of scope; mandatory in every
  RFC, guidance in RFC 3552) and Privacy Considerations (data exposed, identifiers, retention;
  RFC 6973 guidance, needed whenever the spec handles personal data).

## 4. Use it

- Plan from it (`task-planning`): each step cites the requirement it satisfies.
- Turn acceptance criteria into tests first where practical (`test-driven-development`).
- When reality forces a change, update the spec in the same PR. A stale spec is worse than none.
- At the end, check every requirement against real evidence (`verification-before-completion`).

## Red flags

| Symptom | Fix |
|---|---|
| Spec longer than the likely diff | Cut to requirements + edge cases + non-goals |
| No non-goals | Scope will creep; add at least two |
| Requirement without an acceptance check | Rewrite it or delete it |
| "TBD" in a requirement | Move to open questions with a default |
| Lowercase "must"/"should" mixed with uppercase in a normative spec | Pick BCP 14 uppercase for requirements; reword the rest |
| No security/privacy section | Add one, even if it says "no new data, no new access" |

Turning the spec into a schedule, estimates and change control: `project-management`.

Product one-pagers, prioritization and launch checklists around the spec: see `product-management`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every requirement is numbered with an acceptance check, non-goals and edge cases are written,
security and privacy are addressed, open questions have defaults, and the user (or ticket
owner) has confirmed or corrected it. Interface specs also define invalid-input behavior and
versioning.
