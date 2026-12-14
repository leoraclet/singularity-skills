# Go Engineering: ecosystem by domain

Go's standard library covers HTTP, TLS, crypto, JSON, SQL interfaces, testing, and profiling;
start there and add a module only when it clearly saves code or risk. Before adding one, check
its last release, `govulncheck`, and its license. Licenses are MIT/BSD/Apache-2.0 unless
noted. Checked Nov 2026.

## Contents
- [Web backend](#web-backend)
- [gRPC and API schemas](#grpc-and-api-schemas)
- [CLI/TUI](#clitui)
- [GUI desktop and mobile](#gui-desktop-and-mobile)
- [Graphics and games](#graphics-and-games)
- [Data and scientific computing](#data-and-scientific-computing)
- [AI/ML and LLM clients](#aiml-and-llm-clients)
- [Networking and communication](#networking-and-communication)
- [Serialization](#serialization)
- [Cybersecurity and cryptography](#cybersecurity-and-cryptography)
- [Databases](#databases)
- [Observability](#observability)
- [Testing](#testing)
- [Concurrency, jobs, workflows](#concurrency-jobs-workflows)
- [Embedded, systems, interop](#embedded-systems-interop)

## Web backend
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP server and routing | `net/http` (`ServeMux` with methods and wildcards, 1.22+) | [chi](https://github.com/go-chi/chi) (stdlib-compatible router + middleware) | std; chi keeps `http.Handler`, so no lock-in |
| Batteries-included framework | [Gin](https://github.com/gin-gonic/gin) | [Echo](https://github.com/labstack/echo), [Fiber](https://github.com/gofiber/fiber) | Gin most used; Fiber is fasthttp-based and **not** `net/http` compatible |
| OpenAPI from code / code from OpenAPI | [Huma](https://github.com/danielgtaylor/huma) / [oapi-codegen](https://github.com/oapi-codegen/oapi-codegen) | [ogen](https://github.com/ogen-go/ogen) | Pick spec-first or code-first and stay consistent (see `api-design`) |
| HTML templates | `html/template` | [templ](https://github.com/a-h/templ) (typed components) | std auto-escapes; templ adds compile-time checks |
| Validation | [validator](https://github.com/go-playground/validator) | hand-written checks | Struct tags; used by Gin |
| Web server / reverse proxy | [Caddy](https://github.com/caddyserver/caddy) | `httputil.ReverseProxy` | Apache-2.0; automatic HTTPS, embeddable modules |

## gRPC and API schemas
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| gRPC | [grpc-go](https://github.com/grpc/grpc-go) | [Connect](https://github.com/connectrpc/connect-go) (gRPC + HTTP/JSON, browser-friendly) | Apache-2.0; Connect runs on plain `net/http` |
| Protobuf runtime | [protobuf-go](https://github.com/protocolbuffers/protobuf-go) | — | `google.golang.org/protobuf`; the old `github.com/golang/protobuf` is deprecated |
| Proto lint, breaking checks, codegen | [buf](https://github.com/bufbuild/buf) | protoc | Apache-2.0 |

## CLI/TUI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Subcommand CLI | [cobra](https://github.com/spf13/cobra) | [urfave/cli](https://github.com/urfave/cli), [kong](https://github.com/alecthomas/kong) (struct tags) | Apache-2.0; used by kubectl, gh; `flag` std for tiny tools |
| Config | [koanf](https://github.com/knadh/koanf) | [viper](https://github.com/spf13/viper) | koanf is lighter with fewer transitive deps |
| TUI | [Bubble Tea](https://github.com/charmbracelet/bubbletea) | — | MIT; Elm architecture; with [Lip Gloss](https://github.com/charmbracelet/lipgloss) styling, [Huh](https://github.com/charmbracelet/huh) forms |
| Releases | GoReleaser (see resources.md) | — | Cross-builds, checksums, packages |

## GUI desktop and mobile
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Native cross-platform widgets | [Fyne](https://github.com/fyne-io/fyne) | — | BSD-3-Clause; desktop and mobile, own rendering |
| Web UI in a desktop shell | [Wails](https://github.com/wailsapp/wails) | — | MIT; Go backend + web frontend, system webview |
| Immediate-mode, low level | [Gio](https://gioui.org/) | — | MIT/Unlicense; developed on SourceHut, GitHub is a mirror |

GUI is not Go's strength; for complex desktop apps weigh Tauri/Slint (Rust) or Qt.

## Graphics and games
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| 2D games | [Ebitengine](https://github.com/hajimehoshi/ebiten) | — | Apache-2.0; desktop, web, mobile, consoles |
| OpenGL windowing | [go-gl/glfw](https://github.com/go-gl/glfw) | — | cgo; for custom renderers |

GC pauses and cgo overhead make Go a poor fit for AAA 3D; use C++, Rust (Bevy/wgpu), or an engine.

## Data and scientific computing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Numerics, linear algebra, stats, plotting | [Gonum](https://github.com/gonum/gonum) | — | BSD-3-Clause; matrices, optimization, graphs; `gonum/plot` for charts |
| Arrow / columnar | [arrow-go](https://github.com/apache/arrow-go) | — | Apache-2.0; moved out of the main Arrow repo |
| Parquet | [parquet-go](https://github.com/parquet-go/parquet-go) | arrow-go `parquet` package | Apache-2.0 |
| Embedded analytics SQL | [duckdb-go](https://github.com/duckdb/duckdb-go) | — | MIT; official, replaces archived marcboeker/go-duckdb; cgo |

No mature dataframe library (gota is archived); do exploration in Python or SQL (DuckDB) and
keep Go for pipelines and services.

## AI/ML and LLM clients
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| OpenAI API | [openai-go](https://github.com/openai/openai-go) (official) | [go-openai](https://github.com/sashabaranov/go-openai) (community) | Apache-2.0 |
| Anthropic API | [anthropic-sdk-go](https://github.com/anthropics/anthropic-sdk-go) (official) | — | Apache-2.0; check current model ids in provider docs |
| Google Gemini / Vertex | [go-genai](https://github.com/googleapis/go-genai) (official) | — | Apache-2.0 |
| LLM app framework | [LangChainGo](https://github.com/tmc/langchaingo) | direct SDK calls | MIT; direct SDKs are often simpler (see `llm-application-development`) |
| Local models | [Ollama](https://github.com/ollama/ollama) API client (`github.com/ollama/ollama/api`) | — | MIT |

Training and most inference libraries live in Python/C++; call models over HTTP/gRPC or ONNX
Runtime via cgo.

## Networking and communication
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP client | `net/http` with `Timeout` and a shared `Transport` | [resty](https://github.com/go-resty/resty), [go-retryablehttp](https://github.com/hashicorp/go-retryablehttp) | MPL-2.0 for retryablehttp |
| WebSocket | [coder/websocket](https://github.com/coder/websocket) | gorilla/websocket (widely used, low activity) | ISC; context-aware, idiomatic |
| QUIC / HTTP/3 | [quic-go](https://github.com/quic-go/quic-go) | — | MIT |
| MQTT | [paho.golang](https://github.com/eclipse-paho/paho.golang) (MQTT v5) | [paho.mqtt.golang](https://github.com/eclipse/paho.mqtt.golang) (v3.1.1) | EPL-2.0; Eclipse |
| Messaging | [nats.go](https://github.com/nats-io/nats.go) | Kafka: [franz-go](https://github.com/twmb/franz-go), [kafka-go](https://github.com/segmentio/kafka-go) | franz-go most complete Kafka client |
| DNS | [miekg/dns](https://github.com/miekg/dns) | `net.Resolver` std | BSD-3-Clause |
| Packet capture | [gopacket](https://github.com/gopacket/gopacket) (community fork) | — | google/gopacket is unmaintained |
| eBPF | [cilium/ebpf](https://github.com/cilium/ebpf) | — | Pure Go loader |
| Extra protocols (HTTP/2 h2c, idna, proxy) | [golang.org/x/net](https://github.com/golang/net) | — | Go team |

## Serialization
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| JSON | `encoding/json` | [go-json-experiment/json](https://github.com/go-json-experiment/json) (json/v2 prototype), [sonic](https://github.com/bytedance/sonic) (speed, amd64/arm64) | json/v2 shipped as `GOEXPERIMENT=jsonv2` in 1.25; check its status in your Go version |
| CBOR | [fxamacker/cbor](https://github.com/fxamacker/cbor) | — | MIT; security-hardened decoder |
| Protobuf | protobuf-go | — | See gRPC section |

## Cybersecurity and cryptography
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| TLS, hashes, AEAD, signatures, ECDH, ML-KEM | `crypto/*` std (`crypto/tls`, `crypto/aes` + `cipher.NewGCM`, `crypto/ed25519`, `crypto/ecdh`, `crypto/mlkem`) | — | BSD-3; audited, constant-time, FIPS 140-3 module since 1.24 (`GOFIPS140`) |
| Extra primitives (argon2, chacha20poly1305, ssh, acme) | [golang.org/x/crypto](https://github.com/golang/crypto) | — | Go team; some packages have moved to std, prefer std when available |
| Random | `crypto/rand` (`rand.Text`, `rand.Read`) | — | Never `math/rand` for secrets |
| JWT | [golang-jwt/jwt](https://github.com/golang-jwt/jwt) | go-jose | Pin allowed algorithms |
| OIDC / JOSE | [go-oidc](https://github.com/coreos/go-oidc), [go-jose](https://github.com/go-jose/go-jose) | — | Apache-2.0 |
| File encryption | [age](https://github.com/FiloSottile/age) | — | BSD-3-Clause; simple, modern |

See `secure-code-review` before custom crypto or auth flows.

## Databases
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| PostgreSQL driver | [pgx](https://github.com/jackc/pgx) | — | MIT; native interface (faster) or `database/sql` adapter; `pgxpool` |
| Type-safe SQL codegen | [sqlc](https://github.com/sqlc-dev/sqlc) | — | MIT; write SQL, get Go functions; pairs with pgx |
| ORM | [GORM](https://github.com/go-gorm/gorm) | [Bun](https://github.com/uptrace/bun) (SQL-first) | Convenient, but hides queries; prefer sqlc for performance-critical paths |
| Migrations | [goose](https://github.com/pressly/goose) | [golang-migrate](https://github.com/golang-migrate/migrate), [Atlas](https://github.com/ariga/atlas) (declarative) | Atlas core Apache-2.0, some features paid |
| SQLite | [modernc.org/sqlite](https://github.com/modernc-org/sqlite) (pure Go) | [mattn/go-sqlite3](https://github.com/mattn/go-sqlite3) (cgo), [ncruces/go-sqlite3](https://github.com/ncruces/go-sqlite3) (wasm) | No cgo keeps cross-compiling easy |
| Redis | [go-redis](https://github.com/redis/go-redis) | — | BSD-2-Clause; official |
| MongoDB | [mongo-go-driver](https://github.com/mongodb/mongo-go-driver) | — | Apache-2.0; official |

See `databases-sql` for schema and query design.

## Observability
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Structured logging | `log/slog` | [zap](https://github.com/uber-go/zap), [zerolog](https://github.com/rs/zerolog) | std since 1.21; zap/zerolog only for measured hot paths |
| Metrics | [Prometheus client](https://github.com/prometheus/client_golang) | OTel metrics | Apache-2.0 |
| Traces (and metrics/logs) | [OpenTelemetry Go](https://github.com/open-telemetry/opentelemetry-go) | — | Apache-2.0; `otelhttp`, `otelgrpc` instrumentation |
| Profiling | `net/http/pprof`, `runtime/trace` | continuous profilers (Pyroscope) | See resources.md |

## Testing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Assertions | `testing` + [go-cmp](https://github.com/google/go-cmp) diffs | [testify](https://github.com/stretchr/testify) | std style is plain `if got != want`; testify widely used |
| Mocks | hand-written fakes on small interfaces | [uber-go/mock](https://github.com/uber-go/mock) | golang/mock is archived; uber fork is the successor |
| Real dependencies in tests | [Testcontainers](https://github.com/testcontainers/testcontainers-go) | — | MIT; Postgres, Kafka, etc. in Docker |
| HTTP | `net/http/httptest` | — | std |

## Concurrency, jobs, workflows
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Fan-out with errors and limits | errgroup (see resources.md) | [conc](https://github.com/sourcegraph/conc) | conc adds panic-safe pools |
| Durable workflows | [Temporal Go SDK](https://github.com/temporalio/sdk-go) | — | MIT; retries and state across failures |

## Embedded, systems, interop
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Microcontrollers, small wasm | [TinyGo](https://github.com/tinygo-org/tinygo) | — | BSD-3-Clause; subset of Go, check package support |
| Call C | cgo | [purego](https://github.com/ebitengine/purego) (dlopen without cgo) | cgo disables easy cross-compiling and adds call overhead |
| Expose Go to C/others | `-buildmode=c-shared` / `c-archive` | gRPC/HTTP sidecar | One Go runtime per process |
| WebAssembly | `GOOS=js GOARCH=wasm`, `GOOS=wasip1` | TinyGo (smaller output) | Std targets |
