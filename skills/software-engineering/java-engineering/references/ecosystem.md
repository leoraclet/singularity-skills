# Java ecosystem by domain

Defaults are the industry-standard choice; prefer what the project already uses. Check each
library's support for your JDK before adding it. Kotlin-first libraries are in
`kotlin-engineering`'s ecosystem file; all of the below also work from Kotlin.

## Contents
- Web backend
- Web frontend
- CLI/TUI
- GUI desktop
- Mobile
- Graphics/rendering & games
- Simulation & scientific computing
- Data processing & dataframes
- AI/ML & LLM clients
- Networking & communication
- Cybersecurity & cryptography
- Databases/ORM
- Concurrency/async
- Testing
- Logging & observability
- Embedded/systems

## Web backend
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Full-stack service framework | [Spring Boot](https://spring.io/projects/spring-boot) | [Quarkus](https://quarkus.io/), [Micronaut](https://micronaut.io/), [Helidon](https://helidon.io/) | Apache-2.0; Spring has the largest ecosystem; Quarkus/Micronaut start faster and target native image |
| Lightweight HTTP | [Javalin](https://javalin.io/) | [Helidon SE](https://helidon.io/), JDK `HttpServer` (tests, tools only) | Apache-2.0; small APIs without a container |
| Reactive stack | [Spring WebFlux](https://docs.spring.io/spring-framework/reference/web/webflux.html) | [Vert.x](https://vertx.io/) | Apache-2.0 / EPL-2.0; with virtual threads, plain blocking MVC is often simpler |
| JSON | [Jackson](https://github.com/FasterXML/jackson) | [Gson](https://github.com/google/gson), [Moshi](https://github.com/square/moshi) | Apache-2.0; Jackson is the framework default |
| Validation | [Hibernate Validator](https://hibernate.org/validator/) (Jakarta Validation) | — | Apache-2.0 |
| API docs | [springdoc-openapi](https://springdoc.org/) | [SmallRye OpenAPI](https://github.com/smallrye/smallrye-open-api) (Quarkus) | Apache-2.0 |
| Kotlin-first server | [Ktor](https://ktor.io/) | — | Apache-2.0; see `kotlin-engineering` |

## Web frontend
Java is a poor fit for browser UI; use TypeScript (`frontend-engineering`). Server-driven Java
UIs exist: [Vaadin](https://vaadin.com/) (Apache-2.0 core, some paid components), Thymeleaf
templates with htmx.

## CLI/TUI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Argument parsing | [picocli](https://picocli.info/) | — | Apache-2.0; subcommands, completion, GraalVM native image friendly |
| Terminal I/O, line editing | [JLine](https://github.com/jline/jline3) | — | BSD-3-Clause |
| Single-file scripts | `java Script.java` (source launcher) | [JBang](https://www.jbang.dev/) | JBang adds dependencies in comments; MIT |

## GUI desktop
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Modern desktop UI | [JavaFX (OpenJFX)](https://openjfx.io/) | [Compose Multiplatform](https://www.jetbrains.com/compose-multiplatform/) (Kotlin) | GPL-2.0+CPE / Apache-2.0; JavaFX ships separately from the JDK |
| Legacy/maintenance UI | Swing (in the JDK) | — | Stable, no new features; [FlatLaf](https://github.com/JFormDesigner/FlatLaf) for a modern look |
| Packaging installers | `jpackage` (in the JDK) | [Conveyor](https://conveyor.hydraulic.dev/) (paid, free for OSS) | Bundles a trimmed runtime via `jlink` |

## Mobile
Android apps: Kotlin with Jetpack Compose is the platform default; see `kotlin-engineering`.
Java still compiles for Android but new APIs and samples are Kotlin-first.

## Graphics/rendering & games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| 2D/3D game framework | [libGDX](https://libgdx.com/) | [jMonkeyEngine](https://jmonkeyengine.org/) (3D scene graph) | Apache-2.0 / BSD-3-Clause; libGDX is desktop, Android, iOS, web |
| Low-level OpenGL/Vulkan/GLFW/OpenAL | [LWJGL 3](https://www.lwjgl.org/) | — | BSD-3-Clause; the binding layer under libGDX and Minecraft |
| Charts in desktop apps | [JFreeChart](https://github.com/jfree/jfreechart) | JavaFX charts, [XChart](https://github.com/knowm/XChart) | LGPL-2.1 / Apache-2.0 |

## Simulation & scientific computing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Math, statistics, optimization | [Hipparchus](https://hipparchus.org/) | [Apache Commons Math](https://commons.apache.org/proper/commons-math/) (Commons Statistics/Numbers split) | Apache-2.0; Hipparchus is the maintained fork of Commons Math 3 |
| Linear algebra | [EJML](https://ejml.org/) | [ojAlgo](https://www.ojalgo.org/) | Apache-2.0 / MIT; pure Java |
| Agent-based and discrete-event simulation | [MASON](https://cs.gmu.edu/~eclab/projects/mason/) | [AnyLogic](https://www.anylogic.com/) (paid, industry tool) | MASON is academic (AFL-3.0); check activity before committing |
| SIMD numerics | `jdk.incubator.vector` (Vector API) | — | Still incubating; needs `--add-modules` |
| Orbit/space dynamics | [Orekit](https://www.orekit.org/) | — | Apache-2.0; industrial flight-dynamics library |

Heavy numerical work is usually better in Python/Julia/C++; call into Java only when the JVM is the platform.

## Data processing & dataframes
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Batch / large-scale processing | [Apache Spark](https://spark.apache.org/) | [Apache Beam](https://beam.apache.org/) | Apache-2.0 |
| Stream processing | [Apache Flink](https://flink.apache.org/) | [Kafka Streams](https://kafka.apache.org/documentation/streams/) | Apache-2.0; Kafka Streams is a library, no cluster |
| Kafka clients | [Apache Kafka clients](https://kafka.apache.org/documentation/#api) | [Spring for Apache Kafka](https://spring.io/projects/spring-kafka) | Apache-2.0 |
| In-memory dataframe | [Tablesaw](https://github.com/jtablesaw/tablesaw) | [Kotlin DataFrame](https://github.com/Kotlin/dataframe) | Apache-2.0 |
| Columnar files | [Apache Arrow Java](https://arrow.apache.org/java/), [Parquet](https://parquet.apache.org/) | — | Apache-2.0 |
| CSV | [Jackson CSV](https://github.com/FasterXML/jackson-dataformats-text) | [Apache Commons CSV](https://commons.apache.org/proper/commons-csv/), [FastCSV](https://github.com/osiegmar/FastCSV) | Apache-2.0 / MIT |

## AI/ML & LLM clients
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| LLM apps, RAG, tools (Spring) | [Spring AI](https://spring.io/projects/spring-ai) | — | Apache-2.0 |
| LLM apps, RAG, tools (framework-neutral) | [LangChain4j](https://github.com/langchain4j/langchain4j) | Vendor SDKs (Anthropic, OpenAI Java SDKs) | Apache-2.0; Quarkus has an extension |
| Agents (Kotlin/JVM) | [Koog](https://github.com/JetBrains/koog) | — | Apache-2.0; JetBrains |
| Inference with PyTorch/ONNX/TF models | [DJL](https://djl.ai/) | [ONNX Runtime Java](https://onnxruntime.ai/docs/get-started/with-java.html) | Apache-2.0 / MIT |
| Training on the JVM | [Deeplearning4j](https://github.com/deeplearning4j/deeplearning4j) | [Tribuo](https://tribuo.org/) (classic ML) | Apache-2.0; most training happens in Python, Java serves the model |

See `llm-application-development` for prompt, eval, and safety practice.

## Networking & communication
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client | `java.net.http.HttpClient` (JDK) | [OkHttp](https://github.com/square/okhttp), Spring `RestClient`/`WebClient` | HTTP/2 built in; OkHttp is Apache-2.0 |
| Async network framework | [Netty](https://netty.io/) | — | Apache-2.0; underlies gRPC, Vert.x, many servers |
| RPC | [gRPC-Java](https://github.com/grpc/grpc-java) + [Protobuf](https://protobuf.dev/) | — | Apache-2.0 / BSD-3-Clause |
| WebSocket | Framework support (Spring, Jakarta WebSocket) | OkHttp client, Netty | |
| MQTT | [Eclipse Paho](https://eclipse.dev/paho/) | [HiveMQ MQTT Client](https://github.com/hivemq/hivemq-mqtt-client) | EPL-2.0 / Apache-2.0 |
| Message brokers | Kafka clients, [RabbitMQ Java client](https://www.rabbitmq.com/client-libraries/java-client) | JMS via [Apache ActiveMQ Artemis](https://activemq.apache.org/components/artemis/) | |

## Cybersecurity & cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Authn/authz in web apps | [Spring Security](https://spring.io/projects/spring-security) | Quarkus/Micronaut security modules | Apache-2.0; see `authentication-authorization` |
| JWT/JOSE, OAuth2/OIDC | [Nimbus JOSE + JWT](https://connect2id.com/products/nimbus-jose-jwt) | Spring Security OAuth2 resource server (uses Nimbus) | Apache-2.0 |
| Identity provider integration | [Keycloak](https://www.keycloak.org/) admin client / OIDC | — | Apache-2.0; old Keycloak adapters are deprecated, use standard OIDC |
| Crypto primitives beyond the JCA | [Bouncy Castle](https://www.bouncycastle.org/) | JDK JCA (default for AES-GCM, ECDSA, ML-KEM/ML-DSA since 24) | MIT-style; FIPS variant available |
| Password hashing | Spring Security `Argon2PasswordEncoder` / BCrypt | [Password4j](https://github.com/Password4j/password4j) | Never roll your own |
| HTML sanitizing | [OWASP Java HTML Sanitizer](https://github.com/OWASP/java-html-sanitizer) | — | Apache-2.0 |

## Databases/ORM
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Plain SQL | JDBC + [HikariCP](https://github.com/brettwooldridge/HikariCP) pool | Spring `JdbcClient`, [Jdbi](https://jdbi.org/) | Apache-2.0 |
| Type-safe SQL | [jOOQ](https://www.jooq.org/) | — | Apache-2.0 for open-source DBs, paid for commercial DBs |
| ORM | [Hibernate ORM](https://hibernate.org/orm/) (Jakarta Persistence) | [EclipseLink](https://eclipse.dev/eclipselink/), Spring Data JPA on top | Apache-2.0 (Hibernate 7); watch N+1 and lazy loading |
| Kotlin SQL DSL | [Exposed](https://github.com/JetBrains/Exposed) | — | Apache-2.0 |
| Migrations | [Flyway](https://github.com/flyway/flyway) | [Liquibase](https://www.liquibase.com/) | Apache-2.0 community editions |
| Embedded DB for tools/tests | [H2](https://h2database.com/), SQLite JDBC | — | Use Testcontainers for prod-like tests |

See `databases-sql` for schema, index, and query practice.

## Concurrency/async
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Blocking I/O at scale | Virtual threads (JDK) | — | Final since 21 |
| Composition of async calls | `CompletableFuture`, `StructuredTaskScope` (preview) | [Project Reactor](https://projectreactor.io/), [RxJava](https://github.com/ReactiveX/RxJava) | Reactive only when streaming backpressure is the requirement |
| Caching | [Caffeine](https://github.com/ben-manes/caffeine) | — | Apache-2.0 |
| Resilience (retry, circuit breaker) | [Resilience4j](https://github.com/resilience4j/resilience4j) | [Failsafe](https://failsafe.dev/) | Apache-2.0 |

## Testing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Test framework | [JUnit Jupiter](https://junit.org/) | [TestNG](https://testng.org/) | EPL-2.0 |
| Assertions | [AssertJ](https://assertj.github.io/doc/) | Hamcrest, [Truth](https://truth.dev/) | Apache-2.0 |
| Mocks | [Mockito](https://site.mockito.org/) | — | MIT; Java 21+ needs the Mockito agent configured |
| Real dependencies | [Testcontainers](https://java.testcontainers.org/) | — | MIT |
| HTTP stubs | [WireMock](https://wiremock.org/) | MockWebServer (OkHttp) | Apache-2.0 |
| Property tests | [jqwik](https://jqwik.net/) | — | EPL-2.0 |
| Mutation tests | [PIT](https://pitest.org/) | — | Apache-2.0 |
| Architecture rules | [ArchUnit](https://www.archunit.org/) | — | Apache-2.0 |
| Async waits | [Awaitility](https://github.com/awaitility/awaitility) | — | Apache-2.0; no `Thread.sleep` in tests |

## Logging & observability
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Logging API | [SLF4J](https://www.slf4j.org/) | `System.Logger` (JDK, for zero-dep libs) | MIT |
| Logging backend | [Logback](https://logback.qos.ch/) | [Log4j 2](https://logging.apache.org/log4j/2.x/) | EPL-1.0/LGPL / Apache-2.0; keep Log4j patched |
| Metrics | [Micrometer](https://micrometer.io/) | — | Apache-2.0; Spring Boot default |
| Tracing | [OpenTelemetry Java agent](https://opentelemetry.io/docs/zero-code/java/agent/) | — | Apache-2.0; zero-code instrumentation |

## Embedded/systems
JVM fits gateways and Raspberry Pi-class boards ([Pi4J](https://pi4j.com/), Apache-2.0), not
microcontrollers; use C/Rust there (`embedded-c-firmware`). For native libraries use the FFM
API with `jextract`.
