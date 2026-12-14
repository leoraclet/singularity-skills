---
name: authentication-authorization
description: Designing and reviewing authentication and authorization — password storage, MFA and passkeys, sessions vs tokens, cookie flags, OAuth 2.0 and OpenID Connect flows (authorization code with PKCE), JWT validation pitfalls, service-to-service auth, and authorization models (RBAC, ABAC, ReBAC) with object-level checks. Use when building login, signup, password reset, sessions, SSO, API tokens, or permission checks, integrating an identity provider, or reviewing auth code for vulnerabilities. Mots-clés FR — authentification, autorisation, mot de passe, double authentification (MFA), connexion SSO, gestion des sessions, jeton JWT, contrôle d'accès, gestion des droits, réinitialisation de mot de passe, fournisseur d'identité, revue de sécurité du login
license: MIT
---

# Authentication and Authorization

Don't build an identity system if you can use one: a mature IdP (Keycloak, Authentik, Zitadel,
Ory — open source; or the platform's managed one) or the framework's built-in auth.
References: OWASP ASVS 5.0 (authentication, session management, and authorization chapters) and OWASP Cheat Sheets; NIST SP 800-63B for passwords.

## Authentication

- **Passwords**: hash with Argon2id (OWASP floor: m=19 MiB, t=2, p=1; or scrypt N=2^17/r=8/p=1, bcrypt
  cost ≥ 10, PBKDF2-HMAC-SHA256 600k if FIPS), tuned to ~tens of ms per hash; never SHA-256 alone.
  bcrypt silently truncates at 72 bytes: enforce or pre-hash safely. Accept at least 64 characters. Minimum length 8 with MFA / 15 without (NIST 800-63B-4), no composition rules,
  no forced periodic rotation, check against breached-password lists, allow paste and managers.
- **MFA**: passkeys/WebAuthn (phishing-resistant) > TOTP > SMS. NIST 800-63B-4: AAL2 must offer a
  phishing-resistant option, synced passkeys qualify at AAL2, SMS/voice is a restricted
  authenticator. Recovery codes hashed like passwords; account recovery is as strong as the weakest path.
- **Login flows**: same response and timing for unknown user vs wrong password; rate limit per
  account and per IP; lock with backoff, not permanently.
- **Reset tokens**: random ≥ 128 bits, single use, short expiry (≤ 1 h), stored hashed,
  invalidate sessions after reset. Email links never contain the password.

## Sessions

- Browser apps: server-side session (or encrypted cookie) with `HttpOnly; Secure; SameSite=Lax`
  (Strict where workable), `__Host-` prefix. Regenerate the session ID on login and privilege change.
- Idle and absolute timeouts; server-side revocation on logout and password change.
- CSRF: SameSite plus a CSRF token (or require a custom header) for state-changing requests on cookie auth.
- Tokens in `localStorage` are readable by any XSS; prefer cookies for browser sessions.

## OAuth 2.0 / OpenID Connect

- Use **authorization code + PKCE** for every client type (SPA, mobile, server; RFC 9700: MUST for
  public clients, RECOMMENDED for confidential). The password grant MUST NOT be used and the implicit
  grant SHOULD NOT (RFC 9700 security BCP; both are omitted from the OAuth 2.1 draft): don't use either.
- Validate `state` (CSRF) and OIDC `nonce`; exact redirect URI matching (no wildcards).
- SPAs: backend-for-frontend (BFF) keeps tokens server-side when possible.
- Access tokens short-lived; refresh tokens rotated with reuse detection, or sender-constrained
  (DPoP RFC 9449, mTLS RFC 8705) for public clients.
- Clients talking to more than one authorization server: check the `iss` response parameter
  (RFC 9207) against mix-up attacks.
- Use a certified library (openid.net lists them); don't hand-roll the protocol.

## JWT validation (when you accept JWTs)

Pin the expected algorithm (reject `none` and alg switching such as RS256→HS256); verify
signature with keys from the issuer's JWKS (cache, handle rotation by `kid`); check `iss`,
`aud`, `exp`, `nbf`; small clock skew. JWTs can't be revoked before expiry: keep them short or
add a denylist. Check `typ` (e.g. `at+jwt`, RFC 9068) so an ID token or another service's token
is not accepted as an access token (RFC 8725). Don't put secrets in the payload (it is only encoded).

## Service-to-service

mTLS or workload identity (SPIFFE/SPIRE, cloud IAM roles, Kubernetes service account tokens
with audience) over long-lived shared API keys. API keys if needed: random, prefixed for
secret scanning, stored hashed, scoped, rotatable.

## Authorization

- Deny by default; check on the **server** for every request, at the object level
  ("can user U do action A on resource R?"), not just "is logged in" (IDOR/BOLA is the top API bug).
- Model: RBAC for coarse roles, ABAC for attribute rules, ReBAC (Zanzibar-style: OpenFGA, SpiceDB)
  for sharing and hierarchies. Centralize policy (one function/service, or OPA/Cedar), not
  ad-hoc `if` statements spread across handlers.
- Multi-tenant: tenant ID derived from the authenticated principal, never from the request body;
  enforce in queries (row-level security or a scoped repository).
- Test authorization: for each endpoint, a test that another user/tenant gets 403/404.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Credentials are hashed with a modern KDF, sessions/tokens have the flags, lifetimes, and
revocation above, OAuth uses code + PKCE with exact redirects, and every endpoint has a
server-side object-level check with a cross-user test.
