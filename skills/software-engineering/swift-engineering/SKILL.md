---
name: swift-engineering
description: Modern, production-grade Swift practice — Swift 6 language mode and strict concurrency (actors, Sendable, MainActor, default isolation, task cancellation), SwiftPM packages, swift-format and SwiftLint, Swift Testing versus XCTest, value types and copy-on-write, optionals and typed throws, ARC retain cycles, Swift on Linux and the server, and C/C++ interop. Use when writing, reviewing, or setting up Swift code or a Package.swift, migrating to Swift 6 or fixing data-race / Sendable / actor-isolation errors, debugging leaks or retain cycles, writing Swift tests, building Swift for Linux, or choosing Swift libraries for iOS/macOS apps, server, graphics, or ML. Mots-clés FR — développement Swift, programmation en Swift, application iOS, concurrence Swift, acteurs, fuite mémoire, cycle de rétention, tests unitaires Swift, paquet Swift, migration vers Swift 6, débogage, Swift sous Linux
license: MIT
---

# Swift Engineering

Follow the repo's existing tools, Swift version, and test framework first; for new code use the
defaults below. Apple UI specifics belong to the platform docs; this skill covers the language
and package layer.

## Versions (as of Nov 2026)

- Current release **Swift 6.4** (Sep 2026); 6.2 introduced "approachable concurrency", 6.3 the
  official Android SDK and `@c`. Check swift.org/install for the latest point release.
- Use **Swift 6 language mode** for new code (data races become compile errors). Migrate old
  targets one at a time: enable `StrictConcurrency=complete` warnings in 5 mode, fix, then switch.
- Toolchains: Xcode on macOS; **swiftly** on Linux/macOS for non-Xcode toolchains.

## Project setup

```bash
swift package init --type executable --name MyTool   # or --type library
swift build ; swift test ; swift build -c release
swift format lint --strict -r Sources Tests ; swift format -i -r Sources Tests  # bundled with the toolchain
swiftlint lint --strict                                # if the repo uses SwiftLint
swift test --sanitize=thread ; swift test --sanitize=address
```

- `Package.swift` with `// swift-tools-version: 6.x`; set `swiftLanguageModes: [.v6]`.
  Commit `Package.resolved` for apps and executables, not for libraries.
- Per-target settings: `.defaultIsolation(MainActor.self)` for app/UI targets (6.2+);
  `.enableUpcomingFeature("NonisolatedNonsendingByDefault")` so plain `async` functions run on
  the caller's actor; keep libraries `nonisolated` by default.
- Pin dependencies with `from:` (semver) ranges; avoid `branch:` dependencies in releases.
- `.swift-format` JSON at the root for formatting; `.swiftlint.yml` only for rules swift-format lacks.

## Language idioms

- Prefer `struct` and `enum` (value semantics); `final class` when identity or shared mutable
  state is needed; `actor` when that shared state crosses concurrency domains.
- Large value types: copy-on-write via `isKnownUniquelyReferenced`. `~Copyable` types, `Span`,
  `InlineArray` for ownership-heavy or allocation-free code (6.2+).
- Optionals: `guard let x else { return }`, `if let x`, `??`, optional chaining. No `!` outside
  tests and IBOutlets; no `try!` outside tests or truly impossible failures.
- Protocols with `some P` (static dispatch) over `any P` (existential box) unless heterogeneous
  storage is required. Primary associated types: `some Collection<Int>`.
- Errors: enums conforming to `Error`; typed throws `throws(ParseError)` for closed sets in
  internal or embedded code, plain `throws` in public APIs that may evolve.
- `Codable` for serialization; custom `init(from:)` to validate untrusted input.
- Access control: `internal` default, `public` deliberately, `package` for cross-module-internal.

## Concurrency (Swift 6)

| Trap | Fix |
|---|---|
| "Sending X risks causing data races" / non-Sendable crossing actors | Make it a `Sendable` value type, an `actor`, or isolate it to one actor; `sending` parameters for transfer |
| `@unchecked Sendable` / `nonisolated(unsafe)` to silence errors | Only with an internal lock (`Mutex` from `Synchronization`) and a comment why |
| Actor reentrancy: state changed across `await` inside an actor | Re-check invariants after each `await`; do the mutation before suspending; cache in-flight `Task`s |
| UI updated off the main actor | `@MainActor` on view models; `await MainActor.run {}` only at boundaries |
| `Task.detached` by habit | Plain `Task {}` inherits isolation and priority; detached only for deliberate escape; `@concurrent` (6.2+) to run an async function off the actor |
| Unstructured `Task {}` never cancelled | Prefer `async let` / `withTaskGroup`; store tasks and `cancel()` in `deinit`/`onDisappear`; SwiftUI `.task {}` cancels automatically |
| Ignoring cancellation | `try Task.checkCancellation()` in loops; `withTaskCancellationHandler` for callbacks |
| `DispatchSemaphore` / `.sync` waiting on async work | Deadlock or thread-pool starvation; never block a cooperative thread |
| Third-party module not yet Sendable-annotated | `@preconcurrency import Module`, then remove when it updates |

