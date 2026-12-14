---
name: network-debugging
description: Diagnosing network, DNS, TLS, and HTTP problems layer by layer with curl, dig, openssl, ss, tcpdump, and mtr — slow requests, connection refused or timeouts, certificate errors, random 502/504s behind load balancers, proxies, and MTU issues. Use when a service is unreachable, requests are slow or fail intermittently, DNS doesn't resolve as expected, TLS/certificate verification fails, or a load balancer returns 5xx. Also when something works from a laptop but times out from a container, VM, or server. Mots-clés FR — diagnostic réseau, dépannage réseau, résolution DNS, certificat expiré, erreur TLS, délai d'attente dépassé, connexion refusée, lenteur, erreur 502, répartiteur de charge, capture de paquets, proxy inverse, analyse de trafic, marche en local mais pas dans le conteneur, réseau Docker, timeout
license: MIT
---

# Network Debugging

Go in layer order: **DNS → TCP connect → TLS → HTTP**. Time each step first:

```bash
curl -so /dev/null -w 'dns %{time_namelookup} tcp %{time_connect} tls %{time_appconnect} ttfb %{time_starttransfer} total %{time_total} code %{http_code}\n' https://host/path
curl -v --resolve host:443:10.0.0.5 https://host/   # pin an IP but keep SNI/cert checks
```

Curling a bare IP breaks SNI and certificate validation; use `--resolve` (or `--connect-to
host:443:lb.internal:443`). Compare `curl -4` vs `curl -6` and `--http1.1`/`--http2`/`--http3`
to isolate an address-family or protocol-specific failure; `-w '%{remote_ip}'` shows which
backend IP answered.

## DNS

- `dig` bypasses `/etc/hosts` and nsswitch; **`getent hosts name`** shows what apps see;
  systemd-resolved: `resolvectl query name`.
- `dig +trace name` (delegation), `dig @1.1.1.1 name` (compare resolvers), check `AAAA` (broken
  IPv6 path → slow connects).
- DNSSEC: `SERVFAIL` from a validating resolver while `dig +cd name` (checking disabled)
  returns an answer = broken DNSSEC (expired RRSIG, DS at the parent not matching the DNSKEY).
  Check with `dig +dnssec` or DNSViz.
- Lower TTLs at least one old-TTL before a cutover; negative answers are cached (SOA minimum);
  no CNAME at the zone apex. Kubernetes `ndots:5` walks search domains first: use FQDNs with a
  trailing dot for external names.

## TCP

Error meaning: **connection refused** = nothing listening (or bound to 127.0.0.1, common inside
containers: check `ss -tlnp`) · **timeout** = packets dropped (firewall/security group/route)
· **reset mid-stream** = idle timeout or middlebox. Quick check: `nc -vz host port`. Path/loss:
`mtr -rwzc 100 host` (loss only at an intermediate hop that does not persist to the end is
ICMP rate limiting, not real loss).

Host-side exhaustion (intermittent timeouts under load, nothing wrong on the wire):
- `dmesg | grep conntrack` showing "table full, dropping packet" → raise
  `nf_conntrack_max` or stop tracking that traffic; `conntrack -S` for drops.
- Ephemeral port exhaustion to one destination: `ss -s`, `ss -tan state time-wait | wc -l`;
  fix with connection pooling/keep-alive, not by shrinking TIME_WAIT.
- Listen backlog overflow: `nstat -az TcpExtListenOverflows TcpExtListenDrops` rising.

## TLS

```bash
openssl s_client -connect host:443 -servername host -showcerts </dev/null
openssl x509 -noout -dates -subject -ext subjectAltName -in cert.pem
```

Without `-servername` you get the default cert. CN is ignored; the **SAN** must match.
Incomplete chain works in browsers (AIA fetching) but fails in curl/Go/Java/Python: serve
leaf + intermediates (not the root). Also check clock skew, expiry, and that cert and key match (compare `openssl x509 -noout
-pubkey -in cert.pem` with `openssl pkey -pubout -in key.pem`). Force a protocol with `-tls1_2` /
`-tls1_3` to test old clients.

- Public certificate lifetime is capped at **200 days since 15 Mar 2026**, 100 days from Mar
  2027, 47 days from Mar 2029 (CA/B Forum SC-081). Manual renewal will fail: automate with ACME
  and alert when less than a third of the lifetime remains.
- Let's Encrypt shut down OCSP in Aug 2025 (CRLs only): missing OCSP stapling with LE certs is
  expected; don't set OCSP Must-Staple.

## HTTP and load balancers

- Random **502s**: upstream keep-alive idle timeout must be **longer** than the LB's (AWS ALB
  60 s → app ~65 s). 502 = bad/closed upstream response; 504 = upstream timeout.
- Check proxy env vars (`HTTP_PROXY`/`http_proxy`/`NO_PROXY`): casing and CIDR support differ by tool.
- 503 from an LB usually means no healthy targets (check target health / readiness); nginx 499
  = the client gave up first (client timeout shorter than upstream latency).
- Small requests fine, large ones hang → PMTU blackhole: `tracepath host` finds the path MTU;
  `ping -M do -s 1472 host` (1500 − 28; IPv6: `ping -6 -M do -s 1452`). ICMP "fragmentation
  needed" / ICMPv6 "packet too big" must not be firewalled. Clamp MSS on VPNs/overlays.

## Packet capture (last resort, decisive)

`tcpdump -i any -nn -s0 -w cap.pcap host X and port 443` → open in Wireshark; look for SYN
retransmits (drops), RSTs (who sends them), TLS alerts, zero windows. Capture on **both** ends
at once: a SYN leaving the client but never reaching the server locates the drop between them.
Bound captures (`-c 10000` or `-G 60 -W 5`). In Kubernetes, attach a tools image with
`kubectl debug -it POD --image=nicolaka/netshoot --target=C`. Filters, statistics, TLS
decryption and tshark automation: `wireshark`.

Designing the network itself (addressing, VLANs, firewall, DNS, Wi-Fi, VPN): see `network-engineering`.
Smart home IoT VLANs and Matter/mDNS across segments: see `home-automation`.

Fixing proxy misconfigurations behind 502/504, redirect loops and broken WebSockets: see `web-servers-reverse-proxy`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The failing layer is identified with evidence (timing breakdown, error, or capture), the fix is
confirmed by re-running the same `curl -w` / `dig` / `openssl s_client` check from the affected
client's network (not only from your own host), and certificate expiry and renewal are
monitored if TLS was involved.
