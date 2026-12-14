# Rust Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [The Rust Programming Language](https://doc.rust-lang.org/book/) — the official book; ownership and borrowing chapters first.
- [Rust standard library](https://doc.rust-lang.org/std/) — API docs with examples.
- [Rust compiler error index](https://doc.rust-lang.org/error_codes/) — explanation for each `E0xxx` error.
- [The Cargo Book](https://doc.rust-lang.org/cargo/) — workspaces, features, profiles, `--locked`.
- [Rust Blog: release announcements](https://blog.rust-lang.org/releases/) — what each 6-weekly release stabilizes (e.g. 1.97 `CARGO_BUILD_WARNINGS`, 1.100 `global-min-publish-age`).
- [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/) — naming, traits to implement, future-proofing.
- [The Rustonomicon](https://doc.rust-lang.org/nomicon/) — unsafe Rust rules and invariants.
- [Tokio tutorial](https://tokio.rs/tokio/tutorial) — async runtime, spawning, channels, select.
- [Rust 2024 edition guide](https://doc.rust-lang.org/edition-guide/rust-2024/index.html) — every 2024 change (unsafe extern, RPIT capture, `static mut`, resolver v3) and migration.
- [Rust release notes](https://doc.rust-lang.org/stable/releases.html) — what each stable version stabilized; check before using a new API against `rust-version`.
- [Cargo lints table](https://doc.rust-lang.org/cargo/reference/lints.html) and [rust-version](https://doc.rust-lang.org/cargo/reference/rust-version.html) — manifest lint config and MSRV.
- [Clippy configuration](https://doc.rust-lang.org/clippy/configuration.html) — `clippy.toml`, lint levels, MSRV handling.
- [API Guidelines checklist](https://rust-lang.github.io/api-guidelines/checklist.html) — one-page review list for public crates.
- [Unsafe Code Guidelines](https://rust-lang.github.io/unsafe-code-guidelines/) and [Reference: unsafety](https://doc.rust-lang.org/reference/unsafety.html) — what unsafe code may assume and what is UB.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Toolchains | [rustup](https://rustup.rs/) | MIT/Apache-2.0; stable/nightly, components |
| Lints | [Clippy](https://doc.rust-lang.org/clippy/) | MIT/Apache-2.0; [lint list](https://rust-lang.github.io/rust-clippy/master/) |
| Test runner | [cargo-nextest](https://nexte.st/) | MIT/Apache-2.0; faster, per-test isolation |
| UB detection | [Miri](https://github.com/rust-lang/miri) | MIT/Apache-2.0; nightly, run on tests touching unsafe |
| Licenses, advisories, duplicates | [cargo-deny](https://embarkstudios.github.io/cargo-deny/) | MIT/Apache-2.0 |
| Advisories | [cargo-audit / RustSec](https://rustsec.org/) | MIT/Apache-2.0 |
| Dependency audits | [cargo-vet](https://mozilla.github.io/cargo-vet/) | MIT/Apache-2.0; record who audited each crate version, import peers' audits |
| Semver checks | [cargo-semver-checks](https://github.com/obi1kenobi/cargo-semver-checks) | MIT/Apache-2.0; catches breaking API changes before publish |
| Coverage | [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) | MIT/Apache-2.0; source-based coverage, works with nextest |
| Benchmarks | [criterion.rs](https://github.com/bheisler/criterion.rs) | MIT/Apache-2.0 |
| Flame graphs | [cargo-flamegraph](https://github.com/flamegraph-rs/flamegraph) | MIT/Apache-2.0 |
| Mutation testing | [cargo-mutants](https://mutants.rs/) | MIT |
| Errors | [thiserror](https://docs.rs/thiserror) / [anyhow](https://docs.rs/anyhow) | MIT/Apache-2.0; libraries / applications |
| Crate docs and discovery | [docs.rs](https://docs.rs/) / [crates.io](https://crates.io/) / [lib.rs](https://lib.rs/) | Free |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); LSP-backed, rust-analyzer for Rust; stdio |

No mature MCP server as of Nov 2026 for cargo, Clippy or Miri, and crates.io/docs.rs servers are small one-person projects; use `cargo` via shell and docs.rs directly.

## Learning (books, courses, guides)
- [Rust by Example](https://doc.rust-lang.org/rust-by-example/) — runnable examples per concept.
- [Rustlings](https://github.com/rust-lang/rustlings) — small exercises fixing compiler errors.
- *Rust for Rustaceans* (Jon Gjengset) — intermediate API design, unsafe, async.
- [Learning Rust With Entirely Too Many Linked Lists](https://rust-unofficial.github.io/too-many-lists/) — ownership, Rc/RefCell, and unsafe by example.
- [The Rust Performance Book](https://nnethercote.github.io/perf-book/) — profiling, build config, allocation.
- [Async Book](https://rust-lang.github.io/async-book/) — futures, pinning, cancellation.

## Quick references and cheat sheets
- [cheats.rs](https://cheats.rs/) — dense syntax and semantics reference.

## Communities / where experts answer
- [Rust Users Forum](https://users.rust-lang.org/) — help questions, very responsive.
- [Rust Zulip](https://rust-lang.zulipchat.com/) / [Tokio Discord](https://discord.gg/tokio) — compiler, project, and async questions.
