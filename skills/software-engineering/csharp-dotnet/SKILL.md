---
name: csharp-dotnet
description: Modern, production-grade C# and .NET practice — dotnet CLI and SDK-style projects, Central Package Management, nullable reference types, Roslyn analyzers with .editorconfig and dotnet format, async/await pitfalls (async void, sync-over-async, ConfigureAwait), IDisposable and IAsyncDisposable, records, Span and Memory, xUnit/NUnit/MSTest and assertion-library licensing, BenchmarkDotNet, NativeAOT and trimming, and .NET security traps. Use when writing, reviewing, or setting up a C# or .NET project (.csproj, .sln/.slnx, Directory.Build.props, Directory.Packages.props, NuGet), upgrading the target framework, debugging deadlocks or ObjectDisposedException, or choosing .NET libraries for web, GUI, games, data, AI, or networking. Mots-clés FR — développement C#, projet .NET, programmation asynchrone, tests unitaires C#, bibliothèque NuGet, mise à jour du framework, analyse statique, débogage, fuite mémoire, performances .NET, application console
license: MIT
---

# C# and .NET Engineering

Follow the repo's existing tools, target framework, and test stack first; for new projects use
the defaults below.

## Versions (as of Nov 2026)

- **.NET 10 is the current LTS** (C# 14, supported to Nov 2028); **.NET 11** (C# 15, STS,
  Nov 2026) is the newest. .NET 8 and 9 are out of support. Default new production code to the
  LTS; check dotnet.microsoft.com/platform/support/policy before pinning.
- Pin the SDK with `global.json` (`"rollForward": "latestFeature"`) so CI and devs build alike.
- C# language version follows the target framework; do not raise `LangVersion` above it.

## Project setup

```bash
dotnet new sln -n MyApp                       # .NET 10 SDK writes .slnx (XML) by default
dotnet new classlib -o src/MyApp.Core ; dotnet new xunit3 -o tests/MyApp.Core.Tests  # xunit3 needs xunit.v3.templates
dotnet sln add src/MyApp.Core tests/MyApp.Core.Tests
dotnet add tests/MyApp.Core.Tests reference src/MyApp.Core
dotnet build -warnaserror ; dotnet test ; dotnet format --verify-no-changes
dotnet list package --vulnerable --include-transitive ; dotnet list package --outdated
```

- SDK-style `.csproj` only; move shared settings to `Directory.Build.props` at the repo root:
  `<Nullable>enable</Nullable>`, `<ImplicitUsings>enable</ImplicitUsings>`,
  `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`, `<AnalysisLevel>latest-recommended</AnalysisLevel>`,
  `<EnforceCodeStyleInBuild>true</EnforceCodeStyleInBuild>`.
- **Central Package Management**: `Directory.Packages.props` with
  `<ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>` and `<PackageVersion>`
  items; projects use `<PackageReference Include="X" />` without versions. Enable lock files
  (`RestorePackagesWithLockFile`) and `dotnet restore --locked-mode` in CI for apps.
- NuGet Audit warns on vulnerable packages at restore (transitive by default since .NET 9);
  keep it on and fail CI on `NU1903`/`NU1904` (high/critical).
- Scripts and quick tools: `dotnet run app.cs` runs a single file (.NET 10+), with `#:package` directives.
- `.editorconfig` at the root holds naming and style rules plus analyzer severities
  (`dotnet_diagnostic.CA2007.severity = warning`). `dotnet format` applies them.

## Language idioms

- Nullable reference types on everywhere; fix warnings, don't sprinkle `!`. Use
  `[NotNullWhen]`, `[MemberNotNull]` on helpers; `ArgumentNullException.ThrowIfNull(x)` at public
  boundaries (NRT is compile-time only).
- `record` / `record struct` for immutable data with value equality; `sealed` classes by default;
  primary constructors for DI; `required` + `init` for object initialisation; file-scoped
  namespaces; pattern matching and switch expressions over type-check chains.
- C# 14: `field` keyword in property accessors, extension members (`extension(T x) { ... }`),
  null-conditional assignment `a?.B = c`. C# 15 (.NET 11): union types; use only when targeting 11.
- Collection expressions `[1, 2, ..rest]`; `IReadOnlyList<T>` / `IReadOnlyDictionary` in APIs.
- `Span<T>` / `ReadOnlySpan<T>` for synchronous slicing and parsing without allocation; `Memory<T>`
  when it must cross `await`, be captured in a lambda, or be stored in a field.
- `TimeProvider` instead of `DateTime.UtcNow` for testable time; `DateTimeOffset` for stored instants.

## Correctness and security traps

