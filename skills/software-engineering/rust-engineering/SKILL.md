---
name: rust-engineering
description: Idiomatic, production Rust — ownership and borrowing fixes without fighting the compiler, error handling with Result, thiserror and anyhow, choosing smart pointers, async with Tokio, unsafe discipline, workspace and feature setup, clippy, testing, and performance. Use when writing, reviewing, or debugging Rust code, resolving borrow-checker or lifetime errors, designing a Rust crate API, or setting up a Rust project and CI. Mots-clés FR — programmation en Rust, langage Rust, emprunt et durée de vie, borrow checker, gestion des erreurs, crate, tests unitaires Rust, code unsafe, programmation asynchrone, débogage Rust, performances, intégration continue
license: MIT
---

# Rust Engineering

Follow the crate's existing edition, MSRV (`rust-version`), and patterns. Toolchain: `rustup`, `cargo`.
Current as of Nov 2026: stable 1.100, edition 2024 (since 1.85; no 2027 edition announced). New crates:
`edition = "2024"`, set `rust-version`, commit `Cargo.lock`. Don't use an API stabilized after
the crate's `rust-version` (check the `since` badge in std docs). Edition 2024 defaults to the
MSRV-aware resolver (v3): it prefers dependency versions compatible with `rust-version`.
Migrate editions with `cargo fix --edition`, then flip `edition` and fix the rest by hand.

## Daily loop

```bash
cargo check                      # fastest feedback
cargo clippy --all-targets --all-features -- -D warnings
cargo fmt --check ; cargo test ; cargo doc --no-deps
cargo nextest run                # faster test runner if installed
cargo test --doc                 # nextest does not run doctests
```

CI: `cargo build --locked`; deny warnings with `CARGO_BUILD_WARNINGS=deny` (1.97+; unlike
`RUSTFLAGS=-Dwarnings` it does not invalidate the build cache); check the MSRV with
`cargo +<msrv> check` (or `cargo hack --rust-version`); libraries also run `cargo semver-checks`
before release.

## Lints in Cargo.toml

Configure lints in the manifest (`[lints]`, workspace-wide via `[workspace.lints]` +
`lints.workspace = true`), not with `#![deny]` scattered in sources:

```toml
[lints.rust]
unsafe_op_in_unsafe_fn = "deny"
[lints.clippy]
pedantic = { level = "warn", priority = -1 }   # group first, then per-lint overrides
undocumented_unsafe_blocks = "deny"
unwrap_used = "warn"                           # restriction lints are opt-in, one by one
```

Never enable the whole `restriction` group. Clippy reads `rust-version` as its MSRV and won't
suggest newer APIs. Silence a false positive with `#[expect(clippy::lint, reason = "...")]`
(1.81+): it warns once the lint no longer fires, unlike `#[allow]`.

## Borrow-checker errors: fix the design, not the symptom

1. Read the full error and its notes: rustc usually names the conflicting borrows and suggests a fix.
2. Shorten borrows: finish using a reference before mutating; split a struct borrow into fields.
3. Own the data at the boundary: take `String`/`Vec<T>` when storing, `&str`/`&[T]` when only reading.
4. Indices or IDs into a `Vec` instead of references between graph nodes.
5. Shared ownership only when the domain needs it: `Rc<RefCell<T>>` (single thread),
   `Arc<Mutex<T>>`/`Arc<RwLock<T>>` (threads). `.clone()` to get unstuck is fine for cheap types;
   in hot paths it is a smell.
6. Lifetimes in structs are rarely needed in application code; own the data instead.
7. Edition 2024 `impl Trait` in return position captures all in-scope lifetimes; if that
   over-borrows, add `+ use<'a, T>` to list exactly what it captures.

## Errors

- Libraries: typed errors with `thiserror` (2.x); applications: `anyhow::Result` with `.context("…")`.
  Never expose `anyhow::Error` in a library's public API; `#[non_exhaustive]` on public error enums.
- Error `Display` messages: lowercase, no trailing period, don't repeat the source's message
  (expose it via `source()`/`#[source]` instead), so chains print cleanly.
- `?` for propagation; no `unwrap()`/`expect()` on recoverable paths. `expect("why this can't fail")` documents invariants.
- FFI: a panic escaping an `extern "C"` fn aborts the process (1.81+); use `extern "C-unwind"`
  only when unwinding across the boundary is intended, otherwise `catch_unwind` at the edge.

## API design

