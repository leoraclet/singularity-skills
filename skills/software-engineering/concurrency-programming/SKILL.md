---
name: concurrency-programming
description: Writing and debugging correct concurrent code in threads, async runtimes, and processes — data races, atomicity and check-then-act bugs, lock ordering and deadlock, memory visibility, cancellation and timeouts, bounded queues and backpressure, and tools (thread sanitizer, go test -race, loom, stress tests). Use when code shares state across threads, goroutines, tasks, or processes, when a bug is intermittent or load-dependent, when adding parallelism or async I/O, or when reviewing locking and synchronization code. Also for shared counters or variables modified by two threads and tests that fail now and then. Mots-clés FR — programmation concurrente, concurrence, multithreading, threads, verrou, interblocage, deadlock, situation de compétition, race condition, asynchrone, programmation parallèle, bug intermittent, annulation et délai d'attente, variable partagée, compteur partagé, accès concurrent, deux threads, échoue de temps en temps
license: MIT
---

# Concurrency Programming

Embedded/RTOS specifics: `rtos-concurrency`. Across machines (retries, idempotency):
`distributed-systems`. This skill is in-process concurrency.

## 1. Choose the simplest model

1. **No shared mutable state**: immutable data, message passing (channels, queues, actors), or
   one owner per piece of state. Most concurrency bugs disappear.
2. **Coarse lock** around the shared structure; measure before going finer.
3. Concurrent library structures (`ConcurrentHashMap`, `sync.Map`, `crossbeam`, `queue.Queue`).
4. Lock-free / atomics: only with a measured need and a review by someone who has done it before.

Async (event loop) for many I/O waits; threads/processes for CPU work (Python: processes or
native extensions because of the GIL; the free-threaded build is officially supported from 3.14
but costs ~1-8% single-thread speed (pyperformance average, per the free-threading HOWTO) and needs thread-safe C extensions).

## 1b. Runtime-specific traps (current versions)

| Runtime | Rule |
|---|---|
| Python asyncio | Keep a reference to every `create_task()` result (or use `TaskGroup`): the loop holds only weak refs, so tasks can vanish. Catching `CancelledError` must re-raise. Use `asyncio.timeout()` (3.11+). Blocking calls go to `asyncio.to_thread` |
| Python multiprocessing | 3.14 default start method on Linux is `forkserver` (macOS/Windows: `spawn`); never `fork` a process that has threads |
| Java virtual threads (21+) | Never pool them; cap concurrency on a resource with a `Semaphore`. JDK 24+ (JEP 491): `synchronized` no longer pins; remaining pinning (native frames, class init) shows as JFR `jdk.VirtualThreadPinned`. On JDK 21-23 replace `synchronized` around blocking I/O with `ReentrantLock` |
| Java DCL | Double-checked locking needs a `volatile` field (C++/Rust: acquire/release atomics) or it publishes a half-built object |
| Go | Bound fan-out (`errgroup.SetLimit`, semaphore); use `sync.WaitGroup.Go` (1.25+); only the sender closes a channel; GOMAXPROCS honours cgroup CPU limits from 1.25 |

## 2. Bug patterns

| Pattern | Example | Fix |
|---|---|---|
| Data race | Two threads `count++` | Lock, atomic, or single owner |
| Check-then-act | `if !exists(k) { insert(k) }` | Atomic op (`putIfAbsent`, `INSERT … ON CONFLICT`, `O_EXCL`) |
| Deadlock | A locks m1→m2, B locks m2→m1 | Global lock order; `try_lock` with timeout; fewer locks |
| Lock held across I/O / await | Slow call inside critical section | Copy data out, release, then call |
| Visibility | Flag written without sync, reader spins forever | Atomics/volatile with correct ordering, or a lock |
| Lost wakeup | Condition checked outside the lock | `while (!cond) cv.wait(lock)` |
| Unbounded queue | Producer faster than consumer → OOM | Bounded queue; block, drop, or shed load |
| Leaked task / goroutine | Nobody cancels or awaits it | Structured concurrency (TaskGroup, errgroup, scopes), context cancellation |
| Missing timeout | Await on a peer that never answers | Deadline on every external wait |

## 3. Test and debug

- Race detectors: `go test -race`, ThreadSanitizer (`-fsanitize=thread` for C/C++; Rust nightly:
  `RUSTFLAGS=-Zsanitizer=thread cargo +nightly test -Zbuild-std --target <triple>`),
  Java: jcstress for memory-model tests; Rust `loom` for exhaustive interleavings of small models.
- Race detectors only see races on paths that actually ran (Go: memory 5-10x, time 2-20x):
  drive concurrent paths in tests and run `-race` in CI, not just locally.
- Time-dependent concurrent code: Go `testing/synctest` (GA in 1.25: fake clock, `synctest.Wait`
  until all goroutines block) instead of real sleeps; Rust `shuttle`/`loom`; inject a clock elsewhere.
- Stress: run the test in a loop with high parallelism (`go test -count=1000 -race`,
  `pytest --count` via pytest-repeat, `cargo test` in a loop); add random yields/sleeps near suspect points.
- Deadlock: thread dump (`jstack`, `py-spy dump`, `kill -QUIT` for Go, `gdb thread apply all bt`)
  and read who holds what. Hung asyncio (3.14+): `python -m asyncio pstree <pid>` shows the
  await tree. JVM virtual threads: `jcmd <pid> Thread.dump_to_file -format=json <file>`.
- Intermittent failure = assume a race until proven otherwise; never "fix" with a sleep.

## 4. Review checklist

For each shared variable: who writes it, who reads it, what protects it. For each lock: what it
guards (comment it), order relative to other locks, nothing slow inside. For each task/thread:
who owns its lifetime, how it is cancelled, where its errors go.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every shared mutable state has a named protection, tests pass under the race detector and a
stress loop, and every background task has an owner, cancellation, and a timeout.
