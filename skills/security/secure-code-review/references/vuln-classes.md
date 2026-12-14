# Vulnerability Classes: Sinks, Checks, and False-Positive Traps

Open during the data-flow hunt of `secure-code-review`. Each class: where it lives, what makes
it real, and what commonly makes it a false positive.

## Contents

- Injection (SQL, command, template, LDAP/XPath, NoSQL)
- Cross-site scripting
- Path traversal and file handling
- SSRF
- Deserialization
- XXE and parser issues
- Authentication
- Authorization (IDOR, privilege escalation)
- Session, CSRF, CORS
- Cryptography and secrets
- Memory safety (C/C++/unsafe)
- Concurrency and TOCTOU
- Business logic
- Exceptional conditions (fail-open)
- Supply chain and CI
- LLM/agent applications

## Injection

- **SQL**: string concatenation/format into queries; ORM escape hatches (`.raw()`, `.extra()`,
  `text()`, `Sequelize.literal`, `whereRaw`). Identifiers (table/column names, `ORDER BY`)
  can't be parameterized: need allow-lists. FP: parameterized queries, ORM methods with bound
  values, integers already parsed to int.
- **OS command**: `system`, `popen`, `exec*` with shell, `subprocess(..., shell=True)`,
  `child_process.exec`, backticks. Argument injection even without shell (`git` with `--upload-pack`,
  `tar --checkpoint-action`, filenames starting with `-`: use `--`). FP: argv lists with no shell and
  fixed program + validated args.
- **Template injection (SSTI)**: user input as the *template* (`render_template_string(user)`,
  `Template(user)`), not as a variable passed to a template.
- NoSQL: operator injection (`{"$gt": ""}` from JSON bodies into Mongo queries).

## Cross-site scripting

Sinks: `innerHTML`, `outerHTML`, `document.write`, `dangerouslySetInnerHTML`, `v-html`,
`[innerHTML]`, `|safe`, `mark_safe`, `{!! !!}`, `Html.Raw`, `href`/`src` with `javascript:`
URLs, inline event handlers, jQuery `$(userString)`. FP: framework auto-escaping in text
context (React JSX children, Jinja2/Django default, Angular interpolation). Context matters:
HTML escaping doesn't protect attribute-unquoted, JS, CSS, or URL contexts.

## Path traversal and file handling

User input in file paths (`open`, `send_file`, `path.join` then read/write), archive extraction
(zip slip: entries with `../`, absolute paths, symlinks), upload filenames. Fix: canonicalize
(`realpath`) and check prefix against the base dir *after* resolution; generate server-side
names. Note Python `os.path.join(base, "/etc/passwd")` and Node `path.resolve(base,
"/etc/passwd")` both return `/etc/passwd`: an absolute component discards the base.
Uploads: content-type/extension checks, storage outside webroot, size limits.

## SSRF

Server fetches a URL influenced by the user (webhooks, image fetch, PDF renderers, import-from-URL,
OAuth/OIDC metadata URLs). Real impact needs reaching something: cloud metadata
(169.254.169.254: IMDSv1), internal services, localhost admin ports. Bypasses of naive filters:
redirects, DNS rebinding, IPv6/decimal/octal IP forms, `@` in URLs. Fix: allow-list
destinations, resolve and check IP (block private/link-local) at connect time, disable
redirects or re-check. FP: user controls only the path/query of a fixed trusted host
(usually low impact).

## Deserialization

Native object deserialization of untrusted data: Python `pickle`/`dill`/`shelve`,
`yaml.load` without `SafeLoader`, Java `ObjectInputStream`/XStream/Jackson default typing,
.NET `BinaryFormatter`/`TypeNameHandling`, PHP `unserialize`, Ruby `Marshal.load`. Usually RCE.
JSON into plain data types is fine.

## XXE and parsers

XML parsers with external entities/DTDs enabled (older Java defaults, `lxml` with
`resolve_entities`, .NET `XmlDocument` old versions). Billion-laughs and decompression bombs if
DoS is in scope. Regex on untrusted input: catastrophic backtracking (ReDoS), in scope only if
DoS is.

