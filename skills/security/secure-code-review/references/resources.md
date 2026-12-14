# Secure Code Review: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

Class-by-class sinks, checks, and false-positive traps: [vuln-classes.md](vuln-classes.md) (this file does not repeat them).

## Official docs and standards
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) — requirement list to review against when a standard is asked for.
- [CWE](https://cwe.mitre.org/) and [CWE Top 25](https://cwe.mitre.org/top25/) — IDs for findings; most dangerous weakness classes.
- [OWASP Top 10](https://owasp.org/Top10/) — risk categories for reports.
- [SEI CERT Secure Coding Standards](https://cmu-sei.github.io/secure-coding-standards/) — C, C++, Java rules with noncompliant/compliant examples.
- [NIST SSDF (SP 800-218)](https://csrc.nist.gov/pubs/sp/800/218/final) — where code review sits in a secure development process.
- [OWASP Top 10:2025](https://owasp.org/Top10/2025/) — current categories (supply chain failures and mishandling of exceptional conditions are new) for finding references.
- [A10:2025 Mishandling of Exceptional Conditions](https://owasp.org/Top10/2025/A10_2025-Mishandling_of_Exceptional_Conditions/) — fail-open and error-handling weaknesses.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Pattern/taint search, variant rules | [Semgrep](https://semgrep.dev/docs/) | CE engine LGPL-2.1, free; Pro rules/cross-file (paid); run with `--metrics=off` |
| Open fork of Semgrep CE | [Opengrep](https://github.com/opengrep/opengrep) | LGPL-2.1; community-maintained, compatible rules |
| Semantic queries, data flow | [CodeQL](https://codeql.github.com/) | Free for OSS and research; GitHub Advanced Security (paid) for private repos |
| Python | [Bandit](https://github.com/PyCQA/bandit) | Apache-2.0 |
| Go | [gosec](https://github.com/securego/gosec) | Apache-2.0 |
| Ruby on Rails | [Brakeman](https://github.com/presidentbeef/brakeman) | Brakeman Public Use License; check terms for commercial use |
| Dependency vulnerabilities | [OSV-Scanner](https://github.com/google/osv-scanner), [pip-audit](https://github.com/pypa/pip-audit), `npm audit`, [cargo-audit](https://github.com/rustsec/rustsec) | Apache-2.0 / Apache-2.0 / built in / Apache-2.0 or MIT |
| Secrets | [gitleaks](https://github.com/gitleaks/gitleaks) (MIT), [TruffleHog](https://github.com/trufflesecurity/trufflehog) (AGPL-3.0) | Scan full history, not only HEAD |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Semgrep scans and rule writing | [Semgrep MCP](https://github.com/semgrep/semgrep/tree/develop/cli/src/semgrep/mcp) | Official (Semgrep), LGPL-2.1; built into the `semgrep` binary (`semgrep mcp`), the old semgrep/mcp repo is archived; stdio |
| Code scanning, Dependabot, secret alerts | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--toolsets code_security,dependabot,secret_protection --read-only`; remote or local |
| Dependency vulnerabilities | [OSV-Scanner MCP](https://github.com/google/osv-scanner/tree/main/cmd/osv-scanner/mcp) | Official (Google), Apache-2.0; `osv-scanner experimental-mcp`; scan deps, vuln details; experimental |

CodeQL: no mature MCP as of Nov 2026 (community codeql-mcp is unlicensed and inactive); run `codeql database analyze` via CLI or read its alerts through the GitHub server.

## Learning (books, courses, guides)
- [Trail of Bits Testing Handbook](https://appsec.guide/) — Semgrep and CodeQL chapters: writing rules, checking coverage.
- [GitHub Security Lab](https://securitylab.github.com/) — variant analysis write-ups and CodeQL queries from real CVEs.
- *The Art of Software Security Assessment* (Dowd, McDonald, Schuh; 2006) — still the reference for auditing C/C++ and review method.
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) — see how each web class is exploited before judging reachability.

## Quick references and cheat sheets
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — correct defenses to recommend in fixes.
- [Semgrep Registry](https://semgrep.dev/r) — existing rules to adapt for variant analysis.

## Communities / where experts answer
- [Information Security Stack Exchange](https://security.stackexchange.com/) — is-this-exploitable questions.
- [CodeQL discussions](https://github.com/github/codeql/discussions) — query writing help.
