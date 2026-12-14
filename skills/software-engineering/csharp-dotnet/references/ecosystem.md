# C# and .NET: ecosystem by domain

Defaults are the mainstream choice as of Nov 2026; FOSS preferred, (paid) marked. Check the
license on every major-version upgrade: several popular .NET libraries went commercial in
2025 (FluentAssertions 8, AutoMapper 15, MediatR 13, MassTransit 9).

## Contents
- [Web backend](#web-backend)
- [Web frontend](#web-frontend)
- [CLI/TUI](#clitui)
- [GUI desktop and mobile](#gui-desktop-and-mobile)
- [Graphics/rendering and games](#graphicsrendering-and-games)
- [Audio/media](#audiomedia)
- [Simulation and scientific computing](#simulation-and-scientific-computing)
- [Data science and dataframes](#data-science-and-dataframes)
- [AI/ML and LLM clients](#aiml-and-llm-clients)
- [Networking and communication](#networking-and-communication)
- [Cybersecurity and cryptography](#cybersecurity-and-cryptography)
- [Databases/ORM](#databasesorm)
- [Concurrency/async and messaging](#concurrencyasync-and-messaging)
- [Logging and observability](#logging-and-observability)
- [Testing](#testing)
- [Embedded/systems and interop](#embeddedsystems-and-interop)

## Web backend
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP APIs | [ASP.NET Core](https://github.com/dotnet/aspnetcore) minimal APIs | Controllers (MVC), [FastEndpoints](https://github.com/FastEndpoints/FastEndpoints) | MIT; minimal APIs are AOT-friendly; controllers fine in existing codebases |
| OpenAPI | `Microsoft.AspNetCore.OpenApi` (built in) | Swashbuckle, NSwag | MIT; built-in generator since .NET 9; add Scalar or Swagger UI for a viewer |
| Validation | Built-in minimal API validation (.NET 10+) / DataAnnotations | [FluentValidation](https://github.com/FluentValidation/FluentValidation) | Apache-2.0 for FluentValidation |
| Local orchestration, service defaults | [Aspire](https://github.com/microsoft/aspire) | docker compose | MIT; dashboard, OpenTelemetry wiring, dev-time resources |
| Reverse proxy / gateway | [YARP](https://github.com/dotnet/yarp) | Ocelot | MIT; Microsoft-maintained |
| Background jobs | `BackgroundService` / hosted services | [Hangfire](https://github.com/HangfireIO/Hangfire), [Quartz.NET](https://github.com/quartznet/quartznet) | Hangfire LGPL-3.0 core, Pro (paid); Quartz Apache-2.0 |
| Object mapping | Hand-written mapping | [Mapperly](https://github.com/riok/mapperly) (source-generated) | Apache-2.0; AutoMapper 15+ is commercial dual-licensed |
| In-process mediator | Plain interfaces / DI | [Mediator](https://github.com/martinothamar/Mediator) (source-generated) | MIT; MediatR 13+ commercial dual-licensed |

## Web frontend
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| C# UI in the browser | Blazor (Server / WebAssembly / Auto render modes) | Razor Pages + htmx | MIT; part of ASP.NET Core; WASM payload is large, prefer static SSR + islands |
| Component libraries | [MudBlazor](https://github.com/MudBlazor/MudBlazor) | Fluent UI Blazor, Radzen (MIT core), Telerik (paid) | MIT |

For SPA-heavy frontends use TypeScript (`typescript-engineering`, `frontend-engineering`) against an ASP.NET Core API.

## CLI/TUI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Argument parsing | [System.CommandLine](https://github.com/dotnet/command-line-api) | Spectre.Console.Cli, CommandLineParser | MIT; 2.0 stable alongside .NET 10 (check current) |
| Rich console output | [Spectre.Console](https://github.com/spectreconsole/spectre.console) | Terminal.Gui (full TUI) | MIT |
| Distribution | `dotnet tool` packages; NativeAOT single binary | | `dnx` runs a tool without install (.NET 10+) |

## GUI desktop and mobile
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Cross-platform desktop (Win/macOS/Linux) | [Avalonia](https://github.com/AvaloniaUI/Avalonia) | [Uno Platform](https://github.com/unoplatform/uno) | MIT / Apache-2.0; both XAML; Avalonia renders itself (Skia), consistent look |
| Windows-only, existing app | WPF | WinForms | MIT; mature, still serviced; WPF has Fluent theme since .NET 9 |
| Windows-only, new native look | WinUI 3 (Windows App SDK) | WPF | MIT; packaging and tooling rougher than WPF |
| Mobile + desktop from one codebase | [.NET MAUI](https://github.com/dotnet/maui) | Avalonia (mobile), Uno | MIT; no Linux desktop target in MAUI |
| MVVM helpers | [CommunityToolkit.Mvvm](https://github.com/CommunityToolkit/dotnet) | ReactiveUI | MIT; source-generated `[ObservableProperty]`, `[RelayCommand]` |
| Charts | [ScottPlot](https://github.com/ScottPlot/ScottPlot) | LiveCharts2, OxyPlot | MIT |

## Graphics/rendering and games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Commercial 3D/2D game engine | [Unity](https://unity.com/) (paid tiers) | Godot (C#) | Proprietary; largest asset store and platform reach; Unity's C# lags current .NET |
| FOSS engine with C# | [Godot](https://github.com/godotengine/godot) .NET build | [Stride](https://github.com/stride3d/stride) | MIT; Godot 4 C# targets modern .NET but no web export for C# projects (check current) |
| Code-first 2D/3D framework | [MonoGame](https://github.com/MonoGame/MonoGame) | FNA | MS-PL; XNA lineage, ships on consoles |
| Low-level graphics/windowing bindings | [Silk.NET](https://github.com/dotnet/Silk.NET) | Veldrid (dormant), OpenTK | MIT; OpenGL, Vulkan, D3D, WebGPU, GLFW/SDL |
| 2D drawing / imaging | [SkiaSharp](https://github.com/mono/SkiaSharp) | [ImageSharp](https://github.com/SixLabors/ImageSharp) | MIT; ImageSharp is Six Labors Split License (paid above revenue threshold) |

## Audio/media
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Audio playback/recording (Windows) | [NAudio](https://github.com/naudio/NAudio) | | MIT; Windows-centric |
| Cross-platform audio | Silk.NET OpenAL, engine audio | ManagedBass (wraps paid BASS) | |
| Video/transcoding | [FFMpegCore](https://github.com/rosenbjerg/FFMpegCore) (wraps ffmpeg CLI) | Sdcb.FFmpeg / FFmpeg.AutoGen | MIT wrapper; ffmpeg itself LGPL/GPL |

## Simulation and scientific computing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Linear algebra, statistics, special functions | [Math.NET Numerics](https://github.com/mathnet/mathnet-numerics) | ILNumerics (paid) | MIT; mature and slow-moving (last commit Mar 2025); optional native MKL/OpenBLAS providers |
| SIMD numeric kernels | `System.Numerics.Tensors` (`TensorPrimitives`), `Vector<T>`, `Vector128/256/512` | | MIT; in the BCL, hardware intrinsics |
| Optimisation / solvers | Google OR-Tools .NET | Math.NET optimisation | Apache-2.0 |
| Units of measure | [UnitsNet](https://github.com/angularsen/UnitsNet) | | MIT-0 |

For heavy scientific work Python (`python-engineering`) or Julia has far more libraries; call them from .NET or vice versa only when there is a reason.

## Data science and dataframes
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| DataFrame | `Microsoft.Data.Analysis` (in [ML.NET](https://github.com/dotnet/machinelearning) repo) | Deedle | MIT; basic compared with pandas/polars |
| Embedded analytics SQL | [DuckDB.NET](https://github.com/Giorgi/DuckDB.NET) | Apache Arrow C# | MIT |
| CSV | [CsvHelper](https://github.com/JoshClose/CsvHelper) | Sep (fast), Sylvan.Data.Csv | MS-PL / Apache-2.0 dual |
| Excel | [ClosedXML](https://github.com/ClosedXML/ClosedXML) | EPPlus (paid for commercial), NPOI | MIT |
| Parquet | [ParquetSharp](https://github.com/G-Research/ParquetSharp) | Parquet.Net (pure managed) | Apache-2.0; wraps Apache Arrow C++ |
| Notebooks | none: Polyglot Notebooks and .NET Interactive were deprecated in 2026 | `dotnet run app.cs` scripts; Jupyter with Python | Do not start new work on .NET Interactive |

## AI/ML and LLM clients
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Provider-neutral chat/embedding abstractions | [Microsoft.Extensions.AI](https://github.com/dotnet/extensions) (`IChatClient`) | | MIT; middleware for caching, telemetry, function calls |
| Agents / orchestration | [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) | [Semantic Kernel](https://github.com/microsoft/semantic-kernel) | MIT; direct successor to Semantic Kernel and AutoGen (migration guides exist); .NET packages still prerelease as of Nov 2026, so SK remains the stable choice |
| OpenAI | [OpenAI .NET](https://github.com/openai/openai-dotnet) | Azure.AI.OpenAI (Azure-hosted) | MIT / Apache-2.0; official |
| Anthropic Claude | [Anthropic C# SDK](https://github.com/anthropics/anthropic-sdk-csharp) | | Apache-2.0; official (see `llm-application-development`) |
| MCP servers/clients | [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) | | Apache-2.0 / MIT; official, with Microsoft |
| Model inference (ONNX) | [ONNX Runtime](https://onnxruntime.ai/) | | MIT; CPU, CUDA, DirectML; also runs exported LLMs via onnxruntime-genai |
| Classic ML (tabular, AutoML) | [ML.NET](https://github.com/dotnet/machinelearning) | | MIT; train in C#, good for classification/regression/forecasting |
| Deep learning training | [TorchSharp](https://github.com/dotnet/TorchSharp) | Python + export to ONNX | MIT; for serious training use Python |
| Tokenizers | `Microsoft.ML.Tokenizers` | | MIT; tiktoken, Llama, BPE |

## Networking and communication
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client | `HttpClient` via `IHttpClientFactory` | Refit (typed REST) | MIT; never one per request |
| Resilience (retry, timeout, circuit breaker) | `Microsoft.Extensions.Http.Resilience` | [Polly](https://github.com/App-vNext/Polly) v8 directly | BSD-3 (Polly); the extension wraps Polly v8 |
| gRPC | [grpc-dotnet](https://github.com/grpc/grpc-dotnet) (`Grpc.AspNetCore`, `Grpc.Net.Client`) | gRPC-JSON transcoding, protobuf-net.Grpc (code-first) | Apache-2.0; official; old Grpc.Core is dead |
| Real-time to browsers | SignalR (ASP.NET Core) | Raw `WebSocket` | MIT; fallbacks, groups, Redis/Azure backplane |
| MQTT | [MQTTnet](https://github.com/dotnet/MQTTnet) | | MIT; client and broker, under the .NET Foundation |
| Serialization | `System.Text.Json` (source-generated) | [MessagePack-CSharp](https://github.com/MessagePack-CSharp/MessagePack-CSharp), Google.Protobuf, Newtonsoft.Json (legacy) | MIT; STJ is AOT-safe with `JsonSerializerContext` |
| Raw sockets / pipelines | `System.Net.Sockets` + `System.IO.Pipelines` | Kestrel `ConnectionHandler` | MIT; backpressure-aware parsing |

## Cybersecurity and cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Primitives (AES-GCM, ECDSA, SHA-2, HKDF, RNG) | `System.Security.Cryptography` | [BouncyCastle.Cryptography](https://github.com/bcgit/bc-csharp) (exotic algorithms) | MIT; uses OS crypto (CNG/OpenSSL/Apple); ML-KEM/ML-DSA post-quantum from .NET 10 where the OS supports it |
| Users, passwords, 2FA, passkeys | ASP.NET Core Identity | | MIT; passkey support added in .NET 10 |
| OIDC / OAuth2 server | [OpenIddict](https://github.com/openiddict/openiddict-core) | Duende IdentityServer (paid), Keycloak (external) | Apache-2.0 |
| Token validation / Entra ID | `Microsoft.AspNetCore.Authentication.JwtBearer`, Microsoft.Identity.Web | | MIT |
| Data protection (cookies, tokens at rest) | ASP.NET Core Data Protection | Azure Key Vault / AWS KMS for keys | MIT; persist and protect the key ring in multi-instance deployments |
| SAST / dependency audit | .NET analyzers (CA2xxx/CA3xxx/CA5xxx), NuGet Audit | CodeQL, Semgrep | See `secure-code-review` |

## Databases/ORM
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| ORM | [EF Core](https://github.com/dotnet/efcore) | NHibernate, linq2db | MIT; migrations, LINQ; watch N+1 and tracking costs (`AsNoTracking`) |
| Micro-ORM / raw SQL | [Dapper](https://github.com/DapperLib/Dapper) | EF Core `SqlQuery`, ADO.NET directly | Apache-2.0; parameters always |
| PostgreSQL driver | [Npgsql](https://github.com/npgsql/npgsql) | | PostgreSQL license |
| SQL Server driver | `Microsoft.Data.SqlClient` | | MIT; replaces `System.Data.SqlClient` (deprecated) |
| SQLite | `Microsoft.Data.Sqlite` | | MIT |
| MongoDB | MongoDB C# Driver | | Apache-2.0; official |
| Redis | [StackExchange.Redis](https://github.com/seredis/StackExchange.Redis) | HybridCache (`Microsoft.Extensions.Caching.Hybrid`) on top | MIT |
| Migrations outside EF | [DbUp](https://github.com/DbUp/DbUp) | FluentMigrator, EF migration bundles | MIT |

## Concurrency/async and messaging
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| In-process pipelines | `System.Threading.Channels` | TPL Dataflow | MIT; BCL |
| Reactive streams | [Rx.NET](https://github.com/dotnet/reactive) | | MIT |
| Distributed actors | [Orleans](https://github.com/dotnet/orleans) | Akka.NET, Dapr | MIT |
| Message bus abstraction | [Wolverine](https://github.com/JasperFx/wolverine) | Rebus, MassTransit 8 (Apache-2.0), MassTransit 9 / NServiceBus (paid) | MIT |
| Kafka / RabbitMQ clients | Confluent.Kafka / RabbitMQ.Client | | Apache-2.0 / Apache-2.0 + MPL |

## Logging and observability
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Logging API | `Microsoft.Extensions.Logging` (`ILogger<T>`) | | MIT; libraries depend only on the abstractions |
| Structured logging sinks | [Serilog](https://github.com/serilog/serilog) | NLog | Apache-2.0 / BSD-3 |
| Traces, metrics, logs export | [OpenTelemetry .NET](https://github.com/open-telemetry/opentelemetry-dotnet) | | Apache-2.0; `ActivitySource` and `Meter` are in the BCL |
| Diagnostics | dotnet-counters, dotnet-trace, dotnet-dump, dotnet-gcdump | PerfView, JetBrains dotTrace/dotMemory (paid) | MIT |

## Testing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Test framework | [xUnit v3](https://github.com/xunit/xunit) | [NUnit](https://github.com/nunit/nunit) 4, [MSTest](https://github.com/microsoft/testfx) 4 | Apache-2.0 / MIT / MIT; all support Microsoft.Testing.Platform |
| Assertions | [AwesomeAssertions](https://github.com/AwesomeAssertions/AwesomeAssertions) | [Shouldly](https://github.com/shouldly/shouldly), FluentAssertions 7.x, FluentAssertions 8+ (paid for commercial) | Apache-2.0 fork of FluentAssertions 7 / BSD-3 |
| Mocking | [NSubstitute](https://github.com/nsubstitute/NSubstitute) | Moq (4.20.2+), FakeItEasy | BSD-3; Moq 4.20.0 briefly shipped SponsorLink email harvesting |
| Snapshot tests | [Verify](https://github.com/VerifyTests/Verify) | | MIT |
| Real dependencies in tests | [Testcontainers for .NET](https://github.com/testcontainers/testcontainers-dotnet) | | MIT |
| ASP.NET Core integration | `WebApplicationFactory<T>` (Microsoft.AspNetCore.Mvc.Testing) | | MIT |
| Browser E2E | [Playwright .NET](https://github.com/microsoft/playwright-dotnet) | bUnit (Blazor components) | Apache-2.0 |
| Property-based | [CsCheck](https://github.com/AnthonyLloyd/CsCheck) | FsCheck | Apache-2.0 / BSD-3 |
| Mutation testing | [Stryker.NET](https://github.com/stryker-mutator/stryker-net) | | Apache-2.0 |
| Test data | [Bogus](https://github.com/bchavez/Bogus) | AutoFixture | MIT |
| Benchmarks | [BenchmarkDotNet](https://github.com/dotnet/BenchmarkDotNet) | | MIT; the standard |

## Embedded/systems and interop
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| GPIO/I2C/SPI on Linux SBCs | [.NET IoT](https://github.com/dotnet/iot) (`System.Device.Gpio`, Iot.Device.Bindings) | | MIT; Raspberry Pi class hardware |
| Microcontrollers | [.NET nanoFramework](https://github.com/nanoframework/nf-interpreter) | | MIT; ESP32, STM32; subset of .NET. For hard real-time use C (`embedded-c-firmware`) |
| Calling native C | `[LibraryImport]` source generator | [ClangSharp](https://github.com/dotnet/ClangSharp) (binding generation) | MIT |
| Win32 APIs | [CsWin32](https://github.com/microsoft/CsWin32) | | MIT; generates P/Invoke on demand |
| Exposing .NET to C | NativeAOT `[UnmanagedCallersOnly]` shared library | DNNE | MIT |
| Python interop | [pythonnet](https://github.com/pythonnet/pythonnet) | CSnakes | MIT |
