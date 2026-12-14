---
name: web-servers-reverse-proxy
description: Choosing and configuring web servers and reverse proxies — nginx, Caddy, Traefik, HAProxy, Apache httpd; TLS with ACME and Let's Encrypt (shorter certificate lifetimes, ARI renewal, OCSP ended), HTTP/2 and HTTP/3, security headers, rate limiting, caching and compression, WebSocket and SSE proxying, load balancing and health checks, static files, access logs, real client IP behind proxies and CDNs, common misconfigurations (proxy_pass trailing slash, Host header, X-Forwarded-For trust), Docker Compose setups and Cloudflare Tunnel. Use when putting a proxy in front of an app, setting up HTTPS certificates, writing or reviewing an nginx, Caddyfile, Traefik or HAProxy config, debugging 502/504 errors, redirect loops or broken WebSockets, or exposing self-hosted services. Mots-clés FR — serveur web, proxy inverse, reverse proxy, nginx, Caddy, Traefik, certificat SSL, HTTPS, Let's Encrypt, répartition de charge, load balancer, en-têtes de sécurité, limitation de débit, auto-hébergement
license: MIT
---

# Web Servers and Reverse Proxies

Versions as of Nov 2026 (verify current): nginx 1.30 stable / 1.31 mainline, Caddy 2.11,
Traefik 3.7, HAProxy 3.4 LTS, Apache httpd 2.4. Kubernetes ingress choices (ingress-nginx
retired, Gateway API): `containers-kubernetes`. Layer-by-layer debugging with curl/openssl:
`network-debugging`. Home network exposure and VPN: `network-engineering`.

## 1. Choose

| Server | Pick when | Watch |
|---|---|---|
| **Caddy** | Small/medium sites, self-hosting, want automatic HTTPS with near-zero config | Plugins need a custom build (`xcaddy`); fewer tuning knobs |
| **nginx** | Default general purpose: static files, reverse proxy, high traffic, huge doc base | No auto-HTTPS without the ACME module or certbot; config traps (section 7) |
| **Traefik** | Docker/Kubernetes with dynamic discovery by labels, many services changing often | Docker socket access is root-equivalent; label sprawl |
| **HAProxy** | Pure load balancing (L4/L7), advanced health checks, stick tables for rate limiting, highest observability | Not a static file server; ACME integration is newer (check your version) |
| **Apache httpd** | Legacy apps, `.htaccess` shared hosting, mod_php | Use event MPM + PHP-FPM; prefer others for new builds |
| **Managed edge** (Cloudflare, cloud LB) | DDoS, global CDN, WAF in front of any of the above | Origin must still be locked down |

Rule: Caddy for "just give me HTTPS for these services"; nginx when you need tuning or serve
lots of static content; Traefik when containers come and go; HAProxy when balancing is the job.

## 2. TLS and certificates

- ACME everywhere: Caddy and Traefik built in; nginx `ngx_http_acme_module` (dynamic module,
  since 1.29/1.30 packages) or certbot/lego/acme.sh; HAProxy via acme.sh or its newer ACME
  support. Use DNS-01 for wildcards or hosts not reachable on port 80.
- **Lifetimes are shrinking** (CA/Browser Forum: 200 days max since 15 Mar 2026, 100 in 2027,
  47 in 2029). Let's Encrypt plans 64-day certs from Feb 2027 and 45-day from Feb 2028, and
  offers opt-in 6-day short-lived certs via ACME profiles. Never hardcode "renew every 60 days":
  use a client that supports **ARI** (renewal info) or renews at ~1/3 lifetime remaining, and
  alert on certs expiring in < 14 days.
- **OCSP is gone at Let's Encrypt** (responders shut down Aug 2025): remove `ssl_stapling` /
  must-staple config for LE certs; revocation relies on CRLs and short lifetimes.
- Protocols: TLS 1.2 + 1.3 only; Mozilla "intermediate" profile (ssl-config.mozilla.org).
  HSTS after HTTPS works everywhere: `max-age=31536000; includeSubDomains`; add `preload` only
  when every subdomain is HTTPS forever.
- Let's Encrypt rate limits exist (per registered domain per week): use staging while testing.
- Keep private keys `0600`, owned by the server user; Caddy/Traefik store them in their data
  volume: persist and back up that volume or you re-issue on every restart.

## 3. Protocols

