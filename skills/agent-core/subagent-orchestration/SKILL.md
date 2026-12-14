---
name: subagent-orchestration
description: When and how to delegate work to subagents or parallel workers — splitting tasks, writing briefs, isolating context, and verifying results. Use when a task has independent parts, needs wide reading that would flood your context, benefits from an unbiased second opinion, or when coordinating multiple agents. Mots-clés FR — sous-agents, déléguer, tâches en parallèle, agents multiples, orchestration, découper une tâche, rédiger un brief, second avis, vérifier le travail délégué, recherche à grande échelle.
license: MIT
---

# Subagent Orchestration

A subagent costs a full context of its own and returns only a summary; both handoffs lose
detail. Delegate when that trade pays off. Rough cost: an agent uses ~4× the tokens of a chat
turn, a multi-agent run ~15×; a fresh subagent must also re-gather context you already have,
so it can be slower than doing the work yourself.

## Delegate or not

| Delegate | Do it yourself |
|---|---|
| Reading ≫ returning (survey 30 files, research a topic) | A lookup whose target you know |
| Truly independent parts that can run in parallel | Steps that depend on each other's results |
| Review that must not be anchored on your reasoning | A check that takes 1-3 tool calls |
| Context isolation (noisy logs, big data) | Work that needs your accumulated context |
| Breadth-first research over many sources | Most coding: tightly coupled edits, shared state, real-time coordination |

## Splitting

- Split along **independent boundaries**: separate files, modules, sources, or questions.
  Two agents editing the same file = conflicts; give each one ownership of disjoint paths.
- Fewer, well-scoped agents beat many tiny ones. Each one has a fixed spin-up cost.
  Scale to the task: a simple lookup = no subagent (3-10 tool calls yourself); a comparison =
  2-4 agents; only broad research justifies more, each with a distinct slice.
- Launch independent agents in one turn so they run in parallel, not one after another.
- Keep the **integration step** (merging results, final edits, final verification) for yourself.

## The brief (the agent knows only what you write)

1. **Goal** and why it matters: one or two sentences.
2. **Context**: relevant paths, constraints, what's already been ruled out.
3. **Scope**: exactly what to do and what not to touch (e.g. "read-only", "only `src/net/`"),
   and what sibling agents cover, so two agents don't research the same slice.
4. **Tools and sources**: which to use and which to distrust (primary docs over SEO pages).
5. **Output contract**: format, length cap (~1-2k tokens), and what each item must contain,
   e.g. "ranked list; each item: file:line, claim, evidence, confidence". Large outputs (code,
   reports, data) go to a file; the agent returns the path.
6. **Done criteria and budget**: how it knows it's finished, and a stop rule ("stop once 3
   independent sources agree", "≤ 15 tool calls") so it doesn't keep searching.

Don't hand over your hypothesis when you want independent judgment. Give the evidence, not
your conclusion, or you'll get your conclusion back.

## Patterns

- **Fan-out / fan-in**: N parallel researchers on different sources → you synthesize.
- **Writer / reviewer**: one agent produces, a fresh one reviews against the spec with no access
  to the writer's reasoning. Ask for correctness gaps against the spec, ranked, and say "skip
  style": a reviewer told to find problems always finds some, and fixing every nit adds bloat.
  Enforce read-only with the agent's tool list, not with a sentence in the brief.
- **Plan / execute**: one task per agent from a written plan; you review each diff before the next.
- **Adversarial verify**: for each finding, a separate agent tries to refute it; keep survivors.

## Verifying results

Subagent reports are claims, written in the same confident tone whether right or wrong. Before
relying on one: spot-check its key evidence (open the cited file:line, rerun the command),
check it answered the question asked, and treat "all done, tests pass" as unverified until
you've seen the output. See `verification-before-completion`.

Use the cheapest model tier that can do a simple job (link checks, collecting imports); keep
the strong model for judgment.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each delegation passed the table above; briefs named goal, scope, sibling boundaries, output
contract, and stop rule; and every result you relied on was spot-checked against its evidence.
