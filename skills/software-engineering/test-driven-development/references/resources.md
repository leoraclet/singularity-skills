# Test-Driven Development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [pytest](https://docs.pytest.org/) — fixtures, parametrize, markers.
- [Vitest](https://vitest.dev/) / [Jest](https://jestjs.io/) — JS/TS unit testing.
- [Go testing package](https://pkg.go.dev/testing) — table tests, subtests, fuzzing.
- [Rust: writing tests](https://doc.rust-lang.org/book/ch11-00-testing.html) — unit and integration test layout.
- [JUnit 5](https://junit.org/junit5/docs/current/user-guide/) — JVM testing, parameterized tests.
- [GoogleTest](https://google.github.io/googletest/) — C++ tests and mocks; also for host-side firmware tests.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Property-based (Python) | [Hypothesis](https://hypothesis.readthedocs.io/) | MPL-2.0; shrinking, generation stats |
| Property-based (JS/TS) | [fast-check](https://fast-check.dev/) | MIT |
| Property-based (Rust) | [proptest](https://github.com/proptest-rs/proptest) | MIT/Apache-2.0 |
| Property-based (Haskell, origin) | [QuickCheck](https://hackage.haskell.org/package/QuickCheck) | BSD-3 |
| Embedded unit tests | [Unity / CMock](https://www.throwtheswitch.org/) | MIT; C on host with fakes |
| Clock control | [freezegun](https://github.com/spulec/freezegun) / Vitest fake timers | Apache-2.0 / MIT |
| Approval / characterization | [ApprovalTests](https://approvaltests.com/) | Apache-2.0; pin legacy behavior |
| Mutation check of tests | See `testing-strategy` resources | Stryker, PIT, mutmut, cargo-mutants |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No TDD-specific MCP server as of Nov 2026; run the test runner via shell for a fast red/green loop. See `testing-strategy` for Playwright and LocalStack servers.

## Learning (books, courses, guides)
- *Test-Driven Development: By Example* (Kent Beck) — the original red-green-refactor walkthrough.
- *Growing Object-Oriented Software, Guided by Tests* (Freeman and Pryce) — outside-in TDD, mocking roles not objects.
- *Working Effectively with Legacy Code* (Michael Feathers) — characterization tests and seams.
- *Unit Testing Principles, Practices, and Patterns* (Vladimir Khorikov) — what makes tests valuable vs brittle.
- [Martin Fowler: Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html) — test doubles vocabulary.
- [Kent Beck: Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd) — the loop starting from a test list, with the common mistakes at each step.

## Quick references and cheat sheets
- [Hypothesis: what you can generate](https://hypothesis.readthedocs.io/en/latest/data.html) — strategy reference.

## Communities / where experts answer
- [Software Engineering Stack Exchange `tdd` tag](https://softwareengineering.stackexchange.com/questions/tagged/tdd) — test-design questions.
