# Kotlin ecosystem by domain

Kotlin on the JVM can use every Java library (see `java-engineering`'s ecosystem file); this
list leads with Kotlin-first picks and marks which support Multiplatform (KMP). Prefer what
the project already uses; check KMP target support on [klibs.io](https://klibs.io/).

## Contents
- Web backend
- Web frontend
- CLI/TUI
- GUI desktop
- Mobile (Android and KMP)
- Graphics/rendering & games
- Simulation & scientific computing
- Data science & dataframes
- AI/ML & LLM clients
- Networking & communication
- Cybersecurity & cryptography
- Databases/ORM
- Concurrency/async
- Dependency injection
- Testing
- Logging

## Web backend
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Full-featured service | [Spring Boot](https://spring.io/guides/tutorials/spring-boot-kotlin/) (Kotlin) | [Quarkus](https://quarkus.io/guides/kotlin), [Micronaut](https://micronaut.io/) | Apache-2.0; first-class Kotlin and coroutine support |
| Kotlin-native server | [Ktor](https://ktor.io/) | [http4k](https://www.http4k.org/) | Apache-2.0; coroutine-based, small, JetBrains |
| JSON | [kotlinx.serialization](https://github.com/Kotlin/kotlinx.serialization) | Jackson + `jackson-module-kotlin` | Apache-2.0; KMP, no reflection |

## Web frontend
Usually TypeScript (`frontend-engineering`). Kotlin options: Compose Multiplatform for web
(Kotlin/Wasm, beta at last check), [Kobweb](https://github.com/varabyte/kobweb), Kotlin/JS with React
wrappers; choose them mainly to share code with a KMP app.

## CLI/TUI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Argument parsing | [Clikt](https://github.com/ajalt/clikt) | picocli | Apache-2.0; KMP, native binaries possible |
| Styled terminal output | [Mordant](https://github.com/ajalt/mordant) | — | Apache-2.0 |
| Scripting | `.main.kts` scripts | JBang | |

## GUI desktop
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Desktop UI | [Compose Multiplatform](https://github.com/JetBrains/compose-multiplatform) | JavaFX, Swing | Apache-2.0; shares UI code with Android/iOS |

## Mobile (Android and KMP)
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Android UI | [Jetpack Compose](https://developer.android.com/compose) | Views (legacy) | Apache-2.0; platform default |
| Shared iOS/Android UI | Compose Multiplatform | SwiftUI + shared KMP logic | iOS target stable |
| Android architecture | [Jetpack](https://developer.android.com/jetpack) ViewModel, Navigation, Room, WorkManager | — | Follow the official app architecture guide |
| Swift interop | [SKIE](https://github.com/touchlab/SKIE) | Swift export (check stability) | Apache-2.0; Flows and sealed classes in Swift |
| Image loading | [Coil](https://github.com/coil-kt/coil) | Glide | Apache-2.0; KMP |

See `mobile-app-security` for platform security.

## Graphics/rendering & games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Game framework | [libGDX](https://libgdx.com/) with [KTX](https://github.com/libktx/ktx) extensions | [KorGE](https://github.com/korlibs/korge) (KMP game engine) | libGDX Apache-2.0, KTX CC0-1.0 (slow release cadence) |
| Low-level OpenGL/Vulkan | [LWJGL 3](https://www.lwjgl.org/) | — | BSD-3-Clause |
| 3D scene graph | [jMonkeyEngine](https://jmonkeyengine.org/) | — | BSD-3-Clause |
| Plotting | [Kandy](https://github.com/Kotlin/kandy) | [Lets-Plot Kotlin](https://github.com/JetBrains/lets-plot-kotlin) | Apache-2.0 / MIT; notebook-friendly |

## Simulation & scientific computing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Math and statistics | Java libraries (Hipparchus, EJML) | [KMath](https://github.com/SciProgCentre/kmath) | KMath is experimental |
| Notebooks | [Kotlin Notebook](https://kotlinlang.org/docs/kotlin-notebook-overview.html) (IntelliJ) | Jupyter Kotlin kernel | |

For heavy numerics prefer Python/Julia/C++ and call results from Kotlin.

## Data science & dataframes
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Dataframes | [Kotlin DataFrame](https://github.com/Kotlin/dataframe) | Tablesaw | Apache-2.0; typed column access |
| Big data | Apache Spark / Flink Java APIs | — | Use the Java APIs; Kotlin wrappers are thin |
| Kafka | Apache Kafka clients | Spring for Apache Kafka | Apache-2.0 |

## AI/ML & LLM clients
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Agents, tools, LLM workflows | [Koog](https://github.com/JetBrains/koog) | [LangChain4j](https://github.com/langchain4j/langchain4j), [Spring AI](https://spring.io/projects/spring-ai) | Apache-2.0; Koog is Kotlin-first and KMP |
| Model inference | [DJL](https://djl.ai/) / ONNX Runtime | — | Apache-2.0 / MIT |
| Vendor APIs | Official Java/Kotlin SDKs | Ktor client + kotlinx.serialization | |

See `llm-application-development`.

## Networking & communication
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client | [Ktor client](https://ktor.io/docs/client-create-new-application.html) (KMP) | [OkHttp](https://github.com/square/okhttp) + [Retrofit](https://github.com/square/retrofit) (Android/JVM) | Apache-2.0 |
| gRPC | [gRPC-Kotlin](https://github.com/grpc/grpc-kotlin) | [Wire](https://github.com/square/wire) (KMP Protobuf) | Apache-2.0; coroutine stubs |
| Serialization formats | kotlinx.serialization (JSON, CBOR, ProtoBuf) | — | Apache-2.0 |
| WebSocket | Ktor (client and server) | OkHttp | |
| Low-level async I/O | Netty (JVM) | Ktor network sockets | |

## Cybersecurity & cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Web security | Spring Security (Kotlin DSL) | Ktor auth plugins (JWT, OAuth) | Apache-2.0; see `authentication-authorization` |
| JWT/JOSE | Nimbus JOSE + JWT | — | Apache-2.0 |
| Crypto on JVM | JDK JCA, Bouncy Castle | — | See `crypto-review` |
| Crypto in KMP | [cryptography-kotlin](https://github.com/whyoleg/cryptography-kotlin) | — | Apache-2.0; wraps platform providers |

## Databases/ORM
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| SQL DSL / light ORM (JVM) | [Exposed](https://github.com/JetBrains/Exposed) | [jOOQ](https://www.jooq.org/), [Komapper](https://github.com/komapper/komapper) | Apache-2.0 |
| Type-safe SQL from `.sq` files (KMP) | [SQLDelight](https://github.com/sqldelight/sqldelight) | Room (KMP) | Apache-2.0 |
| Android local DB | [Room](https://developer.android.com/training/data-storage/room) | SQLDelight | Apache-2.0 |
| JPA | Hibernate with `kotlin-jpa` / all-open plugins | — | No `data class` entities |
| Migrations | Flyway | Liquibase | Apache-2.0 |

## Concurrency/async
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Async and structured concurrency | [kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines) | — | Apache-2.0 |
| Atomics in KMP | [atomicfu](https://github.com/Kotlin/kotlinx-atomicfu) | `kotlin.concurrent.atomics` (stdlib, experimental) | Apache-2.0 |
| Functional error handling, resilience | [Arrow](https://github.com/arrow-kt/arrow) | — | Apache-2.0; `Either`, `Raise`, retry/schedule |
| Date/time in KMP | [kotlinx-datetime](https://github.com/Kotlin/kotlinx-datetime) | `java.time` (JVM only) | Apache-2.0 |

## Dependency injection
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Android | [Hilt](https://developer.android.com/training/dependency-injection/hilt-android) | Koin | Apache-2.0; compile-time |
| KMP | [Koin](https://github.com/InsertKoinIO/koin) | [Metro](https://github.com/ZacSweers/metro), kotlin-inject | Apache-2.0 |
| Server | Framework DI (Spring, Quarkus) or constructor wiring | Koin | |

## Testing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Framework | [Kotest](https://github.com/kotest/kotest) or JUnit Jupiter | `kotlin.test` (KMP common) | Apache-2.0 / EPL-2.0 |
| Mocks | [MockK](https://github.com/mockk/mockk) | Mokkery (KMP) | Apache-2.0 |
| Coroutines and Flow | kotlinx-coroutines-test, [Turbine](https://github.com/cashapp/turbine) | — | Apache-2.0 |
| Containers | Testcontainers (+ Kotest extension) | — | MIT |
| Android UI | Compose UI test, Espresso, [Roborazzi](https://github.com/takahirom/roborazzi) (screenshots) | Paparazzi | Apache-2.0 |
| Power asserts | Kotlin power-assert compiler plugin | — | Ships with Kotlin |

## Logging
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| JVM logging | [kotlin-logging](https://github.com/oshai/kotlin-logging) over SLF4J + Logback | SLF4J directly | Apache-2.0; lazy `logger.info { }` |
| KMP logging | [Kermit](https://github.com/touchlab/Kermit) | Napier | Apache-2.0 |
