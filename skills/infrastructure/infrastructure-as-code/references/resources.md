# Infrastructure as Code: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Terraform docs](https://developer.hashicorp.com/terraform) — language, state, `moved`/`import` blocks, backends (BUSL-1.1 since 1.6).
- [OpenTofu docs](https://opentofu.org/docs/) — MPL-2.0 fork of Terraform; native state encryption.
- [Terraform: write-only arguments](https://developer.hashicorp.com/terraform/language/manage-sensitive-data/write-only) and [OpenTofu: ephemerality](https://opentofu.org/docs/language/ephemerality/ephemeral-resources/) — keeping secrets out of state.
- [Terraform S3 backend](https://developer.hashicorp.com/terraform/language/backend/s3) — `use_lockfile` native locking, DynamoDB deprecation, IAM needs.
- [Terraform tests](https://developer.hashicorp.com/terraform/language/tests) — `terraform test`, mocks, assertions.
- [Terraform Registry](https://registry.terraform.io/) — provider docs, including which attributes force replacement.
- [Pulumi docs](https://www.pulumi.com/docs/) — IaC in general-purpose languages (Apache-2.0 engine).
- [AWS CloudFormation docs](https://docs.aws.amazon.com/cloudformation/) — change sets, drift detection, stack policies.
- [Ansible docs](https://docs.ansible.com/) — modules, check mode, Vault, rolling `serial`.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Terraform lint | [TFLint](https://github.com/terraform-linters/tflint) | MPL-2.0; provider-aware rules |
| Policy and misconfig scan | [Checkov](https://www.checkov.io/), [Trivy](https://trivy.dev/) `config` | Apache-2.0; CIS-style checks in CI |
| PR-driven plan/apply | [Atlantis](https://www.runatlantis.io/) | Apache-2.0; plans in PR comments, locking |
| DRY multi-env wrapper | [Terragrunt](https://terragrunt.gruntwork.io/) | MIT; many small root modules |
| Cost of a plan | [Infracost](https://www.infracost.io/) | Apache-2.0 CLI, paid cloud; cost diff per PR |
| Module docs | [terraform-docs](https://terraform-docs.io/) | MIT; generate input/output tables |
| Ansible lint and tests | [ansible-lint](https://ansible.readthedocs.io/projects/lint/), Molecule | GPL-3 / MIT |
| Managed runs | HCP Terraform, Spacelift, env0 | (paid, free tiers); remote state, policy, approvals |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Terraform registry docs, HCP Terraform workspaces | [terraform-mcp-server](https://github.com/hashicorp/terraform-mcp-server) | Official (HashiCorp), MPL-2.0; provider/module docs; workspace tools need a token; stdio or HTTP |
| Pulumi stacks, registry, previews | [Pulumi MCP server](https://www.pulumi.com/docs/iac/guides/ai-integration/mcp-server/) | Official (Pulumi); remote or local |
| AWS docs, CDK, CloudFormation, Terraform on AWS | [AWS MCP servers](https://github.com/awslabs/mcp) | Official (AWS Labs), Apache-2.0; many servers, install only the one you need |

No mature Ansible MCP server as of Nov 2026; run `ansible-playbook --check --diff` and `ansible-lint` via shell. Never let an agent run `terraform apply` through a server without review of the plan.

## Learning (books, courses, guides)
- [Terraform Best Practices (Anton Babenko)](https://www.terraform-best-practices.com/) — module and repo structure conventions.
- [Google Cloud: Terraform best practices](https://cloud.google.com/docs/terraform/best-practices/general-style-structure) — structure, state, and naming guidance that applies beyond GCP.
- Brikman, *Terraform: Up & Running* (O'Reilly, 3rd ed.) — state, modules, testing, team workflows.

## Communities / where experts answer
- [HashiCorp Discuss](https://discuss.hashicorp.com/) — Terraform and Packer questions.
- [OpenTofu community](https://opentofu.org/) — Slack and GitHub discussions linked from the site.
