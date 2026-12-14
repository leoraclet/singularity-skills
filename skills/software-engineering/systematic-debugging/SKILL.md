---
name: systematic-debugging
description: Root-cause debugging for software and firmware, including flaky and intermittent failures. Use when encountering any bug, test failure, crash, hang, wrong output, regression, or unexpected behavior, and especially when a quick fix already failed or you are tempted to patch a symptom. Also for a test that fails one run in twenty on CI, or an app crashing in production since the last update with no obvious cause. Mots-clés FR — débogage, déboguer, corriger un bug, trouver la cause racine, bug intermittent, plantage, test qui échoue, régression, comportement inattendu, erreur inexplicable, le programme plante, diagnostic de panne, test qui échoue de temps en temps, plante en prod, depuis la dernière mise à jour, d'où vient le problème
license: MIT
---

# Systematic Debugging

**No fix without a root cause.** Guess-and-patch produces new bugs and hides the old one.
The procedure is faster than thrashing even when it feels slower.

## Phase 1: Build the feedback loop

Building a fast, reliable signal for "is the bug present?" **is** most of debugging.

- Get the **exact** failure: full error text, stack trace, inputs, environment, versions, commit.
  Read the whole message; the answer is often in line 2 of the trace.
- Pick the cheapest loop that shows the symptom, in roughly this order: failing unit test →
  scripted request (`curl`, CLI invocation) diffed against expected output → replay of a captured
  input/trace → throwaway harness that calls the suspect code directly → fuzz/stress loop →
  `git bisect run` → differential run (old vs. new version, same input) → scripted manual steps.
- Tighten it: **faster** (seconds, not minutes), **sharper** (asserts the symptom itself, not
  "something failed"), **deterministic** (pin time, random seeds, ordering, network).
- Intermittent? Don't chase a perfect repro; **raise the reproduction rate** (loop 200×, add load,
  shrink timing windows, run tests in random order) and record the rate. You'll need it to prove
  the fix.
- Hang or deadlock: dump every thread's stack before anything else (`py-spy dump --pid`,
  `python -m pdb -p PID` and `python -m asyncio pstree PID` on 3.14+, `gdb -p PID -batch -ex
  'thread apply all bt'`, `jstack`, Go `SIGQUIT`).
- **Done when** you have one command, already run, whose output shows the failure.

## Phase 2: Isolate

- **What changed?** `git log`/`git bisect` between last-good and first-bad; diff configs,
  dependency versions (lockfiles), environment, data. `git bisect run ./check.sh`: exit 0 =
  good, 1-127 = bad, except 125 = skip (untestable commit, e.g. doesn't build).
- **Binary search the space**: inputs (shrink the input until the bug just persists), code path
  (comment out / stub halves), time (bisect), layers (does the raw request fail without the UI?).
- **Trace data backward**: from the wrong value, find where it was produced, then where *its*
  inputs came from, until you reach the first incorrect value. The bug is there, not where it
  crashed.
- Compare with a **working example** of the same thing (another call site, an older version, the
  reference implementation) and list every difference.

## Phase 3: Hypothesize and test

- Keep a **debugging log** (file or scratch notes): each hypothesis, the experiment, the
  prediction, the result. It stops you re-running refuted ideas and is the handoff if you
  stop or escalate.
- Write the hypothesis down: "X happens because Y; if so, then Z should be observable."
- Test **one variable at a time** with the cheapest decisive experiment (a print, an assert, a
  debugger breakpoint, a unit test). Predict the result before running it.
- Refuted → discard it fully; don't stack half-believed theories.
- **3 failed fixes → stop.** The mental model is wrong. Re-read the code you assumed correct,
  question the architecture, check the environment (wrong binary, stale build, cached artifacts,
  wrong config file loaded).

## Phase 4: Fix and prevent

1. Write/keep the failing test first.
2. Fix the root cause in the shared place, once. Grep for the same pattern elsewhere.
3. Run the repro (now passes), the regression test, and the surrounding suite.
4. For intermittent bugs: rerun the loop and show the failure rate dropped to 0 over enough
   trials to matter.
5. Remove debug prints/instrumentation you added.

## High-yield suspects (check early)

Off-by-one/boundaries · null/empty/unset · stale cache or build artifact · wrong environment or
config file · timezone/locale/encoding · integer overflow, float comparison · shared mutable state
and races · error swallowed upstream (empty `catch`, ignored return code) · mismatched versions
between components · test pollution / order dependence · async not awaited.

Firmware/hardware extras: uninitialized peripheral clock, missing `volatile`, ISR priority or
reentrancy, stack overflow, watchdog reset masquerading as a crash, power/brown-out, wrong pin
mux. See `embedded-c-firmware` and `hardware-debugging`.

## Don'ts

Change several things at once · "fix" by adding retries/sleeps/try-except around the symptom ·
disable the failing test · declare fixed without rerunning the original repro.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The original repro command now passes, a regression test that failed before the fix passes
after it, the surrounding suite is green, the root cause is stated in one sentence (what was
wrong and why it produced the symptom), and for intermittent bugs the post-fix failure rate
over N runs is reported.
