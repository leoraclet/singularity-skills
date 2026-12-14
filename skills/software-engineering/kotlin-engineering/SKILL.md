---
name: kotlin-engineering
description: Modern, production-grade Kotlin 2.x practice with the K2 compiler — Gradle Kotlin DSL builds and version catalogs, idioms (data and sealed classes, value classes, scope functions), null safety at Java interop boundaries, coroutines with structured concurrency, Flow, ktlint and detekt, testing with Kotest or JUnit plus MockK and kotlinx-coroutines-test, and Kotlin Multiplatform. Use when writing, reviewing, or setting up a Kotlin project (JVM server, Android, or Multiplatform), migrating Java code to Kotlin, debugging coroutine leaks, cancellation, or Flow behaviour, or fixing a Kotlin-specific gotcha. Mots-clés FR — développement Kotlin, programmation en Kotlin, coroutines, application Android, migration de Java vers Kotlin, tests unitaires Kotlin, Gradle, null safety, débogage, multiplateforme, bibliothèque Kotlin
license: MIT
---

# Kotlin Engineering

Follow the repo's existing Kotlin version, build, and style first; for new projects use the
defaults below. JVM fundamentals (JDK choice, JFR, deserialization, SQL safety) are in
`java-engineering`.

## Toolchain

- Kotlin 2.x, K2 compiler (default since 2.0). Releases: language release every ~6 months
  (2.x.0), tooling release 3 months later (2.x.20); check kotlinlang.org/docs/releases for current.
