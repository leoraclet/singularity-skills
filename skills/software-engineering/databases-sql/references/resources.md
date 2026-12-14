# Databases and SQL: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [PostgreSQL documentation](https://www.postgresql.org/docs/current/) — types, indexes, EXPLAIN, locking, ALTER TABLE behavior per version.
- [PostgreSQL: ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html) — which forms rewrite or scan, `NOT VALID` / `VALIDATE CONSTRAINT` lock levels.
- [PostgreSQL 18 release notes](https://www.postgresql.org/docs/release/18.0/) — `uuidv7()`, B-tree skip scan, BUFFERS in EXPLAIN ANALYZE, NOT NULL `NOT VALID`, async I/O.
- [PostgreSQL 19 release notes](https://www.postgresql.org/docs/19/release-19.html) — `REPACK (CONCURRENTLY)`, `log_lock_waits` on by default, JIT off by default, upgrade incompatibilities.
- [PostgreSQL: explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html) — which DDL takes which lock (migration safety).
- [PostgreSQL: pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html) — finding the queries that cost the most.
- [PostgreSQL wiki: Don't Do This](https://wiki.postgresql.org/wiki/Don%27t_Do_This) — type and design anti-patterns (`timestamp`, `money`, `serial`).
- [MySQL 8.4 Reference Manual](https://dev.mysql.com/doc/refman/8.4/en/) — InnoDB, online DDL (`ALGORITHM=INSTANT/INPLACE`).
- [PgBouncer docs](https://www.pgbouncer.org/config.html) — pool modes and `max_prepared_statements`.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Connection pooling | [PgBouncer](https://www.pgbouncer.org/) | ISC |
| Visualize EXPLAIN plans | [explain.dalibo.com](https://explain.dalibo.com/), [explain.depesz.com](https://explain.depesz.com/) | Free web tools; PEV2 is open source (PostgreSQL license) |
| Migration lint (Postgres) | [Squawk](https://squawkhq.com/) | Apache-2.0; flags locking DDL in CI |
| Schema migrations | [Flyway](https://documentation.red-gate.com/fd), [Liquibase](https://docs.liquibase.com/), [Atlas](https://atlasgo.io/), [sqitch](https://sqitch.org/) | Apache-2.0 / MIT cores; paid tiers exist |
| Zero-downtime Postgres migrations | [pgroll](https://github.com/xataio/pgroll) | Apache-2.0; automates expand-contract |
| MySQL online schema change | [gh-ost](https://github.com/github/gh-ost), [pt-online-schema-change](https://docs.percona.com/percona-toolkit/pt-online-schema-change.html) | MIT / GPL-2.0 |
| Index advice | [HypoPG](https://github.com/HypoPG/hypopg) | PostgreSQL license; hypothetical indexes to test plans |
| Log-based query analysis | [pgBadger](https://github.com/darold/pgbadger) | PostgreSQL license |
| SQL lint/format | [SQLFluff](https://docs.sqlfluff.com/) | MIT |
| Tests against a real DB | [Testcontainers](https://testcontainers.com/) | MIT; disposable Postgres/MySQL in tests |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Postgres EXPLAIN, index advice, health checks | [Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp) | Community (Crystal DBA), MIT; `--access-mode=restricted` for read-only; hypothetical indexes via HypoPG |
| Many databases (Postgres, MySQL, SQL Server, SQLite, BigQuery) | [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) | Official (Google), Apache-2.0; you define the SQL tools in `tools.yaml` |
| Supabase projects | [Supabase MCP](https://github.com/supabase/mcp) | Official (Supabase), Apache-2.0; `--read-only`, scope to one project |

Never point a write-enabled server at production; use a read-only role.

## Learning (books, courses, guides)
- [Use The Index, Luke](https://use-the-index-luke.com/) — free guide to indexing and pagination (keyset vs OFFSET).
- *SQL Performance Explained*, Markus Winand — book form of the above.
- *Designing Data-Intensive Applications*, Martin Kleppmann (2nd ed. 2025) — isolation levels, replication, storage engines.
- *The Art of PostgreSQL*, Dimitri Fontaine — writing real SQL instead of ORM loops.
- [CMU 15-445 Database Systems](https://15445.courses.cs.cmu.edu/) — free database internals course (videos, slides).

## Quick references and cheat sheets
- [PostgreSQL: SQLSTATE error codes](https://www.postgresql.org/docs/current/errcodes-appendix.html) — `40001`, `40P01`, `23505` for retry logic.
- [GitLab migration style guide](https://docs.gitlab.com/development/migration_style_guide/) — production-tested rules for migrations on big Postgres tables.

## Communities / where experts answer
- [DBA Stack Exchange](https://dba.stackexchange.com/) — plan and locking questions.
- [pgsql-performance mailing list](https://www.postgresql.org/list/pgsql-performance/) — Postgres developers answer tuning questions.
