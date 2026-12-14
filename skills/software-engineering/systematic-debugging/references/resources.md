# Systematic Debugging: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [git bisect](https://git-scm.com/docs/git-bisect) — binary search over history, including `git bisect run`.
- [GDB documentation](https://sourceware.org/gdb/documentation/) — breakpoints, watchpoints, core dumps.
- [LLDB](https://lldb.llvm.org/) — debugger for Clang/Rust/Swift toolchains.
- [Python pdb](https://docs.python.org/3/library/pdb.html) — stdlib debugger; `breakpoint()`; attach to a live process with `-p PID` (3.14+, PEP 768).
- [Python asyncio introspection](https://docs.python.org/3/library/asyncio-graph.html) — task call graphs; CLI `python -m asyncio ps PID` and `pstree PID` (3.14+).
- [Chrome DevTools](https://developer.chrome.com/docs/devtools/) — JS debugging, network, performance.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Record and replay (Linux) | [rr](https://rr-project.org/) | MIT; reverse execution, best for intermittent native bugs |
| Memory errors, UB, races | [Sanitizers](https://github.com/google/sanitizers) (ASan, UBSan, TSan, MSan) | Apache-2.0; built into Clang/GCC |
| Memory errors (no rebuild) | [Valgrind](https://valgrind.org/) | GPL |
| Go races / debugging | `go test -race`, [Delve](https://github.com/go-delve/delve) | Free; Delve MIT |
| Syscall tracing | [strace](https://strace.io/) / ltrace | LGPL/GPL; "what is it actually opening/waiting on" |
| HTTP diffing and capture | [mitmproxy](https://mitmproxy.org/) | MIT; capture and replay requests |
| Fuzzing | [AFL++](https://aflplus.plus/) / [libFuzzer](https://llvm.org/docs/LibFuzzer.html) | Apache-2.0; generate failing inputs |
| Input shrinking | [Hypothesis](https://hypothesis.readthedocs.io/), [C-Vise](https://github.com/marxin/cvise) | MPL-2.0 / NCSA; C-Vise is the maintained successor of C-Reduce |
| Crash reporting | [Sentry](https://sentry.io/) | FSL source-available; free tier; stack traces with context |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Crash and error triage | [Sentry MCP](https://docs.sentry.io/product/sentry-mcp/) | Official (Sentry), FSL-1.1; hosted remote, OAuth; free tier |
| Browser console, network, JS errors | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Official (Chrome DevTools), Apache-2.0; source-mapped stack traces; stdio |

No mature MCP server as of Nov 2026 for gdb, rr, Valgrind or strace; drive them via shell (e.g. `gdb -batch -ex bt`).

## Learning (books, courses, guides)
- *Debugging: The 9 Indispensable Rules* (David Agans) — make it fail, quit thinking and look, change one thing at a time, keep an audit trail.
- *Why Programs Fail* (Andreas Zeller) — scientific debugging, delta debugging.
- [The Debugging Book](https://www.debuggingbook.org/) (Zeller et al.) — free, interactive; delta debugging and tracing in Python.
- [Julia Evans: debugging zines and posts](https://jvns.ca/) — practical strace, networking, and debugging mindset.

## Quick references and cheat sheets
- [GDB to LLDB command map](https://lldb.llvm.org/use/map.html) — equivalent commands side by side.

## Communities / where experts answer
- [Stack Overflow](https://stackoverflow.com/) — with a minimal reproducible example ([how to write one](https://stackoverflow.com/help/minimal-reproducible-example)).
