# Testing Strategy: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Testcontainers](https://testcontainers.com/) — real Postgres/Kafka/Redis in tests; Java, Go, Python, Node, .NET, Rust modules.
- [Pact docs](https://docs.pact.io/) — consumer-driven contract testing and `can-i-deploy`.
- [Playwright](https://playwright.dev/) — E2E testing, locators, web-first assertions, trace viewer.
- [Playwright best practices](https://playwright.dev/docs/best-practices) — locator and isolation rules.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Real dependencies in tests | [Testcontainers](https://testcontainers.com/) | MIT; Testcontainers Cloud paid option |
| AWS services locally | [LocalStack](https://www.localstack.cloud/) | Community edition free; Pro paid |
| HTTP stubs (JVM/standalone) | [WireMock](https://wiremock.org/) | Apache-2.0 |
| HTTP mocks (Node) | [nock](https://github.com/nock/nock) / [MSW](https://mswjs.io/) | MIT; MSW also in browsers |
| Contract tests | [Pact](https://pact.io/) + [Pact Broker](https://github.com/pact-foundation/pact_broker) | MIT; PactFlow (paid) hosted broker |
| E2E browser | [Playwright](https://playwright.dev/) | Apache-2.0 |
| Mutation (JS/TS, C#, Scala) | [Stryker](https://stryker-mutator.io/) | Apache-2.0 |
| Mutation (Java) | [PIT](https://pitest.org/) | Apache-2.0 |
| Mutation (Python) | [mutmut](https://github.com/boxed/mutmut) | BSD-3 |
| Mutation (Rust) | [cargo-mutants](https://mutants.rs/) | MIT |
| Flaky repro (Python) | [pytest-repeat](https://github.com/pytest-dev/pytest-repeat), [pytest-randomly](https://github.com/pytest-dev/pytest-randomly) | MPL-2.0 / MIT |
| Parallel tests (Python) | [pytest-xdist](https://github.com/pytest-dev/pytest-xdist) | MIT; `-n auto` |
| Patch coverage gates | [Codecov](https://about.codecov.io/) / [diff-cover](https://github.com/Bachmann1234/diff_cover) | Codecov free for OSS; diff-cover Apache-2.0 |
| Affected-test selection | [Nx](https://nx.dev/) / [Bazel](https://bazel.build/) / [Turborepo](https://turborepo.com/) | MIT / Apache-2.0 / MIT |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Explore and author E2E browser tests | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; accessibility-tree snapshots; keep final tests as code; stdio |
| AWS services locally | [localstack-mcp-server](https://github.com/localstack/localstack-mcp-server) | Official (LocalStack), Apache-2.0; experimental preview; starts LocalStack, deploys IaC |
| CI test failures and logs | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`, `--toolsets actions`; remote or local |

No mature MCP server as of Nov 2026 for Testcontainers, Pact or mutation tools; run them via CLI.

## Learning (books, courses, guides)
- [Martin Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) — tiers and what belongs where.
- [Google Testing Blog](https://testing.googleblog.com/) — flaky tests, test sizes, hermetic tests.
- [Google Testing Blog: Flaky tests at Google and how we mitigate them](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) — flake rates at scale, quarantine and re-run policy.
- [Software Engineering at Google, ch. 11 Testing Overview](https://abseil.io/resources/swe-book/html/ch11.html) — test size (small/medium/large) vs scope, hermeticity.
- *Software Engineering at Google* ([free online](https://abseil.io/resources/swe-book)) — chapters on testing at scale, test doubles, larger tests.
- [Martin Fowler: Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) — causes of flakiness and fixes.

## Quick references and cheat sheets
- [Playwright locators](https://playwright.dev/docs/locators) — role-based locator reference.

## Communities / where experts answer
- [Ministry of Testing](https://www.ministryoftesting.com/) — testing community and forum.
- [Pact Foundation Slack](https://slack.pact.io/) — contract-testing questions.
