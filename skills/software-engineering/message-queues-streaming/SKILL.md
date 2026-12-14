---
name: message-queues-streaming
description: Choosing, configuring and operating message brokers and event streams — queue vs log vs pub/sub, Apache Kafka (KRaft, share groups), Redpanda, RabbitMQ (quorum queues, streams), NATS JetStream, Redis Streams, Amazon SQS/SNS, Apache Pulsar; delivery semantics and acks, idempotent consumers, ordering and partition keys, retries and dead-letter queues, transactional outbox, schema registry and evolution, backpressure and prefetch, consumer lag monitoring, partition and cluster sizing, and MQTT for IoT. Use when picking a message broker, designing topics, queues or partitions, writing producers or consumers, debugging duplicates, lost or out-of-order messages, growing consumer lag or poison messages, or sizing a Kafka or RabbitMQ cluster. Mots-clés FR — file de messages, file d'attente, courtier de messages, broker, bus d'événements, streaming, Kafka, RabbitMQ, partition, groupe de consommateurs, retard de consommation, lag, file de lettres mortes, DLQ, publication abonnement
license: MIT
---

# Message Queues and Streaming

Correctness patterns that apply to any messaging (idempotent consumer, outbox, sagas,
retry budgets) are in `distributed-systems`; read its Messaging section first. This skill is
the broker-specific layer: choice, configuration, operations. Versions move: check current
release notes before pinning (Nov 2026: Kafka 4.4.0 / 4.3.2, RabbitMQ 4.4.x / 4.3.x).

## 1. Pick the model, then the product

| Model | Semantics | Consumers | Use for |
|---|---|---|---|
| **Queue** (work distribution) | Each message processed by one consumer, deleted on ack | Competing consumers, per-message ack/retry | Jobs, tasks, commands, uneven processing times |
| **Log** (stream) | Append-only, retained by time/size, consumers track offsets | Consumer groups, replay from any offset | Event sourcing, CDC, analytics feeds, many independent readers, replay |
| **Pub/sub** (fan-out) | Copy per subscription | Each subscriber gets all | Notifications, cache invalidation, triggering several services |

| Product | Model | Pick when | Avoid when |
|---|---|---|---|
| **Kafka** (Apache-2.0; KRaft only since 4.0) | Log (+ share groups for queue semantics since 4.2) | High throughput, replay, ecosystem (Connect, Streams, Debezium, Flink) | Small team, low volume, per-message routing or delays |
| **Redpanda** (Kafka API; BSL source-available, public GitHub repo archived Nov 2026: check current licensing and distribution) | Log | Kafka API with simpler ops, single binary, low latency | You need Apache-licensed or every Kafka feature |
| **RabbitMQ** 4.x (MPL-2.0) | Queue + routing (exchanges) + streams | Task queues, flexible routing, per-message TTL/priority, AMQP 0.9.1/1.0, MQTT | Replay of long history at high volume |
| **NATS + JetStream** (Apache-2.0) | Pub/sub + persisted streams + KV | Lightweight, edge/IoT, request-reply, multi-region leaf nodes | You need the Kafka ecosystem |
| **Redis Streams / Valkey** | Log with consumer groups | Already run Redis, modest volume, short retention | Data must survive node loss without careful persistence/replication |
| **SQS** (+ **SNS** for fan-out) | Queue (Standard or FIFO) | On AWS, zero ops, spiky load, Lambda triggers | Replay, multi-cloud, strict global ordering at high rate |
| **Pulsar** (Apache-2.0) | Log + queue subscriptions, multi-tenant, tiered storage | Many tenants/topics, geo-replication built in | Small team: BookKeeper + brokers + metadata store to run |
| **Postgres as queue** (`SELECT ... FOR UPDATE SKIP LOCKED`, pgmq, River, Oban, Solid Queue) | Queue | Low volume (hundreds/s), want transactional enqueue with your data | High throughput, many consumers |

