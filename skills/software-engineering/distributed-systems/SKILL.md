---
name: distributed-systems
description: Correctness and resilience patterns for systems that span processes, services, queues, caches, and databases — timeouts and retries, idempotency, at-least-once delivery, outbox, caching, replication lag, locks and clocks, concurrency, backpressure, and sagas. Use when building or reviewing microservices, message consumers, background jobs, caching layers, or anything with retries, queues, or multiple data stores, or debugging duplicates, lost updates, or cascading failures. Also for avoiding processing the same message twice when a consumer crashes. Mots-clés FR — systèmes distribués, microservices, tolérance aux pannes, nouvelles tentatives, idempotence, file de messages, cohérence éventuelle, délai d'attente, cache, réplication, panne en cascade, tâches de fond, résilience, message traité deux fois, doublons, consommateur qui plante, au moins une fois
license: MIT
---

# Distributed Systems Patterns

Assume every network call can succeed, fail, or **have an unknown outcome**, and every message
can arrive twice, late, or out of order.

## Timeouts and retries

- Every network call has a connect timeout and a request timeout; each hop's is shorter than its
  caller's; propagate deadlines (gRPC does this natively). A timeout means "unknown", not "failed".
- Size the request timeout from the dependency's measured latency at the percentile matching an
  acceptable false-timeout rate (e.g. p99.9 for 0.1%), plus padding for high-latency clients.
- Retry with exponential backoff + **full jitter** (`sleep = rand(0, min(cap, base·2^n))`),
  ≤ ~3 attempts, at **one layer only** (3 layers × 3 tries = 27× load), within a retry budget
  (token bucket: retries ≤ ~10% of requests, then stop retrying).
- Retry only transient errors (5xx, throttling, connection reset); never plain 4xx. Jitter
  periodic jobs and cache TTLs too, not only retries.
- Never retry a non-idempotent operation without an idempotency key.

## Messaging

- Queues are at-least-once. "Exactly once" = **idempotent consumer**: dedupe table keyed by
  message ID, written in the same transaction as the side effect.
- **Dual writes** (DB + broker, DB + cache) lose data on crash → **transactional outbox** (event
  row in the same DB transaction, relayed by polling or CDC/Debezium) + inbox on the consumer.
- Kafka orders only within a partition (key by entity ID); retries and parallel consumers
  reorder. Idempotent producer is the default (3.0+); exactly-once holds only Kafka-to-Kafka
  (transactions + consumers on `isolation.level=read_committed`), never for external side
  effects. Share groups (queue semantics, production-ready in 4.2; use 4.2.1+) give per-record
  acks but no ordering. Poison messages → DLQ after N attempts, with a redrive path. SQS: visibility timeout
  above worst-case processing time.

## Caching

Cache-aside: on write, commit DB **then delete** the key (don't set it); a concurrent reader can
still repopulate a stale value, so bound it with a TTL or use leases/versioned sets. TTL on everything,
with jitter. Stampede protection: request coalescing (singleflight) or early probabilistic
refresh. Cache negative results briefly. Know what staleness the business tolerates.

## Replication and consistency

Read replicas lag: for read-your-writes, route the user to the primary briefly after a write
or wait for the replica to reach the write's LSN. Name the consistency each read needs.

## Locks and clocks

Distributed locks/leases are unsafe for correctness without **fencing tokens** checked by the
resource (GC pauses and clock jumps outlive a lease). Never order events by wall clock across machines; measure durations with a monotonic
clock. Prefer database constraints/conditional writes over locks.

## Concurrency (in-process)

In-process threads/async in depth: `concurrency-programming`. Check-then-act is a race: use atomic ops/constraints. Global lock order; never hold a lock
across I/O or `await`. Go: `go test -race`; only senders close channels. Python asyncio: one
blocking call stalls the loop; use `asyncio.TaskGroup` for structured cancellation.

## Capacity and overload

Little's law `L = λ·W` sizes pools/queues. Latency climbs steeply above ~70-80% utilization.
**Bounded** queues, backpressure, load shedding (fail fast with 429/503) instead of unbounded
buffering. Circuit breakers on failing dependencies; graceful degradation paths.

## Cross-service workflows

Saga with explicit compensating actions and idempotent steps; avoid 2PC across services.
Don't trust a store's or broker's stated guarantee for a correctness-critical path: check its
Jepsen analysis and the exact config it held under (acks, write concern, isolation level).
Model the workflow state explicitly (a state machine or a workflow engine like Temporal).

## Review questions

What happens if this call times out after succeeding? If this message is delivered twice? If
the process crashes between these two writes? If this dependency is slow for 10 minutes? If
two requests race here?

Choosing and operating a broker (Kafka, RabbitMQ, NATS, SQS), partition sizing, DLQs and lag monitoring: see `message-queues-streaming`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every review question above has a written answer; each remote call has a timeout and a single
retry layer with a budget; every consumer is idempotent and tested with duplicate and
out-of-order delivery; every dual write goes through an outbox; and failure paths were exercised
with fault injection (Toxiproxy or equivalent) for latency, errors, and dropped connections.
