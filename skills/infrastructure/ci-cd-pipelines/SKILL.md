---
name: ci-cd-pipelines
description: Fast, reliable, secure CI/CD pipelines — GitHub Actions, GitLab CI, and similar — covering caching, test stages, artifact flow, deployment strategies, and supply-chain security. Use when writing or debugging a CI workflow, a pipeline is slow or flaky, setting up deployments or releases, or hardening a pipeline. Mots-clés FR — intégration continue, déploiement continu, pipeline CI/CD, mise en production, build, GitLab CI, pipeline lent, tests instables, livraison continue, sécurité de la chaîne d'approvisionnement, cache, déploiement, recette
license: MIT
---

# CI/CD Pipelines

## Fast and reliable

- Order stages by cost: lint/format/type-check (seconds) → unit tests → build → integration
  → e2e. Fail fast; run independent jobs in parallel.
- Cache dependencies keyed on the **lockfile hash** (GitHub: current `actions/cache` major;
  releases before v3.4.0/v4.2.0 stopped working on 1 Feb 2025) (`actions/setup-*` `cache:`,
  `actions/cache` with `hashFiles('**/package-lock.json')`). Cache downloads, not build outputs
  that can go stale.
- Build once, promote the same artifact/image (by digest) through environments. Never rebuild
  per environment.
- Cancel superseded runs on the same branch: `concurrency: {group: ${{ github.workflow }}-${{ github.ref }},
  cancel-in-progress: true}` (a group alone only queues; don't cancel deploy jobs mid-run).
- Flaky test → quarantine with a tracked issue and fix; never blanket `retry: 3` on the suite.
- Reproduce CI failures locally in the same container image; for GitHub Actions, `act` helps.
- Debugging a red run: read the **first** error in the log, not the last; check if it fails on
  main too (pre-existing), and what changed (deps without lockfile? runner image update?).

## GitHub Actions gotchas

- Merge queues: workflows must also trigger on `merge_group`, or required checks never report.
- A required check from a workflow skipped by `paths:` stays "Pending" forever; filter at job
  level (`if:` + a paths-filter action) instead. A skipped *job* counts as passing.
- Events created with `GITHUB_TOKEN` don't trigger other workflows (except
  `workflow_dispatch`/`repository_dispatch`); use a GitHub App token. Fork PRs get a read-only
  token and no secrets.
- Set `timeout-minutes` (default 360); matrix `fail-fast: false` for test matrices; use
  `if: ${{ !cancelled() }}` instead of `always()` for reports/cleanup; step outputs are
  strings (`== 'true'`).
- Docker layer cache: `cache-from: type=gha`, `cache-to: type=gha,mode=max`. Build arm64 on
  native arm runners instead of QEMU emulation.
- Debug from the terminal: `gh run view ID --log-failed`, `gh run watch ID --exit-status`.

## GitLab CI gotchas

`workflow:rules` to avoid duplicate branch+MR pipelines · don't mix `rules` with
`only/except` · `needs:` for a DAG · `interruptible: true` + auto-cancel · `rules:changes`
is always true on new branches (add `compare_to: refs/heads/main`) · protected variables are
empty on unprotected branches · cache is best-effort, artifacts are guaranteed (key cache with
`cache:key:files: [lockfile]`).

## Secure (supply chain)

- **Pin third-party actions to a full commit SHA**, not tags (tags can be moved). Dependabot/
  Renovate to update them. Since Oct 2026 GitHub also supports a **workflow lockfile**
  (`gh extension install github/gh-actions-lock`, then `gh actions-lock`; writes
  `.github/workflows/actions.lock`) that also pins transitive actions inside composite
  actions; run `gh actions-lock --verify` in CI (the extension is pre-1.0: pin a recent release). Pins and lockfiles only freeze code: review each bump,
  never auto-merge action updates. Org admins can require full-SHA pins via the allowed-actions
  policy.
- Minimal `permissions:` at workflow top (`contents: read`), elevate per job.
- **Never** run untrusted PR code with secrets: avoid `pull_request_target` + checkout of the PR
  head; don't interpolate `${{ github.event.* }}` (titles, branch names) directly into `run:`.
  Pass via `env:` and quote. That's a script injection vector.
- `pull_request_target`: since Dec 2025 it always runs the workflow file from the **default
  branch**; from **2 Dec 2026** it is blocked by default in public repos unless an Actions event
  policy allows that workflow. Prefer `pull_request` + a separate `workflow_run` job for
  anything needing secrets, and treat fork artifacts it downloads as untrusted.
- `actions/checkout` with `persist-credentials: false` unless a later step must push. Don't
  restore caches in release/publish workflows (cache poisoning from PR runs). Never attach
  self-hosted runners to public repos; use ephemeral (`--ephemeral`/autoscaled) runners.
- Cloud credentials via **OIDC** federation, not long-lived secrets. Scope secrets to
  environments with required reviewers for prod.
- Generate SBOM, sign artifacts (Sigstore/cosign), provenance (SLSA v1 Build L2+: hosted
  build, signed provenance). On GitHub: `actions/attest-build-provenance` (needs
  `id-token: write`, `attestations: write`), consumers check with `gh attestation verify`.
  Scan deps and images.
- Lint workflows: `actionlint`, `zizmor` (security).

## Deploy

| Strategy | Use when |
|---|---|
| Rolling | Default; backward-compatible changes |
| Blue/green | Need instant rollback, can afford 2× capacity |
| Canary (1% → 10% → 100%, gated on SLO metrics) | High-traffic, risky changes |
| Feature flags | Decouple deploy from release; dark launches |

- **Database migrations**: expand → deploy code that handles both → migrate data → contract.
  Each step backward-compatible with the previous release so rollback stays possible.
- Automated rollback on health/SLO regression; deploys are boring and frequent.
- Releases: semantic versioning, changelog from commits, tags created by the pipeline.
- Track the DORA metrics (deployment frequency, lead time for changes, change failure rate,
  failed-deployment recovery time) to know whether pipeline changes helped.

Compiler caches, remote build caches and hermetic toolchains (Nix, devcontainers): see `build-systems`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The pipeline is green on a clean run and on a re-run (no flakes hidden by retries); `actionlint`
and `zizmor` (or the GitLab equivalent) report no errors; third-party actions are SHA-pinned or
locked; `permissions:` are minimal; no secret is reachable from fork PR code; and deploys
promote one artifact by digest with a tested rollback.
