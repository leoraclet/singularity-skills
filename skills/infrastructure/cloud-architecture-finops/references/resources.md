# Cloud Architecture and FinOps: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) — six pillars, review questions.
- [Azure Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/) — pillars, workload checklists.
- [Google Cloud Well-Architected Framework](https://cloud.google.com/architecture/framework) — pillars and recommendations.
- [ANSSI: SecNumCloud](https://cyber.gouv.fr/secnumcloud) — referential and the live list of qualified and in-progress offers.
- [Thales: S3NS receives SecNumCloud qualification](https://www.thalesgroup.com/en/news-centre/insights/group/s3ns-receives-secnumcloud-qualification-turning-point-trusted-cloud) — Premi3ns qualified (SecNumCloud 3.2, Dec 2025); confirm others on the ANSSI list.
- [Agence du Numérique en Santé: HDS certification](https://esante.gouv.fr/produits-services/hds) — health data hosting rules in France.
- [EU Data Act (Regulation 2023/2854)](https://eur-lex.europa.eu/eli/reg/2023/2854/oj) — cloud switching rights and charges (Arts. 23-29).
- [FinOps Framework](https://www.finops.org/framework/) — phases, capabilities, maturity.
- [FOCUS specification](https://focus.finops.org/) — vendor-neutral billing data schema.
- [AWS Disaster Recovery whitepaper](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-workloads-on-aws.html) — backup/restore to active-active.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Cost diff in Terraform PRs | [Infracost](https://github.com/infracost/infracost) | Apache-2.0 CLI; hosted dashboard paid |
| Kubernetes cost allocation | [OpenCost](https://github.com/opencost/opencost) | Apache-2.0, CNCF; per-namespace/label cost |
| Policy and cleanup automation | [Cloud Custodian](https://github.com/cloud-custodian/cloud-custodian) | Apache-2.0; tag enforcement, off-hours, orphan cleanup |
| Price estimates | [AWS Pricing Calculator](https://calculator.aws/), [Azure Pricing Calculator](https://azure.microsoft.com/en-us/pricing/calculator/), [GCP Pricing Calculator](https://cloud.google.com/products/calculator) | Free; export estimates with assumptions |
| Native cost views | AWS Cost Explorer + Data Exports, Azure Cost Management, GCP billing export to BigQuery | Built in; turn on exports on day one |
| Landing zone | [AWS Control Tower](https://docs.aws.amazon.com/controltower/), [Azure Landing Zones](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/) | Reference account/subscription structures |
| Commercial FinOps platforms | Apptio Cloudability, CloudZero, Vantage (paid) | Multi-cloud allocation at scale |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| AWS pricing, billing, cost explorer, docs | [awslabs/mcp](https://github.com/awslabs/mcp) | Official (AWS Labs), Apache-2.0; separate servers per service; use a read-only billing role |
| Azure resources and cost | [microsoft/mcp (Azure MCP Server)](https://github.com/microsoft/mcp) | Official (Microsoft), MIT; replaces the archived Azure/azure-mcp |
| Google Cloud via gcloud | [gcloud-mcp](https://github.com/googleapis/gcloud-mcp) | Official (Google), Apache-2.0; inherits gcloud credentials: use a viewer account |

No official MCP server for OVHcloud, Scaleway, Hetzner or Infracost as of Nov 2026; use their CLIs (`ovhcloud`, `scw`, `hcloud`, `infracost`).

## Learning (books, courses, guides)
- J.R. Storment and Mike Fuller, *Cloud FinOps* (O'Reilly, 2nd ed. 2023) — FinOps practice and culture.
- [AWS Architecture Center](https://aws.amazon.com/architecture/) and [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/) — reference architectures.
- [Corey Quinn / Duckbill: Last Week in AWS](https://www.lastweekinaws.com/) — AWS billing traps and news.

## Quick references and cheat sheets
- [AWS: data transfer costs overview (Architecture Blog)](https://aws.amazon.com/blogs/architecture/overview-of-data-transfer-costs-for-common-architectures/) — where egress, cross-AZ, and NAT charges appear.
- [Hetzner Cloud pricing](https://www.hetzner.com/cloud/) and [Scaleway pricing](https://www.scaleway.com/en/pricing/) — EU price baselines (check current).

## Communities / where experts answer
- [FinOps Foundation Slack](https://www.finops.org/community/) — practitioners and vendor-neutral answers.
- [r/aws](https://www.reddit.com/r/aws/), [r/AZURE](https://www.reddit.com/r/AZURE/), [r/googlecloud](https://www.reddit.com/r/googlecloud/) — provider-specific questions.
