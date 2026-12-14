# Data Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [dbt docs](https://docs.getdbt.com/) — models, incremental strategies (merge, microbatch), tests, contracts, snapshots.
- [dbt licensing FAQ](https://www.getdbt.com/licenses-faq) — dbt v2 distributions (dbt OSS Apache-2.0 vs proprietary dbt), Core 1.x end of line.
- [Apache Airflow docs](https://airflow.apache.org/docs/apache-airflow/stable/) — data intervals, backfills, Assets, upgrade notes for 3.x.
- [Dagster docs](https://docs.dagster.io/) — software-defined assets, partitions, backfills, dbt integration.
- [Apache Iceberg spec](https://iceberg.apache.org/spec/) — table format versions (v2/v3), hidden partitioning, maintenance procedures.
- [Delta Lake docs](https://docs.delta.io/) — OPTIMIZE, VACUUM, schema evolution, deletion vectors.
- [Apache Parquet docs](https://parquet.apache.org/docs/) — file layout, row groups, encodings.
- [Debezium docs](https://debezium.io/documentation/) — connectors, snapshots, outbox event router.
- [PostgreSQL: logical replication](https://www.postgresql.org/docs/current/logical-replication.html) — slots, publications, WAL retention.
- [OpenLineage spec](https://openlineage.io/docs/) — lineage events from Airflow, Spark, dbt.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Single-node analytics | [DuckDB](https://duckdb.org/docs/) | MIT; SQL on Parquet/CSV/Iceberg, LTS releases |
| DataFrames | [Polars](https://docs.pola.rs/) | MIT; lazy, multi-core, out-of-core streaming |
| Transformations | [dbt Core](https://github.com/dbt-labs/dbt-core) | Apache-2.0 (Core 1.x and dbt OSS v2); full "dbt" v2 distribution is proprietary |
| Transformations (alt.) | [SQLMesh](https://github.com/TobikoData/sqlmesh) | Apache-2.0; virtual envs, column lineage |
| Orchestration | [Airflow](https://github.com/apache/airflow), [Dagster](https://github.com/dagster-io/dagster), [Prefect](https://github.com/PrefectHQ/prefect) | All Apache-2.0 |
| Orchestration (alt.) | [Kestra](https://github.com/kestra-io/kestra) | Apache-2.0; YAML workflows |
| Ingestion as code | [dlt](https://github.com/dlt-hub/dlt) | Apache-2.0; Python EL with incremental state and schema evolution |
| Managed ingestion | Fivetran (paid), [Airbyte](https://docs.airbyte.com/) | Airbyte: ELv2 platform, connectors mostly MIT |
| Lakehouse formats | [Iceberg](https://github.com/apache/iceberg), [Delta](https://github.com/delta-io/delta), [DuckLake](https://github.com/duckdb/ducklake) | Apache-2.0 / Apache-2.0 / MIT |
| CDC | [Debezium](https://github.com/debezium/debezium) | Apache-2.0; Kafka Connect or Debezium Server |
| Data quality | [Great Expectations (GX Core)](https://github.com/great-expectations/great_expectations) | Apache-2.0 |
| Data quality (alt.) | [Soda Core](https://github.com/sodadata/soda-core) | Elastic License 2.0 (source-available) |
| Lineage | [Marquez](https://github.com/marquezproject/marquez) | Apache-2.0; OpenLineage reference backend |
| Warehouses | BigQuery, Snowflake, Redshift, Databricks (paid); [ClickHouse](https://clickhouse.com/docs) | ClickHouse Apache-2.0 self-hosted |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| dbt project, lineage, Semantic Layer | [dbt-mcp](https://github.com/dbt-labs/dbt-mcp) | Official (dbt Labs), Apache-2.0; can run dbt commands: restrict tools in prod |
| DuckDB / MotherDuck queries | [mcp-server-motherduck](https://github.com/motherduckdb/mcp-server-motherduck) | Official (MotherDuck), MIT; local DuckDB files too; use read-only mode |
| Warehouse SQL (BigQuery, Postgres, others) | [MCP Toolbox for Databases](https://github.com/googleapis/genai-toolbox) | Official (Google), Apache-2.0; define allowed queries as tools |
| Catalog and lineage | [mcp-server-datahub](https://github.com/acryldata/mcp-server-datahub) | Official (DataHub/Acryl), Apache-2.0 |

## Learning (books, courses, guides)
- Joe Reis and Matt Housley, *Fundamentals of Data Engineering* (O'Reilly, 2022) — lifecycle, storage, ingestion trade-offs.
- Martin Kleppmann, *Designing Data-Intensive Applications* (O'Reilly, 2nd ed. 2025) — logs, CDC, batch vs stream.
- [Maxime Beauchemin, "Functional Data Engineering"](https://maximebeauchemin.medium.com/functional-data-engineering-a-modern-paradigm-for-batch-data-processing-2327ec32c42a) — idempotent, partition-overwrite pipelines.
- [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) — free hands-on course.

## Quick references and cheat sheets
- [dbt incremental models](https://docs.getdbt.com/docs/build/incremental-models) — strategies per adapter, `unique_key`, `on_schema_change`.
- [Iceberg maintenance](https://iceberg.apache.org/docs/latest/maintenance/) — expire snapshots, compaction, orphan files.

## Communities / where experts answer
- [dbt Community Slack](https://www.getdbt.com/community/join-the-community) — modeling and dbt questions.
- [r/dataengineering](https://www.reddit.com/r/dataengineering/) — tool choices and war stories.
- [Apache Airflow Slack](https://apache-airflow-slack.herokuapp.com/) and Dagster Slack — orchestrator-specific behavior.
