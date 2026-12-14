# Releases and Dependencies: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Semantic Versioning 2.0.0](https://semver.org/) — the spec, including pre-release and build-metadata precedence.
- [Conventional Commits](https://www.conventionalcommits.org/) — commit format that drives automated versioning.
- [Keep a Changelog](https://keepachangelog.com/) — human-readable changelog conventions.
- [npm semver calculator](https://semver.npmjs.com/) — check what a range (caret, tilde) actually matches.
- [Go modules reference](https://go.dev/ref/mod) — major-version suffixes, go.sum, `go mod verify`.
- [Cargo: SemVer compatibility](https://doc.rust-lang.org/cargo/reference/semver.html) — what counts as breaking in Rust.
- [SLSA v1.2 specification](https://slsa.dev/spec/v1.2/) — Build track levels (provenance, hosted, isolated signing) and the Source track.
- [EU Cyber Resilience Act (Regulation (EU) 2024/2847)](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) — Article 14 reporting (from 11 Sep 2026), Annex I SBOM and vulnerability-handling duties (from 11 Dec 2027).
- [European Commission: CRA reporting](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) — what to report, deadlines, ENISA Single Reporting Platform.
- [CycloneDX specification](https://cyclonedx.org/specification/overview/) — SBOM format, standardised as ECMA-424 (v1.7 = 2nd edition).
- [SPDX specifications](https://spdx.dev/use/specifications/) — SBOM format (ISO/IEC 5962 for 2.2.1; 3.0 current).
- [npm trusted publishing](https://docs.npmjs.com/trusted-publishers) — OIDC publishing, supported CI providers, disallowing tokens.
- [GitHub artifact attestations](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations/using-artifact-attestations-to-establish-provenance-for-builds) — SLSA provenance from Actions, `gh attestation verify`.
- [GitHub Actions secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) — SHA pinning, `permissions`, `pull_request_target` risks.
- [Dependabot options: cooldown](https://docs.github.com/en/code-security/dependabot/working-with-dependabot/dependabot-options-reference#cooldown-) — minimum release age per semver level.
- [pnpm: mitigating supply chain attacks](https://pnpm.io/supply-chain-security) — `minimumReleaseAge`, `trustPolicy`, build-script allowlists.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Automated dependency updates | [Renovate](https://docs.renovatebot.com/) | AGPL-3.0 (hosted app free); grouping, `minimumReleaseAge` |
| Automated dependency updates (GitHub) | [Dependabot](https://docs.github.com/en/code-security/dependabot) | Free on GitHub; simpler config |
| Release from commits | [release-please](https://github.com/googleapis/release-please) | Apache-2.0; release PRs + changelog |
| Release from commits | [semantic-release](https://semantic-release.gitbook.io/) | MIT; fully automated publish |
| Monorepo versioning | [Changesets](https://github.com/changesets/changesets) | MIT |
| Vulnerability scanning | [OSV-Scanner](https://google.github.io/osv-scanner/) | Apache-2.0; multi-ecosystem, OSV database |
| Ecosystem audits | `npm audit`, [pip-audit](https://github.com/pypa/pip-audit), [cargo-audit](https://rustsec.org/) / [cargo-deny](https://embarkstudios.github.io/cargo-deny/), [govulncheck](https://go.dev/doc/tutorial/govulncheck) | All free/OSS; govulncheck reports reachability |
| Signing and provenance | [Sigstore](https://www.sigstore.dev/) / [npm provenance](https://docs.npmjs.com/generating-provenance-statements) | Apache-2.0 / free |
| Project security posture | [OpenSSF Scorecard](https://scorecard.dev/) | Apache-2.0; evaluate a dependency before adopting |
| SBOM generation | [Syft](https://github.com/anchore/syft) / [cdxgen](https://github.com/CycloneDX/cdxgen) | Apache-2.0; CycloneDX and SPDX output from images, dirs, lockfiles |
| Artifact signing | [cosign](https://github.com/sigstore/cosign) | Apache-2.0; keyless signing via Sigstore, `cosign verify-blob` |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Release PRs, Dependabot alerts, Actions runs | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--read-only`, `--toolsets dependabot,actions,pull_requests`; remote or local |
| Vulnerability lookup (OSV) | [osv-mcp](https://github.com/StacklokLabs/osv-mcp) | Community (Stacklok), Apache-2.0; small community project; read-only queries to osv.dev; stdio |
| Package risk before adopting | [socket-mcp](https://github.com/SocketDev/socket-mcp) | Official (Socket), MIT; dependency score; hosted `mcp.socket.dev` (OAuth) or local npm |

## Learning (books, courses, guides)
- [Hyrum's Law](https://www.hyrumslaw.com/) — why observable behavior is part of the contract.
- *Software Engineering at Google* (free online at [abseil.io/resources/swe-book](https://abseil.io/resources/swe-book)) — chapter on dependency management.
- [OpenSSF Concise Guide for Evaluating Open Source Software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software) — checklist before adding a dependency.
- [OpenSSF Concise Guide for Developing More Secure Software](https://best.openssf.org/Concise-Guide-for-Developing-More-Secure-Software) — release-side checklist (2FA, signed releases, SBOM, dependency hygiene).

## Quick references and cheat sheets
- [pnpm settings](https://pnpm.io/settings) — build-script allowlisting and other supply-chain options for the installed version.

## Communities / where experts answer
- [OpenSSF](https://openssf.org/) working groups — supply-chain security practice.
