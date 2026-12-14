# Message Queues and Streaming: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Apache Kafka documentation](https://kafka.apache.org/documentation/) — producer/consumer configs, KRaft, share groups, tiered storage.
- [Apache Kafka 4.3.0 release announcement](https://kafka.apache.org/blog/2026/05/22/apache-kafka-4.3.0-release-announcement/) — 4.3 line (4.3.2 bugfix Oct 2026); 4.4.0 released Oct 2026, see [Kafka downloads](https://kafka.apache.org/community/downloads/).
- [RabbitMQ release information](https://www.rabbitmq.com/release-information) — supported series and end-of-support dates (4.4 and 4.3 in community support, Nov 2026).
- [RabbitMQ documentation](https://www.rabbitmq.com/docs) — quorum queues, streams, publisher confirms, consumer acks and prefetch, monitoring.
- [NATS docs, JetStream](https://docs.nats.io/nats-concepts/jetstream) — streams, consumers, dedupe, KV.
- [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/) — consumer groups, XAUTOCLAIM, trimming.
- [Amazon SQS developer guide](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html) — visibility timeout, FIFO, DLQ redrive, 1 MiB messages.
- [Apache Pulsar docs](https://pulsar.apache.org/docs/) — subscriptions, geo-replication, tiered storage.
- [Redpanda docs](https://docs.redpanda.com/) — Kafka-compatible broker, licensing page.
- [AsyncAPI specification](https://www.asyncapi.com/docs/reference/specification/latest) — documenting event-driven APIs.
- [MQTT 5.0 (OASIS)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html) — IoT messaging standard.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Kafka web UI (topics, groups, lag) | [kafka-ui (kafbat)](https://github.com/kafbat/kafka-ui) | Apache-2.0; active fork of provectus kafka-ui |
| Kafka/Redpanda console | [Redpanda Console](https://github.com/redpanda-data/console) | Source-available (BSL); works with any Kafka |
| Lag and broker metrics to Prometheus | [kafka_exporter](https://github.com/danielqsj/kafka_exporter) | Apache-2.0 |
| Lag evaluation service | [Burrow](https://github.com/linkedin/Burrow) | Apache-2.0; sliding-window lag status |
| Schema registry | [Apicurio Registry](https://github.com/Apicurio/apicurio-registry) | Apache-2.0; Confluent-compatible API |
| Schema registry (Kafka REST too) | [Karapace](https://github.com/Aiven-Open/karapace) | Apache-2.0 |
| Outbox relay / CDC | [Debezium](https://debezium.io/documentation/) | Apache-2.0 |
| Postgres queue | [pgmq](https://github.com/pgmq/pgmq), [River (Go)](https://github.com/riverqueue/river) | PostgreSQL license; MPL-2.0 |
| Autoscale consumers on lag/depth | [KEDA](https://github.com/kedacore/keda) | Apache-2.0; Kafka, RabbitMQ, SQS, NATS scalers |
| NATS server | [nats-server](https://github.com/nats-io/nats-server) | Apache-2.0 |
| MQTT brokers | [Mosquitto](https://github.com/eclipse-mosquitto/mosquitto), [EMQX](https://github.com/emqx/emqx) | EPL-2.0/EDL; EMQX open-source edition (check license) |
| Fault injection in tests | [Toxiproxy](https://github.com/Shopify/toxiproxy) | MIT |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Kafka topics, Schema Registry, Flink on Confluent | [mcp-confluent](https://github.com/confluentinc/mcp-confluent) | Official (Confluent), MIT; works with Confluent Cloud/Platform; scope API keys read-only |
| SQS/SNS queues and topics | [AWS MCP servers](https://github.com/awslabs/mcp) | Official (AWS Labs), Apache-2.0; includes an SNS/SQS server; least-privilege IAM |

No mature official MCP server for RabbitMQ or NATS as of Nov 2026: use `rabbitmqadmin`/HTTP API and the `nats` CLI.

## Learning (books, courses, guides)
- [Designing Data-Intensive Applications, 2nd ed. (Kleppmann, Riccomini)](https://dataintensive.net/) — logs, streams, delivery guarantees.
- [Confluent Developer courses](https://developer.confluent.io/courses/) — free Kafka internals, Streams, schema evolution.
- [Enterprise Integration Patterns](https://www.enterpriseintegrationpatterns.com/) — canonical messaging patterns (claim check, DLQ, idempotent receiver).

## Quick references and cheat sheets
- [Kafka CLI tools (consumer groups, reassign)](https://kafka.apache.org/documentation/#basic_ops) — basic operations.
- [RabbitMQ production checklist](https://www.rabbitmq.com/docs/production-checklist) — limits, alarms, queue types.

## Communities / where experts answer
- [Apache Kafka users mailing list](https://kafka.apache.org/contact) — committers answer.
- [RabbitMQ GitHub Discussions](https://github.com/rabbitmq/rabbitmq-server/discussions) — maintainers answer.
- [NATS Slack](https://slack.nats.io/) — Synadia and community.
