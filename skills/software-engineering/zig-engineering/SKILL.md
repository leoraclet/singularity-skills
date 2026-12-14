---
name: zig-engineering
description: Production Zig on a pre-1.0 language — confirming the toolchain version and its breaking changes (std.Io interface, Writergate readers and writers, Juicy Main, @cImport removal), build.zig and build.zig.zon packages, explicit allocators and ownership, error unions with try, defer and errdefer, comptime generics, zig test, safety modes, C interop and zig cc cross-compilation, and ZLS. Use when writing, reviewing, porting, or upgrading Zig code, setting up a Zig project or build.zig, using Zig as a C/C++ cross compiler, or debugging a Zig memory or build error. Mots-clés FR — programmation en Zig, langage Zig, build.zig, allocateurs, gestion mémoire, compilation croisée, interopérabilité avec C, tests unitaires Zig, gestion des erreurs, débogage Zig, mise à jour de version
license: MIT
---

# Zig Engineering

Follow the repo's pinned Zig version first (`build.zig.zon` `minimum_zig_version`, `.zigversion`,
CI). Zig is pre-1.0: every minor release breaks code, and most web examples target an older one.

## 1. Confirm the version before writing code

```bash
zig version                      # then read that version's release notes and langref
```

As of Nov 2026 the latest release is **0.17.1** (0.17.0 Oct 2026, 0.16.0 Apr 2026); check
ziglang.org/download for newer. The project moved to Codeberg (codeberg.org/ziglang/zig);
the GitHub repo is a stale mirror. Breaking changes an agent's memory usually gets wrong:

| Since | Change | Write instead |
|---|---|---|
| 0.15 | "Writergate": old generic `std.io` readers/writers replaced by non-generic `std.Io.Reader`/`std.Io.Writer` with the buffer in the interface | Give the writer a buffer, write through its `interface`, **`flush()`** before returning |
| 0.15 | `usingnamespace`, `async`/`await` keywords removed | Explicit re-exports; concurrency via `std.Io` |
| 0.15 | `std.ArrayList` is the unmanaged one | `var l: std.ArrayList(T) = .empty;` `try l.append(gpa, x);` `l.deinit(gpa);` |
| 0.16 | All blocking or nondeterministic work takes an `Io` instance | Thread `io: std.Io` through like an allocator; `std.testing.io` in tests |
| 0.16 | "Juicy Main": env vars and args are no longer global | `pub fn main(init: std.process.Init) !void` gives `gpa`, `io`, `arena`, `environ_map`, args |
| 0.16 | `std.Thread.Pool` removed | `std.Io.Group` / `io.async` (`io.concurrent` when parallelism is required) |
| 0.16 | Deps fetched into `zig-pkg/` next to `build.zig`; `fingerprint` and enum-literal `.name` required | Do not commit `zig-pkg/`; `zig build --fork=path` to test a local fork |
| 0.17 | `@cImport` removed; `addTranslateC` deprecated | Official translate-c package (section 6) |
| 0.17 | `errdefer \|err\|` capture removed | Split into an inner `!T` function and `catch \|err\|` in the wrapper |
| 0.17 | `std.heap.DebugAllocator` deprecated for `SafeAllocator`; `StackFallbackAllocator` became `BufferFirstAllocator`; `std.fmt.allocPrint(a, …)` became `a.print(…)` | Use the new names |
| 0.17 | `std.builtin` deprecated for `std.lang`; `OptimizeMode` becomes `Optimize` with tags `debug`/`safe`/`fast`/`small` | `-Doptimize=safe`, `-Ofast` (0.16 and older: `ReleaseSafe`, `ReleaseFast`) |

When upgrading, go one minor at a time with each release note's upgrade guide; `zig fmt` fixes
some syntax automatically.

## 2. Project setup and build

```bash
zig init                         # build.zig, build.zig.zon, src/main.zig, src/root.zig
zig build                        # artifacts in zig-out/
zig build run -- args ; zig build test --summary all
zig fetch --save git+https://host/owner/repo#tag   # adds a hashed dependency to build.zig.zon
zig fmt --check .
```

- `build.zig` is Zig code: `b.standardTargetOptions`, `b.standardOptimizeOption`,
  `b.createModule`, `b.addExecutable`/`addLibrary`, `b.dependency("name", .{})`. Keep logic
  declarative; no network or side effects at configure time.
- `build.zig.zon` holds `.name` (enum literal), `.version`, `.fingerprint` (never change it),
  `.minimum_zig_version`, `.dependencies` (url + hash), `.paths`. Commit it.
