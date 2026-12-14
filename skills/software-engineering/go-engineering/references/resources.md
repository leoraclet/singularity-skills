# Go Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [go.dev/doc](https://go.dev/doc/) — official docs hub: tutorials, modules, diagnostics.
- [Effective Go](https://go.dev/doc/effective_go) — core idioms (older; complement with the style guides below).
- [Go Code Review Comments](https://go.dev/wiki/CodeReviewComments) — common review feedback on idiomatic Go.
- [Google Go Style Guide](https://google.github.io/styleguide/go/) — detailed naming, errors, and API design decisions.
- [Go module layout](https://go.dev/doc/modules/layout) — official guidance on `cmd/`, `internal/`, package structure.
- [Go release notes](https://go.dev/doc/devel/release) — what each version changed (loopvar 1.22, `b.Loop` 1.24).
- [Standard library](https://pkg.go.dev/std) — `net/http`, `log/slog`, `errors`, `context`, `slices`, `testing`.
- [Go blog](https://go.dev/blog/) — authoritative posts on errors, context, generics, slog, fuzzing.
- Release notes [Go 1.25](https://go.dev/doc/go1.25), [1.26](https://go.dev/doc/go1.26), [1.27](https://go.dev/doc/go1.27) — synctest, `WaitGroup.Go`, container GOMAXPROCS, `errors.AsType`, go fix modernizers, json/v2, generic methods.
- [Go toolchains](https://go.dev/doc/toolchain) — meaning of the `go` and `toolchain` lines, automatic toolchain switching.
- [Google Go Style Best Practices](https://google.github.io/styleguide/go/best-practices) — error wrapping (`%w` vs `%v`), package size, global state.
- [Testing time with synctest](https://go.dev/blog/synctest) — fake-clock testing of concurrent code.
- [Using go fix to modernize Go code](https://go.dev/blog/gofix) — modernizers and `//go:fix inline`.
- [Container-aware GOMAXPROCS](https://go.dev/blog/container-aware-gomaxprocs) — why not to set GOMAXPROCS by hand in containers.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Lint aggregator | [golangci-lint](https://golangci-lint.run/) | GPL-3.0; v2 config (`version: "2"`, v2.15 as of Oct 2026); runs staticcheck, errcheck, revive, etc. |
| Static analysis | [Staticcheck](https://staticcheck.dev/) | MIT |
| Vulnerability scan | [govulncheck](https://go.dev/doc/security/vuln/) ([tutorial](https://go.dev/doc/tutorial/govulncheck), [flags](https://pkg.go.dev/golang.org/x/vuln/cmd/govulncheck)) | BSD-3; reports only reachable vulns; `-mode=binary` for built artifacts |
| Fan-out with errors | [errgroup](https://pkg.go.dev/golang.org/x/sync/errgroup) | BSD-3 |
| Goroutine leak tests | [goleak](https://github.com/uber-go/goleak) | MIT |
| Language server | [gopls](https://go.dev/gopls/) | BSD-3 |
| Debugger | [Delve](https://github.com/go-delve/delve) | MIT |
| Profiling | [pprof](https://pkg.go.dev/net/http/pprof), [diagnostics guide](https://go.dev/doc/diagnostics) | BSD-3; CPU, heap, goroutine, block profiles |
| Release builds | [GoReleaser](https://goreleaser.com/) | MIT core; Pro is paid |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Workspace symbols, references, diagnostics, vulncheck | [gopls MCP](https://go.dev/gopls/features/mcp) | Official (Go team), BSD-3-Clause; `gopls mcp`; stdio or HTTP |
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; still check the version it returns |

No mature MCP server for Delve or pprof; drive `dlv` and `go tool pprof` via CLI.

## Learning (books, courses, guides)
- [A Tour of Go](https://go.dev/tour/) — fast syntax and semantics refresher.
- [Go by Example](https://gobyexample.com/) — short runnable examples per feature.
- *Learning Go*, 2nd ed., Jon Bodner (O'Reilly) — idiomatic modern Go including generics.
- *100 Go Mistakes and How to Avoid Them*, Teiva Harsanyi ([site](https://100go.co/)) — catalog of real bugs (loops, slices, concurrency).
- *Concurrency in Go*, Katherine Cox-Buday — goroutine lifetimes and patterns.
- [Uber Go Style Guide](https://github.com/uber-go/guide) — practical production conventions.

## Communities / where experts answer
- [Gophers Slack](https://invite.slack.golangbridge.org/) and [golang-nuts](https://groups.google.com/g/golang-nuts) — Go team members and experienced users answer.
