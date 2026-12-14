# Reverse proxy config snippets

Starting points to adapt; check directive names against your server version's docs.

## Contents
- nginx reverse proxy site with WebSockets
- nginx real IP behind a trusted proxy or CDN
- Caddyfile
- Traefik with Docker Compose
- HAProxy backend with health checks

## nginx reverse proxy site with WebSockets

```nginx
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}

upstream app {
    server app:8080;
    keepalive 32;
}

server {
    listen 80;
    server_name example.org;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl;
    listen 443 quic reuseport;
    http2 on;
    server_name example.org;

    ssl_certificate     /etc/ssl/example.org/fullchain.pem;
    ssl_certificate_key /etc/ssl/example.org/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;

    add_header Alt-Svc 'h3=":443"; ma=86400' always;
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options nosniff always;
    add_header Referrer-Policy strict-origin-when-cross-origin always;
    server_tokens off;
    client_max_body_size 20m;

    location /static/ {
        alias /srv/static/;
        expires 1y;
        add_header Cache-Control "public, immutable" always;
    }

    location /ws/ {
        proxy_pass http://app;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;
        proxy_set_header Host $host;
        proxy_read_timeout 1h;
    }

    location / {
        proxy_pass http://app;
        proxy_http_version 1.1;          # default from nginx 1.30
        proxy_set_header Connection "";  # upstream keepalive (older nginx)
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Request-ID $request_id;
    }
}
```

Note: `add_header` in `location /static/` drops the server-level headers there; repeat them
or move them to an included snippet.

## nginx real IP behind a trusted proxy or CDN

```nginx
# Only the proxy/CDN ranges you control or publish; keep the list current.
set_real_ip_from 10.0.0.0/8;
real_ip_header X-Forwarded-For;
real_ip_recursive on;
```

## Caddyfile

```caddyfile
{
    email ops@example.org
}

example.org {
    encode zstd gzip
    header {
        Strict-Transport-Security "max-age=31536000; includeSubDomains"
        X-Content-Type-Options nosniff
        Referrer-Policy strict-origin-when-cross-origin
        -Server
    }
    handle_path /static/* {
        root * /srv/static
        file_server
    }
    reverse_proxy app:8080 {
        health_uri /healthz
        trusted_proxies private_ranges
    }
}
```

Caddy issues and renews certificates, enables HTTP/3 and proxies WebSockets without extra
config. Persist `/data` and `/config`.

## Traefik with Docker Compose

```yaml
services:
  socket-proxy:
    image: tecnativa/docker-socket-proxy   # pin a version tag
    environment: { CONTAINERS: 1 }
    volumes: ["/var/run/docker.sock:/var/run/docker.sock:ro"]
    networks: [socket]

  traefik:
    image: traefik:v3.7                    # pin current
    command:
      - --providers.docker.endpoint=tcp://socket-proxy:2375
      - --providers.docker.exposedbydefault=false
      - --entrypoints.web.address=:80
      - --entrypoints.web.http.redirections.entrypoint.to=websecure
      - --entrypoints.websecure.address=:443
      - --entrypoints.websecure.http3
      - --certificatesresolvers.le.acme.email=ops@example.org
      - --certificatesresolvers.le.acme.storage=/letsencrypt/acme.json
      - --certificatesresolvers.le.acme.tlschallenge=true
    ports: ["80:80", "443:443", "443:443/udp"]
    volumes: ["./letsencrypt:/letsencrypt"]
    networks: [socket, web]

  app:
    image: example/app:1.2.3
    labels:
      - traefik.enable=true
      - traefik.http.routers.app.rule=Host(`example.org`)
      - traefik.http.routers.app.entrypoints=websecure
      - traefik.http.routers.app.tls.certresolver=le
      - traefik.http.services.app.loadbalancer.server.port=8080
    networks: [web]

networks:
  socket: { internal: true }
  web: {}
```

## HAProxy backend with health checks

```haproxy
frontend fe_https
    bind :443 ssl crt /etc/haproxy/certs/ alpn h2,http/1.1
    http-request set-header X-Forwarded-Proto https
    option forwardfor
    default_backend be_app

backend be_app
    balance leastconn
    option httpchk
    http-check send meth GET uri /healthz
    http-check expect status 200
    server app1 10.0.1.11:8080 check inter 2s fall 3 rise 2
    server app2 10.0.1.12:8080 check inter 2s fall 3 rise 2
```
