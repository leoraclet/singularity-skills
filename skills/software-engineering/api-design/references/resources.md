# API Design: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) — authoritative meaning of methods, status codes, conditional requests (ETag, If-Match).
- [RFC 9457 Problem Details](https://www.rfc-editor.org/rfc/rfc9457) — the `application/problem+json` error format.
- [RFC 7396 JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396) — PATCH semantics (`null` deletes, arrays replaced).
- [RFC 3339 Date and Time](https://www.rfc-editor.org/rfc/rfc3339) — timestamp format on the wire.
- [RFC 8594 Sunset header](https://www.rfc-editor.org/rfc/rfc8594) and [RFC 9745 Deprecation header](https://www.rfc-editor.org/rfc/rfc9745) — announcing removal of endpoints.
- [IETF Idempotency-Key draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/) — header semantics for idempotent POST (still a draft; widely implemented).
- [IETF RateLimit header fields draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/) — `RateLimit` / `RateLimit-Policy` quota headers (draft; parameters still changing).
- [OpenAPI 3.2.0](https://spec.openapis.org/oas/v3.2.0.html) — Sept 2025 release: QUERY method, `in: querystring`, streaming/SSE media types.
- [Standard Webhooks spec](https://github.com/standard-webhooks/standard-webhooks) — Apache-2.0; webhook headers, HMAC/ed25519 signing, retries, idempotency ([site](https://www.standardwebhooks.com/)).
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — schema for HTTP APIs.
- [Google AIPs](https://google.aip.dev/) — resource-oriented design rules: pagination (AIP-158), field masks (AIP-134), LROs (AIP-151), errors (AIP-193).
- [Protocol Buffers docs](https://protobuf.dev/) — field numbering, `reserved`, proto best practices.
- [gRPC docs](https://grpc.io/docs/) — deadlines, status codes, retry policy.
- [GraphQL specification](https://spec.graphql.org/) and [GraphQL best practices](https://graphql.org/learn/best-practices/) — nullability, pagination, schema evolution.
- [Relay cursor connections spec](https://relay.dev/graphql/connections.htm) — the standard GraphQL pagination shape.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| OpenAPI breaking-change gate | [oasdiff](https://github.com/oasdiff/oasdiff) | Apache-2.0; `oasdiff breaking` in CI |
| OpenAPI lint / style rules | [Spectral](https://github.com/stoplightio/spectral) | Apache-2.0; custom rulesets for house style |
| Protobuf lint + breaking check | [Buf CLI](https://buf.build/docs/) | Apache-2.0 CLI; `buf lint`, `buf breaking` |
| GraphQL schema diff | [GraphQL Inspector](https://the-guild.dev/graphql/inspector) | MIT; `graphql-inspector diff` in CI |
| GraphQL N+1 batching | [DataLoader](https://github.com/graphql/dataloader) | MIT; reference implementation (ports exist per language) |
| Contract testing | [Pact](https://docs.pact.io/) | MIT; consumer-driven contracts between services |
| Spec-driven fuzz testing | [Schemathesis](https://schemathesis.readthedocs.io/) | MIT; generates requests from OpenAPI/GraphQL schema |
| Manual requests / collections | [Bruno](https://www.usebruno.com/) | MIT; git-friendly alternative to Postman (free tier, paid plans) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Collections, specs, mock servers, test runs | [Postman MCP](https://github.com/postmanlabs/postman-mcp-server) | Official (Postman), Apache-2.0; needs a Postman API key; remote or stdio |
| Expose GraphQL operations as tools, schema introspection | [Apollo MCP Server](https://github.com/apollographql/apollo-mcp-server) | Official (Apollo), MIT; stdio or streamable HTTP; small but vendor-maintained |

No mature MCP server as of Nov 2026 for oasdiff, Spectral, Buf or Pact; run their CLIs in shell or CI.

## Learning (books, courses, guides)
- [Microsoft REST API Guidelines](https://github.com/microsoft/api-guidelines) — detailed, battle-tested guideline doc (errors, LROs, versioning).
- [Zalando RESTful API Guidelines](https://opensource.zalando.com/restful-api-guidelines/) — prescriptive rules with MUST/SHOULD, good for house style.
- *API Design Patterns*, JJ Geewax (Manning) — book form of the AIP patterns.
- [Stripe API reference](https://docs.stripe.com/api) — widely copied example of idempotency keys, pagination, versioning by date.

## Quick references and cheat sheets
- [HTTP status codes (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) — quick status-code lookup.
- [OWASP API Security Top 10](https://owasp.org/API-Security/) — authz-per-object and other API-specific risks.
