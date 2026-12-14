---
name: infrastructure-as-code
description: Safe Terraform/OpenTofu (and similar IaC) practice — module structure, state management, plan review, drift, secrets, and avoiding destructive applies. Use when writing or reviewing Terraform, OpenTofu, Pulumi, CloudFormation, or Ansible, reading a plan, importing resources, or refactoring IaC. Mots-clés FR — infrastructure as code, infrastructure en tant que code, Terraform, OpenTofu, Ansible, plan d'exécution, état Terraform, dérive de configuration, déploiement d'infrastructure, relecture de plan, import de ressources, refactorisation
license: MIT
---

# Infrastructure as Code

## Non-negotiables

- **Remote state with locking** (S3 with `use_lockfile = true`, GCS, HCP Terraform), encrypted,
  versioned. S3-native locking needs Terraform/OpenTofu 1.10+; the S3 backend's
  `dynamodb_table` is deprecated since Terraform 1.11 (both can run side by side while
  migrating). Never commit `terraform.tfstate`; it contains secrets in plaintext. OpenTofu can
  also encrypt state and plan files client-side (`encryption {}` block, 1.7+).
- **Pin versions**: `required_version`, provider versions (`~>`), module versions/tags; commit
  `.terraform.lock.hcl`.
- **Always read the plan before apply.** In CI: `plan -out=tfplan`, review, then `apply tfplan`
  (the exact reviewed plan). The saved plan file holds secrets too: keep it a short-lived,
  access-controlled CI artifact.
- Gate destroys in CI: `terraform show -json tfplan | jq -r '.resource_changes[] |
  select(.change.actions | index("delete")) | .address'` and require explicit approval if
  non-empty.
- Never run `apply` or `destroy` against shared/prod environments without explicit approval.

## Reading a plan

Search the plan for `destroy` and `must be replaced` first. Replacements usually come from
changing a ForceNew attribute (name, AMI, subnet, availability zone, DB `engine`; note RDS `engine_version` updates in place). For each:

- Is data lost (DBs, buckets, volumes, KMS keys)? Then stop. Use `lifecycle {
  prevent_destroy = true }` on stateful resources, `create_before_destroy` for zero-downtime swaps.
- A resource **renamed in code** shows as destroy+create: use a `moved {}` block (or `terraform
  state mv`) instead. To stop managing a resource without destroying it, use a `removed {}`
  block with `lifecycle { destroy = false }` (Terraform 1.7+) rather than `state rm`, so the
  change is reviewed in a plan.
- `-target` is for emergencies only; routine use leaves state partially applied and hides
  dependent changes.
- Unexpected changes on resources you didn't touch → drift or provider upgrade; investigate
  before applying.

## Structure

- Root modules per environment/stack (small blast radius); reusable modules for patterns.
  Separate state for long-lived foundations (network, IAM) and fast-changing apps.
- Variables typed with `validation` blocks; outputs for what other stacks need.
- `for_each` over maps (stable keys) instead of `count` for collections. Removing an item from a
  `count` list shifts every index and recreates resources.
- Tag everything (owner, env, cost center) via provider `default_tags`.
- Existing resources: `import {}` blocks (accept `for_each` since 1.7) + `plan
  -generate-config-out` (still experimental), then tidy until the plan shows no changes.
- Test modules with `terraform test` / `tofu test` (`*.tftest.hcl`; mock providers since 1.7)
  for validation rules and conditional logic.
- CDK for Terraform was deprecated and archived by HashiCorp in Dec 2025: for new work use HCL
  (or Pulumi for general-purpose languages); migrate with `cdktf synth --hcl`.

## Secrets and security

- No secrets in `.tf` or `tfvars` in git. Use a secret manager data source, or pass via env
  (`TF_VAR_x`) from CI secrets; mark variables/outputs `sensitive = true` (it still lands in
  state, so protect the state).
- To keep a secret **out of state and plan**, use ephemeral resources/variables and
  write-only arguments (`password_wo` + `password_wo_version`; Terraform 1.11+, OpenTofu 1.11+,
  provider must support them). Bump the `_wo_version` to rotate, since changes to the value
  itself are not detected.
- Least-privilege CI credentials; OIDC federation instead of long-lived keys.
- Scan in CI: `tflint`, `checkov` or `trivy config`, `terraform validate`, `terraform fmt -check`.

## Drift and changes outside IaC

`terraform plan -refresh-only` shows drift. Either codify the manual change or revert it. Never
leave them diverged.

## Ansible notes

Idempotent tasks (use modules, not `shell`; if `shell`, set `creates:`/`changed_when:`),
`--check --diff` before real runs, Vault for secrets, `serial:` for rolling changes.

For provider choice, account structure, and cost estimation (Infracost), see `cloud-architecture-finops`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`fmt -check`, `validate`, `tflint`, and a policy scan pass; versions and the lock file are
pinned; the reviewed saved plan contains no unexplained replace/destroy (stateful resources
carry `prevent_destroy`); state is remote, locked, encrypted, and versioned; and after apply a
fresh `plan` shows no changes.
