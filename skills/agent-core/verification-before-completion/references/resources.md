# Verification Before Completion: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) — give the agent a way to verify its work (tests, screenshots, expected output).
- [Anthropic: Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) — citing sources, allowing "I don't know", verification by quotes.
- [Google engineering practices: code review](https://google.github.io/eng-practices/review/) — what a reviewer must actually check.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Run one test, then the suite | [pytest](https://docs.pytest.org/) / [Vitest](https://vitest.dev/) / `go test -run` | MIT; select tests by name or node id |
| Prove flakiness | [pytest-rerunfailures](https://github.com/pytest-dev/pytest-rerunfailures) or `go test -count=N` | MPL-2.0; rerun to show it, not to hide it |
| Before/after performance | [hyperfine](https://github.com/sharkdp/hyperfine) | MIT/Apache-2.0; statistics beat a single timing |
| Regression bisect | [git bisect](https://git-scm.com/docs/git-bisect) | GPL-2.0; find the change that broke it |
| Check a fact/API exists | Installed source, `--help`, versioned docs | See `source-driven-development` |
| CI as independent evidence | [GitHub Actions](https://docs.github.com/en/actions) | Free tier; `gh run watch --exit-status` |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Check a UI change in a real browser | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; accessibility-tree based; stdio |
| Read CI runs and logs as evidence | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--toolsets actions --read-only`; `gh run watch` via shell also works |

## Learning (books, courses, guides)
- [Software Engineering at Google (free online)](https://abseil.io/resources/swe-book) — testing chapters: test sizes, flakiness, what "green" means.
- [Google Testing Blog: Flaky tests at Google](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) — why flakes must be proven, not assumed.
- [Chain-of-Verification (Dhuliawala et al., 2023)](https://arxiv.org/abs/2309.11495) — planning verification questions reduces hallucination.
- [LLMs Cannot Self-Correct Reasoning Yet (Huang et al., 2023)](https://arxiv.org/abs/2310.01798) — re-reading your own work is weak; use external evidence.
- [obra/superpowers verification skill](https://github.com/obra/superpowers) — MIT; origin of the evidence-gate pattern for agents.
- [When Can LLMs Actually Correct Their Own Mistakes? (Kamoi et al., TACL 2024)](https://arxiv.org/abs/2406.01297) — self-correction works with reliable external feedback, rarely without.
- [Anthropic: Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — end-to-end testing caught what unit tests and curl missed.
