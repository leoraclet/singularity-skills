---
name: network-engineering
description: Designing and building small-to-medium business and homelab networks — IPv4/IPv6 addressing and subnetting, VLAN segmentation, routing and NAT, firewalls (OPNsense, pfSense), DNS (split horizon, Pi-hole, AdGuard Home), DHCP, Wi-Fi design, VPN (WireGuard, Tailscale), switching (STP, LACP), monitoring, and self-hosting behind a reverse proxy. Use when planning a home, homelab, or small-office network, splitting IoT or guest devices into VLANs, choosing a firewall or router, setting up DNS or ad blocking, fixing Wi-Fi coverage, exposing self-hosted services safely, or building remote access with WireGuard or Tailscale. Also when devices like Chromecast are no longer detected across VLANs or guest Wi-Fi (mDNS). Mots-clés FR — architecture réseau, réseau local, adressage IP, découpage en sous-réseaux, VLAN, pare-feu, routage, Wi-Fi, VPN, box et routeur, serveur DNS, DHCP, auto-hébergement, accès à distance, segmentation, homelab, appareil non détecté, wifi invité, découverte mDNS
license: MIT
---

# Network Engineering (SMB and homelab)

Diagnosing a broken network (dig, curl, mtr, tcpdump): `network-debugging` and `wireshark`.
Host hardening: `system-hardening`. VMs and hypervisors: `virtual-machines`. Containers:
`containers-kubernetes`. Backups of configs: `backup-disaster-recovery`.

## Workflow

1. **Inventory and requirements**: devices per class (trusted, servers, IoT, cameras, guests,
   management), what must talk to what, WAN type (FTTH ONT, ISP box, CGNAT or public IPv4,
   IPv6 prefix size), budget, and who maintains it after you.
2. **Address plan** (below) and VLAN table written down before touching hardware.
3. **Policy matrix**: rows = source zone, columns = destination zone, cells = allowed
   services. Default deny between zones; allow by exception.
4. Build in order: firewall/router → switch trunks → APs → DHCP/DNS → inter-VLAN rules →
   VPN → services. Keep an out-of-band path (a management port or console) before changing
   VLANs on the uplink you are connected through.
5. **Verify** from each zone (tests in Done when), then document and back up configs.

## Addressing

- IPv4: RFC 1918 only, but avoid `192.168.0.0/24` and `192.168.1.0/24` (collide with every
  hotel and ISP box, breaking VPN routes) and `10.0.0.0/24`. Pick something like
  `10.42.0.0/16` and carve `/24` per VLAN: third octet = VLAN ID (`10.42.20.0/24` = VLAN 20).
  Never use `100.64.0.0/10` (CGNAT; Tailscale uses it) or `172.17.0.0/16` (Docker default).
- Reserve per subnet: `.1` gateway, `.2-.49` static/infra, `.50-.249` DHCP pool, document it.
- IPv6: get a delegated prefix from the ISP (DHCPv6-PD; many give `/56`, some `/60` or `/48`,
  check yours; some French ISP boxes need the box in bridge mode or a specific setting to
  delegate). One **`/64` per VLAN**, always (SLAAC needs it). Use SLAAC + RDNSS for clients;
  stateful DHCPv6 only where you need address control (Android does not take DHCPv6 addresses). ULA
  (`fd00::/8`, random 40-bit global ID) only for stable internal addressing beside the GUA,
  not instead of it. Dynamic prefixes change: refer to hosts by DNS, and use
  interface-identifier-based firewall rules or dynamic aliases.
- No NAT for IPv6; the firewall's stateful default deny inbound replaces it. Allow ICMPv6
  (neighbor discovery, packet-too-big) or IPv6 breaks.

## VLAN segmentation

| VLAN | Zone | Typical policy |
|---|---|---|
| 10 | Management (switches, APs, hypervisor UIs) | Reachable only from admin devices/VPN |
| 20 | Trusted clients | Out to internet, to servers on listed ports |
| 30 | Servers / homelab | Inbound only via reverse proxy or listed ports |
| 40 | IoT / smart home | Internet only if needed; no access to other zones; controller in trusted or servers zone initiates |
| 50 | Cameras / NVR | No internet; only NVR reaches them |
| 60 | Guests | Internet only, client isolation on Wi-Fi |

- Native/untagged VLAN on trunks: set to an unused VLAN, tag everything else. Never leave
  management on VLAN 1.
