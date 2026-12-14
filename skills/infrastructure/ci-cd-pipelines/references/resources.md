# CI/CD Pipelines: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [GitHub Actions docs](https://docs.github.com/en/actions) — workflow syntax, caching, OIDC, security hardening, merge queues.
- [GitLab CI/CD docs](https://docs.gitlab.com/ci/) — `.gitlab-ci.yml` reference, `rules`, `needs`, caching vs. artifacts.
- [GitHub: Lock workflow dependencies](https://docs.github.com/en/actions/how-tos/secure-your-work/lock-workflow-dependencies) — `actions.lock`, `gh actions-lock`, require-lockfile policy.
- [GitHub changelog: workflow lockfiles GA (28 Oct 2026)](https://github.blog/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available) — release date and scope.
- [actions/cache releases](https://github.com/actions/cache/blob/main/RELEASES.md) — Feb 2025 cache-service cutover and minimum versions.
- [GitHub: Securely using pull_request_target](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target) — default-branch semantics and the Dec 2026 default block.
- [GitHub Actions security hardening](https://docs.github.com/en/actions/reference/security/secure-use) — tokens, injection, third-party actions, runners.
- [SLSA](https://slsa.dev/) — supply-chain levels and provenance requirements.
- [Sigstore docs](https://docs.sigstore.dev/) — `cosign` keyless signing and verification.
- [Semantic Versioning](https://semver.org/) and [Conventional Commits](https://www.conventionalcommits.org/) — versioning and changelog generation.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Run GitHub Actions locally | [act](https://github.com/nektos/act) | MIT; approximates runners, not exact |
| Lint workflows | [actionlint](https://github.com/rhysd/actionlint) | MIT; syntax, expressions, shellcheck in `run:` |
| Workflow security audit | [zizmor](https://docs.zizmor.sh/) | MIT; injection, `pull_request_target`, unpinned actions |
| Pin and update actions/deps | [Renovate](https://docs.renovatebot.com/), Dependabot | AGPL-3 / free on GitHub; SHA pinning with updates |
| Runner egress hardening | [harden-runner](https://github.com/step-security/harden-runner) | Apache-2.0, free tier; detects exfiltration |
| Repo security posture | [OpenSSF Scorecard](https://scorecard.dev/) | Apache-2.0; checks pinning, token permissions, branch protection |
| SBOM and vuln scan | [Trivy](https://trivy.dev/) | Apache-2.0; images, deps, IaC; SBOM output |
| Progressive delivery on k8s | [Argo Rollouts](https://argoproj.github.io/rollouts/) | Apache-2.0; canary/blue-green gated on metrics |
| Feature flags | [OpenFeature](https://openfeature.dev/) | Apache-2.0; vendor-neutral flag API |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| GitHub Actions runs, logs, reruns | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--toolsets actions`, `--read-only`; remote or stdio |
| GitLab pipelines, MRs, issues | [GitLab MCP server](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_server/) | Official (GitLab); beta; Premium/Ultimate (paid) with GitLab Duo |
| Argo CD apps, sync status, resources | [mcp-for-argocd](https://github.com/argoproj-labs/mcp-for-argocd) | Official (argoproj-labs), Apache-2.0; read-only mode via env var; stdio or HTTP |

## Learning (books, courses, guides)
- [DORA research](https://dora.dev/) — evidence on deployment frequency, lead time, change failure rate.
- Humble and Farley, *Continuous Delivery* (Addison-Wesley) — build once, promote, deployment pipelines.
- [Martin Fowler, Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html) — principles behind fast, trunk-based CI.

## Communities / where experts answer
- [GitHub Community discussions (Actions)](https://github.com/orgs/community/discussions) — runner and workflow behavior.
- [GitLab Forum](https://forum.gitlab.com/) — CI configuration questions.
