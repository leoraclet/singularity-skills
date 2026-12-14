# C# and .NET Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [.NET documentation](https://learn.microsoft.com/en-us/dotnet/) — runtime, SDK, BCL, "What's new" per release.
- [C# language docs](https://learn.microsoft.com/en-us/dotnet/csharp/) — language reference and what's new in C# 14/15.
- [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core) — LTS/STS dates and end of support.
- [Breaking changes by version](https://learn.microsoft.com/en-us/dotnet/core/compatibility/breaking-changes) — read before every target-framework upgrade.
- [Code analysis rules](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/overview) — CA/IDE rule reference and `.editorconfig` configuration.
- [Central Package Management](https://learn.microsoft.com/en-us/nuget/consume-packages/central-package-management) — `Directory.Packages.props`.
- [Native AOT deployment](https://learn.microsoft.com/en-us/dotnet/core/deploying/native-aot/) — limitations and trim/AOT warnings.
- [ASP.NET Core security](https://learn.microsoft.com/en-us/aspnet/core/security/) — auth, data protection, CORS, secrets.
- [C# language design repo](https://github.com/dotnet/csharplang) — proposals and championed features.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| SDK, build, test, publish | [dotnet CLI](https://learn.microsoft.com/en-us/dotnet/core/tools/) | MIT; `dotnet build/test/format/publish` |
| Format + style | [dotnet format](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-format) | MIT; bundled in the SDK, reads `.editorconfig` |
| Extra analyzers | [Roslynator](https://github.com/dotnet/roslynator), [Meziantou.Analyzer](https://github.com/meziantou/Meziantou.Analyzer) | Apache-2.0 / MIT; add as analyzer-only packages |
| IDE | [C# Dev Kit](https://learn.microsoft.com/en-us/visualstudio/subscriptions/vs-c-sharp-dev-kit) / Visual Studio / [Rider](https://www.jetbrains.com/rider/) | Dev Kit free for individuals, VS Community free; Rider free non-commercial, (paid) otherwise |
| Benchmarks | [BenchmarkDotNet](https://github.com/dotnet/BenchmarkDotNet) | MIT |
| Diagnostics | [dotnet-counters / dotnet-trace / dotnet-dump](https://learn.microsoft.com/en-us/dotnet/core/diagnostics/) | MIT; production-safe |
| Decompile / inspect IL | [ILSpy](https://github.com/icsharpcode/ILSpy) | MIT |
| Try snippets | [SharpLab](https://sharplab.io/) | Free; shows lowered C#, IL, JIT asm |
| Vulnerability audit | NuGet Audit, `dotnet list package --vulnerable` | Built in; GitHub Advisory data |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Current Microsoft/.NET docs and code samples | [Microsoft Learn MCP](https://github.com/MicrosoftDocs/mcp) | Official (Microsoft), MIT; remote HTTP, no auth |
| Package search, updates, vulnerability fixes | [NuGet MCP Server](https://learn.microsoft.com/en-us/nuget/concepts/nuget-mcp-server) | Official (NuGet team); runs via `dnx`, needs .NET 10 SDK; telemetry can be disabled |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); C# via Roslyn language server |
| Build your own server | [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) | Official (MCP + Microsoft); library, not a server |

No mature MCP server for `dotnet test`, debugging, or profiling; run the CLI tools via shell.

## Learning (books, courses, guides)
- [Microsoft Learn .NET paths](https://learn.microsoft.com/en-us/training/dotnet/) — free official courses.
- *C# 12 in a Nutshell* (Joseph Albahari) — dense language and BCL reference (check for a newer edition).
- *Concurrency in C# Cookbook*, 2nd ed. (Stephen Cleary) — async, cancellation, Channels, Rx.
- [Async guidance (David Fowler)](https://github.com/davidfowl/AspNetCoreDiagnosticScenarios/blob/master/AsyncGuidance.md) — concrete async do/don't list for ASP.NET Core.
- [.NET Blog](https://devblogs.microsoft.com/dotnet/) — release posts, yearly performance-improvements deep dives.

## Quick references and cheat sheets
- [Framework design guidelines](https://learn.microsoft.com/en-us/dotnet/standard/design-guidelines/) — naming and API shape for libraries.
- [Trimming / AOT warning codes](https://learn.microsoft.com/en-us/dotnet/core/deploying/trimming/fixing-warnings) — what IL2xxx/IL3xxx mean and how to fix.

## Communities / where experts answer
- [dotnet/runtime discussions](https://github.com/dotnet/runtime/discussions) and [C# Discord](https://discord.gg/csharp) — runtime engineers and experienced users.
- [Stack Overflow `c#` tag](https://stackoverflow.com/questions/tagged/c%23) — specific questions.
