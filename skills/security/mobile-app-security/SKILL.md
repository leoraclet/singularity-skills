---
name: mobile-app-security
description: Reviewing and testing Android and iOS apps for security in authorized engagements or your own code, using OWASP MASVS and MASTG — local data storage, network and certificate handling, platform interaction (intents, deep links, WebViews, exported components), authentication and session handling, cryptography, code tampering and reverse engineering resilience, and privacy. Use when reviewing mobile app source, assessing an APK or IPA you are authorized to test, configuring network security or keychain/keystore usage, or preparing an app for a security audit. Mots-clés FR — sécurité des applications mobiles, audit d'application Android, application iOS, test d'intrusion mobile, stockage local, certificate pinning, deep link, rétro-ingénierie, analyse de risques, durcissement, audit de sécurité
license: MIT
---

# Mobile App Security

Standard: **OWASP MASVS** (requirements) and **MASTG** (test procedures). Scope and
authorization first (`pentest-methodology`). The backend API is usually the real attack surface:
review it with `web-app-security-testing` and `secure-code-review`.

## 1. Core rule

The client is untrusted. Anything in the app (keys, endpoints, business rules, "premium" flags,
root checks) can be read and changed by its user. Authorization lives on the server.

## 2. Checks by MASVS area

| Area | Look for |
|---|---|
| **Storage** | Secrets/tokens in SharedPreferences, NSUserDefaults, plist, SQLite, logs, screenshots, backups (`android:allowBackup`), clipboard. Use Android Keystore / iOS Keychain with the right accessibility class |
| **Crypto** | Hardcoded keys, ECB, static IVs, custom crypto (`crypto-review`) |
| **Auth** | Tokens stored securely, refreshed and revoked server-side; biometrics bound to a Keystore/Keychain key, not a boolean check; OAuth via system browser + PKCE |
| **Network** | TLS everywhere; no `cleartextTrafficPermitted`, no NSAllowsArbitraryLoads without reason; no trust-all TrustManager or hostname verifier; pinning only with a rotation plan |
| **Platform** | Exported activities/services/receivers/providers (`android:exported`); `PendingIntent` without `FLAG_IMMUTABLE`; intent redirection; deep link / universal link parameters treated as untrusted; WebView `setJavaScriptEnabled` + `addJavascriptInterface` on untrusted content; file:// access |
| **Code** | Debuggable release builds, verbose logging, outdated SDKs/libraries, secrets in the binary (`strings`, decompiled resources) |
| **Resilience** | Root/jailbreak/tamper/debugger detection is defense in depth only, never a security boundary. Where integrity matters, verify Play Integrity API / App Attest verdicts **on the server** |
| **Privacy** | Data minimization, permissions justified, third-party SDK data flows, platform privacy manifests |

## 3. Tooling (free/open source)

- Static: **MobSF** (APK/IPA scan), **jadx** (Android decompile), apktool, Semgrep / mobsfscan rules,
  Android Lint security checks.
- Dynamic (authorized device or emulator): **Frida**/objection for runtime inspection,
  mitmproxy or OWASP ZAP / Burp as the HTTPS proxy, `adb shell` + `run-as` for app data on
  debuggable builds, drozer for Android IPC.
- Inventory: `aapt dump badging app.apk`, the merged AndroidManifest, iOS `Info.plist` and entitlements.

## 4. Process

1. Inventory: platforms, min OS, components, permissions, endpoints, third-party SDKs.
2. Static review against the table; then dynamic tests to confirm each candidate.
3. Every finding: MASVS v2 control ID (e.g. `MASVS-STORAGE-1`), the MASWE weakness ID and MASTG
   test ID used (MASVS v1 L1/L2 levels are replaced by MAS testing profiles), evidence (request, file, screenshot), impact on a real user,
   fix. Unconfirmed candidates are listed separately, not reported as findings.

For building and shipping the app itself (stack choice, store rules, privacy manifests), see `mobile-app-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every MASVS area in scope was checked, each finding has reproduction evidence and a MASVS
reference, and server-side controls for the app's API were reviewed or explicitly out of scope.
