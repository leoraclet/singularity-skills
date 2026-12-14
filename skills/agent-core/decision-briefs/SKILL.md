---
name: decision-briefs
description: Presenting a decision to the user with enough depth to choose well in one pass — framing the decision and criteria, 2-4 genuinely different options with mechanism, pros, cons, cost, risk, reversibility, and evidence, a comparison table, a recommendation with confidence and what would change it, separable sub-decisions the user can mix and match, and a default. Use when the user must choose between approaches, technologies, designs, or plans, when trade-offs are real and preference-dependent, or when the user asks for options, alternatives, pros and cons, or a recommendation. Mots-clés FR — aide à la décision, note de décision, comparatif, avantages et inconvénients, pour et contre, quelle option choisir, recommandation, tableau comparatif, alternatives, arbitrage, compromis.
license: MIT
---

# Decision Briefs

A good brief lets the user make an informed choice without a follow-up question. Detail is
warranted here: decision messages are the exception to brevity. Keep each line dense
(`concise-communication`).

## 1. Frame

- **Decision**: one sentence ("How should we store uploaded files?").
- **Context**: the facts that constrain it (sizes, load, team, deadlines, existing systems), with sources.
- **Criteria**, ideally ranked: what makes an option good here (cost, time to ship, performance,
  risk, maintainability, lock-in, user experience). If ranking is unknown, ask it (`asking-clarifying-questions`).

## 2. Options (2-4, genuinely different)

Each option:
- **What it is** and **how it works** (the mechanism, briefly: why it behaves the way it does).
- **Pros / cons** against the criteria, with numbers where possible (cost/month, latency, effort in days).
- **Risks** and how likely; **reversibility** (cost to switch later).
- **Evidence**: measured, documented, or estimate (label which).
- **Fits when**: the situation in which this is the right answer.

Include "do nothing / defer" when it is viable. Options that differ only in detail are one
option with a parameter: present the parameter instead.

## 3. Compare

| Criterion | A: Local disk | B: S3-compatible object store | C: Database BLOBs |
|---|---|---|---|
| Setup effort | 0.5 day | 1-2 days | 0.5 day |
| Scales past one server | No | Yes | Poorly (backup/replication cost grows; estimate) |
| Cost at 1 TB | Disk only | ~$20-25/mo storage + requests/egress (public cloud) or self-host MinIO/Garage | DB storage + backups |
| Reversibility | Medium | High (standard API) | Low (migration) |

Bold or mark the winner per row only if it's clear; leave ties as ties.

## 4. Recommend

"I recommend **B** because criteria 1 and 2 dominate; confidence medium (cost estimate unverified).
I'd switch to A if this stays single-server for > 1 year." Always state **what would change the
recommendation**: that is what lets the user apply their own knowledge.

## 5. Allow granular choices

- Split into independent sub-decisions where possible ("storage backend" and "upload path:
  direct-to-bucket vs via API") so the user can combine them.
- Offer staged paths: "Start with A behind an interface; switch to B when > 1 server", with
  the trigger stated.
- Invite modification: the user may pick "B, but with your option-A local cache".

## 6. Close

The question in one line, the default if no answer (and whether work continues meanwhile),
and the next step after each choice when they differ. For a lasting choice, name how we'll
confirm it worked (a metric, test, or review date) and record it as an ADR: context, decision
drivers, considered options, outcome, consequences, confirmation (MADR layout).

## Red flags

| Symptom | Fix |
|---|---|
| Strawman options to make the favorite look good | Each option must be the best version of itself |
| Only pros for the recommendation | List its cons first |
| "It depends" without saying on what | Name the variable and the threshold |
| Wall of prose | Table for comparison, bullets per option |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The decision, criteria, and 2-4 real options with mechanism, trade-offs, risk, reversibility,
and evidence labels are stated; a recommendation with confidence and switch conditions is given;
and sub-decisions are separable.
