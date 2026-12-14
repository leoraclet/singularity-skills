---
name: data-engineering
description: Building reliable, cheap data pipelines and analytics platforms — batch vs streaming, ELT with dbt, orchestration (Airflow, Dagster, Prefect), lakehouse table formats (Parquet, Iceberg, Delta), DuckDB and Polars for small-to-medium data, cloud warehouses, change data capture (Debezium), data quality tests (dbt tests, Great Expectations, Soda), schema evolution, idempotent pipelines and backfills, lineage, and cost control. Use when designing or reviewing an ETL/ELT pipeline, a dbt project, an Airflow DAG or Dagster asset, choosing a warehouse or lakehouse format, ingesting from a production database, backfilling history, a pipeline produced duplicates or missing rows, or a warehouse bill is growing. Mots-clés FR — ingénierie des données, pipeline de données, ETL, ELT, entrepôt de données, data warehouse, lac de données, orchestration, qualité des données, reprise d'historique, traitement par lots, flux en temps réel, doublons, coût du cloud
license: MIT
---

# Data Engineering

A pipeline is correct only if re-running it for the same input gives the same output. Design
for re-runs and backfills first, speed second. SQL tuning and OLTP schemas are in
`databases-sql`; delivery semantics and consensus in `distributed-systems`; statistics on the
result in `data-analysis-statistics`.

## 1. Size the problem before choosing tools

| Data size (hot working set) | Default |
|---|---|
| Under ~100 GB, one team | DuckDB or Polars on one machine, Parquet files on disk or object storage, dbt-duckdb; Postgres if it is already there |
| 100 GB - tens of TB | A managed warehouse (BigQuery, Snowflake, Redshift, Databricks SQL, ClickHouse) or Iceberg/Delta + a query engine (Trino, Spark, DuckDB) |
| Many engines must share tables, or vendor lock-in matters | Open table format (Iceberg first; Delta if Databricks-centric) with a REST catalog |

- A 32-64 GB laptop processes tens of GB with DuckDB/Polars faster than a small Spark cluster
  starts. Reach for Spark only when one node truly cannot do it.
- Batch unless a consumer acts on data within minutes. "Real-time dashboard" refreshed hourly
  by a human is batch. Streaming (Kafka/Redpanda + Flink, or Spark Structured Streaming) costs
  several times more to operate; prove the latency need with the consumer first.
- Micro-batch every 5-15 min covers most "near-real-time" asks at batch cost.

## 2. Layering (ELT)

1. **Raw/bronze**: land source data unchanged, append-only, with `_ingested_at` and source
   file/offset. Never transform on the way in; raw is your replay log.
2. **Staging/silver**: one model per source table: rename, cast, dedupe, standardize time
   zones (store UTC), no joins across sources.
3. **Marts/gold**: business entities and facts at a declared grain ("one row per order line").
   Write the grain in the model description and test it with a unique key test.
- Ingestion: managed EL (Fivetran, Airbyte) or code (dlt, Meltano/Singer). Prefer the tool's
  incremental cursor; full reloads only for small tables.
- dbt: `ref()`/`source()` everywhere (no hard-coded schemas); `incremental` models with
  `unique_key` and `merge` or `microbatch` for big facts; `on_schema_change` set explicitly;
  model contracts on marts that others consume; unit tests for tricky SQL logic.
  dbt v2 (Rust, ex-Fusion, GA Sept 2026) ships as **dbt OSS** (Apache-2.0) and **dbt** (OSS +
  proprietary parts, dbt Product Licensing Agreement); dbt Core 1.x (Python, Apache-2.0) ends
  at 1.13 with security patches only. Check adapter/package support before moving to v2.
  SQLMesh is the main alternative (virtual environments, column-level lineage built in).

## 3. Idempotency and backfills (hard rules)

- Every run is parameterized by a **logical interval** (`data_interval_start/end` in Airflow,
  partition key in Dagster), never by `now()`. A backfill is the same job over past intervals.
- Write with **overwrite-by-partition** or **MERGE on a business key**, never blind `INSERT`.
  Plain append + retry = duplicates.
- Late-arriving data: reprocess a lookback window (e.g. last 3 days) each run, or use event
  time + watermark; document the lateness you accept.
- Deduplicate with a deterministic rule (`row_number() over (partition by key order by
  updated_at desc, _ingested_at desc)`), not `DISTINCT` on all columns.
- Backfill checklist: run on a copy or dev target first; cap concurrency (warehouse slots and
  source API limits); compare row counts and sums per partition against the old output;
  backfill in chronological order when models depend on prior state (SCD, cumulative).
- Snapshots / SCD2 (`dbt snapshot`) for dimensions whose history matters; you cannot
  reconstruct history you never captured.

## 4. Orchestration

| Tool | Choose when |
|---|---|
| Airflow (3.x) | Team already runs it, many operators/providers needed, managed options (MWAA, Cloud Composer, Astronomer) |
| Dagster | Greenfield, asset-centric (tables as first-class), strong partitions/backfills and dbt integration |
| Prefect | Python-first workflows, dynamic tasks, light ops |
| cron + a script | One or two jobs; add retries and an alert on failure, upgrade when dependencies appear |

