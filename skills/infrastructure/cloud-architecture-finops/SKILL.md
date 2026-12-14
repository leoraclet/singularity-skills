---
name: cloud-architecture-finops
description: Choosing and shaping cloud infrastructure and keeping its bill under control — AWS vs Azure vs GCP vs European providers (OVHcloud, Scaleway, Hetzner), data sovereignty and SecNumCloud, Well-Architected pillars, landing zones, managed vs self-hosted, serverless vs containers vs VMs, multi-region and DR tiers, egress and NAT costs, FinOps practice (tagging, budgets, rightsizing, savings plans, reserved instances, spot), cost estimation (Infracost), cheap setups for small projects. Use when picking a cloud provider or hosting, designing a cloud architecture or account structure, estimating or reviewing cloud costs, a bill spiked, planning multi-region/DR, deciding between Lambda, Kubernetes, and VMs, or hosting regulated data. Mots-clés FR — architecture cloud, choix d'un hébergeur, souveraineté des données, SecNumCloud, coûts du cloud, facture cloud, optimisation des coûts, hébergement de données de santé (HDS), multi-région, serverless, PRA, budget, réduire la facture
license: MIT
---

# Cloud Architecture and FinOps

Pick the least-operated architecture that meets the stated requirements, then make its cost
visible from day one. Security posture review is `cloud-security-review`; Terraform practice is
`infrastructure-as-code`; RPO/RTO and backups are `backup-disaster-recovery`; Kubernetes
manifests are `containers-kubernetes`.

## 1. Requirements first (write them down)

Users and regions, peak vs average load, data size and growth, availability target (99.9% =
~43 min/month down; 99.99% = ~4.3 min), RPO/RTO, regulatory constraints (GDPR, health data, public
sector, sector rules), team skills and on-call capacity, monthly budget. No numbers, no design.

## 2. Provider choice

| Situation | Default |
|---|---|
| Team already deep in one hyperscaler | Stay; multi-cloud for its own sake doubles ops |
| Small project, predictable load, EU users | Hetzner, Scaleway, or OVHcloud VPS/instances: far cheaper compute and bundled traffic |
| Need broad managed services (queues, ML, serverless, global DB) | AWS, Azure, or GCP |
| Microsoft 365/Entra-centric org | Azure |
| French public sector or "sensitive" state data | SecNumCloud-qualified offer (cloud doctrine "cloud au centre") |
| Health data in France | HDS-certified host (verify current scope) |

- **Sovereignty**: an EU region of a US provider is still subject to US extraterritorial law
  (CLOUD Act). SecNumCloud (ANSSI, referential v3.2) requires immunity from non-EU law and is
  granted per offer, not per company. Qualified offers include some from OVHcloud, 3DS Outscale,
  Cloud Temple, Numspot, and S3NS (Thales/Google); Bleu (Orange/Capgemini/Microsoft) was still
  in qualification as of late 2026. Always check the live ANSSI list before relying on it.
- AWS European Sovereign Cloud (EU-operated, separate partition, first region in Germany) and
  similar hyperscaler "sovereign" offers improve residency and operations control, but are not
  SecNumCloud unless listed by ANSSI.
- EU providers: fewer managed services (check managed Postgres, Kubernetes, object storage,
  load balancers, IAM granularity), simpler pricing, low or bundled egress. Hetzner has limited
  enterprise compliance and support SLAs; check what your auditors need.
- Lock-in budget: portable layers (containers, Postgres, S3 API, Terraform/OpenTofu,
  OpenTelemetry) make an exit possible. The EU Data Act bans switching charges, including egress
  tied to switching, from 12 January 2027 (Reg. 2023/2854); ordinary egress stays billable.

## 3. Compute model

| Workload | Default |
|---|---|
| Spiky or low traffic, event-driven, short requests | Serverless containers (Cloud Run, Azure Container Apps, AWS App Runner/Fargate) or functions |
| Steady web/API, small team | Managed container service or 1-3 VMs with Docker Compose behind a load balancer |
| Many services, platform team exists | Managed Kubernetes (EKS, AKS, GKE, Scaleway Kapsule, OVH MKS) |
| Licensed software, special kernels, GPUs on a budget | VMs |

- Kubernetes needs at least one person who owns it; below ~10 services or without that person,
  it costs more than it saves.
- Functions: watch cold starts, 15-min limits (Lambda), and per-request cost at sustained load;
  above a steady few requests per second, containers are usually cheaper. Compute it.
- Managed database over self-hosted by default: backups, PITR, failover, patching are the work.
  Self-host only with tested restores and someone on call.

## 4. Account structure and landing zone

- Separate accounts/subscriptions/projects per environment (prod, staging, dev) and per
  security boundary; a management/billing root with no workloads; a log-archive and a security
  account.
- AWS: Organizations + Control Tower (or a Terraform landing zone), SCPs to deny unused regions
  and root actions. Azure: management groups + subscriptions + Policy. GCP: organization,
  folders, projects, organization policies.
