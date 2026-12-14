# Concurrency Programming: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [The Go Memory Model](https://go.dev/ref/mem) — happens-before rules for goroutines.
- [Go data race detector](https://go.dev/doc/articles/race_detector) — `-race` usage and limits.
- [Java Concurrency (java.util.concurrent)](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/package-summary.html) — executors, concurrent collections, memory consistency properties.
- [Rust Book: Fearless Concurrency](https://doc.rust-lang.org/book/ch16-00-concurrency.html) and [Rustonomicon: Atomics](https://doc.rust-lang.org/nomicon/atomics.html) — ownership-based concurrency and memory ordering.
- [Python asyncio](https://docs.python.org/3/library/asyncio.html) — TaskGroup, timeouts, cancellation; [free-threading HOWTO](https://docs.python.org/3/howto/free-threading-python.html) for no-GIL builds.
- [JEP 491: Synchronize Virtual Threads without Pinning](https://openjdk.org/jeps/491) — JDK 24 fix for `synchronized` pinning and the remaining pinning cases.
- [Go testing/synctest](https://pkg.go.dev/testing/synctest) — deterministic tests of concurrent, time-dependent Go code (GA in Go 1.25).
- [What's new in Python 3.14](https://docs.python.org/3/whatsnew/3.14.html) — free-threading status, `python -m asyncio ps/pstree`, `forkserver` default.
- [cppreference: std::memory_order](https://en.cppreference.com/w/cpp/atomic/memory_order) — C/C++ atomic orderings.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Race detection C/C++/Rust/Go | [ThreadSanitizer](https://clang.llvm.org/docs/ThreadSanitizer.html) | Apache-2.0 (LLVM); `-fsanitize=thread` |
| Race detection Go | `go test -race` | BSD-3; built in |
| Exhaustive interleavings Rust | [loom](https://github.com/tokio-rs/loom) | MIT; model-check small concurrent code |
| JVM memory-model tests | [jcstress](https://github.com/openjdk/jcstress) | GPL-2.0 w/ Classpath exception |
| Deterministic Rust async tests | [shuttle](https://github.com/awslabs/shuttle) | Apache-2.0; randomized scheduler, larger than loom can handle |
| Python thread dumps | [py-spy](https://github.com/benfred/py-spy) | MIT; `py-spy dump --pid` on a hung process |
| Repeat tests to expose flakes | [pytest-repeat](https://github.com/pytest-dev/pytest-repeat) | MPL-2.0; `--count` |
| Data race checker (Valgrind) | [Helgrind / DRD](https://valgrind.org/docs/manual/hg-manual.html) | GPL-2.0; when TSan can't be used |
| Model checking designs | [TLA+](https://lamport.azurewebsites.net/tla/tla.html) | MIT tools; specify and check a protocol before coding |

## MCP servers
No mature MCP server as of Nov 2026 for race detectors, loom, jcstress or TLA+; run them via CLI (`go test -race`, `-fsanitize=thread`, TLC).

## Learning (books, courses, guides)
- *Java Concurrency in Practice*, Goetz et al. — still the clearest treatment of visibility, atomicity, and safe publication.
- *Rust Atomics and Locks*, Mara Bos ([free online](https://marabos.nl/atomics/)) — atomics and memory ordering for any language.
- *The Art of Multiprocessor Programming*, Herlihy and Shavit — lock-free algorithms and correctness theory.
- [Is Parallel Programming Hard? (Paul McKenney)](https://mirrors.edge.kernel.org/pub/linux/kernel/people/paulmck/perfbook/perfbook.html) — free book on locking, RCU, memory barriers.
- [Notes on structured concurrency (Nathaniel J. Smith)](https://vorpus.org/blog/notes-on-structured-concurrency-or-go-statement-considered-harmful/) — why every task needs an owner.
- [Go Concurrency Patterns: Pipelines and cancellation](https://go.dev/blog/pipelines) — bounded fan-out and cancellation in Go.
