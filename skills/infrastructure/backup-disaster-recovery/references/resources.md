# Backup and Disaster Recovery: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [NIST SP 800-34 Rev. 1, Contingency Planning Guide](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) — BIA, RPO/RTO, DR plan structure.
- [CISA #StopRansomware](https://www.cisa.gov/stopransomware) — ransomware guide: offline/immutable backups, separate credentials, recovery steps.
- [CISA #StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide) — "maintain offline, encrypted backups" and "regularly test the availability and integrity of backups" (fetched 2026-11-30).
- [AWS S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) — WORM storage; compliance vs. governance mode.
- [PostgreSQL: pg_combinebackup](https://www.postgresql.org/docs/current/app-pgcombinebackup.html) — rebuilding a full backup from PG 17+ incrementals.
- [PostgreSQL: Making an Incremental Backup (25.3.3)](https://www.postgresql.org/docs/current/continuous-archiving.html) and [WAL summarization settings](https://www.postgresql.org/docs/current/runtime-config-wal.html#RUNTIME-CONFIG-WAL-SUMMARIZATION) — `--incremental=<prior backup_manifest>` needs WAL summaries, written when `summarize_wal = on`.
- [PostgreSQL: Backup and Restore](https://www.postgresql.org/docs/current/backup.html) — `pg_dump`, base backups, WAL archiving, PITR concepts.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Files/servers, encrypted dedup | [restic](https://restic.readthedocs.io/) | BSD-2; many backends, `check --read-data-subset` |
| Files/servers, encrypted dedup | [BorgBackup](https://borgbackup.readthedocs.io/) | BSD-3; SSH targets, append-only mode |
| Files/servers with UI | [Kopia](https://kopia.io/) | Apache-2.0; CLI + GUI, object-lock support |
| Off-site copy to cloud | [rclone](https://rclone.org/) | MIT; sync/copy to 70+ storage providers |
| PostgreSQL PITR | [pgBackRest](https://pgbackrest.org/) | MIT; parallel, `verify`, retention |
| PostgreSQL PITR (alt.) | [WAL-G](https://github.com/wal-g/wal-g), [Barman](https://pgbarman.org/) | Apache-2.0 / GPL-3 |
| MySQL physical backups | [Percona XtraBackup](https://docs.percona.com/percona-xtrabackup/) | GPL-2; hot backups + binlogs; MariaDB uses `mariabackup` |
| Kubernetes | [Velero](https://velero.io/) | Apache-2.0; resources + volume snapshots |
| VMs on Proxmox | [Proxmox Backup Server](https://www.proxmox.com/en/products/proxmox-backup-server/overview) | AGPL-3, paid support optional; dedup, verify jobs |
| Missing-backup alert | [Healthchecks.io](https://healthchecks.io/) | BSD-3 self-host or free tier; alerts when a job does not check in |
| Enterprise backup | Veeam (paid) | Industry standard for VMware/Hyper-V estates |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for restic, Borg, Kopia, pgBackRest or Velero; drive them via their CLIs (`restic check`, `pgbackrest verify`, `velero backup describe`). For cluster state during a restore, see the Kubernetes servers in `containers-kubernetes`.

## Learning (books, courses, guides)
- [Google SRE Book, "Data Integrity"](https://sre.google/books/) — why restores, not backups, are the goal; defense in depth.
- [AWS Well-Architected: Disaster Recovery whitepaper](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-workloads-on-aws.html) — backup/restore, pilot light, warm standby, active-active trade-offs.

## Communities / where experts answer
- [r/sysadmin](https://www.reddit.com/r/sysadmin/) and [Server Fault](https://serverfault.com/) — backup design and restore war stories.
- restic, Borg, and pgBackRest GitHub discussions/forums — tool-specific behavior.
