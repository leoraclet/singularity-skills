---
name: cloud-security-review
description: Reviewing cloud and infrastructure security posture — IAM and least privilege, network exposure, storage, secrets, logging, Kubernetes, and IaC misconfigurations in AWS, Azure, and GCP — with attack-path thinking and prioritized fixes. Use when auditing a cloud account or architecture, reviewing Terraform/CloudFormation/Kubernetes for security, investigating overly permissive IAM, public buckets, or exposed services, or hardening a cloud environment. Mots-clés FR — sécurité du cloud, audit cloud, moindre privilège, durcissement, exposition réseau, bucket public, gestion des secrets, revue de configuration, sécurité Kubernetes, analyse de risques cloud, SecNumCloud, journalisation
license: MIT
---

# Cloud Security Review

Prioritize by **attack path**, not by checklist count: an internet-exposed workload with a role
that can read all secrets beats 50 low-risk findings.

## 1. Inventory and exposure

- Accounts/subscriptions/projects, regions in use, organizational guardrails (SCPs, Azure
  Policy, GCP Org Policies).
- **Internet exposure**: public IPs, load balancers, API gateways, security groups/NSGs/
  firewall rules with `0.0.0.0/0` (especially SSH 22, RDP 3389, databases, Kubernetes API,
  admin panels), public storage buckets/blobs, public snapshots/AMIs/images, functions with
  public URLs.
- Tools: Prowler, ScoutSuite, Steampipe, CloudSploit, provider-native (AWS Security Hub /
  IAM Access Analyzer, Defender for Cloud, Security Command Center). Validate every finding.

## 2. Identity and access (highest impact)

- Root/global-admin accounts: MFA, no access keys, unused for daily work. AWS Organizations:
  centralized root access management removes member-account root credentials; data perimeter
  with SCPs (principals) + RCPs (resources: block access from outside the org). GCP: org policies
  `iam.disableServiceAccountKeyCreation` and `iam.automaticIamGrantsForDefaultServiceAccounts`.
- Human access via SSO/federation with MFA; no long-lived IAM user keys (find keys older than
  90 days, unused keys).
- **Least privilege**: wildcards (`"Action": "*"`, `"Resource": "*"`, `iam:PassRole` on `*`,
  `Owner`/`Editor` primitive roles); privilege escalation paths (`iam:CreatePolicyVersion`,
  `iam:AttachUserPolicy`, `iam:PassRole` + `lambda:CreateFunction`/`ec2:RunInstances`,
  `sts:AssumeRole` trust policies that allow `*` or broad external accounts without
  `ExternalId`/conditions). Tools: PMapper, Cloudsplaining, IAM Access Analyzer.
- Workload identity: instance/task/pod roles scoped per workload; **IMDSv2 required** on EC2 (SSRF
  to IMDSv1 leaks credentials); GKE Workload Identity/EKS IRSA/Pod Identity instead of node
  roles; CI via OIDC federation with repo/branch conditions (the trust policy must pin the `sub`
  claim to the exact repo and ref/environment; a wildcard `sub` lets any repo assume the role).
- Images: launch from AMIs/images filtered by trusted owner ID, never by name alone (name-squatted
  public AMIs).

## 3. Data

Encryption at rest (KMS keys with restrictive key policies; who can decrypt?), bucket policies
and Block Public Access, presigned URL lifetimes, database exposure (publicly accessible flags,
snapshots shared), backups protected from deletion (immutability/vault lock) and in a separate
account for ransomware resilience.

## 4. Secrets

No secrets in environment variables of functions/containers visible in console, in IaC,
user-data, or images; use Secrets Manager/Key Vault/Secret Manager with rotation; scan repos and
images (gitleaks, trufflehog).

## 5. Network

Private subnets for data stores; egress controls (NAT + allow-lists or egress firewall) to
limit exfiltration and C2; VPC endpoints/Private Link for provider services; flow logs
enabled; WAF for public web apps; segmentation between environments (prod/dev in separate
accounts).

## 6. Logging and detection

CloudTrail (all regions, org trail, log file validation, data events for sensitive buckets),
Azure Activity + Entra ID logs, GCP Audit Logs (Data Access where needed); logs in a separate,
locked-down account; GuardDuty/Defender/SCC threat detection enabled; alerts on root login, IAM
policy changes, disabling logging, key creation.

## 7. Kubernetes and IaC

Kubernetes: RBAC least privilege (no `cluster-admin` for apps, no wildcard verbs), Pod Security
Admission `restricted`, NetworkPolicies, API server not public or IP-restricted, secrets
encryption, admission policies (see `containers-kubernetes`). IaC: scan with Checkov, tfsec/
Trivy config, KICS in CI and review plans for security-relevant changes (see
`infrastructure-as-code`).

## Baselines

Compare against the CIS Benchmark for the provider and the provider's own security reference
(AWS Security Hub foundational best practices, Microsoft cloud security benchmark, GCP security
foundations). A benchmark gap is a finding only after attack-path prioritization above.

## Report

Per finding: resource ARN/ID, issue, **attack path** (how an attacker reaches and uses it),
impact, evidence (policy JSON snippet, CLI output), fix (exact policy/config change), and
priority. Group systemic issues (e.g. "no guardrail prevents public buckets") above individual
instances.

For architecture, landing zones, sovereignty (SecNumCloud), and cost, see `cloud-architecture-finops`.
Mapping cloud findings to ISO 27001, SOC 2 and NIS2 evidence: `security-compliance`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Internet exposure and IAM escalation paths were enumerated for every account in scope,
each finding states its attack path and exact fix, and systemic guardrail gaps are listed
above individual instances.