- HTTP/2 on by default in Caddy/Traefik; nginx `http2 on;` (1.25.1+). HTTP/3 (QUIC) needs
  **UDP 443 open** in firewall and Docker port mapping (`443:443/udp`) plus `Alt-Svc`; Caddy
  enables it by default, nginx with `listen 443 quic reuseport;` and `add_header Alt-Svc`.
- Upstream (proxy to app) is HTTP/1.1 keepalive or h2c/gRPC. nginx 1.30 proxies with HTTP/1.1
  and upstream keepalive by default; on older nginx set `proxy_http_version 1.1;` and
  `proxy_set_header Connection "";` plus `keepalive N;` in the upstream.

## 4. Headers and security

Set on HTML responses (adjust CSP per app):

| Header | Value |
|---|---|
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` |
| `Content-Security-Policy` | Start with `Content-Security-Policy-Report-Only`, then enforce; `frame-ancestors 'self'` replaces X-Frame-Options |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | Disable unused features (`camera=(), geolocation=()`) |

Also: hide version (`server_tokens off;`), drop `X-Powered-By` from upstream, default server
block that returns 444/close for unknown Host names, deny dotfiles (`/.git`, `/.env`), limit
methods if the app does. `X-XSS-Protection` is obsolete: do not add. Test with
securityheaders.com / Mozilla Observatory.

## 5. Real client IP and forwarded headers

- The proxy sets `X-Forwarded-For`, `X-Forwarded-Proto`, `X-Forwarded-Host` (or `Forwarded`).
- The app or next hop must **trust only known proxy IPs**: nginx `set_real_ip_from <CIDR>;
  real_ip_header X-Forwarded-For; real_ip_recursive on;`; Traefik `forwardedHeaders.trustedIPs`;
  frameworks' trusted-proxy settings. Trusting the header from anyone lets clients spoof IPs,
  bypass rate limits and poison logs.
- Behind Cloudflare: trust Cloudflare's published IP ranges only and use
  `CF-Connecting-IP`; better, block direct origin access (firewall allowlist or Tunnel).
- Pass the original Host (`proxy_set_header Host $host;`) unless the upstream needs its own
  name (S3, SaaS); wrong Host causes redirect loops and wrong absolute URLs.
- App generates `http://` links or loops on redirect → it does not see `X-Forwarded-Proto: https`.

## 6. Performance

- **Compression**: gzip or Brotli/zstd for text types only (HTML, CSS, JS, JSON, SVG); never for
  already-compressed images/video/zip; precompress static assets at build (`gzip_static`,
  Caddy `precompressed`).
- **Static files**: serve directly from the proxy with `sendfile`, long `Cache-Control:
  public, max-age=31536000, immutable` for hashed filenames, short or `no-cache` for HTML.
- **Proxy cache** (nginx `proxy_cache`, Varnish, CDN): cache only what is safe; key on
  host + URI (+ relevant headers); never cache responses with `Set-Cookie` or `Authorization`
  unless intended; use `proxy_cache_use_stale` and `proxy_cache_lock` against stampedes.
- **Buffers and limits**: `client_max_body_size` (nginx default 1 MB: uploads fail with 413);
  timeouts per route (long for uploads/reports, short elsewhere).
- Workers: `worker_processes auto;` and `worker_connections` ≥ expected concurrent connections
  × 2 when proxying; raise `ulimit -n`.

## 7. Common misconfigurations

| Symptom | Cause | Fix |
|---|---|---|
| Paths doubled or missing (`/api/api/x`) | nginx `proxy_pass` with vs without URI part: `proxy_pass http://up/;` replaces the matched location prefix, `proxy_pass http://up;` keeps it | Pick deliberately; match trailing slashes on `location` and `proxy_pass` |
| Headers vanish in one location | nginx `add_header` in a child block drops all inherited ones | Repeat headers or use an include snippet in each block |
| `502 Bad Gateway` | Upstream down, wrong port, container name not resolvable, upstream closed keepalive | Check upstream from the proxy host/container (`curl` from inside) |
| `504 Gateway Timeout` | Slow upstream | Raise `proxy_read_timeout` for that route, or fix the app |
| Redirect loop with HTTPS | App does not see `X-Forwarded-Proto`, or CDN "Flexible SSL" to HTTP origin | Forward proto; use Full (strict) TLS to origin |
| WebSocket drops after 60 s / never upgrades | Missing `Upgrade`/`Connection` headers or idle timeout | See snippet; raise read timeout; ping frames |
| SSE / streaming arrives in one chunk | Proxy buffering | `proxy_buffering off;` or `X-Accel-Buffering: no` for that route |
| Container restart breaks nginx | nginx resolves upstream names only at start | `resolver 127.0.0.11 valid=10s;` with a variable in `proxy_pass`, or `upstream` with `resolve` (1.27.3+) |
| `if` inside `location` misbehaves | nginx `if` is a rewrite-module directive | Use `map`, `try_files`, separate locations |
| Open proxy or path traversal via alias | `alias` without trailing slash pairing | `location /static/ { alias /srv/static/; }` both with slash |

