---
name: go-engineering
description: Idiomatic, production Go — project layout and modules, error wrapping with errors.Is and errors.As, interfaces defined by the consumer, context propagation and cancellation, goroutine lifetimes with errgroup, generics, structured logging with slog, table-driven tests, and lint and vulnerability tooling. Use when writing, reviewing, or debugging Go code, designing a Go package API, setting up a Go service or CLI, or fixing goroutine leaks and context bugs. Mots-clés FR — programmation en Go, langage Golang, goroutines, gestion des erreurs, contexte, concurrence, tests unitaires Go, modules Go, fuite de goroutines, service Go, débogage, bibliothèque Go
license: MIT
---

# Go Engineering

Follow the module's existing layout and Go version (`go.mod` `go` / `toolchain` lines).
Current as of Nov 2026: Go 1.27 (Aug 2026); 1.26 is the other supported release (each is
supported until two newer majors ship). The `go` line is a minimum requirement and also sets
language semantics per file; raise it only on purpose (`go get go@1.N`). Don't use std APIs newer
than the `go` line (`vet`'s `stdversion` check, on by default in `go test` since 1.27, catches it).

## Daily loop

```bash
go build ./... && go vet ./... && go test -race ./...
golangci-lint run          # staticcheck, errcheck, etc. if configured
govulncheck ./...          # reachable known vulnerabilities
gofmt -l . ; go mod tidy
go fix ./...               # 1.26+ modernizers: rewrite to current idioms (review the diff)
```

Pin dev tools in `go.mod` with `go get -tool <pkg>` and run `go tool <name>` (1.24+), not a
`tools.go` blank-import file. golangci-lint v2 needs `version: "2"` in `.golangci.yml`;
formatters (`gofmt`, `goimports`, `gofumpt`) live under `formatters:` and run with `golangci-lint fmt`.

## Layout

Start flat: one package per meaningful domain concept, `cmd/<app>/main.go` for binaries,
`internal/` for code other modules must not import. No `utils`/`common` packages; no
premature `pkg/`. Package names are short, lowercase, and not repeated in identifiers (`user.New`, not `user.NewUser`).

## Errors

- Return errors; wrap with context: `fmt.Errorf("load config %s: %w", path, err)`.
- Inspect with `errors.Is(err, fs.ErrNotExist)` and the generic `errors.AsType`, type parameter
  `*fs.PathError`, returning `(pe, ok)` (1.26+; `errors.As(err, &target)` on older go lines);
  never compare strings.
- `%w` only when callers may depend on the wrapped error (it becomes API); `%v` to hide it.
  Put `%w` at the end (`"...: %w"`); don't `%w`-wrap a `*E` when `E` itself implements
  `error` (breaks `errors.Is`/`As`; vet flags it since 1.27). Multiple causes: `errors.Join` or several `%w`.
- Sentinel errors (`var ErrNotFound = errors.New(...)`) for conditions callers branch on.
- Handle each error once: log **or** return, not both. `panic` only for programmer errors.
- Check `err` before using the other return values (1.25 fixed a compiler bug that hid misuse
  of `f` from `os.Open` before the check; such code now panics).

## Interfaces

Accept interfaces, return concrete types. Define small interfaces where they are **used**, not
where implemented. A nil pointer in an interface is a non-nil interface: return a literal `nil`.

## Concurrency

- Every goroutine has an owner that knows how it stops; no fire-and-forget goroutines in
  libraries or request handlers. Use `errgroup.WithContext` for fan-out with error propagation
  and `g.SetLimit(n)` for bounding; `wg.Go(func(){...})` (1.25+) instead of `Add`/`Done` pairs.
- Leak checks: `goleak.VerifyTestMain` in tests; in production the `goroutineleak` pprof profile
  (`/debug/pprof/goroutineleak`, GA in 1.27) reports goroutines blocked forever.
- `ctx context.Context` is the first parameter of anything doing I/O; pass it down, respect `ctx.Done()`;
  never store it in a struct. Set timeouts at the edge (`context.WithTimeout`), always `defer cancel()`.
  `context.WithoutCancel` for work that must outlive the request; `context.Cause(ctx)` to learn why.
  In tests use `t.Context()` (1.24+), canceled when the test ends.
- Only the sender closes a channel. Prefer mutexes for shared state, channels for handing off work.
- Since Go 1.22 loop variables are per-iteration (the old capture bug is gone in modules declaring ≥ 1.22).
- Channel buffers: unbuffered or size 1 by default; any larger size needs a reason.
- Don't set `GOMAXPROCS` or import `automaxprocs` in containers: since 1.25 the runtime follows
  the cgroup CPU limit and updates it live (setting it manually turns that off).

## Standard library first

`net/http` (1.22+ routing with methods and wildcards: `mux.HandleFunc("GET /items/{id}", h)`),
`log/slog` for structured logs, `encoding/json`, `slices`/`maps`/`iter` (range-over-func, 1.23+), `testing`.
HTTP servers need `ReadHeaderTimeout` and friends set; clients need a `Timeout`. Browser-facing
state-changing endpoints: wrap with `http.NewCrossOriginProtection().Handler(h)` (1.25+, Fetch-metadata
CSRF defense, no tokens). Untrusted file paths: open through `os.OpenRoot(dir)` (1.24+), which
blocks `..` and symlink escapes.

JSON: since 1.27 `encoding/json/v2` is standard and v1 runs on it (error text may differ; opt
out temporarily with `GOEXPERIMENT=nojsonv2`). v2 rejects invalid UTF-8 and duplicate keys by
default; prefer it for new code. Use the `omitzero` tag (1.24+) over `omitempty` for structs
and `time.Time`.

Generics: use them for containers and algorithms over many types, not to avoid writing one
interface. Since 1.27 methods may have their own type parameters (they can't satisfy interface
methods). `new(expr)` (1.26+) gives a pointer to a computed value for optional fields.

## Tests

Table-driven tests with `t.Run(tc.name, ...)`; `t.Parallel()` where independent; `t.Helper()`
in helpers; `t.Cleanup`; `httptest` for HTTP; fuzzing via `func FuzzX(f *testing.F)`;
benchmarks with `b.Loop()` (1.24+; prevents dead-code elimination, setup outside runs once)
rather than `b.N`. Time-dependent and concurrent code: `testing/synctest` (1.25+) runs the test in
a bubble with a fake clock, so no real sleeps or flaky timeouts; `httptest.NewTestServer` (1.27)
works inside it. Compare benchmarks with `benchstat` over `-count=10` runs, never a single run.
Coverage across packages: `go test -coverpkg=./... ./...`.

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`go vet`, `go test -race ./...`, the configured linter, and `govulncheck ./...` pass (also
`govulncheck -mode=binary` on release artifacts); `go mod tidy` leaves no diff;
every goroutine has a stop path; no std API newer than the `go` line.
