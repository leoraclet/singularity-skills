---
name: databases-sql
description: Relational database work done right — schema and type choices, composite indexing, reading EXPLAIN plans, query tuning, pagination, transactions and concurrency, connection pooling, and zero-downtime migrations (PostgreSQL first, MySQL notes). Use when designing tables, writing or optimizing SQL, a query is slow, adding indexes, writing a migration on a live database, or debugging locks, deadlocks, or connection exhaustion. Mots-clés FR — base de données, requête SQL, optimisation de requête, index, plan d'exécution, modélisation de schéma, migration de base de données, transactions, verrous, pool de connexions, PostgreSQL, requête lente, MySQL
license: MIT
---

# Databases and SQL

## Schema and types (Postgres)

`timestamptz` (never `timestamp` without tz) · `numeric` for money (never float/`money`) ·
`text` + `CHECK (length(x) <= n)` over `varchar(n)` · `bigint GENERATED ALWAYS AS IDENTITY`
over `serial` · UUIDv7 over v4 when UUIDs are keys (B-tree locality; built-in `uuidv7()` in PG18, an extension
or app-side generation before) · `NOT NULL` by default ·
constraints (FK, UNIQUE, CHECK) in the database, not only in app code. **Postgres doesn't index
FK columns automatically**: add the index or deletes/joins scan.

## Indexing

- Composite order: **equality columns first, then the range/ORDER BY column**. "Most selective
  first" is a myth. `(tenant_id, created_at)` serves `WHERE tenant_id=? ORDER BY created_at
  DESC LIMIT 20` with no sort. PG18 B-tree skip scan can use the index when a low-cardinality
  leading column is unconstrained, but don't design for it: check the plan.
- Index-killers: function/cast on the column (`WHERE date(ts)=…` → `ts >= d AND ts < d+1`),
  leading `%` in `LIKE` (use `pg_trgm` GIN), `OR` across columns, param/column type mismatch.
- Partial indexes for hot subsets (`WHERE status='pending'`); covering (`INCLUDE`) for
  index-only scans. Every index slows writes. Drop unused ones (`pg_stat_user_indexes.idx_scan = 0`).

## Query tuning

1. Find the cost: `pg_stat_statements` ranked by **`total_exec_time`** (not mean).
2. `EXPLAIN (ANALYZE, BUFFERS)` (PG18 adds BUFFERS by default): it **executes** the query, so wrap
   DML in `BEGIN … ROLLBACK`. Run it twice and read `shared read` vs `hit`: cold-cache timings mislead.
   Estimated vs actual rows off by ≥10× → `ANALYZE` the table, or `CREATE STATISTICS` for
   correlated columns. Look for seq scans on big tables, sorts spilling to disk, nested loops
   over many rows.
3. `NOT IN (subquery)` returns nothing if the subquery yields a NULL. Use `NOT EXISTS`.
4. N+1 from ORMs: count queries per request; batch/join/prefetch.

**Pagination**: keyset, not OFFSET: `WHERE (created_at, id) < ($1, $2) ORDER BY created_at DESC,
id DESC LIMIT n` with a matching index. OFFSET is O(offset) and skips/duplicates on concurrent writes.

## Transactions and concurrency

- Defaults: Postgres READ COMMITTED; MySQL InnoDB REPEATABLE READ.
- Lost updates: atomic `SET x = x + 1`, `SELECT … FOR UPDATE`, or a version column.
  SERIALIZABLE requires a retry loop on SQLSTATE `40001` (and `40P01` deadlocks).
- Job queues: `SELECT … FOR UPDATE SKIP LOCKED LIMIT n`.
- Deadlocks: lock rows in a consistent order; keep transactions short; no network calls inside one.
- Set `statement_timeout` and `idle_in_transaction_session_timeout` (PG17+: also
  `transaction_timeout`) per role, so one stuck client can't hold locks or block vacuum.

## Connections

Postgres = one process per connection: pool (PgBouncer). Transaction pooling breaks session
state (`SET`, advisory locks, `LISTEN`, and prepared statements unless PgBouncer ≥ 1.21 with
`max_prepared_statements`, protocol-level only). Keep DB-side pools small (start ~2× cores); more connections ≠ more
throughput.

## Zero-downtime migrations (Postgres)

- Start with `SET lock_timeout = '5s'`: DDL waiting for a lock blocks every query behind it.
- `CREATE INDEX CONCURRENTLY`: not inside a transaction (disable the migration tool's wrapper);
  on failure it leaves an INVALID index → drop and retry.
- FK/CHECK: add `NOT VALID`, then `VALIDATE CONSTRAINT` separately.
- NOT NULL: PG18+ `ADD CONSTRAINT c_nn NOT NULL c NOT VALID` → `VALIDATE CONSTRAINT c_nn`.
  PG12-17: `ADD CHECK (c IS NOT NULL) NOT VALID` → validate → `SET NOT NULL` (skips the scan) → drop the check.
- `ADD COLUMN … DEFAULT <constant>` is instant (PG11+); volatile defaults and most type changes
  rewrite the table.
- Backfill in committed batches (1k-10k rows by PK), not one giant UPDATE.
- Bloated table: PG19+ `REPACK (CONCURRENTLY) t` rebuilds without blocking reads/writes (needs
  `max_repack_replication_slots`); before PG19 use the `pg_repack` extension, never `VACUUM FULL` live.
- Expand → migrate → contract, each step compatible with the previous app release.

**MySQL**: state `ALGORITHM=INSTANT` (no LOCK clause) or `ALGORITHM=INPLACE, LOCK=NONE` so unsafe DDL errors instead of copying
the table; gh-ost/pt-online-schema-change for big tables; `utf8mb4`, never `utf8`.

For analytics pipelines, warehouses, CDC, and dbt, see `data-engineering`.
When a spreadsheet should become a database, and how to migrate it: `spreadsheets-modeling`.

Text encoding, collations and time zone storage for multilingual data: see `software-internationalization`.

For PostGIS spatial queries and indexes, see `gis-geospatial`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The plan (EXPLAIN ANALYZE) shows the intended index use with realistic data volume, and
migrations have been run against a production-sized copy with lock timeouts set and pass a
migration linter (Squawk or the repo's equivalent).