Default for a small team: a Postgres-backed job queue or the cloud queue; RabbitMQ for real
routing needs; Kafka/Redpanda only when you need a retained log or very high throughput.

## 2. Delivery semantics (configure, then design for duplicates)

- **At-most-once**: ack before processing. Only for loss-tolerant telemetry.
- **At-least-once** (default target): process, then ack/commit. Duplicates happen on
  redelivery, rebalance, producer retry. Make every consumer idempotent (`distributed-systems`).
- **Exactly-once** exists only inside one system (Kafka transactions read-process-write,
  `isolation.level=read_committed`). Any external side effect needs idempotency.

Producer settings that prevent loss:

| Broker | Settings |
|---|---|
| Kafka | `acks=all`, `enable.idempotence=true` (default), topic `replication.factor=3`, `min.insync.replicas=2`, `unclean.leader.election.enable=false`; handle send callbacks/errors |
| RabbitMQ | Publisher confirms, durable exchanges, quorum queues (replicated), persistent messages, `mandatory` flag or alternate exchange for unroutable |
| NATS JetStream | Publish with ack (`js.Publish`), stream replicas 3, `Nats-Msg-Id` header for dedupe window |
| SQS | Check `SendMessageBatch` per-entry failures; FIFO dedup ID |

Consumer settings: manual ack/commit after processing; Kafka `enable.auto.commit=false` (or
commit only processed offsets); RabbitMQ `basic.qos` prefetch (start 10-100, tune) and manual
ack; SQS visibility timeout above worst-case processing time, extend for long jobs.

## 3. Ordering and partitioning

- Ordering is per partition (Kafka, Redpanda, Pulsar key-shared), per queue with a single
  active consumer (RabbitMQ SAC), per message group (SQS FIFO `MessageGroupId`), per subject
  (NATS with one consumer). Nothing gives global order at scale: design so you only need
  per-entity order.
- Key = entity ID (order ID, account ID). Watch for hot keys: one huge tenant pins one
  partition; split the key (tenant + shard) if per-entity order allows.
- Retries break ordering: a retry topic lets later messages pass the failed one. If order is
  essential, block the key (park all later messages for that key) instead of skipping.
- Increasing Kafka partitions remaps keys: plan the count up front.
- Consumers handle out-of-order anyway: carry a version/sequence and ignore stale updates.

## 4. Retries, poison messages, DLQ

1. Classify errors: transient (timeout, 503, lock) → retry with backoff; permanent (validation,
   schema, missing entity) → DLQ immediately.
2. Bounded retries: RabbitMQ quorum queues have a delivery limit (default 20 in 4.x, verify
   current) with dead-lettering; SQS `maxReceiveCount` redrive policy; Kafka needs retry
   topics with delays (`orders.retry.1m`, `orders.retry.10m`, `orders.dlq`) or the framework's
   (Spring Kafka `@RetryableTopic`).
3. DLQ messages keep original payload, headers, error, attempt count, source
   topic/partition/offset.
4. Alert on DLQ depth > 0; have a tested redrive tool and an owner. A DLQ nobody reads is data
   loss with extra steps.

## 5. Publishing reliably from a service

Never write to the database and the broker in two steps. Use the **transactional outbox**:
insert the event row in the same transaction, relay with a poller or CDC (Debezium outbox
event router). Consumers dedupe by event ID. Details: `distributed-systems`; CDC pipelines:
`data-engineering`.

## 6. Schemas and evolution

- Treat messages as a public API (`api-design`): versioned, documented (AsyncAPI), owned.
- Use a schema registry (Confluent Schema Registry, Apicurio, Karapace; Redpanda has one
  built in) with Avro or Protobuf; set compatibility to `BACKWARD` (consumers upgrade first)
  or `FULL` for long-retention topics. Validate in CI.
- Additive changes only: new optional fields with defaults; never reuse or retype a field; to
  break, publish a new topic/version and run both.
