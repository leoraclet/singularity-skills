# Network Debugging: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Everything curl](https://everything.curl.dev/) — the official curl book; `-w` timing variables, `--resolve`, proxies.
- [OpenSSL docs](https://docs.openssl.org/) — `s_client`, `x509`, `verify` manual pages.
- [BIND 9 docs](https://bind9.readthedocs.io/) — `dig` and DNS behavior (TTLs, negative caching).
- [Wireshark docs and wiki](https://wiki.wireshark.org/) — display filters, TCP analysis flags.
- [tcpdump and libpcap](https://www.tcpdump.org/) — capture filter syntax and man pages.
- [MDN: HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) — status codes, headers, caching, CORS.
- [CA/Browser Forum ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/) — schedule cutting certificate lifetime to 200/100/47 days.
- [Let's Encrypt: OCSP service end of life](https://letsencrypt.org/2025/08/06/ocsp-service-has-reached-end-of-life/) — revocation via CRLs only since Aug 2025.
- [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110), RFC 8446 (TLS 1.3), RFC 1034/1035 (DNS) — the primary specifications.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Path loss and latency | [mtr](https://github.com/traviscross/mtr) | GPL-2; per-hop loss with `-rwzc` |
| Packet analysis | Wireshark / tcpdump | GPL-2 / BSD; decisive evidence |
| Public TLS check | [SSL Labs Server Test](https://www.ssllabs.com/ssltest/) | Free; chain, protocols, misconfigs |
| TLS check (local, internal hosts) | [testssl.sh](https://testssl.sh/) | GPL-2; scriptable, works on private networks |
| Certificate transparency lookup | [crt.sh](https://crt.sh/) | Free; which certs exist for a domain |
| DNSSEC and delegation | [DNSViz](https://dnsviz.net/) | Free; visual delegation and DNSSEC errors |
| ACME/Let's Encrypt issues | [Let's Debug](https://letsdebug.net/) | Free; why HTTP-01/DNS-01 validation fails |
| HTTP(S) interception for debugging | [mitmproxy](https://mitmproxy.org/) | MIT; inspect client traffic you control |
| Throughput | [iperf3](https://iperf.fr/) | BSD-3; bandwidth between two hosts |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Analyse packet captures you own | [Wireshark-MCP](https://github.com/bx33661/Wireshark-MCP) | Community, MIT; drives `tshark`; tools marked read vs write; authorized captures only |

No mature MCP server as of Nov 2026 for mtr, dig, testssl.sh or iperf3; run them via shell.

## Learning (books, courses, guides)
- [High Performance Browser Networking, Grigorik](https://hpbn.co/) — free; TCP, TLS, HTTP/2 performance.
- [Julia Evans zines](https://wizardzines.com/) (paid, some free) — DNS, HTTP, and networking tools explained.

## Communities / where experts answer
- [Server Fault](https://serverfault.com/) — DNS, load balancer, and TLS configuration.
- [Network Engineering Stack Exchange](https://networkengineering.stackexchange.com/) — routing, MTU, protocol behavior.
