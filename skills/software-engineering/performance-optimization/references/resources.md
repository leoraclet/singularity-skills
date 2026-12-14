# Performance Optimization: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Linux perf wiki](https://perf.wiki.kernel.org/) — perf record/stat/report usage, events, and PMU counters.
- [Go diagnostics](https://go.dev/doc/diagnostics) — pprof, tracing, and benchmark guidance for Go.
- [Python profiling docs](https://docs.python.org/3/library/profile.html) — cProfile/profile; pair with `timeit` and `tracemalloc` docs.
- [PostgreSQL: Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) — reading query plans and `EXPLAIN (ANALYZE, BUFFERS)`.
- [web.dev Performance](https://web.dev/explore/fast) — Core Web Vitals and frontend latency.
- [web.dev: Web Vitals](https://web.dev/articles/vitals) — LCP/INP/CLS thresholds at p75, field vs lab measurement.
- [Python `profiling` package (3.15)](https://docs.python.org/3.15/library/profiling.html) — built-in sampling profiler (Tachyon, PEP 799); `profile` module deprecated.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Benchmark CLI commands | [hyperfine](https://github.com/sharkdp/hyperfine) | MIT/Apache-2.0; warmup, stats, export |
| Microbenchmarks (Rust) | [criterion.rs](https://github.com/bheisler/criterion.rs) | MIT/Apache-2.0; statistical comparison vs baseline |
| Microbenchmarks (C++) | [Google Benchmark](https://github.com/google/benchmark) | Apache-2.0; `DoNotOptimize` |
| Microbenchmarks (Python) | [pytest-benchmark](https://github.com/ionelmc/pytest-benchmark) | BSD-2; compare runs in pytest |
| HTTP load | [k6](https://k6.io/) / [wrk](https://github.com/wg/wrk) / [wrk2](https://github.com/giltene/wrk2) | k6 AGPL-3.0 (cloud paid), use arrival-rate executors; wrk Apache-2.0; wrk and wrk2 stable, low activity; wrk2 adds constant throughput and corrects coordinated omission |
| CPU sampling (Linux) | perf + [FlameGraph](https://github.com/brendangregg/FlameGraph) | GPL / CDDL; the standard flame graph scripts; stable, low activity |
| CPU sampling (Python) | [py-spy](https://github.com/benfred/py-spy) | MIT; attach to running process, no code change |
| CPU sampling (any native) | [samply](https://github.com/mstange/samply) | MIT/Apache-2.0; Firefox Profiler UI, macOS/Linux/Windows |
| Go profiles | [pprof](https://github.com/google/pprof) | Apache-2.0; CPU, heap, mutex, block |
| Memory (Python) | [memray](https://github.com/bloomberg/memray) | Apache-2.0; native + Python allocations |
| Memory (native) | [heaptrack](https://github.com/KDE/heaptrack) / [Valgrind](https://valgrind.org/) | GPL; massif for heap over time |
| Intel hardware analysis | [VTune](https://www.intel.com/content/www/us/en/developer/tools/oneapi/vtune-profiler.html) | Free, proprietary; microarchitecture analysis |
| macOS | Instruments (Xcode) | Free, proprietary; Time Profiler, Allocations |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Web page performance traces | [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Official (Chrome DevTools), Apache-2.0; records traces, Core Web Vitals insights; trace URLs may be sent to the CrUX API; stdio |
| Load tests with k6 | [mcp-k6](https://github.com/grafana/mcp-k6) | Official (Grafana), AGPL-3.0; experimental; validates and runs k6 scripts locally; stdio |
| Continuous profiles and metrics | [mcp-grafana](https://github.com/grafana/mcp-grafana) | Official (Grafana), Apache-2.0; `query_pyroscope`, Prometheus; `--disable-write`; stdio or remote |

No mature MCP server as of Nov 2026 for perf, py-spy, samply or heaptrack; run them via shell and read their text/JSON output.

## Learning (books, courses, guides)
- [Brendan Gregg: Linux performance](https://www.brendangregg.com/linuxperf.html) — methodology (USE method), off-CPU analysis, tool maps.
- [Brendan Gregg: Performance analysis methodology](https://www.brendangregg.com/methodology.html) — named methods (USE, RED, TSA, drill-down, active benchmarking) and anti-methods (streetlight, random change).
- [Brendan Gregg: The USE Method](https://www.brendangregg.com/usemethod.html) — per-resource utilization/saturation/errors checklist.
- *Systems Performance*, 2nd ed. (Brendan Gregg) — the reference book on OS-level performance analysis.
- [Performance Analysis and Tuning on Modern CPUs](https://github.com/dendibakh/perf-book) (Denis Bakhvalov) — free book on hardware-level tuning and `perf stat` counters.
- [Use The Index, Luke](https://use-the-index-luke.com/) — SQL indexing and query performance, vendor-neutral.

## Quick references and cheat sheets
- [Latency numbers every programmer should know](https://gist.github.com/jboner/2841832) — orders of magnitude for back-of-envelope estimates.
- [Brendan Gregg perf examples](https://www.brendangregg.com/perf.html) — copy-paste perf one-liners.

## Communities / where experts answer
- [Mechanical Sympathy group](https://groups.google.com/g/mechanical-sympathy) — low-level performance discussion.
- [Stack Overflow `performance` tag](https://stackoverflow.com/questions/tagged/performance) — specific, reproducible questions.