- Envelope: event ID (UUID), type, version, occurred-at, producer, correlation/trace ID
  (W3C `traceparent` in headers), payload.

## 7. Backpressure and flow control

- Bound everything: prefetch/`max.poll.records`, in-flight work per consumer, worker pools.
- Kafka: processing slower than `max.poll.interval.ms` triggers a rebalance and duplicate work;
  lower `max.poll.records` or hand off and pause partitions.
- RabbitMQ: memory/disk alarms block publishers; use quorum queues and avoid long queues as
  storage (consume, do not park millions).
- Scale consumers on lag or queue depth (KEDA on Kubernetes), capped by partition count for
  logs.

## 8. Monitoring

| Signal | Why | How |
|---|---|---|
| Consumer lag (messages and **time**) | Main health signal; alert on time lag vs SLO | `kafka-consumer-groups.sh --describe`, kafka_exporter, Redpanda Console, kafka-ui |
| Queue depth and age of oldest message | Queue equivalent of lag | RabbitMQ Prometheus plugin, SQS `ApproximateAgeOfOldestMessage` |
| DLQ depth | Poison or bugs | Alert > 0 |
| Rebalance rate | Consumer instability | Client metrics, logs |
| Under-replicated / offline partitions, ISR shrink | Data-loss risk | Broker JMX/Prometheus |
| Publish errors, confirms nacked | Silent loss | Producer metrics |
| Disk usage and retention | Brokers die on full disk | Node metrics |

Dashboards and alerting setup: `observability-incident-response`.

## 9. Sizing rules of thumb (validate with a load test)

- Kafka partitions per topic ≈ max(target MB/s ÷ per-partition producer MB/s, target
  consumer parallelism). Start 6-12 for normal topics; tens of thousands of partitions per
  cluster are feasible with KRaft but cost memory and recovery time.
- Storage = ingress MB/s × retention seconds × replication factor × 1.2 headroom. Tiered
  storage (Kafka, Redpanda, Pulsar) moves old segments to object storage.
- 3 brokers minimum for RF 3 (spread across availability zones); RabbitMQ and NATS clusters
  use odd node counts (3 or 5) for Raft quorum.
- Message size: keep under ~1 MB (Kafka default limit ~1 MB; SQS max 1 MiB since Aug 2025);
  store large blobs in object storage and send a reference (claim-check).
- Managed options (Confluent Cloud, Amazon MSK, Aiven, CloudAMQP, Synadia) trade cost for ops:
  compare against `cloud-architecture-finops`.

## 10. MQTT and IoT

Devices publish over MQTT (5.0 preferred) to Mosquitto, EMQX, HiveMQ, NanoMQ or RabbitMQ's MQTT
plugin; bridge into Kafka/NATS for processing. QoS 1 means duplicates are possible; use retained
messages for last-known state and the session expiry for offline devices. Device links and
security: `iot-connectivity`, `firmware-security`.

## Traps

| Trap | Fix |
|---|---|
| Auto-commit offsets, crash mid-batch, messages lost | Commit after processing |
| Consumer not idempotent | Dedupe by event ID in the same transaction |
| Kafka used as a job queue with slow jobs | Share groups (4.2+), or a real queue |
| One partition, global order assumed | Key by entity; scale by partitions |
| Infinite redelivery of a poison message | Delivery limit + DLQ |
| RabbitMQ classic mirrored queues in old configs | Removed in 4.0: migrate to quorum queues |
| Huge messages | Claim-check pattern |
| Lag alert in message counts only | Alert on time lag |
| ZooKeeper-based Kafka still running | Migrate to KRaft on 3.9 before upgrading to 4.x |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The model and broker choice is justified against volume, retention and ops capacity; producers
cannot lose acked messages (acks/confirms, replication); consumers commit after processing and
are idempotent; ordering needs map to partition or group keys; retries are bounded with a
monitored DLQ and redrive path; events go through an outbox with registered, compatible
schemas; and time-based lag, DLQ depth and replication health are alerted on.
