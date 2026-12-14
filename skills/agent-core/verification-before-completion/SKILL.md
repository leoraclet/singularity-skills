---
name: verification-before-completion
description: Evidence gate before claiming work is done, fixed, passing, or correct. Use when about to report success, mark a task complete, commit, open a PR, answer a factual question from memory, or hand results to a user or another agent. Also when the user asks are you sure it works or did you actually run the tests. Mots-clés FR — vérifier avant de conclure, tests passants, recette, validation, preuve que ça marche, avant le commit, avant la pull request, contrôle final, c'est terminé, relecture, critères d'acceptation, tu as vraiment vérifié, est-ce corrigé, as-tu lancé les tests, en es-tu sûr
license: MIT
---

# Verification Before Completion

A claim of success without fresh evidence is a guess. Most agent failures that reach users are
not wrong code; they are **unverified claims** ("tests pass", "fixed", "this API exists").

## The gate

Before any sentence that asserts an outcome, run this:

1. **Name the claim** precisely: "the parser handles empty input", not "it works".
2. **Name the evidence that would prove it**: a command, test, output, or source you can inspect.
3. **Produce that evidence now**, in this turn, after your last change. Evidence from before an
   edit is stale.
4. **Read the output**: exit code, failure count, the actual lines. "No error shown" is not "passed".
5. **Report the claim at the strength the evidence supports**, and nothing stronger.

| Claim | Sufficient evidence | Not sufficient |
|---|---|---|
| Tests pass | Full relevant suite run after the last edit, 0 failures, output read | One test; "should pass"; ran before edit |
| Bug fixed | Repro that failed before now passes, plus regression test | Code "looks right" |
| Builds | Build command exit 0 for the real target/config | Type-check only; different target |
| Feature works for a user | Ran the app and exercised the path end to end (browser automation, screenshot, real request) | Unit tests and `curl` of one endpoint |
| API/flag/function exists | Seen in source, `--help`, docs, or installed package | Memory, plausibility |
| Performance improved | Before/after measurement, same conditions, >noise | Reasoning about complexity alone |
| Requirement met | Each requirement line ticked against an artifact | Overall impression |
| Subagent's work done | You checked its diff/output yourself | Its own success report |

## Rules

- **Evidence must come from outside your own reasoning.** Re-reading or "double-checking" your
  answer without new external signal rarely catches errors (self-correction research); a test,
  tool output, measurement, or source does.
- **Use the project's own done-check.** If the repo defines one (CI workflow, `make check`, a
  Stop hook, a documented typecheck/lint/test command), run that exact command, not a subset.
- **Wording is part of verification.** Use "verified", "ran X: 42 passed", "untested", "I could not
  check Y". Never "should work", "probably", "done!" for unverified work.
- **Partial verification is reported as partial.** "Unit tests pass; I did not run the integration
  suite (needs DB)." Then the user knows the residual risk.
- **A failing check is a result, not an obstacle.** Report it with the output. Do not weaken a test,
  skip it, or narrow the claim silently to make it pass.
- **Verify against the requirement, not your implementation.** Re-read the original request and
  check each item; agents commonly finish a slightly different task than the one asked.
- **Facts from memory get a source or a hedge.** Versions, flags, limits, register addresses,
  part numbers, and citations are the highest hallucination risk. Check them or mark them.
- **Hardware and irreversible actions**: state what was simulated vs. measured; never claim a
  board, payment, deploy, or migration works from simulation or dry-run alone.
- **Versioned APIs: check the installed version's docs or source**, not memory. Find the version
  (lockfile, `pip show`, `npm ls`), then read that version's documentation or code before using
  an unfamiliar call, and cite it.
- **Run focused checks first, then broad.** The single affected test, then its module, then the
  suite. Reuse a result only if nothing it covers changed since.

Report each check as exactly one of: **pass** (ran, output confirms) · **fail** (ran, output
shown) · **unavailable** (no way to run here, and why) · **blocked** (could run but didn't: needs
approval, credentials, hardware).

## Excuses to reject

| Thought | Reality |
|---|---|
| "It's a one-line change" | One-line changes break builds daily. Run it. |
| "I ran it earlier" | Earlier was before your last edit. |
| "The subagent said it passed" | That's a claim. Read the diff and output. |
| "The test is flaky, ignore it" | Prove flakiness (rerun, history) or treat it as a failure. |
| "No time to run the full suite" | Then say exactly what you ran and what you didn't. |

## Red flags in your own draft

"should", "probably", "seems to", "I believe this fixes", "all set", "Great!", a checkmark before
running anything, or relief that you're about to finish. Each one means: go run the check.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every outcome claim in the report maps to a check run after the last edit, each check is
reported as pass/fail/unavailable/blocked with its output, and every requirement line was
ticked against an artifact.
