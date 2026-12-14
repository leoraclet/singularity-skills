---
name: task-planning
description: Turn a multi-step or ambiguous request into an executable plan, run it autonomously with checkpoints, and recover from failures. Covers clarifying requirements, decomposition, plan files, progress tracking, and when to stop and ask. Use when a task needs more than a few steps, touches several files or systems, will run long or across sessions, or the request is vague. Also when asked to plan out a feature with many parts and work through it on your own. Mots-clés FR — planifier une tâche, plan d'action, découpage en étapes, feuille de route, suivi d'avancement, tâche longue, demande vague, reprise après échec, plan de travail, organiser le travail, planifier une fonctionnalité, avancer en autonomie, nombreuses parties
license: MIT
---

# Task Planning and Autonomous Execution

## 1. Clarify (cheaply)

- Extract the **requirements list** from the request: every noun the user expects to exist and
  every verb they expect to happen. Keep it; you'll check against it at the end.
- Ask only when the answer **changes what you build** and can't be found in the code, docs, or
  a sensible convention. Otherwise choose the default, state it in one line, and proceed.
- When and how to ask (stakes × uncertainty, question formats): `asking-clarifying-questions`;
  presenting options: `decision-briefs`.
- Batch questions into one message, each with your recommended answer phrased so "yes" accepts
  it. Never ask the user a fact you can look up in the environment.
- Write the **goal** as: outcome + evidence of success + threshold (number or pass/fail) + scope
  bounds + when to stop and ask. Reject activity-only goals ("investigate X", "improve Y").
  Weak: "make the API faster". Good: "p99 of `GET /orders` < 150 ms on the bench dataset, no
  schema changes; stop if it needs a new cache service."

Feature with undecided behavior: write a short spec first (`writing-specs`). If the user hasn't
thought it through, interview them (one batched round at a time) until you could write it, save
it as `SPEC.md`, and build from that file; it is also the reviewer's checklist.

## 2. Investigate before planning

Read the code/data the task touches and its callers, tests, config. A plan written before
looking is a guess. Note existing patterns to reuse. The best plan extends what's there.

## 3. Decompose

- Break work into steps that are each **small** (one focused change), **verifiable** (has a check
  that can fail), and **ordered by dependency and risk**: do the step most likely to invalidate
  the plan first (spike the unknown API, the hardest algorithm, the migration).
- Each step names: files touched, the change, the check. Example:
  `3. Add retry to fetch() in net/client.py; test: test_client.py::test_retry_on_503 passes.`
- Vertical slices (thin end-to-end path first) beat horizontal layers. You find integration
  problems early.

For anything over ~5 steps or likely to outlive the session, keep state on disk:

- `PLAN.md`: goal, requirements checklist, steps with status, decisions + reasons, open questions.
- `NOTES.md`: findings. Write them down **as you discover them**, at least every few
  searches/reads. Insights held only in context are lost at compaction.
- An error log inside the plan: each failed attempt with what was tried, so you don't repeat it.
- Many features or acceptance tests: keep them as a JSON list (`id`, `description`,
  `verify` steps, `passes: false`). Agents rewrite Markdown checklists freely but edit JSON
  less; only ever flip `passes`, never delete or reword an entry to make it pass.

Re-read the plan before each major decision. On resume or handoff: read the files first, then
`git log --oneline -10` and `git status`/`git diff --stat` to catch work the files don't
record, then run the smoke check (start script + one end-to-end test) **before** new work, so
you don't build on a broken state. A handoff note lists: goal, state, next step, pitfalls, how
to start and test the app, and paths to artifacts (reference them, don't paste them).

## 4. Execute

- One step (one feature) at a time: change → run its check → mark done → next. Don't stack
  unverified changes, and don't one-shot the whole thing: running out of context mid-feature
  leaves half-built work the next session must reverse-engineer.
- Leave every stopping point clean: builds, tests green, progress note updated, committed.
- Keep the plan honest: when reality diverges, **update the plan** before continuing; don't
  silently drift.
- Commit (or checkpoint) at green states so a bad step is cheap to revert.
- **Surgical changes**: edit the narrowest layer that owns the problem; no polish, renames, or
  extras once the step's check passes. Stop when the proof is done.

## 5. When things fail

1. Read the actual error. Reproduce it in isolation.
2. Fix the root cause, not the symptom (see `systematic-debugging`).
3. **Three-strikes rule**: after 3 failed attempts at the same step, stop patching. Re-examine
   the assumption behind the step, or re-plan. If the context is full of failed attempts, log
   them in the plan and continue from a fresh context (`context-efficiency`).
4. Never "fix" by weakening a test, deleting a check, or catching-and-ignoring an error.

## 6. Stop and ask when (cadence for longer work: `collaborative-checkpoints`)

- The next action is destructive or outward-facing (delete data, force-push, deploy, send,
  spend money) and wasn't explicitly authorized.
- Requirements conflict, or the evidence says the request is based on a wrong premise.
- You're about to expand scope well beyond what was asked.

Otherwise keep going; finishing is part of the job.

## 7. Finish

Walk the requirements checklist item by item against real artifacts (`verification-before-completion`).
Existing progress is not completion: don't declare the project done because most items pass.
Report: what was done, what was verified and how, what was skipped or assumed, and any risk.

Planning a human project (WBS, estimates, critical path, risks, status reports): `project-management`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every requirement in the checklist is marked done with its evidence or explicitly reported as
skipped; the plan file matches what happened; and the last state is committed and green.