Accept generic inputs (`impl AsRef<Path>`, `impl Into<String>`), return concrete types.
Implement standard traits (`Debug`, `Clone`, `Default`, `PartialEq`, `From`, `Display` for errors).
Newtypes for units/IDs. `#[non_exhaustive]` on public enums/structs you may extend.
Features are additive; never use a feature to remove functionality. Public types should be
`Send + Sync` where possible (test with a static assertion); don't leak dependency types in your
public API unless you re-export that crate and accept its semver. Run the
[API Guidelines checklist](https://rust-lang.github.io/api-guidelines/checklist.html) before 1.0.

Std now covers common crates: `std::sync::LazyLock`/`OnceLock` (not `lazy_static`/`once_cell`),
`cfg_select!` (1.95, not `cfg-if`), `core::mem::DropGuard` (1.100, simple `scopeguard` uses),
`!`/`Infallible` (same type since 1.100). Use let chains (`if let Some(x) = a && x > 0`, 2024 edition).

## Async (Tokio)

- Never block the runtime: `tokio::task::spawn_blocking` for CPU/blocking I/O; `tokio::fs`, not `std::fs`, in async code.
- Don't hold a `std::sync::Mutex` guard across `.await` (use `tokio::sync::Mutex` or restructure).
- Cancellation = the future is dropped at an `.await`: keep state consistent at every await point; `tokio::select!` drops the losing branches.
- Bound concurrency (`Semaphore`, `buffer_unordered(n)`); timeouts with `tokio::time::timeout`.
- Structured tasks: `JoinSet` (aborts its tasks on drop) and `tokio_util::sync::CancellationToken`
  for shutdown; a bare `tokio::spawn` is detached, so keep and await or abort its `JoinHandle`.
- `async fn` in traits (1.75+) is not `dyn`-compatible and gives no `Send` bound on the future:
  for multithreaded runtimes declare `fn f(&self) -> impl Future<Output = T> + Send`
  (or use `trait-variant`); use `async-trait`/boxing only when you need `dyn Trait`.
- Async closures `async || {}` and `AsyncFn*` bounds (1.85+) replace `Fn() -> Fut` generics.

## Unsafe

Minimize and encapsulate behind a safe API; every `unsafe` block gets a `// SAFETY:` comment
stating the invariant, and every `pub unsafe fn` a `# Safety` doc section listing the caller's
obligations. Soundness rule: no safe caller, in any order of calls, may trigger UB; the module
containing the unsafe code is the unit of trust, so keep invariant-bearing fields private.
Edition 2024 makes this explicit: `unsafe {}` required inside `unsafe fn` (`unsafe_op_in_unsafe_fn`),
`unsafe extern "C" { ... }` blocks, `#[unsafe(no_mangle)]`/`#[unsafe(export_name)]`, references to
`static mut` denied (use atomics, `Mutex`, or `&raw const`/`&raw mut`), and `std::env::set_var`/
`remove_var` are `unsafe` (call them only before spawning threads).
Prefer `&raw mut x` / `ptr::addr_of_mut!` over `&mut x as *mut _` for raw pointers to possibly
unaligned or uninit data; `MaybeUninit`, never `mem::uninitialized`/`zeroed` for non-zeroable types.
Test with Miri (`cargo +nightly miri test`, catches UB including aliasing violations) on every
test touching unsafe; sanitizers (`-Zsanitizer=address`) on nightly for FFI.

## Supply chain and performance

`cargo deny check` (advisories, licenses, bans, sources) in CI; `cargo vet` when you must
attest that each dependency was audited. Cooldown fresh releases (common supply-chain attack
window): `[registry] global-min-publish-age` in `.cargo/config.toml` (1.100+). Act on Cargo's
`unused dependency` warnings (1.100+). Before adding a crate: check downloads, maintenance,
`unsafe` use, and transitive count (`cargo tree -e normal`); pin `default-features = false`.

Profile before optimizing (`cargo flamegraph`, `perf`; `debug = "line-tables-only"` in the
release profile for symbols); benchmark with criterion (or divan). Release profile when size/speed
matter: `lto = "fat"` (or `"thin"` for faster builds), `codegen-units = 1`, `panic = "abort"`
only for binaries that never need to catch panics, `strip = true` for size.

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

For no_std, microcontrollers, Embassy/RTIC and probe-rs, see `embedded-rust`.
For Tauri, egui, and Slint apps plus installers, signing, and auto-update, see `desktop-gui-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`cargo clippy --all-targets --all-features -- -D warnings`, `cargo fmt --check`, `cargo test`
(including doctests), and `cargo deny check` pass; the crate builds on its declared
`rust-version`; no new `unwrap` on recoverable paths; every `unsafe` block has a SAFETY comment
and Miri passes on the tests that exercise it; libraries pass `cargo semver-checks`.
