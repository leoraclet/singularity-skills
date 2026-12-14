---
name: performance-optimization
description: Measurement-driven performance work — defining the target, profiling to find the real bottleneck, choosing the fix with the best payoff, and proving the gain. Covers CPU, memory, I/O, database, and latency. Use when code is slow, uses too much memory, a latency/throughput target is missed, or when asked to optimize or benchmark. Mots-clés FR — optimisation des performances, code lent, profilage, benchmark, goulot d'étranglement, consommation mémoire, latence, débit, temps de réponse, amélioration de la vitesse, mesure de performance, fuite mémoire
license: MIT
---

# Performance Optimization

**Measure, don't guess.** Intuition about bottlenecks is wrong most of the time.

## 1. Define the target

Metric (p50/p99 latency, throughput, peak RSS, time-to-first-byte, energy), workload (realistic
input sizes and mix), environment (hardware, build mode: always **optimized/release** builds),
and the goal number. Stop when you hit it.

- Write the problem statement first: what is slow, for whom, since when, what changed
  (deploy, data volume, traffic mix). A regression is often found faster by diffing than profiling.
- Web frontends: Core Web Vitals at the **75th percentile of field data**, mobile and desktop
  separately: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. Lab tools (Lighthouse) can't measure INP;
  they use Total Blocking Time as a proxy, so confirm with field data (CrUX, `web-vitals`).

## 2. Build a reliable benchmark

- Warm up; run enough iterations; report median and spread, not one run.
- Fix noise sources: CPU frequency scaling, background load, caches cold vs. warm (choose
  deliberately), debug builds, logging.
- Tools: `hyperfine` (commands), `pytest-benchmark`/`timeit`, Go `testing.B`, Rust `criterion`,
  Google Benchmark (C++), `wrk`/`k6` (HTTP).
- Beware benchmarks the compiler optimizes away (use the result; `black_box`/`DoNotOptimize`).
- Load tests: use an **open model** (fixed arrival rate: k6 `constant-arrival-rate`, wrk2), not
  closed loops that wait for each response; closed loops hide queueing (coordinated omission)
  and understate p99. Report percentiles with the sample count.
- **Active benchmarking**: while the benchmark runs, watch the system (`top`, `perf`, `iostat`)
  and name what limits it. If you can't say what the limiter is, the number is not yet trusted.

## 3. Profile to find the bottleneck

Start wide, then drill down: **USE** per resource (Utilization, Saturation, Errors for CPU,
memory, disk, network, locks, pools) and **RED** per service (Rate, Errors, Duration) show
which resource or hop to profile.

| Question | Tool |
|---|---|
| Where is CPU time going? | Sampling profiler → flame graph: `perf`, `py-spy` (or `python -m profiling.sampling`, 3.15+), `pprof`, `samply`, Instruments, VTune. Broken stacks: build with frame pointers (`-fno-omit-frame-pointer`) |
| Waiting, not computing? | Wall-clock vs CPU time; trace I/O/locks (`strace -c`, off-CPU flame graph, async tracing) |
| Memory growth? | Heap profiler: `heaptrack`, `memray`, `tracemalloc`, pprof heap, Valgrind massif |
| Database slow? | `EXPLAIN (ANALYZE, BUFFERS)`, slow-query log, count queries per request |
| Hardware-level | `perf stat` (IPC, cache misses, branch misses); Intel top-down (`perf stat --topdown`, VTune) to classify front-end/back-end/speculation stalls |
| Browser | DevTools Performance panel (long tasks > 50 ms, layout thrash), Lighthouse for lab LCP/CLS/TBT |

Amdahl's law: speeding up a part that is 10% of runtime gives ≤10% total. Work on the top of
the profile.

## 4. Fix, in order of typical payoff

1. **Do less work**: better algorithm/data structure (O(n²) → O(n log n)), avoid repeated work
   (cache/memoize, hoist out of loops), remove N+1 queries (batch/join), add the right index.
2. **Do work less often**: batching, debouncing, lazy evaluation, pagination/streaming.
3. **Do I/O better**: fewer round-trips, connection pooling, async/concurrent I/O, compression,
   avoid sync I/O on hot paths.
4. **Use memory well**: contiguous layouts, fewer allocations (reuse buffers, preallocate),
   avoid copies, struct-of-arrays for hot loops.
5. **Parallelize**: only after the serial path is efficient; watch for contention and
   false sharing.
6. **Micro-optimizations**: last, guided by the profiler, verified by the benchmark.

## 5. Prove it

Same benchmark, before vs. after, same conditions, difference larger than the noise. Tests still
pass. Report: baseline → result, % change, method. Keep the benchmark in the repo to guard
against regressions.

## Traps

Optimizing debug builds · optimizing cold code · caching without invalidation or bounds ·
trading correctness for speed silently · parallelism that serializes on a lock · claiming a
speedup from one noisy run · **streetlight** (running only the tools you know) · **random
change** (twiddling tunables until a number improves, without knowing why).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The target metric is met (or the remaining gap is explained), before/after numbers come from
the same benchmark with spread and sample count, the limiting resource after the change is
named, tests pass, and the benchmark is committed.
