---
name: web-app-security-testing
description: Hands-on testing of a running web application or API for vulnerabilities in an authorized engagement — attacker mindset, per-class test techniques (IDOR, auth, injection, SSRF, business logic, race conditions), proving impact, and avoiding false positives. Use when actively testing a live web app or API you are authorized to test, in a pentest, bug bounty, or CTF, as the dynamic complement to secure-code-review (code) and pentest-methodology (scoping/reporting). Mots-clés FR — test d'intrusion web, audit d'application web, test de sécurité d'API, faille IDOR, injection, contournement d'authentification, preuve de concept, bug bounty, OWASP, vulnérabilités web, tests de sécurité, recette sécurité
license: MIT
---

# Web Application Security Testing

Dynamic testing of a live target. **Authorization and scope first** (`pentest-methodology`):
confirm you may test this exact asset, within the rules of engagement, before sending a single
crafted request. Code-level review is `secure-code-review`; vulnerability-class details are in
its [vuln-classes reference](../secure-code-review/references/vuln-classes.md).

## Mindset

Goal is **"prove an attack scenario,"** not "run a scanner." Each session: pick one target
feature and one impact (read data you shouldn't, change data you shouldn't, take over an
account, reach the server/internal network), then choose 1-2 vuln classes and focus.

Think from the developer's likely shortcuts:
- A new feature next to an old, well-guarded one probably reuses less of the guarding.
- Complex flows (coupon + points + refund, multi-step checkout) hide edge cases.
- `/api/v2/x` exists → does `/api/v1/x` still work with weaker checks?
- Client-side control (disabled button, hidden field, role in a cookie/JWT, `price` in the
  body) → bypass it by sending the request directly through an intercepting proxy.

## Setup

Intercepting proxy (Burp Suite / OWASP ZAP) with the browser routed through it; map the app by
using it as a normal user first (authenticated as **two separate low-priv accounts** in
different tenants/roles — the setup that finds authorization bugs). Capture the request
collection; note every parameter, ID, token, and state transition.
Traffic the proxy cannot see (thick clients, mobile apps ignoring the proxy, non-HTTP
protocols): capture and decrypt it in scope with `wireshark`.

## Per-class testing (prove impact, don't just trigger)

- **IDOR / broken object-level authz** (highest yield): take an action as user A, replay it as
  user B changing only the object ID (numeric, UUID, slug, in URL/body/header/JSON). Success =
  B reads or changes A's data. Try sequential, predictable, and leaked IDs; also missing-function
  authz (call admin endpoints as a normal user).
- **Authentication**: password reset token reuse/leak/predictability/no-expiry; JWT (`alg:none`,
  RS→HS confusion, unverified signature, missing `exp`/`aud`); session fixation (does the ID
  rotate on login?); MFA bypass (skip the step, reuse a code, brute the OTP, flag tampering);
  OAuth (`state`, `redirect_uri` matching, leaked code).
- **Injection**: test reflected points with context-appropriate payloads; SQLi via error/boolean/
  time behavior (confirm with a benign proof, not data theft); command/SSTI where input reaches a
  shell or template; confirm by a controlled, non-destructive signal (e.g. timing, your own canary).
- **SSRF**: any server-side fetch of a user URL (webhooks, import-by-URL, image/PDF render,
  link preview). Prove reach: your own listener (out-of-band), then internal/metadata only if in
  scope and permitted; watch for redirect/DNS-rebind/alternate-IP-encoding filter bypasses.
- **Business logic**: negative/huge quantities, price/total tampering, skipped workflow steps
  (hit `/checkout/success` directly), replayed one-time actions, currency/rounding abuse. No
  scanner finds these; reason about the intended invariant and break it.
- **Race conditions**: fire N simultaneous requests at a check-then-act endpoint (coupon redeem,
  withdraw, "claim once", vote) — single-packet / last-byte-sync in Burp Repeater. Success = the
  limit is exceeded.
- **GraphQL**: introspection off is not authz; test per-field/per-resolver authorization,
  aliasing and batching (many operations in one request defeat per-request rate limits on
  login/OTP), and query depth/cost limits.
- **HTTP desync**: front-end/back-end disagreement on `Content-Length`/`Transfer-Encoding` or
  HTTP/2 downgrade (request smuggling); prove with timing or your own requests only, since
  smuggled requests can hit other users.
- Also per class: XSS (which context, does it execute), CSRF (state-changing + cookie auth + no
  token/SameSite), CORS (reflected origin + credentials), file upload, open redirect, host-header,
  cache poisoning. Details and sinks: the vuln-classes reference.

## Proving and reporting

A finding needs a **reproducible chain to attacker-attainable harm**: the request(s), the
attacker's starting capability, and the concrete impact. Apply the verification gates and
false-positive filters from `secure-code-review` — most scanner hits and "best-practice"
observations are not findings without demonstrated impact. For a bug bounty, impact is
mandatory and hygiene (missing headers, EoL banners, stack traces) alone is usually rejected;
for a red-team/pentest engagement, hygiene may be a deliverable — confirm the engagement type
first. Write each finding per `pentest-methodology` / `vulnerability-disclosure` (severity,
repro steps, evidence, fix). Stay in scope, keep proofs non-destructive and minimal, and stop
on unexpected sensitive data or outage.

For WordPress sites (plugin vulnerabilities, hardening, WPScan), see `wordpress-cms`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Authorization was tested with two accounts across tenants/roles for every object-bearing
endpoint in scope, each finding has a reproducible request chain to real impact with a WSTG or
CWE reference, and testing stayed within scope and non-destructive.