| Trap | Fix |
|---|---|
| `async void` methods | Return `Task`; `async void` only for event handlers (exceptions crash the process) |
| `.Result` / `.Wait()` / `GetAwaiter().GetResult()` on tasks (sync-over-async) | Async all the way; deadlocks under a SynchronizationContext, starves the thread pool in ASP.NET Core |
| Missing `ConfigureAwait(false)` in libraries | Add it in library code (CA2007); app code in ASP.NET Core has no context, so skip it there |
| Fire-and-forget `_ = DoAsync()` | Hosted service / `Channel<T>` queue, or observe the exception |
| No `CancellationToken` | Accept and pass `CancellationToken ct` through every async API |
| `IDisposable` not disposed; `using` missing | `using var x = ...`; `await using` for `IAsyncDisposable`; CA2000 |
| `new HttpClient()` per request (socket exhaustion) or static one (stale DNS) | `IHttpClientFactory` / typed clients, or one `SocketsHttpHandler` with `PooledConnectionLifetime` |
| Captured scoped service in a singleton | Validate scopes (`ValidateScopes`/`ValidateOnBuild`); `IServiceScopeFactory` |
| `DateTime.Now` in logic, `DateTimeKind.Unspecified` | `TimeProvider`, `DateTimeOffset`, store UTC |
| Culture-sensitive parse/format (`"1,5"`) | `CultureInfo.InvariantCulture`; `StringComparison.Ordinal` (CA1305, CA1307, CA1309) |
| `double`/`float` for money | `decimal` |
| Mutating a struct through a copy (`list[i].X = 1`, readonly field) | `readonly struct`, records, or classes |
| String-built SQL | Parameters (EF Core LINQ, `FromSql($"...")` interpolation, Dapper params) |
| `BinaryFormatter`, `TypeNameHandling.All`/`Auto` in Newtonsoft.Json | Removed in .NET 9; use `System.Text.Json` with known types / source generators |
| `Random` for tokens, `MD5`/`SHA1` for passwords | `RandomNumberGenerator`; `Rfc2898DeriveBytes.Pbkdf2` (600k+ iterations) or ASP.NET Identity hasher |
| `XmlDocument`/`XmlReader` with DTD on untrusted input | Default settings (DTD prohibited); never set `DtdProcessing.Parse` |
| Path traversal via `Path.Combine(root, userInput)` | `Path.GetFullPath` then check it starts with the root |
| Secrets in `appsettings.json` | User Secrets in dev, environment / Key Vault in prod |

## Errors and logging

- Exceptions for exceptional paths; specific types; `throw;` (not `throw ex;`) to keep the stack.
  Expected failures (validation, not-found) as result types or `TryX` patterns, not exceptions.
- `ILogger<T>` from `Microsoft.Extensions.Logging`; message templates with named holes
  (`log.LogInformation("Order {OrderId} paid", id)`), never string interpolation (CA2254);
  `[LoggerMessage]` source-generated methods on hot paths. Serilog or OpenTelemetry as sinks.
- ASP.NET Core: `AddProblemDetails()` + `UseExceptionHandler()`; never leak stack traces.

## Testing

- Default **xUnit v3** (or keep the repo's NUnit 4 / MSTest 4); all run on Microsoft.Testing.Platform.
- Assertions: **FluentAssertions v8+ is commercially licensed** (Xceed, free only for
  non-commercial); for commercial code use **AwesomeAssertions** (Apache-2.0 fork), **Shouldly**,
  or pin FluentAssertions 7.x. Mocks: NSubstitute or Moq 4.20.2+ (4.20.0 shipped SponsorLink).
  Also check MediatR/AutoMapper (v13+/v15+ commercial dual license) and MassTransit v9 before adopting.
- Integration: `WebApplicationFactory<T>` for ASP.NET Core; Testcontainers for real databases
  (not EF Core InMemory). `FakeTimeProvider` for time. Verify for snapshot tests.
- Coverage: `dotnet test --collect "XPlat Code Coverage"` (coverlet) or Microsoft.Testing.Extensions.CodeCoverage.

## Performance

- Measure with **BenchmarkDotNet** in Release (`[MemoryDiagnoser]`), never `Stopwatch` loops;
  `dotnet-counters` / `dotnet-trace` / `dotnet-gcdump` in production. See `performance-optimization`.
- Avoid LINQ and closures in hot loops; `ArrayPool<T>`, `stackalloc` for small buffers,
  `StringBuilder`, `FrozenDictionary` for read-mostly lookups, `ValueTask` only when measured.
- `System.Text.Json` source generation (`JsonSerializerContext`) for speed and AOT.
- **NativeAOT** (`<PublishAot>true</PublishAot>`): fast startup, small memory, no JIT; reflection,
  `dynamic`, runtime codegen, and many older libraries break. Treat every trim/AOT warning
  (IL2xxx/IL3xxx) as an error; test the published binary, not `dotnet run`.

## Concurrency and interop

- `Task.WhenAll` for fan-out, `Parallel.ForEachAsync` with `MaxDegreeOfParallelism`,
  `Channel<T>` for producer/consumer, `SemaphoreSlim` for async locks (`lock` cannot span
  `await`; .NET 9+ `System.Threading.Lock` for sync locks). See `concurrency-programming`.
- Native interop: `[LibraryImport]` (source-generated, AOT-safe) over `[DllImport]`;
  `SafeHandle` for native resources; blittable structs; `unsafe` only in small audited spots.

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

PowerShell automation, modules and Pester tests: see `windows-powershell`.
For desktop UI stacks (Avalonia, WinUI 3, MAUI), packaging, and signing, see `desktop-gui-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `dotnet build -warnaserror` is clean with nullable enabled and analyzers at `latest-recommended`.
- `dotnet format --verify-no-changes` passes; `dotnet test` passes in CI on the pinned SDK.
- `dotnet list package --vulnerable --include-transitive` reports nothing high/critical; package
  versions live in `Directory.Packages.props`; licenses of new packages checked.
- For AOT/trimmed apps: `dotnet publish` produces no IL2xxx/IL3xxx warnings and the binary runs.
