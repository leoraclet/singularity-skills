# Kotlin Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Kotlin docs](https://kotlinlang.org/docs/home.html) — language, stdlib, Multiplatform, "What's new" per release.
- [Kotlin releases](https://kotlinlang.org/docs/releases.html) — release cadence and current versions.
- [Kotlin language specification](https://kotlinlang.org/spec/) — formal semantics.
- [Kotlin coding conventions](https://kotlinlang.org/docs/coding-conventions.html) — the style ktlint enforces.
- [Coroutines guide](https://kotlinlang.org/docs/coroutines-guide.html) — scopes, cancellation, exceptions, Flow.
- [KEEP](https://github.com/Kotlin/KEEP) — Kotlin language evolution proposals.
- [Android developers](https://developer.android.com/) — Jetpack Compose and architecture guides.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Build | [Gradle](https://gradle.org/) (Kotlin DSL) | Apache-2.0; Maven works via `kotlin-maven-plugin` |
| IDE | [IntelliJ IDEA](https://www.jetbrains.com/idea/) / [Android Studio](https://developer.android.com/studio) | Free editions; best Kotlin support |
| Format + lint | [ktlint](https://github.com/pinterest/ktlint) | MIT; official style |
| Alternative formatter | [ktfmt](https://github.com/facebook/ktfmt) | Apache-2.0; google-java-format-like |
| Static analysis | [detekt](https://github.com/detekt/detekt) | Apache-2.0 |
| Tests | [Kotest](https://github.com/kotest/kotest) / [JUnit](https://junit.org/) | Apache-2.0 / EPL-2.0 |
| Mocks | [MockK](https://github.com/mockk/mockk) | Apache-2.0 |
| Flow testing | [Turbine](https://github.com/cashapp/turbine) | Apache-2.0 |
| Coverage | [Kover](https://github.com/Kotlin/kotlinx-kover) | Apache-2.0; JetBrains |
| Benchmarks | [kotlinx-benchmark](https://github.com/Kotlin/kotlinx-benchmark) | Apache-2.0; JMH on JVM |
| Dependency updates | [Gradle Versions Plugin](https://github.com/ben-manes/gradle-versions-plugin) / [Renovate](https://docs.renovatebot.com/) | Apache-2.0 / AGPL-3.0 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); LSP-backed, Kotlin support via a language server; stdio |

No mature MCP server as of Nov 2026 for Gradle, ktlint, or detekt; run them via shell.

## Learning (books, courses, guides)
- [Kotlin Koans](https://play.kotlinlang.org/koans/overview) — interactive language exercises.
- *Kotlin in Action*, 2nd ed. (Aigner, Elizarov, Isakova, Jemerov) — language and coroutines.
- *Effective Kotlin* (Marcin Moskała) — idioms and API design.
- [Kotlin Multiplatform docs](https://www.jetbrains.com/help/kotlin-multiplatform-dev/get-started.html) — project setup and sharing code.

## Quick references and cheat sheets
- [Kotlin idioms](https://kotlinlang.org/docs/idioms.html) — common constructs at a glance.
- [Coroutine exceptions handling](https://kotlinlang.org/docs/exception-handling.html) — propagation rules.
- [detekt rule sets](https://detekt.dev/docs/rules/comments) — what each rule checks.

## Communities / where experts answer
- [Kotlin Slack](https://slack-chats.kotlinlang.org/) — public archive of the official Slack (#coroutines, #multiplatform).
- [Kotlin Discussions](https://discuss.kotlinlang.org/) — forum.
- [Stack Overflow `kotlin` tag](https://stackoverflow.com/questions/tagged/kotlin) — specific questions.
