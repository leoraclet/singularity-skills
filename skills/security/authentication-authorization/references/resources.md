# Authentication and Authorization: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) — verification requirements for authn, session management, and authz (v5.0).
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) — password length, breached-password checks, MFA assurance levels.
- [RFC 9700: OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700) — current OAuth threat mitigations (PKCE MUST for public clients §2.1.1; implicit grant SHOULD NOT §2.1.2; password grant MUST NOT §2.4).
- [OAuth 2.1](https://oauth.net/2.1/) — consolidated OAuth draft; what is removed and why.
- [OAuth for Browser-Based Apps (IETF draft)](https://datatracker.ietf.org/doc/draft-ietf-oauth-browser-based-apps/) — SPA patterns, including backend-for-frontend.
- [OpenID Connect specifications](https://openid.net/developers/specs/) — Core, Discovery, session/logout specs.
- [RFC 8725: JWT Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725) — algorithm pinning, audience/issuer checks.
- [W3C WebAuthn Level 3](https://www.w3.org/TR/webauthn-3/) — passkey/WebAuthn protocol reference.
- [passkeys.dev](https://passkeys.dev/) — implementer guidance and platform support for passkeys.
- [RFC 9449 OAuth DPoP](https://www.rfc-editor.org/rfc/rfc9449) — sender-constrained access and refresh tokens for public clients.
- [RFC 9207 OAuth Authorization Server Issuer Identification](https://www.rfc-editor.org/rfc/rfc9207) — `iss` parameter against mix-up attacks.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Self-hosted IdP | [Keycloak](https://www.keycloak.org/) | Apache-2.0; CNCF; OIDC/SAML, MFA, passkeys |
| Self-hosted IdP | [Authentik](https://goauthentik.io/), [Zitadel](https://zitadel.com/), [Ory](https://www.ory.sh/) | Open source cores (check each edition's license); Ory is API-first |
| Pick an OIDC library | [OpenID certified implementations](https://openid.net/developers/certified-openid-connect-implementations/) | Certified client/server libraries per language |
| Breached-password check | [Pwned Passwords API](https://haveibeenpwned.com/API/v3) | Free k-anonymity range API for the password endpoint |
| ReBAC (Zanzibar-style) | [OpenFGA](https://openfga.dev/), [SpiceDB](https://authzed.com/spicedb) | Apache-2.0; sharing and hierarchies |
| Policy engine | [Open Policy Agent](https://www.openpolicyagent.org/), [Cedar](https://www.cedarpolicy.com/) | Apache-2.0; centralize authz decisions |
| Workload identity | [SPIFFE/SPIRE](https://spiffe.io/) | Apache-2.0; mTLS identities for services |
| Authz testing | [Autorize](https://github.com/PortSwigger/autorize) (Burp extension) | Replays requests as a second user to find IDOR/BOLA |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Authz replay (with Autorize) | [Burp Suite MCP Server](https://github.com/PortSwigger/mcp-server) | Official (PortSwigger), GPL-3.0; Burp extension, stdio proxy or HTTP; in-scope targets only, disable request-sending tools unless authorized |

No mature MCP server as of Nov 2026 for Keycloak, OpenFGA or OPA (community Keycloak servers are small or unlicensed); use `kcadm.sh`, `fga`, `opa eval`.

## Learning (books, courses, guides)
- [PortSwigger Web Security Academy: authentication, OAuth, JWT](https://portswigger.net/web-security) — free labs showing how these flows break.
- [OWASP API Security Top 10](https://owasp.org/API-Security/) — why BOLA/object-level authz is the top API risk.
- [Zanzibar paper (Google)](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/) — the model behind ReBAC systems.
- *OAuth 2 in Action* (Richer, Sanso; Manning) — protocol internals and attacks; pair with RFC 9700 for current guidance.

## Quick references and cheat sheets
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — Authentication, Password Storage, Session Management, Forgot Password, MFA, Authorization, JWT cheat sheets.
- [OAuth 2.0 Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html) — client and server checklist.

## Communities / where experts answer
- [Information Security Stack Exchange](https://security.stackexchange.com/) — design questions on auth schemes.
- [IETF OAuth WG](https://datatracker.ietf.org/wg/oauth/about/) — drafts and mailing list for protocol-level questions.
