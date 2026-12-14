---
name: backup-disaster-recovery
description: Designing and verifying backups and disaster recovery — RPO and RTO targets, the 3-2-1-1-0 rule, immutable and offline copies against ransomware, database-consistent backups and point-in-time recovery, tools (restic, Borg, pgBackRest, Velero), restore testing, and DR runbooks and failover. Use when setting up backups for servers, databases, Kubernetes, or SaaS data, defining RPO/RTO, preparing for ransomware or region outages, or verifying that existing backups actually restore. Mots-clés FR — sauvegarde, restauration, plan de reprise d'activité (PRA), plan de continuité (PCA), reprise après sinistre, rançongiciel, sauvegarde immuable, test de restauration, règle 3-2-1, sauvegarde de base de données, bascule, RPO RTO
license: MIT
---

# Backup and Disaster Recovery

A backup that has not been restored is a hope. The deliverable is a **tested restore** within
the agreed time.

## 1. Targets first

- **RPO** (max data loss, e.g. 15 min) sets backup frequency / replication.
- **RTO** (max downtime, e.g. 4 h) sets restore method: from backup, warm standby, or active-active.
- Set per system with the owner; cost rises steeply as targets approach zero.
- Derive them from a business impact analysis (NIST SP 800-34): the **MTD** (maximum tolerable
  downtime) bounds them, and RTO + WRT (work recovery time: data re-entry, validation) must fit
  inside it.
- Real RPO = backup interval + job duration + replication/upload lag. Measure it, don't assume it.
- Record the **recovery order** from dependencies: identity/IdP, DNS, network, secrets/KMS, then
  databases, then apps. A perfect app backup is useless if the IdP it logs into is also down.

## 2. The 3-2-1-1-0 rule

3 copies, on 2 different media/services, 1 off-site, 1 **immutable or offline** (object lock /
WORM, air gap), **0** errors in restore verification. Replication (RAID, DB replicas, sync) is
not a backup: it replicates deletions and corruption instantly.

## 3. Ransomware-proofing

Backup credentials separate from production (attacker with prod admin must not be able to
delete backups); S3 Object Lock in compliance mode or equivalent; retention longer than the
likely dwell time (weeks); MFA on backup consoles; monitoring for deletion/retention changes.

- Put the backup vault in a **separate account/tenant** (AWS Backup Vault Lock, logically
  air-gapped vaults, a different cloud) with its own admins.
- S3 Object Lock **governance** mode can be bypassed by anyone holding
  `s3:BypassGovernanceRetention` (plus the bypass header; the S3 console sends it by default); only **compliance** mode stops a stolen admin. Compliance
  retention cannot be shortened even by root, so size it on a test bucket first (cost).
- Alert on backup **size anomalies** (sudden growth or drop, dedup ratio collapse): mass
  encryption or deletion shows up there first.
- Recovering from ransomware: pick a restore point from before the intrusion, restore into an
  isolated network, scan it, and rotate every credential before reconnecting. Backups taken
  during the dwell time may contain the attacker's persistence.

## 4. Consistent backups by data type

| Data | Approach |
|---|---|
| PostgreSQL | pgBackRest or WAL-G / Barman: base backup + WAL archiving for PITR; `pg_dump` for logical/small. PG 17+ native incrementals: `summarize_wal = on`, `pg_basebackup --incremental=PREV/backup_manifest`, restore with `pg_combinebackup`; check with `pg_verifybackup` |
| MySQL/MariaDB | Percona XtraBackup / mariabackup + binlogs for PITR; `mysqldump --single-transaction` for small (consistent for InnoDB only; MyISAM tables need locks) |
| Files/servers | restic or BorgBackup (encrypted, deduplicated); Kopia; filesystem snapshots (ZFS/Btrfs/LVM) as a first tier |
| Kubernetes | Velero for resources + volume snapshots; GitOps repo is the config backup; back up etcd for self-managed clusters |
| VMs | Hypervisor snapshot-based backup (Proxmox Backup Server, etc.) with application quiescing |
| SaaS (Google Workspace, M365, GitHub) | Provider retention is not a backup; export or use a backup service |

Copying a live database's files without its backup tool gives a corrupt backup. Encrypt
backups; store the keys somewhere that survives the disaster (and test that you can get them).

## 5. Verify

- Automated: backup job success alerts **and** a missing-backup alert (no success in N hours).
- `restic check --read-data-subset=5%`, `borg check`, `pgbackrest verify`, checksums.
- **Scheduled restore tests** (monthly for critical systems): restore to an isolated environment,
  run application-level checks (row counts, latest transaction timestamp, app boots), measure time vs RTO.

## 6. DR plan

Runbook per system: decision criteria for declaring disaster, who decides, ordered steps with
commands, dependencies (DNS, secrets, IdP), communication, and failback. Run a game day at
least yearly; update the runbook from what broke.

- Keep the runbook, restore tooling, encryption keys, and backup-system credentials reachable
  **without** the primary site (offline copy, separate account). Check you can reach them from
  a clean laptop.
- Test restoring the backup system itself (catalog, repository index) and failback, not only
  failover.
- Time each restore step during tests; the slowest step (often data transfer from cold
  storage, or a full DB replay of WAL/binlogs) sets the real RTO.

Host hardening baselines and personal-device hygiene: see `system-hardening`.
For DR tier cost trade-offs and multi-region design, see `cloud-architecture-finops`.
Home Assistant backups (encryption key, Zigbee coordinator backup, restore test): see `home-automation`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each system has owner-agreed RPO/RTO that fit its MTD and a recorded recovery order; backups
follow 3-2-1-1-0 with an immutable copy in a separate account; alerts cover failure, absence,
and size anomalies; and a timed restore test within the last period met the RTO with
application-level checks passing.