- Discovery across VLANs (AirPlay, Chromecast, printers, Matter, HomeKit) needs an mDNS
  reflector (Avahi reflector, OPNsense mdns-repeater) plus firewall allows; this is the most
  common "segmentation broke my TV" ticket. Matter/Thread border routers and their controllers
  are happiest on the same L2 with IPv6 enabled.
- Wi-Fi: one SSID per zone that needs it (max ~3-4 SSIDs per radio; each costs airtime with
  beacons), or one SSID with per-key/RADIUS VLAN assignment (PPSK, WPA3-Enterprise).

## Firewall and routing

- Pick: **OPNsense** (BSD-2, frequent releases, API, current default DHCP is dnsmasq with Kea
  available; ISC DHCP moved to a plugin and is EOL) or **pfSense CE** (Netgate is pushing
  Plus; check current CE release). **nftables** on a Linux box (or OpenWrt) when you want
  config-as-code. Avoid consumer ISP routers as the inner firewall; put the ISP box in bridge
  mode where possible, else double NAT is acceptable for a homelab (not for inbound services
  or some VPNs).
- Rules: stateful, default deny inter-VLAN, explicit allow; block RFC 1918 destinations from
  IoT/guest before the "allow internet" rule; log denies for a while after changes.
- Hardware: an x86 box with 2+ Intel NICs (i225/i226 have known firmware issues on early
  revisions; check) handles 1 Gbit/s routing with IDS off; IDS/IPS (Suricata) at gigabit needs
  more CPU. 2.5/10 Gbit/s WAN needs to be sized and tested.
- Port forwards only to the reverse proxy (443) or the VPN (WireGuard UDP port). Nothing else.
- nftables minimum on a Linux router: `inet filter` table, `policy drop` on input and forward,
  `ct state established,related accept`, `ct state invalid drop`, allow `lo`, ICMP/ICMPv6
  essentials, then zone rules; `nat` table `masquerade` on WAN for IPv4 only. Load atomically
  with `nft -f`, test with a scheduled rollback (`at now + 5 min` reverting) when remote.

## DNS and DHCP

- One resolver for the LAN: Unbound on the firewall (recursive or forwarding over DoT), with
  ad/tracker blocking either in Unbound blocklists (OPNsense) or a Pi-hole / AdGuard Home in
  front. Run two resolvers if family members will call you when it is down.
- Split horizon: internal clients resolve `app.example.org` to the internal reverse proxy IP
  via host overrides; public DNS points to your public IP or tunnel. Use a real domain you own
  (not `.local`, which is mDNS; `home.arpa` is the standard for purely internal names) so you
  can get public certificates via ACME DNS-01.
- Force DNS: NAT-redirect outbound UDP/TCP 53 to the local resolver for IoT/guest zones; DoH
  from apps bypasses this (block known DoH endpoints only if it matters).
- DHCP: static mappings for infrastructure, short leases (a few hours) for guests, register
  hostnames in DNS (check which DHCP server integrates with your resolver; on OPNsense dnsmasq
  does, Kea has gaps). Only one DHCP server per segment.

## Wi-Fi design

- Wired backhaul to every AP when possible; mesh wireless backhaul halves throughput per hop.
- 2.4 GHz: 20 MHz only, channels 1/6/11 (Europe also allows 13; stick to 1/5/9/13 only if all
  clients and neighbors permit). 5 GHz: 40 or 80 MHz; avoid 160 MHz in dense areas; DFS
  channels give more spectrum but radar events cause outages. 6 GHz (Wi-Fi 6E/7): in France/EU
  the 5945-6425 MHz band is low-power indoor (about 200 mW EIRP), verify current ARCEP rules;
  requires WPA3 or OWE.
- Lower transmit power on APs so clients roam: AP power should roughly match client power.
  Place APs for coverage at around -67 dBm for voice/video; survey with a phone app or a real
  survey tool, not by bars.
- Roaming: 802.11k/v/r help; 802.11r (fast transition) breaks some old IoT clients, so keep
  it off on the IoT SSID.
- Security: WPA3-SAE (or WPA2/WPA3 transition for old clients); WPA2-only legacy SSID for IoT
  that cannot do WPA3; disable WPS; PMF required where WPA3. Enterprise (802.1X with
  FreeRADIUS) when staff come and go.
- Controllers: UniFi, Omada (cloud or self-hosted), OpenWrt for open firmware. Note the
  vendor-cloud dependency before buying.

## Switching

