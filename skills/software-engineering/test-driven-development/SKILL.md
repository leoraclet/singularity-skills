---
name: test-driven-development
description: Red-green-refactor workflow and test design — writing the failing test first, choosing what to test, avoiding brittle or vacuous tests, and handling legacy code without tests. Use when implementing a feature or bug fix, adding tests, deciding test strategy, or when tests are flaky, slow, or don't catch bugs. Also when the user wants to write tests before the code (test-first). Mots-clés FR — développement piloté par les tests, TDD, tests unitaires, écrire les tests d'abord, rouge vert refactorisation, tests fragiles, couverture de tests, code legacy sans tests, ajouter des tests, tests lents, correction de bug, tests avant le code
license: MIT
---

# Test-Driven Development

## The loop

0. **Test list**: write down the behaviors (scenarios, edge cases, things that must keep
   working) before coding. Behaviors only, no design decisions. Add to it as you learn.
1. **Red**: pick one item and turn it into one concrete test; don't write the whole list as
   tests up front. Run it. **Watch it fail for the right
   reason** (assertion on the behavior, not an import error or typo). A test you never saw fail
   proves nothing.
2. **Green**: write the simplest code that passes. Run the test and the nearby suite. No
   refactoring in this step, and never paste the actual output into the expected value.
3. **Refactor**: clean up names/duplication with tests green. Run again. Duplication is a
   hint, not a command: don't abstract before the design is clear.
4. Repeat until the list is empty. Commit at green.

Bug fix = same loop: the first test is the bug's repro.

## What to test

- **Behavior through the public interface**, not internals. Tests that mirror implementation
  break on every refactor and catch nothing.
- Per unit, cover: the happy path, each boundary (0, 1, max, empty, exactly-at-limit), each error
  path, and each branch the requirements mention.
- One behavior per test; name it as a sentence: `rejects_expired_token`, `rounds_half_to_even`.
- Arrange-Act-Assert; assert on specific values, not just "no exception" or "not None".

## Test quality checks

- **Mutation thought-test**: if I flipped `<` to `<=` or deleted this line, would a test fail?
  If not, the test is vacuous there.
- No logic in tests (loops/ifs computing expected values reimplement the bug). Use literal
  expected values or a trusted oracle.
- Deterministic: inject clock, randomness (seeded), network, and filesystem; no `sleep` for sync.
- Fast: unit tests in ms. Push slow integration tests to a separate tier, but keep some.
- **Mock at boundaries you don't own** (network, clock, hardware), not your own collaborators by
  default. Over-mocking tests the mocks. Never assert on a mock's behavior instead of the code's.
- Don't add test-only methods/flags to production code; restructure for injection instead.

## Test pyramid (adjust per domain)

Many unit tests → fewer integration tests (real DB/filesystem, contracts between modules) → few
end-to-end tests of critical user paths.

**Property-based tests** (Hypothesis, fast-check, proptest, QuickCheck) for parsers, serializers,
math, data structures. Useful property types: round-trip (`decode(encode(x)) == x`), invariant
(sorted output is a permutation and ordered), oracle (matches a slow reference implementation),
idempotence (`f(f(x)) == f(x)`), metamorphic (scaling input scales output). Two ways a property
test silently tests nothing: the property restates the implementation, or `assume()`/filters
reject almost every generated input (check the generation stats).

## Legacy code with no tests

1. Write **characterization tests** that pin current behavior (even if wrong) around the area
   you'll change.
2. Find a seam (parameter, interface, function boundary) to inject dependencies.
3. Make the change under the tests; then fix incorrect pinned behavior deliberately, one test at
   a time.

## Never

Weaken or delete a failing test to get green · `skip` without a tracked reason · assert only
that code runs · write all tests after the code and call it TDD · commit with a red suite.

Embedded: run logic on the host with HAL fakes (Unity/CMock, GoogleTest); keep hardware-in-loop
tests for drivers and timing. See `firmware-testing`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every item on the test list is a test that was seen failing for the right reason and now
passes, the full suite is green, no assertion was weakened or deleted to get there, and the
refactor step left no duplication you would not defend in review.