- Gradle with Kotlin DSL (`build.gradle.kts`), wrapper committed, versions in
  `gradle/libs.versions.toml`, shared config in convention plugins (`build-logic/`), not
  `allprojects {}`. Set `kotlin { jvmToolchain(25) }` (or the project's LTS JDK).
- Compiler: `allWarningsAsErrors = true` for new code; `-Xjsr305=strict` only for old JSR-305
  annotated libraries (JSpecify annotations are already enforced strictly).
- Style: ktlint (official Kotlin style; via Spotless or the ktlint Gradle plugin) for format,
  detekt for code smells and complexity. Commit `.editorconfig`. Alternative formatter: ktfmt.

```bash
./gradlew build              # compile + tests + checks
./gradlew ktlintFormat detekt   # or spotlessApply detekt, per the plugin in use
./gradlew dependencyUpdates     # with the ben-manes versions plugin, or Renovate
```

## Idioms

- `val` by default; `data class` for value carriers (`copy` for updates); `sealed interface` +
  exhaustive `when` (no `else`) for closed hierarchies; `@JvmInline value class` for typed IDs.
- Collections: read-only `List`/`Map` in APIs; they are views, not immutable, so do not
  expose a `MutableList` cast to `List`. `Sequence` only for long or lazy chains.
- Scope functions: `?.let` for null handling, `apply` for configuration, `also` for side
  effects; avoid nesting them, name the variable instead.
- Errors: exceptions for failures, `Result`/sealed result types for expected outcomes;
  `require`/`check`/`error()` for preconditions.
- `kotlinx.serialization` for JSON on Kotlin-first code (compile-time, Multiplatform); Jackson
  needs `jackson-module-kotlin` or default values and nullability are ignored.
- Opt-in and experimental APIs (`@OptIn`, `@ExperimentalXxx`) can change; keep them out of
  library public APIs.

## Null safety at Java interop

| Trap | Fix |
|---|---|
| Platform types (`String!`) from unannotated Java pass as non-null, then NPE far away | Declare the Kotlin type explicitly at the boundary (`val name: String? = javaObj.name`) |
| `!!` to silence the compiler | Handle `null` (`?:`, `?.let`, `requireNotNull(x) { "why" }`); `!!` only with a comment |
| Java library without nullability annotations | Prefer libraries annotated with JSpecify; wrap the rest in a thin Kotlin adapter |
| `lateinit` read before init | Constructor injection or `by lazy`; `::x.isInitialized` only in tests/framework code |
| Kotlin API called from Java | `@JvmStatic`, `@JvmOverloads`, `@JvmField`, `@Throws` where Java callers need them; no checked exceptions otherwise |
| Spring/JPA need open classes, no-arg constructors | `kotlin-spring` (all-open) and `kotlin-jpa` (no-arg) compiler plugins; no `data class` entities |
| `==` vs `===` | `==` is `equals`; `===` identity, rarely wanted |

## Coroutines and structured concurrency

- Every coroutine has a scope that owns it: `coroutineScope {}` in suspend functions,
  `viewModelScope`/`lifecycleScope` on Android, a framework- or app-owned scope on servers.
  Never `GlobalScope`; never `runBlocking` inside a coroutine or on a request thread
  (only in `main` and tests).
- A failing child cancels its siblings and parent; use `supervisorScope` or `SupervisorJob`
  only where children must fail independently.
- Cancellation is cooperative: `CancellationException` must propagate. `runCatching` and
  `catch (e: Exception)` swallow it; rethrow it (or catch narrower types). Use `ensureActive()`
  in CPU loops and `withContext(NonCancellable)` only for cleanup.
- Dispatchers: `Dispatchers.IO` (or `IO.limitedParallelism(n)`) for blocking calls,
  `Default` for CPU work, `Main` for UI. Inject dispatchers so tests can replace them.
- Timeouts: `withTimeout` throws, `withTimeoutOrNull` returns null; set one on every remote call.
- `async` only when you `await` concurrently; for fire-and-forget, `launch` in an owned scope.
- On the JVM, blocking libraries can also run on virtual threads
  (`Executors.newVirtualThreadPerTaskExecutor().asCoroutineDispatcher()`).

## Flow

- `Flow` is cold: nothing runs until collected; each collector re-runs the producer.
- Hot state: `StateFlow` (latest value, conflated, distinct) for UI/state; `SharedFlow` for
  events. Convert with `stateIn`/`shareIn` and an explicit `SharingStarted` policy
  (`WhileSubscribed(5_000)` on Android).
- Change the upstream context with `flowOn`, never `withContext` inside `flow {}`.
- Handle errors with `catch` (upstream only) and `retryWhen`; backpressure with `buffer`,
  `conflate`, or `collectLatest`.
- Android: collect in `repeatOnLifecycle(STARTED)` or `collectAsStateWithLifecycle()`.

See `concurrency-programming` for general races and deadlocks.

## Testing

- JUnit 5/6 platform with Kotest assertions, or Kotest as the full framework (specs,
  property tests); `kotlin.test` in Multiplatform common code.
- MockK for mocks (handles `final` classes, `coEvery` for suspend functions); prefer fakes for
  your own interfaces.
- `runTest` from `kotlinx-coroutines-test` (virtual time, `advanceUntilIdle`), a
  `StandardTestDispatcher` injected in place of real dispatchers; Turbine for Flow assertions.
- Testcontainers for real databases; Kover for coverage.

## Kotlin Multiplatform

- Share domain, data, and networking in `commonMain`; platform code via `expect`/`actual` or
  interfaces injected per platform. Use the default hierarchy template, not hand-wired source sets.
- Libraries must support every target: Ktor client, kotlinx.serialization, kotlinx-datetime,
  SQLDelight or Room (KMP), Koin. Check klibs.io for KMP support.
- UI: Compose Multiplatform (Android, iOS, desktop stable; web via Kotlin/Wasm in beta at last check) or native UI per platform.
- iOS: Swift sees an Objective-C header; SKIE or Swift export (check its current stability) improves interop.
- Android basics (Jetpack Compose, ViewModel, Hilt, Room, Gradle AGP): follow
  developer.android.com guides; mobile security in `mobile-app-security`.

## Performance

Measure with JFR/async-profiler and JMH (`kotlinx-benchmark` for Multiplatform), see
`performance-optimization`. Watch boxing of nullable primitives and generic value classes,
lambda allocation in hot paths (`inline` functions avoid it), and `Sequence` vs list chains.

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

For Android app architecture, Play submission rules, push, and staged rollout, see `mobile-app-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `./gradlew build` passes from a clean checkout with the wrapper, with no compiler warnings
  in new code, ktlint (or ktfmt) check and detekt clean.
- Tests pass, including coroutine tests under `runTest`; no `GlobalScope`, stray
  `runBlocking`, or swallowed `CancellationException` in the change.
- Every Java-interop boundary in the change has explicit Kotlin nullability; no new
  unexplained `!!`.
- For Multiplatform, all declared targets compile and their tests run in CI.