- Libraries track specific Zig versions; check a dependency's `minimum_zig_version` before adding it.

## 3. Memory: allocators are explicit

- Any function that allocates takes `std.mem.Allocator`; the caller owns the result and the
  function's doc comment says who frees it.
- Pair every acquire with `defer` on the next line: `const buf = try gpa.alloc(u8, n); defer gpa.free(buf);`.
- `errdefer` releases only when the function returns an error (for partially built results you return).
- Picks: `init.gpa` in apps (leak-checking in debug), `ArenaAllocator` for request/frame/CLI
  lifetimes, `FixedBufferAllocator` for bounded sizes, `std.heap.c_allocator` when linking libc,
  `std.heap.smp_allocator` for fast release builds, `std.testing.allocator` in tests.
- Pointers into an `ArrayList`/hash map are invalidated by any append or rehash; store indices.

## 4. Errors, comptime, idioms

- Error unions `!T` with `try`; handle with `catch |err| switch (err) { … }`. Exhaustive error
  sets in libraries; `anyerror` only at the very top.
- `catch unreachable` only for proven-impossible errors; in fast mode it is undefined behavior.
- Optionals `?T`: `orelse`, `if (x) |v|`; `.?` asserts.
- Generics are comptime functions returning types: `fn Stack(comptime T: type) type`. Use
  `@typeInfo`, `inline for`, `@compileError` for constraints; keep comptime code small.
- Strings are `[]const u8` (bytes, no encoding); compare with `std.mem.eql`.
- `std.log` with scopes for logging; `std.debug.print` only for temporary debugging.

## 5. Safety modes and traps

| Mode (0.17 name / old) | Safety checks | Use |
|---|---|---|
| `debug` / Debug | on | development, default |
| `safe` / ReleaseSafe | on | production default for most code |
| `fast` / ReleaseFast | off: overflow, bounds, null, `unreachable` become UB | measured hot paths only |
| `small` / ReleaseSmall | off | size-constrained (embedded, wasm) |

| Trap | Fix |
|---|---|
| Returning a slice of a stack array | Allocate, or take a caller buffer |
| Reading `undefined` memory | Initialize; debug fills it with 0xaa to surface bugs |
| Forgetting `flush()` on a buffered writer | Flush before return; output silently lost otherwise |
| Integer overflow panics | `+%` wrapping, `std.math.add` checked, `@intCast` only when proven in range |
| Freeing with a different allocator than allocated | Keep the allocator next to the data, or use unmanaged containers consistently |
| `@ptrCast`/`@alignCast` on untrusted bytes | Parse with `std.mem.readInt` and bounds checks |

Scope runtime safety off (`@setRuntimeSafety(false)`) only per block, after profiling.

## 6. C interop and cross-compilation

- `zig cc` / `zig c++` are drop-in clang with bundled libc headers for many targets:
  `CC="zig cc -target aarch64-linux-musl" make`. Cross-compile Zig with `-Dtarget=x86_64-windows`.
- Calling C (0.17): `zig fetch --save git+https://codeberg.org/ziglang/translate-c#zig-0.17.x`,
  then use its `Translator` in `build.zig` on a `c.h` and import the resulting module.
- Exporting to C: `export fn` with `extern struct`/C ABI types; `callconv(.c)` for callbacks.
- Many C libraries are packaged for `zig build` (allyourcodebase); prefer them over system libs.

## 7. Testing and tooling

```bash
zig build test --summary all     # or: zig test src/file.zig  for one file
```

`test "name" { … }` blocks beside the code; `std.testing.expectEqual(expected, actual)`,
`expectError`, `std.testing.allocator` (fails the test on leaks), `std.testing.FailingAllocator`
for out-of-memory paths. Built-in fuzzing via `std.testing.fuzz` with `zig build test --fuzz`.
Editor: ZLS built for the **same** Zig version, with `zig fmt` on save.

For concurrency design see `concurrency-programming`; profiling `performance-optimization`;
microcontrollers `embedded-c-firmware`; security review `secure-code-review`.

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The Zig version is pinned (`minimum_zig_version`, CI) and code matches that version's APIs.
- `zig build`, `zig build test` (in debug and `safe` modes), and `zig fmt --check .` pass.
- Tests use `std.testing.allocator` and report no leaks; every allocation has a `defer`/`errdefer`
  or a documented owner; buffered writers are flushed.
- Cross-compiled targets the project ships build in CI.
