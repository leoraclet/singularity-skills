---
name: java-engineering
description: Modern, production-grade Java practice on the current LTS JDK — Maven or Gradle builds, SDKMAN toolchains, records, sealed types, pattern matching, virtual threads and structured concurrency, null safety with JSpecify and NullAway, Spotless, Error Prone, SpotBugs, JUnit with AssertJ, Mockito and Testcontainers, JMH and JFR, and the classic correctness and security traps (equals/hashCode, nulls, deserialization, SQL injection). Use when writing, reviewing, or setting up a Java project, upgrading the JDK or a Java codebase to modern idioms, adding static analysis or tests to Java code, profiling a JVM service, or debugging a Java-specific gotcha. Mots-clés FR — développement Java, programmation en Java, projet Maven, Gradle, tests unitaires Java, mise à jour du JDK, threads virtuels, analyse statique, profilage JVM, débogage Java, bibliothèque Java, NullPointerException
license: MIT
---

# Java Engineering

Follow the repo's existing build, JDK, and style first; for new projects use the defaults below.

## Toolchain

- **JDK**: target the current LTS (Java 25, Sept 2025; next LTS expected Java 29). Non-LTS
  releases ship every March/September. Install with SDKMAN (`sdk list java`, then `sdk install java 25.0.N-tem`;
  pin per repo in `.sdkmanrc` via `sdk env init`) or the distro's Temurin/Corretto packages.
- **Build**: Maven for convention-heavy, plugin-standard projects (most enterprise code);
  Gradle (Kotlin DSL, version catalog `gradle/libs.versions.toml`) for multi-module, Android,
  Kotlin, or custom build logic. Always commit the wrapper (`mvnw` / `gradlew`) and build with it.
- Set the language level with `maven.compiler.release` / Gradle `java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }`,
  not `-source/-target` (they do not check API usage against the old JDK).

```bash
./mvnw -q verify            # or: ./gradlew build   (compile + tests + checks)
./mvnw spotless:apply        # or: ./gradlew spotlessApply
./mvnw versions:display-dependency-updates   # or the Gradle versions plugin / Renovate
```

Static analysis defaults: Spotless + google-java-format (or palantir-java-format), Error Prone
as a `javac` plugin with NullAway in JSpecify mode, SpotBugs (+ FindSecBugs) in CI. Fail the
build on new findings; baseline old ones instead of disabling the checker.

## Modern idioms (Java 21-25)

- `record` for immutable data carriers; validate in the compact constructor; copy mutable
  inputs (`List.copyOf`). Records are not entities (JPA needs mutable classes).
- `sealed interface` + records + exhaustive `switch` with record patterns for closed domain
  models; no `default` branch, so a new subtype breaks compilation where it must be handled.
- Pattern matching: `if (o instanceof Point(var x, var y))`, `case Circle c when c.r() > 0 ->`,
  unnamed `_` for ignored parts. Primitive patterns are still preview in 25.
- `var` for locals when the type is obvious from the right-hand side.
- Text blocks for SQL/JSON literals; `SequencedCollection.getFirst()/reversed()`; Stream
  `Gatherers` for windowing; `Optional` only as a return type, never a field or parameter.
- Java 25 final: compact source files and instance `main` (scripts, teaching), module import
  declarations, flexible constructor bodies (statements before `super(...)`), scoped values.
- Preview features need `--enable-preview` at compile and run time and can change; keep them
  out of libraries.

## Correctness and security traps

| Trap | Fix |
|---|---|
| `equals` without `hashCode`, or mutable fields in either | Use a record, or generate both from the same immutable fields; never mutate a key in a `HashMap`/`HashSet` |
| `==` on `String`/boxed `Integer` (cache only -128..127) | `.equals` / `Objects.equals` |
| Null returned or passed silently | JSpecify `@NullMarked` on packages + NullAway; `Objects.requireNonNull` at public boundaries |
| Mutable `static` state (caches, `SimpleDateFormat`, singletons) | Immutable constants; `java.time` (thread-safe); inject dependencies instead of statics |
| Returning internal mutable collections | `List.copyOf` / unmodifiable views; note `Stream.toList()` is unmodifiable |
| `ObjectInputStream.readObject` on untrusted bytes | Never; use JSON/Protobuf; if unavoidable, a strict `ObjectInputFilter` allow-list (JEP 290) |
| Jackson default typing / `@JsonTypeInfo(use = CLASS)` | Explicit subtype registration (`NAME` + `@JsonSubTypes`); keep Jackson patched |
| SQL built with `+` or `String.format` | `PreparedStatement` parameters, jOOQ, or JPA parameters; never concatenate into JPQL either |
| XML parsers with default settings (XXE) | Disable DTDs/external entities (OWASP XXE cheat sheet settings) |
| `Runtime.exec(String)` with user input | `ProcessBuilder` with a list of args |
| Floating-point money | `BigDecimal` with explicit `RoundingMode`, compare with `compareTo` |
| Swallowed `InterruptedException` | Restore with `Thread.currentThread().interrupt()` or rethrow |
| `Date`/`Calendar`, default time zone/charset | `java.time` (`Instant`, `ZonedDateTime`); explicit `ZoneId`; UTF-8 is default since 18 |
| Log injection / secrets in logs | Parameterized logging, never log tokens or full request bodies |

