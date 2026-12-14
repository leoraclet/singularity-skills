---
name: testing-strategy
description: Choosing and running the right mix of tests for a system — integration tests with real dependencies, contract tests, end-to-end tests, mutation testing, coverage gates, and diagnosing and fixing flaky tests. Use when planning test coverage for a service or app, setting up Testcontainers, Pact, or Playwright, deciding what to mock, tests are flaky or slow, or evaluating whether a test suite actually catches bugs. Mots-clés FR — stratégie de tests, tests d'intégration, tests de bout en bout, tests de non-régression, tests instables, tests flaky, couverture de code, mocks, tests de contrat, recette, assurance qualité, suite de tests lente
license: MIT
---

# Testing Strategy

The unit-level loop is in `test-driven-development`; this skill is about the suite as a whole.

## Mix for a typical service

- Classify tests by **size** (resource scope), not by name: small = one process, no network,
  disk, sleep, or real clock; medium = one machine, localhost services (containers) allowed;
  large = multiple machines or external systems. Small and medium tests must be hermetic.
  Never point automated tests at production systems.
- **Push tests down**: put each check at the lowest level that can catch it. A higher-level
  failure with no lower-level failure → add the lower-level test. Delete higher-level tests
  that only repeat lower-level coverage; E2E does not re-test edge cases.

- **Integration tests against real dependencies** (Testcontainers: Postgres, Kafka, Redis,
  LocalStack) give the most confidence per test. Each test creates its own data; no shared
  global seed.
- Assert all **five outcomes**: the response, the DB state, outgoing calls (mocked at the
  network edge: WireMock/nock/MSW), messages published, logs/metrics where they're contractual.
- **Don't mock what you don't own.** Wrap third-party APIs behind your interface; verify the
  boundary with consumer-driven **contract tests** (Pact; gate deploys with `can-i-deploy`).
  Keep fakes honest: run the same contract tests against the fake and the real service.
- **E2E**: only a few critical user journeys. Playwright: role-based locators (auto-wait),
  web-first assertions (`await expect(loc).toBeVisible()`), never `waitForTimeout`,
  `trace: 'on-first-retry'`.

## Flaky tests

Reproduce by looping: `pytest --count=200 -x` (pytest-repeat), `go test -count=100 -race`,
`jest` in a loop. Fix by cause:

| Cause | Fix |
|---|---|
| Order dependence / shared state | Randomize order (`pytest-randomly`, `jest --randomize`, `go test -shuffle=on`); isolate data |
| Time | Inject/freeze the clock |
| Async waits | Poll for the condition with a timeout; never fixed sleeps |
| Ports/files | Bind port 0; per-test temp dirs |
| Concurrency | Race detectors; deterministic schedulers |
| External services | Containers or fakes at the network edge |

Track flake rate per test from CI history (same commit, different result). Quarantine with
an owner and a deadline; never blanket-retry the suite. A retry that passes is still a
failure to investigate: it can be a real race in production code.

## Is the suite any good?

- **Mutation testing** on changed code (Stryker, PIT, mutmut, cargo-mutants): surviving mutants
  show untested logic. Don't chase 100% (equivalent mutants); weigh survivors by what the code does.
- Gate on **diff/patch coverage and branch coverage**, not a global line percentage.
- Every production bug gets a regression test at the lowest level that reproduces it.

## Speed

Parallelize (`pytest -n auto`, Jest workers, `go test -p`); share expensive containers per
worker, not per test; order CI stages by speed (fast, narrow tests first) and split slow tiers into separate jobs; run only affected tests on PRs
when the build tool supports it (Nx, Bazel, Turborepo, `pytest --lf` locally).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The suite has a stated mix by size with hermetic small/medium tests, critical journeys have
E2E coverage and nothing else does, contracts gate deploys, the flake rate is tracked with
quarantined tests owned, and mutation testing or diff coverage on changed code shows no
untested logic that matters.
