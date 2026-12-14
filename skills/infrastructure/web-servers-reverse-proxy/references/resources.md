# Web Servers and Reverse Proxies: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [nginx documentation](https://nginx.org/en/docs/) — directive reference; [ngx_http_acme_module](https://nginx.org/en/docs/http/ngx_http_acme_module.html) for native ACME.
- [nginx CHANGES](https://nginx.org/en/CHANGES) — per-version changes (1.30 proxy HTTP/1.1 and keepalive defaults).
- [Caddy documentation](https://caddyserver.com/docs/) — Caddyfile, automatic HTTPS, reverse_proxy.
- [Traefik documentation](https://doc.traefik.io/traefik/) — providers, routers, middlewares; [release support table](https://doc.traefik.io/traefik/deprecation/releases/).
- [HAProxy documentation](https://docs.haproxy.org/) — configuration manual per version.
- [Apache HTTP Server 2.4 docs](https://httpd.apache.org/docs/2.4/) — mod_proxy, MPMs.
- [Let's Encrypt certificate lifetimes](https://letsencrypt.org/docs/cert-lifetimes/) — 64-day and 45-day schedule, short-lived certs.
- [Let's Encrypt: OCSP service end of life](https://letsencrypt.org/2025/08/06/ocsp-service-has-reached-end-of-life/) — why stapling config should go.
- [Let's Encrypt rate limits](https://letsencrypt.org/docs/rate-limits/) — limits and staging environment.
- [RFC 9773 ACME Renewal Information (ARI)](https://www.rfc-editor.org/rfc/rfc9773) — CA-directed renewal timing.
- [OWASP HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) — which security headers to set or drop.
- [Cloudflare Tunnel docs](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/) — cloudflared setup and routing.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Automatic-HTTPS web server | [Caddy](https://github.com/caddyserver/caddy) | Apache-2.0 |
| Dynamic proxy for containers | [Traefik](https://github.com/traefik/traefik) | MIT |
| Native ACME for nginx | [nginx-acme](https://github.com/nginx/nginx-acme) | Apache-2.0; dynamic module |
| ACME clients | [lego](https://github.com/go-acme/lego), [acme.sh](https://github.com/acmesh-official/acme.sh), [Certbot](https://github.com/certbot/certbot) | MIT; GPL-3.0; Apache-2.0 |
| TLS configuration generator | [Mozilla SSL Config Generator](https://ssl-config.mozilla.org/) | Web tool (repo archived 2026; profiles still useful, check dates) |
| TLS scan from CLI | [testssl.sh](https://github.com/testssl/testssl.sh) | GPL-2.0 |
| Restricted Docker socket | [docker-socket-proxy](https://github.com/Tecnativa/docker-socket-proxy), [socket-proxy](https://github.com/wollomatic/socket-proxy) | Apache-2.0; MIT |
| Caddy configured by Docker labels | [caddy-docker-proxy](https://github.com/lucaslorentz/caddy-docker-proxy) | MIT |
| Tunnel without inbound ports | [cloudflared](https://github.com/cloudflare/cloudflared) | Apache-2.0; Cloudflare account (free tier) |
| Block scanners from logs | [CrowdSec](https://github.com/crowdsecurity/crowdsec) | MIT; bouncers for nginx, Traefik, Caddy, HAProxy |
| Access log analysis | [GoAccess](https://github.com/allinurl/goaccess) | MIT; terminal or HTML reports |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Cloudflare DNS, Workers, observability, Zero Trust | [Cloudflare MCP servers](https://github.com/cloudflare/mcp-server-cloudflare) | Official (Cloudflare), Apache-2.0; remote OAuth; scope tokens per zone |

No mature official MCP server for nginx, Caddy, Traefik or HAProxy as of Nov 2026: edit config files, run the config test, reload.

## Learning (books, courses, guides)
- [NGINX Admin Guide](https://docs.nginx.com/nginx/admin-guide/) — official guide; read the reverse proxy, load balancing and security sections.
- [Mozilla Server Side TLS guidelines](https://wiki.mozilla.org/Security/Server_Side_TLS) — rationale for the TLS profiles.
- [Caddy community wiki](https://caddy.community/c/wiki/13) — recipes for common setups.

## Quick references and cheat sheets
- [SSL Labs server test](https://www.ssllabs.com/ssltest/) — TLS grade and chain check.
- [securityheaders.com](https://securityheaders.com/) — header grading.
- [Mozilla HTTP Observatory](https://developer.mozilla.org/en-US/observatory) — headers, CSP, cookies scan.

## Communities / where experts answer
- [Caddy community forum](https://caddy.community/) — maintainers answer.
- [Traefik community forum](https://community.traefik.io/) — Traefik Labs and users.
- [Let's Encrypt community](https://community.letsencrypt.org/) — ACME and certificate issues.
- [r/selfhosted](https://www.reddit.com/r/selfhosted/) — homelab reverse proxy setups (verify advice).
