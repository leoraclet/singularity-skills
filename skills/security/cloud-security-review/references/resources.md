# Cloud Security Review: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) — per-provider and Kubernetes configuration baselines most scanners map to.
- [AWS Well-Architected Security Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html) — AWS identity, detection, data protection design guidance.
- [Microsoft cloud security benchmark](https://learn.microsoft.com/en-us/security/benchmark/azure/) — Azure control set behind Defender for Cloud recommendations.
- [Google Cloud security best practices](https://cloud.google.com/security/best-practices) — GCP org policy, IAM, and logging guidance.
- [Kubernetes security docs](https://kubernetes.io/docs/concepts/security/) — Pod Security Standards, RBAC good practices, secrets encryption.
- [MITRE ATT&CK Cloud matrix](https://attack.mitre.org/matrices/enterprise/cloud/) — attacker techniques to frame attack paths.
- [AWS root access management](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) — removing root credentials from member accounts.
- [AWS resource control policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html) — org-wide resource-side data perimeter.
- [GitHub Actions OIDC hardening](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect) — `sub` claim conditions for cloud trust policies.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Multi-cloud posture scan | [Prowler](https://github.com/prowler-cloud/prowler) | Apache-2.0; AWS/Azure/GCP/K8s, CIS and compliance mappings; actively maintained |
| Multi-cloud posture scan | [ScoutSuite](https://github.com/nccgroup/ScoutSuite), [CloudSploit](https://github.com/aquasecurity/cloudsploit) | GPL; second opinion; ScoutSuite updates are infrequent |
| Query cloud config as SQL | [Steampipe](https://steampipe.io/) | AGPL-3.0 (plugins Apache-2.0); ad-hoc inventory and custom checks |
| Asset graph / attack paths | [Cartography](https://github.com/cartography-cncf/cartography) | Apache-2.0 (CNCF); Neo4j graph of identities and resources |
| IAM policy analysis | [Cloudsplaining](https://github.com/salesforce/cloudsplaining) | BSD-3; flags wildcard and privesc-capable AWS policies |
| IAM privesc paths | [PMapper](https://github.com/nccgroup/PMapper) | AGPL-3.0; AWS principal graph; little recent maintenance, verify results |
| IAM (native) | AWS IAM Access Analyzer, Defender for Cloud, Security Command Center | Provider-native; enable before third-party tools |
| Authorized AWS exploitation | [Pacu](https://github.com/RhinoSecurityLabs/pacu) | BSD-3; prove an attack path in scope only |
| IaC scanning | [Checkov](https://github.com/bridgecrewio/checkov), [Trivy](https://github.com/aquasecurity/trivy), [KICS](https://github.com/Checkmarx/kics) | Apache-2.0; tfsec is merged into Trivy |
| Kubernetes posture | [kube-bench](https://github.com/aquasecurity/kube-bench), [Kubescape](https://github.com/kubescape/kubescape) | Apache-2.0; CIS K8s benchmark and NSA/CISA hardening checks |
| Secret scanning | [gitleaks](https://github.com/gitleaks/gitleaks) (MIT), [TruffleHog](https://github.com/trufflesecurity/trufflehog) (AGPL-3.0) | Repos, images, history; TruffleHog verifies live keys |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Posture findings, compliance | [Prowler MCP](https://github.com/prowler-cloud/prowler/tree/master/mcp_server) | Official (Prowler), Apache-2.0; preview; hosted or local; can also mute and scan, restrict API key |
| AWS security services, IAM | [well-architected-security](https://github.com/awslabs/mcp/tree/main/src/well-architected-security-mcp-server), [iam](https://github.com/awslabs/mcp/tree/main/src/iam-mcp-server) | Official (AWS Labs), Apache-2.0; use a read-only audit role |
| Azure resources, Defender | [Azure MCP Server](https://github.com/microsoft/mcp) | Official (Microsoft), MIT; Azure/azure-mcp is archived, moved here |
| Google Security Command Center | [mcp-security](https://github.com/google/mcp-security) | Official (Google), Apache-2.0; SCC server |
| Cloud config as SQL | [steampipe-mcp](https://github.com/turbot/steampipe-mcp) | Official (Turbot), Apache-2.0; read-only queries |
| IaC, image, repo scans | [trivy-mcp](https://github.com/aquasecurity/trivy-mcp) | Official (Aqua), MIT; Trivy plugin; quiet since Dec 2025 |

## Learning (books, courses, guides)
- [Hacking the Cloud](https://hackingthe.cloud/) — community encyclopedia of cloud attack techniques and their defenses.
- [flAWS](http://flaws.cloud/) and [flAWS 2](http://flaws2.cloud/) — free AWS misconfiguration walkthroughs (attacker and defender tracks).
- [CloudGoat](https://github.com/RhinoSecurityLabs/cloudgoat) — deploy vulnerable-by-design AWS labs in your own account.

## Quick references and cheat sheets
- [CloudSecList](https://cloudseclist.com/) — weekly digest of cloud security research and tooling.

## Communities / where experts answer
- [fwd:cloudsec](https://fwdcloudsec.org/) — practitioner conference; talks archived on its site.