## 8. Rate limiting and abuse

- nginx: `limit_req_zone $binary_remote_addr zone=api:10m rate=10r/s;` then
  `limit_req zone=api burst=20 nodelay;` on the routes; `limit_conn` for connections; return
  429. Use the real client IP (section 5) as key, else you rate-limit your CDN.
- HAProxy stick tables; Traefik `rateLimit` middleware; Caddy via plugin.
- Stricter limits on login, password reset, search, and expensive endpoints. App-level abuse
  logic: `authentication-authorization`. Fail2ban or CrowdSec on access logs for scanners.

## 9. Load balancing and health checks

- Algorithms: round robin default; least connections for uneven request cost; consistent
  hash (`hash $request_uri consistent`) for cache affinity; sticky sessions only if the app
  cannot share session state (prefer shared sessions).
- Passive checks (nginx OSS: `max_fails`, `fail_timeout`); active checks in HAProxy, Traefik,
  Caddy (`health_uri`), nginx Plus. Health endpoint checks dependencies lightly and fast.
- Graceful deploys: drain (HAProxy `set server ... state drain`, remove from upstream, reload);
  `nginx -s reload` and Caddy/Traefik reload configs without dropping connections.
- Retries only for idempotent requests (`proxy_next_upstream` default excludes non-idempotent
  methods: keep it so).

## 10. Logs

- JSON access logs with: time, client IP (real), host, method, path, status, bytes,
  request time, upstream time, upstream address, request ID (`$request_id` → pass upstream as
  `X-Request-ID`), user agent. Do not log query strings with tokens, or `Authorization`/cookies.
- Rotate (logrotate or container stdout); ship to your log stack:
  `observability-incident-response`. IP addresses are personal data under GDPR: set retention
  (`gdpr-compliance`).

## 11. Docker Compose and tunnels

- One proxy container owns 80/443 (and 443/udp); apps join a shared network and expose no
  host ports. Persist cert/data volumes.
- Traefik/caddy-docker-proxy read the Docker socket: mount it read-only through a socket proxy
  (e.g. `tecnativa/docker-socket-proxy` or `wollomatic/socket-proxy`) allowing only `GET`
  containers/networks.
- Cloudflare Tunnel (`cloudflared`): outbound-only connection, no open inbound ports, origin
  IP hidden; route hostnames to the local proxy or services; add Cloudflare Access for admin
  UIs. Alternatives without a third-party edge: WireGuard/Tailscale (`network-engineering`).
- Config snippets (nginx site, WebSocket map, Caddyfile, Traefik compose labels, HAProxy
  backend): [references/config-snippets.md](references/config-snippets.md).

## Verification

1. Config test before reload: `nginx -t`, `caddy validate`, `haproxy -c -f`, `apachectl configtest`.
2. `curl -sSI https://host/` (headers, HSTS, cache), `curl -sSI --http3 https://host/`
   (if built with HTTP/3), `openssl s_client -connect host:443 -servername host` (chain).
3. testssl.sh or SSL Labs: grade A, no TLS 1.0/1.1; check renewal with a dry run
   (`certbot renew --dry-run`, staging ACME).
4. WebSocket and upload tests through the proxy; check the app logs show the real client IP.
5. Spoof test: send `X-Forwarded-For: 1.2.3.4` from outside; the app must not log 1.2.3.4.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Config passes the server's syntax check; HTTPS is automatic with ARI or 1/3-lifetime renewal
and expiry alerting; no OCSP stapling left for LE certs; TLS and security headers grade well;
real client IP is taken only from trusted proxies; WebSockets, uploads and streaming work
through the proxy; only the proxy exposes host ports; logs are structured without secrets;
and a reload or upstream restart drops no traffic.
