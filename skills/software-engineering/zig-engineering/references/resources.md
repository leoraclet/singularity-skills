# Zig Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid). Zig is pre-1.0: prefer sources that name the Zig version they target.

## Official docs and standards
- [Zig downloads](https://ziglang.org/download/) — current release (0.17.1 as of Nov 2026), tarballs, per-release notes.
- [0.17.0 release notes](https://ziglang.org/download/0.17.0/release-notes.html) — breaking changes and upgrade guides; read the notes of every minor you cross.
- [Language reference 0.17.1](https://ziglang.org/documentation/0.17.1/) — the spec-like reference; [std docs](https://ziglang.org/documentation/0.17.1/std/) for the standard library.
- [Build system guide](https://ziglang.org/learn/build-system/) — build.zig steps, modules, dependencies.
- [Choosing an Allocator](https://ziglang.org/documentation/0.17.1/#Choosing-an-Allocator) — official decision flow.
- [Zig on Codeberg](https://codeberg.org/ziglang/zig) — source and [issue tracker](https://codeberg.org/ziglang/zig/issues) (GitHub is a legacy mirror).
- [Zig devlog](https://ziglang.org/devlog/) — design changes before they ship in a release.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Compiler, build, test, fmt, C/C++ cross compiler | [zig](https://ziglang.org/download/) | MIT; `zig build`, `zig test`, `zig fmt`, `zig cc` |
| Language server | [ZLS](https://zigtools.org/zls/) | MIT; build or download the release matching your Zig version |
| C translation | [translate-c](https://codeberg.org/ziglang/translate-c) | MIT; official package replacing `@cImport` in 0.17 |
| C/C++ libraries packaged for zig build | [All Your Codebase](https://github.com/allyourcodebase) | Community org; mixed upstream licenses, check each |
| Package discovery | [Zigistry](https://zigistry.dev/) | Free index of Zig packages; no official registry exists |
| Debugging | gdb / lldb | Zig emits DWARF/PDB; use the system debugger |
| Profiling | perf, Valgrind, Tracy | Debug info works with standard native profilers |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); LSP-backed, uses ZLS for Zig; stdio |

No mature Zig-specific MCP server as of Nov 2026, and general docs servers often return pre-0.15 APIs; read the versioned langref and std docs directly.

## Learning (books, courses, guides)
- [Ziglings](https://codeberg.org/ziglings/exercises) — small broken programs to fix; tracks recent Zig versions.
- [zig.guide](https://zig.guide/) — community guide; check which Zig version a page targets.
- [Learning Zig](https://www.openmymind.net/learning_zig/) (Karl Seguin) — memory, pointers, and allocators explained; written for an older version, so APIs differ.
- [Zig samples](https://ziglang.org/learn/samples/) — short official examples.

## Quick references and cheat sheets
- [Zig overview](https://ziglang.org/learn/overview/) — the language's design in one page (comptime, errors, no hidden allocations).
- [Zig FAQ (wiki)](https://github.com/ziglang/zig/wiki/FAQ) — recurring questions; may lag the current release.

## Communities / where experts answer
- [Ziggit](https://ziggit.dev/) — main forum; core contributors answer, good for upgrade questions.
- [Zig community page](https://ziglang.org/community/) — Discord, Zulip, IRC, and regional groups; [r/Zig](https://www.reddit.com/r/Zig/).
