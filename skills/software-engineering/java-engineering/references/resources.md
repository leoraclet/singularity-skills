# Java Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [JDK documentation (Java SE 25)](https://docs.oracle.com/en/java/javase/25/) — API docs, tool guides, migration guide.
- [Java Language Specification](https://docs.oracle.com/javase/specs/) — JLS and JVMS per release.
- [OpenJDK JEP index](https://openjdk.org/jeps/0) — status of every feature (preview, final, withdrawn).
- [Oracle Java SE support roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) — LTS releases and support dates.
- [Adoptium Temurin](https://adoptium.net/) — free, TCK-tested OpenJDK builds.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| JDK install and switching | [SDKMAN](https://sdkman.io/) | Apache-2.0; `.sdkmanrc` per repo |
| Build | [Maven](https://maven.apache.org/) / [Gradle](https://gradle.org/) | Apache-2.0; commit the wrapper |
| Format | [Spotless](https://github.com/diffplug/spotless) + [google-java-format](https://github.com/google/google-java-format) | Apache-2.0; palantir-java-format is a wider-line alternative |
| Compile-time bug checks | [Error Prone](https://errorprone.info/) | Apache-2.0; javac plugin |
| Null safety | [NullAway](https://github.com/uber/NullAway) + [JSpecify](https://jspecify.dev/) | MIT / Apache-2.0; JSpecify is the shared annotation standard |
| Bytecode bug and security checks | [SpotBugs](https://spotbugs.github.io/) + [Find Security Bugs](https://find-sec-bugs.github.io/) | LGPL-2.1 |
| Tests | [JUnit](https://junit.org/) + [AssertJ](https://assertj.github.io/doc/) + [Mockito](https://site.mockito.org/) | EPL-2.0 / Apache-2.0 / MIT |
| Integration tests with real services | [Testcontainers](https://java.testcontainers.org/) | MIT; needs Docker or compatible runtime |
| Microbenchmarks | [JMH](https://github.com/openjdk/jmh) | GPL-2.0 with Classpath Exception |
| Profiling | [JDK Mission Control](https://adoptium.net/jmc/) (JFR) / [async-profiler](https://github.com/async-profiler/async-profiler) | UPL / Apache-2.0 |
| Automated upgrades and refactors | [OpenRewrite](https://docs.openrewrite.org/) | Apache-2.0 (core recipes); JDK, Spring, JUnit migrations |
| Dependency vulnerabilities | [OWASP Dependency-Check](https://github.com/dependency-check/DependencyCheck) / [OSV-Scanner](https://github.com/google/osv-scanner) | Apache-2.0 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); LSP-backed (Eclipse JDT LS for Java); stdio |

No mature MCP server as of Nov 2026 for Maven, Gradle, or the JDK tools; run them via shell.

## Learning (books, courses, guides)
- [dev.java](https://dev.java/learn/) — official tutorials for modern Java (records, patterns, virtual threads).
- *Effective Java*, 3rd ed. (Joshua Bloch) — still the reference for API design and equals/hashCode.
- *Java Concurrency in Practice* (Brian Goetz et al.) — the memory model and safe publication.
- [Inside Java](https://inside.java/) — articles and podcasts from the JDK team.

## Quick references and cheat sheets
- [OWASP Deserialization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html) — Java section with filter settings.
- [OWASP XXE Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html) — parser flags per Java API.
- [Error Prone bug patterns](https://errorprone.info/bugpatterns) — what each check means.

## Communities / where experts answer
- [OpenJDK mailing lists](https://mail.openjdk.org/mailman/listinfo) — JDK developers (amber-dev, loom-dev).
- [Stack Overflow `java` tag](https://stackoverflow.com/questions/tagged/java) — specific questions.
- [r/java](https://www.reddit.com/r/java/) — news and discussion.
