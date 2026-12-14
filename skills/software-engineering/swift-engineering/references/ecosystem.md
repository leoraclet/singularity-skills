# Swift: ecosystem by domain

Defaults are the mainstream choice as of Nov 2026; FOSS preferred, (paid) marked. "Apple" means
a system framework shipped with the OS SDK (Apple platforms only, proprietary, no extra
dependency). Prefer swiftlang / apple / swift-server packages for cross-platform code.

## Contents
- [Web backend](#web-backend)
- [CLI/TUI](#clitui)
- [GUI desktop and mobile](#gui-desktop-and-mobile)
- [Graphics/rendering and games](#graphicsrendering-and-games)
- [Audio/media](#audiomedia)
- [Simulation and scientific computing](#simulation-and-scientific-computing)
- [Data and persistence](#data-and-persistence)
- [AI/ML and LLM clients](#aiml-and-llm-clients)
- [Networking and communication](#networking-and-communication)
- [Cybersecurity and cryptography](#cybersecurity-and-cryptography)
- [Concurrency/async and server infrastructure](#concurrencyasync-and-server-infrastructure)
- [Testing and tooling](#testing-and-tooling)
- [Embedded/systems and interop](#embeddedsystems-and-interop)

## Web backend
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Full-featured web framework | [Vapor](https://github.com/vapor/vapor) | | MIT; largest server-Swift community, Fluent ORM, auth, websockets |
| Lightweight, modular HTTP server | [Hummingbird](https://github.com/hummingbird-project/hummingbird) | | Apache-2.0; built on SwiftNIO and structured concurrency; small dependency tree |
| OpenAPI-first APIs (client and server) | [Swift OpenAPI Generator](https://github.com/apple/swift-openapi-generator) | | Apache-2.0; Apple; transports for Vapor, Hummingbird, URLSession, AsyncHTTPClient |
| Service lifecycle, graceful shutdown | [swift-service-lifecycle](https://github.com/swift-server/swift-service-lifecycle) | | Apache-2.0; SSWG |
| Serverless | [Swift AWS Lambda Runtime](https://github.com/awslabs/swift-aws-lambda-runtime) | | Apache-2.0 |

Web frontends: use TypeScript (`frontend-engineering`); SwiftWasm/JavaScriptKit exists but is niche.

## CLI/TUI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Argument parsing | [swift-argument-parser](https://github.com/apple/swift-argument-parser) | | Apache-2.0; Apple; completions and help generation |
| Running subprocesses | [Subprocess](https://github.com/swiftlang/swift-subprocess) | `Foundation.Process` | Apache-2.0; 1.0 with Swift 6.4, async |
| File paths / system calls | [swift-system](https://github.com/apple/swift-system) | Foundation `FileManager` | Apache-2.0 |

## GUI desktop and mobile
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Apple-platform UI (iOS, macOS, watchOS, tvOS, visionOS) | SwiftUI (Apple) | UIKit / AppKit (Apple) | Declarative; drop to UIKit/AppKit via `UIViewRepresentable` for gaps (complex text, collection layouts) |
| State management | `@Observable` (Observation, Apple) | [The Composable Architecture](https://github.com/pointfreeco/swift-composable-architecture) | MIT for TCA; Observation replaces `ObservableObject` on iOS 17+ |
| Charts | Swift Charts (Apple) | | iOS 16+ |
| Cross-platform UI (Windows/Linux) | none mature; use platform toolkits | [swift-cross-ui](https://github.com/moreSwift/swift-cross-ui), The Browser Company's Windows bindings | Experimental; for real cross-platform apps share Swift logic and write native UI per platform |
| Android | Swift SDK for Android + swift-java | Skip (commercial transpiler) | Swift for shared logic; UI in Kotlin/Compose |

## Graphics/rendering and games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| GPU rendering and compute | Metal (Apple) | MetalKit, Metal Performance Shaders | Apple's only first-class GPU API; Metal 4 on recent OSes (check device support) |
| 2D games | SpriteKit (Apple) | | Mature, low maintenance from Apple; fine for 2D |
| 3D / AR / visionOS | RealityKit (Apple) | SceneKit (soft-deprecated, avoid for new work) | RealityKit is Apple's forward path; Reality Composer Pro for assets |
| Cross-platform game engine | Unity or Godot with native Swift plugins | [SwiftGodot](https://github.com/migueldeicaza/SwiftGodot) | MIT; GDExtension bindings, community-maintained |
| 2D drawing | Core Graphics, SwiftUI `Canvas` (Apple) | | |
| Images and video processing | Core Image, Vision, AVFoundation (Apple) | | |

## Audio/media
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Playback, capture, editing | AVFoundation (Apple) | | |
| Low-latency audio graphs, synthesis | AVAudioEngine / Core Audio (Apple) | [AudioKit](https://github.com/AudioKit/AudioKit) | MIT |
| Speech recognition | Speech framework (Apple) | WhisperKit (on-device Whisper) | |

## Simulation and scientific computing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Vectorised math, FFT, BLAS/LAPACK | Accelerate (vDSP, BNNS, LAPACK; Apple) | | Apple-only, very fast on Apple silicon |
| Generic numeric protocols, complex numbers | [swift-numerics](https://github.com/apple/swift-numerics) | | Apache-2.0; `Real`, `Complex` |
| SIMD types | stdlib `SIMD4<Float>` etc., simd module (Apple) | | |
| Arrays on GPU / Apple silicon | [MLX Swift](https://github.com/ml-explore/mlx-swift) | | MIT; NumPy-like arrays with lazy eval |

Swift is a weak fit for general scientific computing off Apple platforms; use Python (`python-engineering`), Julia, or C++ and bridge via C.

## Data and persistence
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| App persistence (Apple) | SwiftData (Apple) | Core Data (Apple) | SwiftData is the modern API over Core Data's store; still rough for complex migrations and large data, so Core Data or GRDB for those |
| SQLite with full control | [GRDB.swift](https://github.com/groue/GRDB.swift) | SQLite.swift | MIT; migrations, observation, WAL, works on Linux |
| Reactive SQLite for SwiftUI | [SQLiteData](https://github.com/pointfreeco/sqlite-data) | | MIT; built on GRDB |
| Server SQL | [PostgresNIO](https://github.com/vapor/postgres-nio) | Fluent (Vapor ORM), MySQLNIO | MIT; async, SSWG-incubated |
| Redis / Valkey | [valkey-swift](https://github.com/valkey-io/valkey-swift) | RediStack | Apache-2.0 (check maturity) |
| Key-value prefs, small files | `UserDefaults`, `FileManager` + `Codable` | | Not for secrets (use Keychain) |
| CSV / tabular | TabularData (Apple) | | `DataFrame` for basic analysis on Apple platforms |
| Collections beyond stdlib | [swift-collections](https://github.com/apple/swift-collections) | [swift-algorithms](https://github.com/apple/swift-algorithms) | Apache-2.0; Deque, OrderedDictionary, Heap |

## AI/ML and LLM clients
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| On-device inference of converted models | Core ML (Apple) | | Convert with coremltools (Python); uses Neural Engine |
| Apple's on-device LLM | Foundation Models framework (Apple) | | Recent OS and Apple Intelligence-capable device required; check availability |
| Run and fine-tune open LLMs on Apple silicon | [MLX Swift](https://github.com/ml-explore/mlx-swift) + [mlx-swift-examples](https://github.com/ml-explore/mlx-swift-examples) | llama.cpp via C interop | MIT |
| Vision, text, sound analysis | Vision, Natural Language, Sound Analysis (Apple) | Create ML for training | |
| Hosted LLM APIs | HTTP via the provider's REST API with `URLSession` / AsyncHTTPClient, or Swift OpenAPI Generator on the provider's spec | Community SDKs (MacPaw OpenAI, SwiftAnthropic) | No official OpenAI or Anthropic Swift SDK as of Nov 2026 (check current); never ship API keys in an app, proxy through your server |
| MCP servers/clients | [MCP Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) | | Apache-2.0 / MIT (relicensing in progress); official |

## Networking and communication
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client (Apple) | `URLSession` async APIs (Foundation) | Alamofire | Set timeouts; `URLSession.shared` has no auth/cookie isolation |
| HTTP client (server/Linux) | [AsyncHTTPClient](https://github.com/swift-server/async-http-client) | `URLSession` (FoundationNetworking, fewer features) | Apache-2.0; NIO-based, connection pooling |
| Low-level async networking | [SwiftNIO](https://github.com/apple/swift-nio) | Network.framework (Apple) | Apache-2.0; event loops, channels; NIOAsyncChannel bridges to async/await |
| gRPC | [gRPC Swift 2](https://github.com/grpc/grpc-swift-2) | | Apache-2.0; async/await, Swift 6; v1 (`grpc/grpc-swift`) is maintenance only |
| Protocol Buffers | [SwiftProtobuf](https://github.com/apple/swift-protobuf) | | Apache-2.0 |
| WebSocket | `URLSessionWebSocketTask` (Apple) | [websocket-kit](https://github.com/vapor/websocket-kit), Hummingbird WebSocket | MIT |
| MQTT | [MQTTNIO](https://github.com/swift-server-community/mqtt-nio) | CocoaMQTT | Apache-2.0 |
| Serialization | `Codable` + `JSONEncoder`/`JSONDecoder` | `PropertyListEncoder`, SwiftProtobuf | |
| Peer-to-peer / local network | Network.framework, MultipeerConnectivity (Apple) | | |

## Cybersecurity and cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Hashing, HMAC, AES-GCM, ChaChaPoly, P-256, Curve25519, HPKE | CryptoKit (Apple) | | Secure Enclave keys on device; quantum-secure ML-KEM/ML-DSA on recent OSes (check availability) |
| Same API on Linux/server | [swift-crypto](https://github.com/apple/swift-crypto) | | Apache-2.0; CryptoKit-compatible, BoringSSL backend |
| X.509, certificates | [swift-certificates](https://github.com/apple/swift-certificates) | [swift-asn1](https://github.com/apple/swift-asn1) | Apache-2.0 |
| Password hashing (server) | Vapor `Bcrypt` | Argon2 via C library | |
| Secret storage | Keychain Services (Apple) | KeychainAccess wrapper | Use `kSecAttrAccessibleWhenUnlockedThisDeviceOnly` for sensitive items |
| Auth for apps | AuthenticationServices: Sign in with Apple, passkeys, `ASWebAuthenticationSession` (Apple) | AppAuth-iOS (OAuth/OIDC) | Never embed OAuth in a `WKWebView` |
| JWT | [jwt-kit](https://github.com/vapor/jwt-kit) | | MIT |

## Concurrency/async and server infrastructure
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Structured concurrency, actors | Language + stdlib | | |
| Async sequence operators | [swift-async-algorithms](https://github.com/apple/swift-async-algorithms) | Combine (Apple, legacy) | Apache-2.0; debounce, merge, zip, channels |
| Locks and atomics | `Synchronization` (`Mutex`, `Atomic`) | [swift-atomics](https://github.com/apple/swift-atomics) (older OSes) | stdlib module; macOS 15 / iOS 18+ on Apple |
| Logging API | [swift-log](https://github.com/apple/swift-log) | `os.Logger` (Apple) | Apache-2.0 |
| Metrics, tracing | [swift-metrics](https://github.com/apple/swift-metrics), [swift-distributed-tracing](https://github.com/apple/swift-distributed-tracing) | swift-otel | Apache-2.0 |
| Clocks and time control in tests | [swift-clocks](https://github.com/pointfreeco/swift-clocks) | | MIT |
| Dependency injection | [swift-dependencies](https://github.com/pointfreeco/swift-dependencies) | Initializer injection | MIT |

## Testing and tooling
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Unit tests | [Swift Testing](https://github.com/swiftlang/swift-testing) | XCTest | Apache-2.0; ships with the toolchain |
| UI tests | XCUITest (Apple) | | |
| Snapshot tests | [swift-snapshot-testing](https://github.com/pointfreeco/swift-snapshot-testing) | | MIT |
| Benchmarks | [package-benchmark](https://github.com/ordo-one/benchmark) | XCTest `measure` | Apache-2.0; CPU, allocations, ARC counts, CI regression gates |
| Formatter | [swift-format](https://github.com/swiftlang/swift-format) | SwiftFormat (nicklockwood) | Apache-2.0; bundled as `swift format` |
| Linter | [SwiftLint](https://github.com/realm/SwiftLint) | | MIT |
| Language server | [SourceKit-LSP](https://github.com/swiftlang/sourcekit-lsp) | | Apache-2.0; VS Code Swift extension, Neovim |
| Build Xcode projects from CLI | `xcodebuild` | [XcodeGen](https://github.com/yonaskolb/XcodeGen), [Tuist](https://github.com/tuist/tuist) | MIT; generate projects to avoid `.pbxproj` merge conflicts |

## Embedded/systems and interop
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Microcontrollers | Embedded Swift (`-enable-experimental-feature Embedded`) | [swift-embedded-examples](https://github.com/swiftlang/swift-embedded-examples) | Subset of Swift, no runtime reflection; Pico, ESP32-C6, STM32. Production firmware: C (`embedded-c-firmware`) |
| C libraries | System library target + module map | C target in the package | |
| C++ libraries | C++ interop (`.interoperabilityMode(.Cxx)`) | | Production-ready for many std types; check the supported-features list |
| Java / Android | [swift-java](https://github.com/swiftlang/swift-java) | | Apache-2.0; JNI and FFM modes |
| WebAssembly | Swift SDK for Wasm + [JavaScriptKit](https://github.com/swiftwasm/JavaScriptKit) | | MIT |