See `concurrency-programming` for general design.

## Memory (ARC) and correctness traps

| Trap | Fix |
|---|---|
| Closure stored on `self` captures `self` strongly | `[weak self]` then `guard let self else { return }` |
| Delegates held strongly | `weak var delegate: (any MyDelegate)?` (class-bound protocol) |
| `unowned` reference outlives target | Crash; use `weak` unless lifetime is provably shorter |
| Long-running `Task` / `AsyncStream` loop capturing `self` | Capture weakly or cancel the task on teardown |
| Integer overflow traps at runtime | Validate ranges; `&+` only when wrapping is intended; `addingReportingOverflow` |
| Array index out of range crashes | Bounds-check untrusted indices; `indices.contains(i)` |
| `Double` for money | `Decimal` or integer minor units |
| Fixed-format date parsing with user locale | `Date.ISO8601FormatStyle`, or `DateFormatter` with `en_US_POSIX` |
| `NSKeyedUnarchiver` on untrusted data | `unarchivedObject(ofClass:from:)` with secure coding, or `Codable` |
| Secrets in `UserDefaults` / plist / source | Keychain (Apple) or a secret store (server) |
| Hand-rolled crypto, `Int.random` for tokens | CryptoKit / swift-crypto; `SystemRandomNumberGenerator` is a CSPRNG |
| Shell commands built from strings | `Subprocess` (1.0 in 6.4) or `Process` with an argument array |

Find leaks with Xcode Memory Graph and Instruments (Leaks, Allocations); on Linux use
`--sanitize=address` and heaptrack/valgrind.

## Errors and logging

- Throw, don't return sentinel values; wrap lower-level errors with context in your own enum.
- Apple: `os.Logger(subsystem:category:)` with privacy annotations (`\(user, privacy: .private)`).
  Server/cross-platform: **swift-log** (`Logger(label:)`) with a backend chosen by the app;
  libraries never bootstrap the logging system.

## Testing

- **Swift Testing** for new unit tests: `@Test`, `#expect`, `try #require`, `@Suite`,
  parameterized `@Test(arguments:)`, traits (`.timeLimit`, `.disabled`, `.bug`); runs in parallel
  by default, so tests must not share mutable state.
- **XCTest** remains for UI tests (XCUITest) and `measure {}` performance tests, and in existing
  suites. Both coexist in one target; 6.4 lets each framework's assertions work in the other.
- Inject protocols or closures for clocks, network, and storage; `swift test --filter` for the loop.

## Performance

Measure in release (`-c release`) with Instruments (Time Profiler) or `perf` on Linux; see
`performance-optimization`. Hot paths: avoid existentials and dynamic casts, `reserveCapacity`,
`ContiguousArray`, `@inlinable` for cross-module generics, `final` classes. Watch for
accidental copies of large values and ARC traffic in tight loops.

## Linux, server, and interop

- Linux: Foundation is the open swift-foundation; `import FoundationEssentials` for smaller
  binaries. No UIKit/AppKit/SwiftUI/Combine. Static binaries with the Static Linux SDK
  (`swift build --swift-sdk x86_64-swift-linux-musl`). CI on Linux catches Darwin-only API use.
- C: system library targets with a module map, or a C target in the package; `@c` (6.3+) exports
  Swift functions to C. Wrap `UnsafePointer` usage in small audited functions.
- C++: `swiftSettings: [.interoperabilityMode(.Cxx)]`; works with std containers; `Span` bridges
  to `std::span` (6.4). Objective-C: automatic via bridging headers / modules.
- Java/Android: swift-java and the Swift SDK for Android (6.3+).

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

For iOS app architecture, store submission, push, and release, see `mobile-app-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `swift build -c release` is warning-free in Swift 6 language mode (no new `@unchecked Sendable`
  or `nonisolated(unsafe)` without a justification comment).
- `swift test` passes on every target platform (macOS and Linux for packages); `--sanitize=thread`
  run clean on concurrent code.
- `swift format lint --strict` (and SwiftLint, if configured) report nothing.
- No retain cycles in Memory Graph / Leaks for the changed screens or services.
