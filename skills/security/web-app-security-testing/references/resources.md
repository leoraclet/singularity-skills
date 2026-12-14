# Web Application Security Testing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid). Test only assets you are authorized to test.

Vulnerability-class sinks and false-positive traps: [secure-code-review vuln-classes](../../secure-code-review/references/vuln-classes.md) (not duplicated here).

## Official docs and standards
- [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/) — test cases by category with procedures.
- [OWASP API Security Top 10](https://owasp.org/API-Security/) — BOLA, broken function-level authz, mass assignment.
- [OWASP Top 10](https://owasp.org/Top10/) — risk categories for reports.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) — requirements to test against when the client asks for a standard.
- [PortSwigger Research](https://portswigger.net/research) — primary write-ups (single-packet race attacks, cache poisoning, request smuggling).
- [OWASP GraphQL Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html) — authz, batching, and query-cost controls to test.
- [PortSwigger: HTTP request smuggling](https://portswigger.net/web-security/request-smuggling) — free labs and safe detection techniques.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Intercepting proxy | Burp Suite (Community free; Pro paid, industry standard), [ZAP](https://www.zaproxy.org/) (Apache-2.0), [Caido](https://caido.io/) (free tier/paid) | Burp Repeater supports single-packet race tests |
| Cross-user authz replay | [Autorize](https://github.com/PortSwigger/autorize) | Burp extension; IDOR/BOLA with two accounts |
| SQL injection confirmation | [sqlmap](https://sqlmap.org/) | GPL-2.0; use with low risk/level and no dumping unless agreed |
| Content/parameter discovery | [ffuf](https://github.com/ffuf/ffuf) | MIT |
| Out-of-band (SSRF, blind) | [interactsh](https://github.com/projectdiscovery/interactsh) (MIT), Burp Collaborator (Pro) | Self-host interactsh to keep data in your control |
| JWT attacks | [jwt_tool](https://github.com/ticarpi/jwt_tool) | GPL-3.0; `alg:none`, key confusion, claim tampering; infrequent updates |
| Template checks | [Nuclei](https://github.com/projectdiscovery/nuclei) | MIT; leads only |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Burp proxy history, Repeater, scanner | [Burp Suite MCP Server](https://github.com/PortSwigger/mcp-server) | Official (PortSwigger), GPL-3.0; Burp extension, stdio proxy or HTTP; in-scope targets only, disable request-sending tools unless authorized |
| ZAP proxy and scans | [ZAP MCP Integration add-on](https://www.zaproxy.org/docs/desktop/addons/mcp-integration/) | Official (ZAP), Apache-2.0; alpha, set the MCP security key; active scans only within authorization |
| Logged-in flows, two-user authz checks | [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official (Microsoft), Apache-2.0; one browser profile per test account |

## Learning (books, courses, guides)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) — free labs for every class in the skill.
- [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) — deliberately vulnerable app for local practice.
- *Real-World Bug Hunting* (Yaworski; No Starch, 2019) — impact-focused case studies.

## Quick references and cheat sheets
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) — what correct defenses look like (for fix recommendations).
- [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings) — payloads per class; choose benign proofs.
- [HackTricks](https://book.hacktricks.wiki/) — bypass techniques per technology.

## Communities / where experts answer
- [r/bugbounty](https://www.reddit.com/r/bugbounty/) — bug bounty practice and triage norms.
- [Information Security Stack Exchange](https://security.stackexchange.com/) — testing questions.
