---
name: release-and-dependencies
description: Versioning, releasing, and managing dependencies safely — semantic versioning edge cases, lockfiles and reproducible installs, automated releases from commits, deprecation policy, dependency updates with supply-chain protections, and resolving version conflicts. Use when cutting a release, choosing version numbers, adding or upgrading dependencies, configuring Dependabot or Renovate, fixing dependency conflicts, or publishing a package. Mots-clés FR — mise en production, publication d'une version, numéro de version, versionnage sémantique, gestion des dépendances, mise à jour des dépendances, fichier de verrouillage, conflit de versions, Dependabot, publier un paquet, changelog, livraison
license: MIT
---

# Releases and Dependencies

## SemVer edge cases

`0.y.z`: anything may break. Caret below 1.0: `^0.2.3` = `>=0.2.3 <0.3.0`; `^0.0.3` = exactly
0.0.3. Pre-releases sort before the release (`1.0.0-rc.1 < 1.0.0`); `+build` metadata is
ignored for precedence. Go modules v2+ need `/v2` in the module path.

## Reproducible installs

Commit lockfiles (apps and libraries; libraries still *publish* ranges). In CI install
strictly: `npm ci` · `pnpm install --frozen-lockfile` · `yarn install --immutable` ·
`uv sync --locked` · `poetry check --lock && poetry sync` (Poetry 2.x) · `cargo build --locked` ·
`go mod download && go mod verify` · `BUNDLE_FROZEN=true bundle install`.

## Updating dependencies

- Automate (Renovate or Dependabot) with grouped minor/patch updates and a **minimum release
  age** of a few days; malicious releases are often yanked within hours. Set it in the bot and
  in the installer, so manual installs are covered too:

  | Tool | Setting |
  |---|---|
  | Renovate | `minimumReleaseAge: "3 days"` |
  | Dependabot | `cooldown: { default-days: 3 }` (security updates bypass it) |
  | npm (11.10+) | `min-release-age=3` in `.npmrc` (days) |
  | pnpm (10.16+) | `minimumReleaseAge: 4320` (minutes; v11 default 1440) in `pnpm-workspace.yaml`; also `trustPolicy: no-downgrade` |
  | uv | `exclude-newer = "3 days"` in `[tool.uv]` |
- Restrict install scripts: pnpm (v10+) blocks dependency lifecycle scripts unless allowlisted
  (`allowBuilds` / `pnpm approve-builds`; `onlyBuiltDependencies` before 10.26, removed in v11); elsewhere `--ignore-scripts` where feasible.
- Read the changelog for majors; run the full suite; upgrade one major at a time.
- Audit: `npm audit`, `pip-audit`, `cargo audit`/`cargo deny`, `govulncheck`, OSV-Scanner.
  Prioritize reachable vulnerabilities over raw counts.

## Conflicts

Inspect the tree: `npm ls <pkg>` / `pnpm why` · `uv tree` / `pipdeptree` · `cargo tree -d` ·
`go mod graph | grep` · `mvn dependency:tree` / `gradle dependencies`. Libraries: avoid
reflexive upper bounds (`<2`) in Python/JS. They make dependents unsolvable. Pin exactly only in apps.
Use overrides/resolutions as a documented, temporary fix.

## Releasing

- Releases come from the pipeline, not a laptop: Conventional Commits → release-please or
  semantic-release (Changesets for monorepos) → tag, changelog, artifacts, provenance/signing.
- Publish with **trusted publishing** (OIDC, short-lived credentials) on npm (CLI ≥ 11.5.1;
  GitHub Actions, GitLab, CircleCI), PyPI, crates.io, RubyGems; then disable token publishing
  (npm: "require 2FA and disallow tokens"). npm provenance and PyPI attestations (PEP 740) are
  generated automatically from public repos on GitHub Actions/GitLab.
- Harden the release workflow (it holds publish rights): pin third-party actions to a full
  commit SHA, set least-privilege `permissions:` per job, never run untrusted PR code under
  `pull_request_target`, separate build from publish jobs. Check with OpenSSF Scorecard.
- Provenance: SLSA v1.2 Build L2 = signed provenance from a hosted build; L3 = build runs
  isolated from the signing key (e.g. GitHub `actions/attest-build-provenance` in a reusable
  workflow, slsa-github-generator). Consumers verify (`npm audit signatures`, `gh attestation
  verify`, `cosign verify-blob`).
- **SBOM** per release, generated in the pipeline from the lockfile/build (CycloneDX 1.6+/
  ECMA-424 or SPDX 2.3/3.0; e.g. `syft`, `cdxgen`, `cargo cyclonedx`), attached to the release
  and signed; list at least all direct dependencies with PURLs.
- **Released versions are immutable.** Never move a tag or republish a version; fix forward
  with a patch. Deprecate rather than delete (`npm deprecate`, `cargo yank`).
- Changelog for humans: breaking changes first, with migration steps.

## EU Cyber Resilience Act (products with digital elements sold in the EU)

Verify current (Regulation (EU) 2024/2847); information, not legal advice. Since
**11 Sep 2026** manufacturers report actively exploited vulnerabilities and severe incidents
via the ENISA Single Reporting Platform: early warning ≤ 24 h, notification ≤ 72 h, final
report ≤ 14 days after a fix is available (vulnerabilities) or ≤ 1 month (incidents). From **11 Dec 2027** the full
essential requirements apply, including a machine-readable SBOM of at least top-level
dependencies, a published vulnerability-disclosure policy, security updates for the support
period, and conformity assessment. Non-commercial open source is out of scope; open-source
stewards have lighter duties (their reporting starts 11 Dec 2027). Keep `SECURITY.md` and an advisory process ready either way.

## Deprecation policy

Announce → runtime warning → keep the old path at least one minor release or a stated period →
remove only in a major. Observable behavior is part of the contract (Hyrum's Law).

For license obligations, compatibility, SPDX/REUSE and choosing a project license, see `intellectual-property-france`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

CI installs from the committed lockfile in strict mode, update bots and installers enforce a
minimum release age, the release was produced by the pipeline with trusted publishing, and
the published artifact has verifiable provenance, an SBOM, and a changelog entry with
migration steps for any breaking change.
