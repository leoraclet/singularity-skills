---
name: code-review
description: High-signal code review of a diff, PR, or file — correctness first, then security, reliability, performance, and maintainability, with findings verified and ranked to minimize false positives. Use when asked to review code or a PR, before merging your own changes, or when auditing a change for bugs. Mots-clés FR — revue de code, relecture de code, relire une merge request, relecture de pull request, vérifier un diff, détecter des bugs, qualité du code, avant fusion, audit de code
license: MIT
---

# Code Review

The value of a review is **true bugs found per minute of the author's attention**. Ten nitpicks
bury the one real bug. Verify every finding before reporting it.

## 1. Understand the change

- Read the PR description / task: what is this *supposed* to do? Review against that.
- Read the diff, then **the code around it**: callers of changed functions, the types they
  receive, the tests. Most bugs live at the boundary between changed and unchanged code.
- For large diffs: skim the whole thing first, then go deep on the riskiest files (auth, money,
  concurrency, persistence, parsing, public APIs).
- **Design first**: if the approach is wrong (or the change shouldn't exist), say so
  immediately with an alternative and stop; line comments on code that will be rewritten waste
  both sides' time. Diffs far over ~400 changed lines: ask for a split rather than skimming.

## 2. Hunt, in priority order

1. **Correctness**: wrong logic, inverted conditions, off-by-one, null/empty/missing cases,
   unhandled error paths, wrong units, partial failures leaving inconsistent state, behavior
   change for existing callers, edge cases the tests don't cover.
2. **Security** (trust boundaries): injection (SQL/shell/template/path), authz checks missing on
   new endpoints, secrets in code/logs, unsafe deserialization, SSRF, user-controlled sizes or
   paths. See `secure-code-review` for depth.
3. **Concurrency & resources**: races on shared state, check-then-act, missing locks or awaits,
   leaks (files, connections, goroutines), unbounded growth (caches, queues, retries).
4. **Performance where it matters**: N+1 queries, O(n²) on user-sized input, work in hot loops,
   sync I/O on hot paths. Ignore micro-optimizations.
5. **Maintainability**: duplicated logic that will diverge, misleading names, dead code, missing
   tests for new branches, needless complexity.
6. **Change-shaped risks** the diff hides: schema/data migrations (reversible? locking on big
   tables? old code running against the new schema during deploy?), wire/serialized formats and
   public APIs (breaking for existing clients? see `api-design`), config/flag defaults, new
   dependencies (maintained, license, pinned), missing logs/metrics for the new failure modes.
7. **Tests**: would they fail if the change were reverted? Assertions on behavior, not on mocks;
   new branches and error paths covered.
8. **Generated or AI-written code**: confirm every imported function, flag, and API really
   exists in the pinned version; look for plausible-but-invented calls, swallowed errors, and
   tests that assert what the code does rather than what it should do.

Also check the two **compliance axes** explicitly. **Spec**: does it do what the issue/PR asked,
completely, and nothing unrequested? **Standards**: does it break a rule the repo documents
(`CONTRIBUTING`, `AGENTS.md`/`CLAUDE.md`, lint config)? Quote the rule when you flag it.

## 3. Verify each finding

For each candidate, construct the **concrete failure**: specific input/state → wrong
result/crash. If you can't, it's a question, not a bug. Check that the "missing" check isn't
handled by a caller, framework, type, or middleware. Run or write a test when cheap.
Drop anything you can't substantiate. On large reviews, have a fresh-context subagent try to
refute each finding and keep only the survivors.

**Not findings** (drop them): pre-existing issues the diff didn't touch or worsen (mention
separately at most) · anything a linter/type-checker/compiler in CI will catch · pure style
preferences not in the repo's rules · code explicitly suppressed with a reasoned comment.

## 4. Report

- Rank: **blocking** (bug, security, data loss) → **should fix** → **nit** (optional, few).
- Each finding: `file:line` · what's wrong · failure scenario · suggested fix.
- Be direct and specific; critique code, not people. Say what's good only when it's informative.
- If nothing important survives verification, say so. An empty review is a valid result.
- Approval bar (Google eng-practices): approve once the change **clearly improves code
  health**, even if imperfect; don't hold it for polish. Prefix optional polish with `Nit:`.
- Human team reviews: first response within one business day; unresolved disagreement goes to
  a synchronous chat, then the owner/lead, never left idle.

## Receiving review

Evaluate each comment technically before acting: reproduce the claimed problem, check it against
the codebase. Implement what's correct, push back with evidence on what isn't, ask about what's
unclear *before* implementing anything. Skip performative agreement, and apply a YAGNI check to
suggested "nice-to-have" extras.

## Reviewing your own change

Before declaring done: re-read your diff as a stranger would, run the checks above, and look
for leftover debug code, commented-out blocks, TODOs, and unrelated edits.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Every reported finding has a concrete failing input/state (or a test) and a `file:line`.
- Callers of every changed public function were read, and tests were checked to fail without the change.
- Findings are ranked; style nits are few and labeled; or the review states that nothing blocking was found.
