---
name: secure-code-review
description: Security review of source code or diffs that finds real, exploitable vulnerabilities with few false positives — trust-boundary mapping, data-flow tracing from attacker input to dangerous sinks, per-class checks, verification gates, and severity. Use when asked for a security review or audit, reviewing a PR for vulnerabilities, checking code for injection, auth/authz, SSRF, deserialization, memory-safety, or secrets issues, or triaging static-analysis (Semgrep/CodeQL) findings. Also to look over a pull request for security holes before merge. Mots-clés FR — revue de code sécurité, audit de code, relecture de code, faille de sécurité, injection SQL, revue de merge request, analyse statique (SAST), vulnérabilité exploitable, faux positifs, développement sécurisé, secrets dans le code, failles dans une pull request, avant le merge
license: MIT
---

# Secure Code Review

LLM reviewers are biased toward **seeing** bugs and **overrating** them. The output that matters
is a short list of findings that are real, reachable, and impactful. Everything else is noise
that costs the reader.

## 1. Build context before hunting

- What does the system do, who are its users and attackers, what are its assets?
- Map **entry points** (HTTP routes, RPC, CLI args, file/upload parsers, message consumers,
  webhooks, IPC, environment from untrusted parents) and **trust boundaries**.
- Find the project's security mechanisms: authn middleware, authz decorators/policies,
  ORM/query builders, template auto-escaping, validation layers, sanitizers. Read them. A
  finding that ignores an existing control is a false positive.
- **Research scope ≠ report scope**: for a diff review, read the whole codebase as needed, but
  report only issues the diff introduces or makes worse.

## 2. Trace data flows: source → sink

For each entry point carrying attacker-controlled data, follow it to dangerous sinks. Record the
validation/encoding applied on the way. The class-by-class sink list and checks:
[references/vuln-classes.md](references/vuln-classes.md). Open it during the hunt.

High-priority areas for any change: authentication, authorization (object-level: IDOR),
crypto/secrets, money/value transfer, file/path handling, parsing of untrusted formats,
removed or weakened validation (`git blame` the removed lines), new dependencies, and error
paths that **fail open** (exception caught → access allowed, check skipped, or partial state
committed; OWASP Top 10:2025 A10).

**Not attacker-controlled by default**: server config, environment variables, CLI flags of a
server process, constants, values signed by the server, admin-only settings. Flag them only if
the threat model says otherwise (e.g. a multi-tenant config editor).

## 3. Verify each candidate (gates)

Restate the finding precisely: vulnerability, root cause (file:line), trigger input, attacker
capability required, impact. Half of false positives die here. Then it must pass **all**:

1. **Reachable**: a real call path from an entry point an attacker can use, through the actual
   routing/middleware. Not only from tests or dead code.
2. **Attacker-controlled**: the data at the sink really is influenced by the attacker under the
   threat model.
3. **No effective control on the path**: validation, type constraints, framework escaping,
   authz checks, length limits. Read them; don't assume they're missing.
4. **Real impact**: the attacker gains something they didn't already have. If exploiting it
   requires a capability that already gives the impact (admin, shell, DB access), it's not a
   vulnerability.
5. **Concrete exploit sketch**: payload + steps + result. If you can't write one, it's at most
   a "needs verification" note.

Rationalizations to reject: "small diff, quick look" (major CVEs have been two-line changes) ·
"clearly critical" (prove it with the gates) · "the framework probably handles it" (check) ·
"tests pass so it's safe" · "nobody would send that input".

## 4. Report

| Confidence | Action |
|---|---|
| High (all gates pass, exploit sketch) | Report |
| Medium (plausible, one gate unverified) | Report as "needs verification", say which gate |
| Low | Don't report |

Each finding: title · severity (impact × likelihood; CVSS if asked) · `file:line` · vulnerable
flow (source → sink) · exploit scenario · fix (specific code change) · references (CWE).

**Title and severity describe only what survived the gates.** If a candidate failed a gate
(e.g. "command injection" whose input is a trusted env var) but the same code has a different
real issue (the route has no auth), title the finding by the real issue and rate that. Never
headline a refuted bug class, and never write a severity you then downgrade in the body.
Refuted candidates go in a short final **"Considered and rejected"** list with the failed gate
("`/reports/<name>` traversal: Flask's default converter rejects `/`"). That shows coverage
without inflating the report.
Order by severity. State coverage: what you reviewed, what you didn't. Zero findings is a valid
result. Say so plainly rather than padding with hardening tips.

Separately and briefly, list **hardening suggestions** (missing headers, rate limits,
dependency updates) only if asked. They're not vulnerabilities.

## 5. Variant analysis (after a confirmed bug)

Extract the root-cause pattern → write an exact-match search (grep/Semgrep/CodeQL) that
finds the known instance (if it doesn't, you misunderstood the bug) → generalize one
element at a time, stopping when most hits are noise → triage hits → propose a CI rule.

## Tools

Use static analysis as a lead generator, not a verdict: Semgrep (`--metrics=off`), CodeQL
(check the database actually extracted the code; zero findings warrants checking coverage),
Bandit, gosec, Brakeman, `cargo audit`/`npm audit`/`pip-audit`/OSV-Scanner for deps,
gitleaks/trufflehog for secrets. Every tool finding still goes through the gates.

PHP-specific traps (unserialize, type juggling, file upload): `php-engineering`; ReDoS review: `regular-expressions`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every entry point in scope was traced to its sinks, each reported finding passed all five
gates with an exploit sketch, refuted candidates are listed with the failed gate, and coverage
(reviewed vs not reviewed) is stated.