- Tasks are idempotent and atomic; pass references (table, path, partition), not data, between
  tasks. Airflow XCom is for small metadata.
- Retries with backoff for transient errors only; a schema or data-quality failure must fail
  fast and page, not retry five times.
- Set SLAs/freshness checks on outputs, not just task success. A green DAG that loaded zero rows
  is a failure.
- Airflow 3 renamed Datasets to Assets and moved tasks to a Task SDK; check current upgrade
  notes before porting 2.x DAGs (direct metadata-DB access from tasks is gone).

## 5. Storage formats and lakehouse

- Columnar Parquet (zstd) for anything analytic; CSV/JSON only at the raw edge.
- Target files of ~128 MB-1 GB; thousands of tiny files kill query planning. Schedule
  compaction (Iceberg `rewrite_data_files`, Delta `OPTIMIZE`) and snapshot expiry
  (`expire_snapshots`, `VACUUM`) or storage and planning time grow without bound.
- Partition by a low-cardinality column used in filters (day or month of event time); never by
  user ID. Iceberg hidden partitioning (`days(ts)`) avoids derived partition columns.
- Iceberg v3 adds deletion vectors, row lineage, and variant types; the v2 to v3 upgrade is
  one-way and engine support varies. Check every engine and catalog you use supports v3 first.
- DuckLake (SQL-database catalog) and Hudi exist; default to Iceberg unless a constraint says otherwise.

## 6. CDC from production databases

- Do not run heavy extracts against the primary. Use log-based CDC (Debezium on Postgres
  logical replication / MySQL binlog) or a read replica.
- Postgres: an unused replication slot retains WAL until the disk fills. Monitor slot lag and
  set `max_slot_wal_keep_size`.
- Initial snapshot + stream must be consistent (Debezium incremental snapshots); deletes arrive
  as tombstones: model them (soft-delete flag) rather than dropping them.
- When the app must publish events reliably, use the transactional outbox pattern instead of
  dual writes.

## 7. Schema evolution and contracts

- Additive changes (new nullable column) are safe; renames, type narrowing, and semantic
  changes (cents to euros) are breaking. Version or coordinate them with consumers.
- Detect upstream drift at ingestion (schema registry for Kafka with compatibility mode
  `BACKWARD` or stricter; dbt `on_schema_change: fail` on critical models).
- Data contracts between producer and pipeline: owner, schema, freshness, and semantics in
  version control; breaking changes go through review.

## 8. Data quality

- Minimum per model: primary key `unique` + `not_null`, `relationships` for foreign keys,
  `accepted_values` for enums, freshness on sources, row-count anomaly vs previous run.
- Tools: dbt tests (+ `dbt-expectations`-style packages) first; Great Expectations (GX Core,
  Apache-2.0) or Soda (Soda Core is Elastic License 2.0, check current) for non-dbt pipelines.
- Severity: `error` blocks downstream (write-audit-publish: build to staging, test, then swap);
  `warn` alerts. Too many warnings that nobody reads = no tests.
- Reconcile against the source of truth (counts, sums of amounts) at least daily for money data.

## 9. Lineage and cost

- Lineage: dbt docs / column lineage, OpenLineage events from Airflow/Spark/dbt into Marquez or
  a catalog (DataHub, OpenMetadata). Needed for impact analysis before a breaking change and
  for GDPR (where personal data flows; see `gdpr-compliance`).
- Cost: scanned bytes and warehouse uptime dominate. Select only needed columns (no
  `SELECT *` in marts), filter on partition/cluster columns, set auto-suspend (Snowflake
  ~60 s), per-query byte limits and budgets (BigQuery `maximum_bytes_billed`), incremental
  models for large facts, and drop unused tables found via access logs. Tag jobs by team. See
  `cloud-architecture-finops` for billing practice.
- Object storage egress between regions/clouds is billed; keep compute next to the data.

## Traps

| Trap | Fix |
|---|---|
| `now()` / "yesterday" inside job logic | Use the orchestrator's logical interval |
| Retries create duplicate rows | MERGE on key or partition overwrite |
| Time zones mixed in raw | Store UTC + source tz; convert only in marts |
| Fan-out join silently multiplies revenue | Assert grain with unique test after every join |
| `float` for money | `numeric/decimal` or integer cents |
| Tests only on happy-path columns | Test keys, freshness, and volume on every mart |
| Streaming chosen for a daily report | Batch or micro-batch |
| Replication slot left behind after a CDC test | Drop it; alert on slot lag |

Broker selection, schema registry setup and consumer lag monitoring for streaming ingestion: see `message-queues-streaming`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Each job runs on a logical interval, and re-running any past interval reproduces the same
  output (verified by a re-run on one partition with identical counts/sums).
- Every mart has a declared grain with a passing unique/not_null test, sources have freshness
  checks, and failures alert a named owner.
- Storage is columnar with compaction/retention scheduled; costliest queries and tables are
  known and have a budget or limit.
- Lineage from source to consumer is visible for the changed models.