Use `secure-code-review` for a full review; `crypto-review` for any crypto code.

## Errors and logging

- Unchecked exceptions for programming errors and most domain failures; checked only when the
  caller can realistically recover. Always chain the cause (`new XException(msg, e)`).
- Try-with-resources for every `AutoCloseable` (streams, JDBC, `ExecutorService` since 19).
- SLF4J API in code, Logback (or Log4j 2) only in the application: `log.info("id={}", id)`,
  exception as the last argument. Libraries depend on `slf4j-api` only.

## Testing

- JUnit Jupiter (JUnit 6 needs Java 17+; JUnit 5 for older JDKs) + AssertJ for assertions,
  `@ParameterizedTest` for tables, Mockito for collaborators you do not own only.
- Testcontainers for real databases/brokers instead of H2 or in-memory fakes of SQL behaviour.
- ArchUnit for layering rules; jqwik for property tests; PIT for mutation testing on core logic;
  JaCoCo for coverage. Unit tests in Surefire/`test`, container tests in Failsafe/an `integrationTest` task.

## Concurrency

- Virtual threads (final since 21) for blocking I/O at high concurrency:
  `Executors.newVirtualThreadPerTaskExecutor()` or framework flags (e.g. Spring Boot
  `spring.threads.virtual.enabled=true`). Do not pool them; limit access to scarce resources
  with a `Semaphore`. Pinning on `synchronized` was fixed in JDK 24; native calls still pin.
  CPU-bound work stays on a bounded platform pool (`ForkJoinPool`, parallel streams sparingly).
- Structured concurrency (`StructuredTaskScope`) is still a preview API through JDK 27 (JEP 533;
  JEP 543 finalizes it for JDK 28, March 2027); use it
  only where preview features are allowed, otherwise `ExecutorService` + `Future` with timeouts.
- `ThreadLocal` with millions of virtual threads costs memory: prefer `ScopedValue` (final in 25).
- See `concurrency-programming` for races, deadlocks, and the memory model (`volatile`,
  happens-before, `java.util.concurrent` over hand-rolled locks).

## Performance

- Measure before tuning (`performance-optimization`): JFR (`-XX:StartFlightRecording`, view in
  JDK Mission Control) or async-profiler in production; JMH for microbenchmarks (never
  `System.nanoTime` loops: JIT warm-up and dead-code elimination lie).
- Default G1 is right for most services; ZGC (generational) for low-pause large heaps.
  Set `-Xmx` or `-XX:MaxRAMPercentage` in containers. Faster startup: AppCDS/AOT cache
  (JDK 24+), CRaC, or GraalVM native image (check library reflection support).

## Dependencies and supply chain

`./mvnw dependency:tree` / `./gradlew dependencies` to find conflicts; enforce convergence
(Maven Enforcer, Gradle `failOnVersionConflict` or platforms/BOMs). Scan with OWASP
Dependency-Check, OSV-Scanner, or Dependabot/Renovate alerts; generate an SBOM (CycloneDX
plugin). See `release-and-dependencies`.

Interop: Kotlin code in the same build follows `kotlin-engineering`; native code via the
Foreign Function & Memory API (final since 22, `jextract` for bindings) instead of JNI.

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `./mvnw verify` or `./gradlew build` passes from a clean checkout with the wrapper on the
  target JDK, including Spotless check, Error Prone/NullAway, and SpotBugs with no new findings.
- Unit and Testcontainers integration tests pass in CI; new logic has tests.
- No known-vulnerable dependencies above the agreed severity; dependency versions converge.
- No untrusted Java deserialization, string-built SQL, or swallowed interrupts in the change.
