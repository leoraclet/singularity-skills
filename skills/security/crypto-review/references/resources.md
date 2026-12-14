# Applied Cryptography Review: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [NIST CSRC publications](https://csrc.nist.gov/publications) — SP 800-38D (GCM), SP 800-57 (key management), SP 800-90A/B (RNG), SP 800-132 (PBKDF).
- [NIST Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography) — FIPS 203 (ML-KEM), 204 (ML-DSA), 205 (SLH-DSA) status and migration.
- [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) — known-answer test vectors for approved algorithms.
- RFCs at [rfc-editor.org](https://www.rfc-editor.org/): 8446 (TLS 1.3), 8439 (ChaCha20-Poly1305), 5869 (HKDF), 9106 (Argon2), 8032 (EdDSA), 6979 (deterministic ECDSA).
- [IRTF CFRG](https://datatracker.ietf.org/rg/cfrg/about/) — where new primitives and constructions (hybrid KEMs, AEGIS) are standardized.
- [Mozilla Server Side TLS](https://wiki.mozilla.org/Security/Server_Side_TLS) — maintained TLS profiles (modern/intermediate).
- [NIST IR 8547 Transition to PQC Standards](https://csrc.nist.gov/pubs/ir/8547/final) — deprecation and disallow timeline for RSA/ECC.
- [FIPS 203 ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [FIPS 204 ML-DSA](https://csrc.nist.gov/pubs/fips/204/final), [FIPS 205 SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final) — post-quantum KEM and signature standards.
- [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) — stateful hash-based signatures (LMS, XMSS) for firmware signing.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| High-level crypto API (C and bindings) | [libsodium](https://doc.libsodium.org/) | ISC; hard-to-misuse AEAD, signatures, password hashing |
| Misuse-resistant API (Java/Go/C++/Python) | [Tink](https://developers.google.com/tink) | Apache-2.0; keysets, rotation, KMS integration |
| Python crypto | [pyca/cryptography](https://cryptography.io/) | Apache-2.0/BSD; use the recipes layer where possible |
| Edge-case test vectors | [Project Wycheproof](https://github.com/C2SP/wycheproof) | Apache-2.0; now maintained under C2SP |
| TLS config generation | [Mozilla SSL Configuration Generator](https://ssl-config.mozilla.org/) | Free; server configs per profile |
| TLS endpoint testing | [testssl.sh](https://testssl.sh/) (GPL-2.0), [SSL Labs](https://www.ssllabs.com/ssltest/) (free web) | Protocols, ciphers, certificate chain |
| Crypto misuse in code | [Semgrep](https://semgrep.dev/docs/) / [CodeQL](https://codeql.github.com/) | Lead generators for weak algorithms, `verify=False`, static IVs |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Crypto misuse rules (Semgrep) | [Semgrep MCP](https://github.com/semgrep/semgrep/tree/develop/cli/src/semgrep/mcp) | Official (Semgrep), LGPL-2.1; built into the `semgrep` binary (`semgrep mcp`), the old semgrep/mcp repo is archived; stdio |
| CodeQL crypto alerts, leaked keys | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; `--toolsets code_security,dependabot,secret_protection --read-only`; remote or local |

No mature MCP server as of Nov 2026 for TLS testing or test vectors; run testssl.sh and Wycheproof via shell.

## Learning (books, courses, guides)
- *Serious Cryptography, 2nd ed.* (Aumasson, No Starch, 2024) — practical primitives and failure modes.
- *Real-World Cryptography* (Wong, Manning, 2021) — protocols, TLS, and modern constructions.
- [A Graduate Course in Applied Cryptography](https://toc.cryptobook.us/) (Boneh, Shoup) — free rigorous reference.
- [Cryptopals challenges](https://cryptopals.com/) — learn misuse by breaking it (padding oracles, CBC, nonce reuse).

## Quick references and cheat sheets
- [OWASP Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html) — algorithm and key management choices.
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) — current Argon2id/scrypt/bcrypt/PBKDF2 parameters.
- [keylength.com](https://www.keylength.com/) — key size recommendations compared across NIST, ANSSI, BSI.

## Communities / where experts answer
- [Cryptography Stack Exchange](https://crypto.stackexchange.com/) — construction and misuse questions.