## Authentication

Password storage (must be bcrypt/scrypt/Argon2id, not fast hashes); comparison of secrets in
constant time; JWT: `alg: none` accepted, algorithm confusion (RS256 key used as HS256 secret),
missing `exp`/`aud`/`iss` validation, decoding without verifying; password reset tokens (random,
single-use, expiring, not leaked in Referer); MFA bypass paths; account enumeration (low);
OAuth: `state` missing (CSRF), redirect_uri not exactly matched, PKCE for public clients.

## Authorization

Start from the **authorization model** (who owns what: ownership fields, tenant IDs, roles,
policy layer), then check each new route/handler against it. IDOR: object fetched by ID
without checking the requester's ownership/tenant (`Model.get(id)` vs
`Model.get(id, owner=user)`). Mass assignment (binding request bodies to models with
`role`/`is_admin` fields). Missing checks on new endpoints, GraphQL resolvers, bulk/export
endpoints, websocket handlers. Client-side checks are not controls.

## Session, CSRF, CORS

Cookies: `HttpOnly`, `Secure`, `SameSite`; session fixation (rotate on login). CSRF:
state-changing GET endpoints, cookie-auth APIs without CSRF tokens or SameSite. CORS:
reflecting arbitrary `Origin` **with** `Access-Control-Allow-Credentials: true` is real;
`*` without credentials is usually not.

## Cryptography and secrets

See `crypto-review`. Quick flags: hardcoded keys/credentials, `Math.random`/`random` for tokens,
ECB mode, static IVs/nonces, unauthenticated encryption (CBC/CTR without MAC), MD5/SHA1 for
signatures/passwords, disabled TLS verification (`verify=False`, `InsecureSkipVerify`),
secrets in logs or error messages, fail-open defaults (empty secret allowed when env var
unset).

## Memory safety (C, C++, unsafe Rust, cgo)

Buffer overflows (length from input, `memcpy`/`strcpy`/`sprintf`, off-by-one in bounds,
signed/unsigned length confusion), integer overflow in size calculations (`n * size` before
`malloc`), use-after-free / double free (ownership on error paths), uninitialized memory
disclosure, format strings (`printf(user)`), type confusion. Verify with a sanitizer build
(ASan/UBSan) and a test input. In memory-safe languages, don't report memory corruption
unless via `unsafe`/FFI.

## Concurrency and TOCTOU

Check-then-use on files (`access()` then `open()`), symlink races in shared temp dirs (use
`mkstemp`/`O_EXCL`/`O_NOFOLLOW`), double-spend races (balance check then debit without
transaction/lock; use atomic conditional updates), coupon/limit reuse via parallel requests.
Confirm concurrency is actually possible (multiple workers/threads/requests).

## Business logic

Negative quantities/prices, rounding exploitation, skipping workflow steps (calling step 3
directly), replaying one-time actions, trusting client-computed totals.

## Exceptional conditions (fail-open)

Catch-all handlers that continue after an authz/validation exception, `try` around a check whose
`except` returns success or a default role, missing-key/timeouts treated as "allow", partially
committed multi-step updates without rollback, error responses leaking stack traces or secrets
(OWASP Top 10:2025 A10). Real only if the attacker can trigger the exception (malformed input,
resource exhaustion, dependency timeout) and the fallback grants something.

## Supply chain and CI

Typosquatted/unpinned dependencies, install scripts, `curl | sh`, GitHub Actions: `pull_request_target`
with PR checkout, `${{ github.event.* }}` interpolated into `run:`, unpinned third-party actions,
over-broad `GITHUB_TOKEN` permissions (see `ci-cd-pipelines`).

## LLM/agent applications

Prompt injection from retrieved/tool content leading to tool calls with the user's authority;
model output rendered as HTML (XSS) or executed (code/SQL); secrets in system prompts; excessive
tool permissions; missing human confirmation on destructive actions; data exfiltration through
rendered links/images. Treat model output as untrusted input to every sink above.