- Managed switches only on the core; unmanaged switches in a trunked area flatten your VLANs.
- STP: enable RSTP/MSTP everywhere, set the core switch as root bridge (lowest priority),
  edge ports as PortFast/edge with BPDU guard. A loop without STP takes the whole LAN down.
- LACP (802.3ad) for switch-to-switch or server bonds; a single flow still uses one link.
  Both ends must be LACP (not static) and use the same hashing.
- PoE budget: sum AP and camera draw (802.3at 30 W, 802.3bt up to 60/90 W per port) against
  the switch's total budget, with margin.
- Jumbo frames only on an isolated storage VLAN where every hop supports the same MTU.

## Remote access and self-hosting

- Default: **Tailscale** (WireGuard-based mesh, free tier for personal use) or self-hosted
  **Headscale** control server; subnet router or exit node on the firewall or a small VM;
  ACLs per user/tag. No inbound ports needed, works behind CGNAT.
- Plain **WireGuard**: one UDP port forwarded; one keypair per device; `AllowedIPs` exact per
  peer; `PersistentKeepalive = 25` for peers behind NAT; MTU 1420 (lower over PPPoE or nested
  tunnels). Keep a non-overlapping VPN subnet.
- Exposing services: reverse proxy (Caddy for automatic HTTPS, Traefik with Docker labels,
  Nginx Proxy Manager for GUI users) in the servers zone; ACME DNS-01 for wildcard certs;
  SSO/MFA in front (Authelia, Authentik) for anything with a login page; Cloudflare Tunnel
  avoids inbound ports but routes your traffic through Cloudflare (TLS terminated there).
  Prefer VPN-only for admin UIs (hypervisor, NAS, firewall). Never expose RDP, SMB, or a NAS
  UI directly.
- CGNAT (no public IPv4): use IPv6 inbound, a tunnel, a VPS relay, or ask the ISP for a
  full-stack IPv4 (several French ISPs offer it on request, check current).

## Monitoring and documentation

- Monitor: firewall and switch SNMP or exporters into LibreNMS or Prometheus + Grafana;
  uptime checks (Uptime Kuma, Gatus); syslog to a central box. Alert on WAN down, disk full,
  certificate expiry, UPS on battery. Details: `observability-incident-response`.
- Document in a source of truth (NetBox for larger setups, a Markdown/YAML file in git for a
  homelab): IP plan, VLAN table, policy matrix, port map per switch, Wi-Fi SSIDs, credentials
  location (password manager, never the doc), ISP details, and recovery steps.
- Back up firewall/switch/AP-controller configs after every change; test restore on spare
  hardware or a VM once.

## Traps

| Symptom | Cause | Fix |
|---|---|---|
| VPN users cannot reach LAN from a hotel | Both sides use `192.168.1.0/24` | Renumber LAN to an uncommon range |
| Casting/printing broke after VLANs | mDNS does not cross subnets | mDNS reflector + targeted allow rules |
| Whole network dies randomly | L2 loop (cheap switch, cable plugged twice) | RSTP + BPDU guard on edge ports |
| IoT devices drop off Wi-Fi | 802.11r, WPA3-only, band steering, 2.4 GHz disabled | Dedicated IoT SSID, WPA2, 2.4 GHz, no FT |
| IPv6 works then stops after ISP box reboot | Prefix changed, static rules/IPs stale | Dynamic prefix tracking, DNS names, ULA for internal |
| Some sites load, large transfers hang over VPN | MTU/PMTU | Lower tunnel MTU, MSS clamping |
| Inbound service unreachable | CGNAT or double NAT | Check WAN IP vs public IP; tunnel or IPv6 |
| Locked out after VLAN change | Changed the VLAN of the port you were managing through | Out-of-band port, scheduled rollback |

Configuring the reverse proxy itself (TLS/ACME, headers, real client IP, WebSockets, Cloudflare Tunnel): see `web-servers-reverse-proxy`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- IP plan, VLAN table, policy matrix, and port map exist in version control or NetBox and
  match the running config.
- From each zone, tests match the policy matrix: a guest/IoT client cannot reach management
  or trusted IPs (`nc -vz`, ping), can reach the internet, and resolves DNS through the local
  resolver; trusted clients reach allowed services.
- IPv6 clients in each VLAN get a `/64` address and reach `ipv6.google.com` or similar; ICMPv6
  is not blocked.
- Only the reverse proxy and VPN ports are open from the internet (checked from an external
  network or a port scan of your public IP).
- Wi-Fi measured at -67 dBm or better where needed and clients roam between APs.
- Config backups exist off the device and one restore was tested.