- SSO (IAM Identity Center, Entra ID, Cloud Identity) with short-lived credentials; no long-lived
  access keys; break-glass account with MFA, alerted on use.
- Everything through IaC from the first resource; console changes are drift.

## 5. Well-Architected review

Use the provider framework as a checklist (AWS: operational excellence, security, reliability,
performance efficiency, cost optimization, sustainability; Azure and GCP have equivalents).
For each pillar record: current state, risk, fix, owner. Highest-value checks: single points of
failure (one AZ, one NAT, one DB instance), untested restores, public endpoints, no budgets,
no tagging, no alarms.

## 6. Availability and DR tiers

| Tier | Mechanism | Rough RTO | Cost multiple |
|---|---|---|---|
| Backup and restore | Backups copied to another region/provider | hours-day | ~1.1x |
| Pilot light | Data replicated, compute off until needed | tens of minutes-hours | ~1.2-1.5x |
| Warm standby | Scaled-down full stack running | minutes | ~1.5-2x |
| Active-active multi-region | Full stack in 2+ regions, global routing | near zero | 2x+ plus data-consistency complexity |

- Multi-AZ in one region is the default for production; multi-region only when the requirement
  (regulation, RTO under regional outage) is written down and funded.
- DR that was never failed over is a hope. Schedule a game day; see `backup-disaster-recovery`.

## 7. Cost traps (check every design)

| Trap | Fix |
|---|---|
| Internet egress at hyperscaler rates (cents per GB) | CDN in front, compress, keep heavy downloads on providers with bundled traffic |
| Cross-AZ and cross-region transfer between chatty services | Co-locate, zone-aware routing, cache |
| NAT gateway processing fees on image pulls and S3 traffic | VPC gateway endpoints for S3/DynamoDB, private registries/endpoints |
| Idle dev/staging 24/7 | Schedule shutdown nights/weekends, scale to zero |
| Oversized instances and DBs from a guess | Rightsize on 2-4 weeks of p95 CPU/memory |
| Orphaned volumes, snapshots, IPs, load balancers | Weekly cleanup report; TTL tags |
| Unbounded logs and metrics retention | Retention policies; sample debug logs |
| Managed service per tiny workload (one cluster each) | Share clusters/instances per environment |
| Per-query warehouse scans | See `data-engineering` cost section |

## 8. FinOps practice

1. **Inform**: mandatory tags/labels (`owner`, `env`, `service`, `cost-center`) enforced by
   policy; cost export to a table (AWS CUR/Data Exports, Azure Cost Management export, GCP
   BigQuery billing export; FOCUS format where available); a per-team monthly cost view.
2. **Budgets and alerts on day one**: budget per account/project with alerts at 50/80/100% of
   forecast plus anomaly detection (AWS Cost Anomaly Detection, Azure anomaly alerts, GCP
   budget alerts). A new account without a budget is a review blocker.
3. **Optimize** in this order: delete waste, rightsize, schedule off-hours, then commit
   (Savings Plans / reserved instances / committed-use discounts) only for the stable
   baseline (commit to ~60-80% of steady usage after rightsizing), then spot/preemptible for
   interruption-tolerant work (batch, CI, stateless workers with 2-min AWS / ~30 s
   Azure/GCP notice; diversify instance types).
4. **Operate**: monthly review of top 10 cost lines with owners; unit economics (cost per
   customer, request, or GB processed) tracked against revenue.
- Estimate before building: provider pricing calculators; Infracost in CI comments the cost
  diff of every Terraform PR; OpenCost/Kubecost for per-namespace Kubernetes cost.
- Prices, free tiers, and discount levels change: quote them as "check current" with the
  date and the calculator link.

## 9. Small-project cheap setup

- One VPS (2-4 vCPU, 4-8 GB) on an EU provider, Docker Compose, Caddy for TLS, Postgres with
  nightly `pg_dump` + WAL or restic to object storage at another provider, uptime check, budget
  cap. Scale up the box before scaling out.
- Or: serverless containers + a managed small Postgres + object storage, inside free tiers,
  with a hard budget alert.
- Static sites: object storage + CDN or a free static host; no servers.
- Upgrade path: second VM + load balancer + managed DB when downtime cost exceeds the
  added spend; Kubernetes only when service count and team justify it.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Requirements (availability, RPO/RTO, regions, regulation, budget) are written and every
  design choice traces to one.
- Provider and sovereignty choice is justified, with the SecNumCloud/HDS status verified on the
  official list when relevant.
- Accounts are separated by environment, managed by IaC, with SSO and no long-lived keys.
- A cost estimate exists (calculator or Infracost) with the egress/NAT/cross-AZ lines included;
  tags are enforced; budgets and anomaly alerts are live; commitments cover only the measured baseline.
- The chosen DR tier is documented and has been tested once.
