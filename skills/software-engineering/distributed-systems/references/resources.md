# Distributed Systems Patterns: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Timeouts, retries and backoff with jitter (AWS Builders' Library)](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter) — percentile-based timeouts, single-layer retries, token-bucket retry limits.
- [Apache Kafka 4.2.0 release announcement](https://kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/) — share groups (queues) production-ready.
- [AWS Builders' Library](https://aws.amazon.com/builders-library/) — timeouts, retries and backoff with jitter, load shedding, avoiding fallback, written by AWS engineers.
- [Google SRE books](https://sre.google/books/) — free online; handling overload and cascading failures chapters.
- [Kafka documentation](https://kafka.apache.org/documentation/) — partitions, ordering, delivery semantics, idempotent producer.
- [Amazon SQS developer guide](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html) — visibility timeout, DLQ redrive, FIFO dedup.
- [gRPC deadlines](https://grpc.io/docs/guides/deadlines/) and [retry](https://grpc.io/docs/guides/retry/) — deadline propagation and retry policy.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Outbox relay via CDC | [Debezium](https://debezium.io/documentation/) | Apache-2.0; outbox event router |
| Durable workflows / sagas | [Temporal](https://docs.temporal.io/) | MIT server and SDKs; Temporal Cloud is paid |
| Resilience (JVM) | [Resilience4j](https://resilience4j.readme.io/) | Apache-2.0; circuit breaker, retry, bulkhead |
| Resilience (.NET) | [Polly](https://www.pollydocs.org/) | BSD-3 |
| Request coalescing (Go) | [singleflight](https://pkg.go.dev/golang.org/x/sync/singleflight) | BSD-3 |
| Fault injection | [Toxiproxy](https://github.com/Shopify/toxiproxy) | MIT; latency, timeouts, dropped connections in tests |
| Linearizability testing | [Jepsen / Elle](https://github.com/jepsen-io/jepsen) | EPL; consistency checking under partitions |
| Distributed tracing | [OpenTelemetry](https://opentelemetry.io/docs/) | Apache-2.0; follow a request across hops |
| Protocol design checking | [TLA+](https://lamport.azurewebsites.net/tla/tla.html) | MIT tools; model-check a protocol before building it |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Inspect Temporal workflows and history | [temporal-mcp](https://github.com/temporalio/temporal-mcp) | Official (Temporal), MIT; pre-release; read-only by default; stdio or HTTP |
| Traces, metrics, logs (Tempo, Prometheus, Loki) | [mcp-grafana](https://github.com/grafana/mcp-grafana) | Official (Grafana), Apache-2.0; `--disable-write`; stdio or HTTP |

No mature MCP server for Debezium, Toxiproxy or Jepsen; Kafka servers are small community projects. Use their CLIs/APIs.

## Learning (books, courses, guides)
- *Designing Data-Intensive Applications*, Martin Kleppmann (2nd ed. 2025) — the standard reference on replication, consistency, and stream processing.
- [How to do distributed locking (Kleppmann)](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) — why leases need fencing tokens.
- [Exponential Backoff and Jitter (AWS Architecture Blog)](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/) — full jitter derivation.
- [microservices.io patterns](https://microservices.io/patterns/) — outbox, saga, idempotent consumer, CDC.
- [Jepsen analyses](https://jepsen.io/analyses) — how real databases and queues violate their stated guarantees.
- [MIT 6.5840 Distributed Systems](https://pdos.csail.mit.edu/6.824/) — free course with Raft labs.
- *Release It!*, 2nd ed., Michael Nygard — stability patterns (circuit breaker, bulkhead, timeouts).

