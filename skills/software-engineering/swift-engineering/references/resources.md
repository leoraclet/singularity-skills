# Swift Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Swift documentation](https://www.swift.org/documentation/) — hub for the language guide, API design guidelines, and server/embedded guides.
- [The Swift Programming Language](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/) — the language book and reference.
- [Swift 6 migration guide](https://www.swift.org/migration/documentation/migrationguide/) — data-race safety, incremental adoption, common errors.
- [Swift Evolution](https://www.swift.org/swift-evolution/) — accepted proposals (SE-xxxx) and what shipped in which version.
- [Swift blog](https://www.swift.org/blog/) — release announcements (6.2, 6.3, 6.4) and ecosystem news.
- [Apple Developer Documentation](https://developer.apple.com/documentation/) — SwiftUI, Foundation, CryptoKit, Core ML, Metal.
- [Swift Package Manager docs](https://www.swift.org/documentation/package-manager/) — `Package.swift`, settings, plugins.
- [Swift Server Workgroup](https://www.swift.org/sswg/) — incubated server packages and maturity levels.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Toolchain install (Linux/macOS) | [swiftly](https://github.com/swiftlang/swiftly) | Apache-2.0; official toolchain manager |
| Build, test, packages | SwiftPM (`swift build/test/package`) | Apache-2.0; bundled |
| Format | [swift-format](https://github.com/swiftlang/swift-format) | Apache-2.0; `swift format` in the toolchain |
| Lint | [SwiftLint](https://github.com/realm/SwiftLint) | MIT |
| IDE | Xcode / [VS Code Swift extension](https://github.com/swiftlang/vscode-swift) | Xcode free (macOS only); extension Apache-2.0, uses SourceKit-LSP |
| Benchmarks | [package-benchmark](https://github.com/ordo-one/benchmark) | Apache-2.0 |
| Profiling, leaks | Instruments (Xcode); `perf`, heaptrack on Linux | Free |
| Sanitizers | `swift test --sanitize=thread\|address\|undefined` | Built in |
| Dependency graph and audit | `swift package show-dependencies`, SBOM via SwiftPM (6.4+) | Built in; no central advisory DB, watch GitHub advisories |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Xcode builds, previews, docs search, project edits | Xcode MCP bridge (`xcrun mcpbridge`) | Official (Apple), proprietary, ships with Xcode 26.3+; needs a running Xcode with the project open |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); Swift via SourceKit-LSP |
| Build your own server | [MCP Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) | Official (MCP); library, not a server |

No mature MCP server for SwiftPM on Linux, swift-format, or SwiftLint; run them via shell.

## Learning (books, courses, guides)
- [Swift Tour](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/guidedtour/) — fast language refresher.
- [Develop in Swift / SwiftUI tutorials](https://developer.apple.com/tutorials/swiftui) — official app-building path.
- [Hacking with Swift](https://www.hackingwithswift.com/) — free tutorials and concurrency guides (some paid books).
- [Point-Free](https://www.pointfree.co/) (paid) — deep dives on concurrency, architecture, testing.
- WWDC session videos on [developer.apple.com/videos](https://developer.apple.com/videos/) — concurrency, Swift Testing, performance.

## Quick references and cheat sheets
- [API Design Guidelines](https://www.swift.org/documentation/api-design-guidelines/) — naming and argument labels.
- [Swift Package Index](https://swiftpackageindex.com/) — package search with platform/Swift-version compatibility and docs.

## Communities / where experts answer
- [Swift Forums](https://forums.swift.org/) — core team, evolution, server and concurrency discussions.
- [Stack Overflow `swift` tag](https://stackoverflow.com/questions/tagged/swift) — specific questions.
