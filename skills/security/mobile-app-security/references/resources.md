# Mobile App Security: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid). Dynamic testing only on apps and devices you are authorized to test.

## Official docs and standards
- [OWASP MASVS](https://mas.owasp.org/MASVS/) — security requirements by area (storage, crypto, auth, network, platform, code, resilience, privacy).
- [OWASP MASTG](https://mas.owasp.org/MASTG/) — test procedures, techniques, and tool guides per MASVS control.
- [Android security guidance](https://developer.android.com/privacy-and-security/security-tips) — exported components, network security config, Keystore.
- [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) — Keychain, data protection classes, app sandbox.
- [OWASP Mobile Top 10](https://owasp.org/www-project-mobile-top-10/) — risk categories for reports.
- [OWASP MASWE](https://mas.owasp.org/MASWE/) — mobile weakness enumeration linking MASVS controls to MASTG tests.
- [OWASP MASTG tests](https://mas.owasp.org/MASTG/tests/) — atomic test procedures per MASVS category.
- [Play Integrity API](https://developer.android.com/google/play/integrity) — server-verified Android app and device integrity verdicts.
- [Apple App Attest](https://developer.apple.com/documentation/devicecheck/establishing-your-app-s-integrity) — server-verified iOS app integrity.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Automated static/dynamic scan | [MobSF](https://github.com/MobSF/Mobile-Security-Framework-MobSF) | GPL-3.0; APK/IPA; triage its output manually |
| Android decompilation | [jadx](https://github.com/skylot/jadx) | Apache-2.0; Java/Kotlin source view |
| Android resource decode/rebuild | [Apktool](https://apktool.org/) | Apache-2.0; manifest and smali |
| Source-level rules | [mobsfscan](https://github.com/MobSF/mobsfscan) (LGPL-3.0), [Semgrep](https://semgrep.dev/docs/) | Android/iOS insecure patterns in CI |
| Runtime instrumentation | [Frida](https://frida.re/), [objection](https://github.com/sensepost/objection) | wxWindows / GPL-3.0; hooking, keychain/keystore inspection |
| HTTPS interception | [mitmproxy](https://mitmproxy.org/) (MIT), [ZAP](https://www.zaproxy.org/) (Apache-2.0), Burp Suite (Community free, Pro paid) | Test the backend API too |
| Android IPC testing | [drozer](https://github.com/ReversecLabs/drozer) | BSD-3; v3 (Python 3), now at ReversecLabs |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Android decompilation in JADX | [jadx-ai-mcp](https://github.com/zinja-coder/jadx-ai-mcp) | Community, Apache-2.0, ~3k stars; JADX plugin + MCP server; read-only code browsing |
| Decode and rebuild APKs | [apktool-mcp-server](https://github.com/zinja-coder/apktool-mcp-server) | Community, Apache-2.0; wraps Apktool |
| Source rules for Android/iOS | [Semgrep MCP](https://github.com/semgrep/semgrep/tree/develop/cli/src/semgrep/mcp) | Official (Semgrep), LGPL-2.1; built into the `semgrep` binary (`semgrep mcp`), the old semgrep/mcp repo is archived; stdio |

MobSF and Frida MCP servers are small or inactive as of Nov 2026; use the MobSF REST API and Frida CLI.

## Learning (books, courses, guides)
- [MAS crackmes](https://mas.owasp.org/crackmes/) — practice apps for reverse engineering and resilience checks.
- MASTG is the book: read its "General Concepts" and platform chapters before testing.

## Quick references and cheat sheets
- [MAS checklist](https://mas.owasp.org/checklists/) — per-control checklist for scoping and reporting.

## Communities / where experts answer
- [OWASP MAS GitHub discussions](https://github.com/OWASP/mastg/discussions) — test procedure questions.
