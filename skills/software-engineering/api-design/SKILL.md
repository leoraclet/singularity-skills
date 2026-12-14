---
name: api-design
description: Designing and evolving HTTP/REST, gRPC, and GraphQL APIs — resource modeling, status codes and error format, pagination, idempotency, concurrency control, partial updates, long-running operations, versioning, and catching breaking changes in CI. Use when designing or reviewing an API or OpenAPI/protobuf/GraphQL schema, adding endpoints or fields, choosing error or pagination formats, or deciding whether a change is breaking. Also when adding a field to a response could break existing clients or SDKs (backward compatibility). Mots-clés FR — conception d'API, API REST, contrat d'API, codes de statut HTTP, pagination, versionnement d'API, rétrocompatibilité, changement cassant, schéma OpenAPI, idempotence, gestion des erreurs API, ajouter un champ, casser les clients existants, compatibilité ascendante, réponse de l'API
license: MIT
---

# API Design

An API is a contract you can't take back (Hyrum's Law: every observable behavior will be
depended on). Design for evolution from day one.

## HTTP semantics

- Errors: RFC 9457 `application/problem+json` (obsoletes 7807) with a stable machine-readable
  `code`. 400 malformed · **401** unauthenticated (+`WWW-Authenticate`) · **403** authenticated
  but forbidden · 404 not found (or hiding existence) · **409** state conflict · **412**
  `If-Match` failed · **422** semantically invalid · **429** rate-limited (+`Retry-After`) · 503
  overloaded (+`Retry-After`). Problem `type` is a stable URI clients can switch on; never put
  stack traces or SQL in `detail`. Error codes are contract: adding a new top-level one is a
  change clients must be told about.
- Create → **201** + `Location`; no body → 204; wrong `Content-Type` → 415. Rate-limited APIs
  can advertise quota with the IETF `RateLimit`/`RateLimit-Policy` headers (still a draft;
  parameter names changed between revisions, so pin the revision you implement).
- Timestamps RFC 3339 UTC; 64-bit IDs as **strings** (JS loses precision above 2^53); money
  as decimal string + currency.

## Pagination

Opaque cursor (`page_size`, `page_token` → `next_page_token`). Clamp oversized page sizes;
reject a token reused with different filters; **a short or empty page doesn't mean the end**:
clients loop until the token is absent (omit it on the last page; never `null`). No OFFSET for
large/changing sets. Build the cursor from the sort key plus a **unique tiebreaker** (e.g.
`(created_at, id)`) so rows never repeat or vanish between pages; make it opaque (base64 or
signed), let it expire, and don't return a total count by default (an extra full scan).

## Safety and concurrency

- **Idempotent POST**: `Idempotency-Key` header. Atomically store key + request hash +
  response; missing key where required → 400; same key + different body → 422; same key in flight → 409; retain keys longer than
  the longest client retry/replay window. (gRPC/AIP: `request_id`.)
- **Optimistic concurrency**: return `ETag`, require `If-Match` on updates → 412 on mismatch.
  `If-None-Match: *` = create-only.
- **PATCH**: JSON Merge Patch (RFC 7396, `Content-Type: application/merge-patch+json`): `null` deletes, arrays replaced whole. Need partial
  array edits or explicit nulls → field masks (AIP-134).
- **Long-running work**: `202 Accepted` + status URL (`Operation-Location`/`Location`) +
  `Retry-After`. Status values `NotStarted`/`Running`/`Succeeded`/`Failed`/`Canceled` (or AIP-151
  `Operation.done`); keep the status resource at least 24 h after completion. Never hold a
  request open for minutes.

## Webhooks (outbound events)

Follow Standard Webhooks: headers `webhook-id`, `webhook-timestamp`, `webhook-signature`; HMAC-SHA256
over `id.timestamp.raw_body` (verify the raw bytes, constant-time compare, reject stale
timestamps to stop replays). Delivery is at-least-once: consumers dedupe on `webhook-id`. Only 2xx
is success; retry with exponential backoff + jitter for days, disable on 410. Prefer thin
payloads (IDs; client fetches current state) since retries arrive late and out of order. Send
through an egress proxy that blocks private IPs (SSRF).

## Evolution

Breaking: removing/renaming anything, changing a type, making a field required, tightening
validation, changing defaults or error codes, **adding an enum value** unless enums were
documented as extensible (tell clients to handle unknown values). Non-breaking: new optional
fields, new endpoints, new optional params. Version only for real breaks (URL `/v2` or a
dated `api-version`); deprecate with notice (`Deprecation`/`Sunset` headers) before removal.
Azure-style: required `api-version=YYYY-MM-DD[-preview]` query param, 400 when missing or
unknown. **Gate in CI**: `oasdiff breaking`, `buf breaking`, `graphql-inspector diff`.

## OpenAPI

Author in **3.1+** (full JSON Schema 2020-12: `type: [string, "null"]` replaces 3.0's
`nullable`). **3.2** (Sept 2025) adds the `QUERY` method, `in: querystring`, and
streaming/SSE media types; adopt only after your generator, linter and gateway support it.
Lint with Spectral in CI; one spec per API version, checked into the repo.

## gRPC / protobuf

Never reuse or renumber field numbers; `reserved` removed numbers and names. Enum value 0 =
`*_UNSPECIFIED`. Always set deadlines. Retry `UNAVAILABLE`; retry `DEADLINE_EXCEEDED` only
for idempotent methods. Rich errors in `google.rpc.Status` details (`ErrorInfo`, `BadRequest`).

## GraphQL

Nullable fields by default (one failing resolver shouldn't null the parent), Relay
connections for pagination, DataLoader batching against N+1, depth/cost limits and persisted
queries for public APIs, evolve with `@deprecated`. Errors arrive with HTTP 200, so monitor the
`errors` array.

## Review checklist

Resource names are nouns, consistent plurality and casing · every list paginated · every
mutation idempotent or keyed · authz per object (see `secure-code-review`) · rate limits
documented · errors documented with codes · schema in the repo (OpenAPI/proto/SDL) and
contract-tested.

Consuming payment-provider webhooks (signatures, idempotency, retries): see `payments-integration`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The schema (OpenAPI/proto/SDL) is in the repo, lints clean, and the breaking-change diff
  against the last release runs in CI and passes (or the break is versioned and announced).
- Every list endpoint paginates, every non-idempotent mutation accepts a key, every error
  path returns a documented problem `type`/`code`.
