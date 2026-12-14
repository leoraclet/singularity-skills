# Network Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OPNsense docs](https://docs.opnsense.org/) — incl. [26.1 release notes](https://docs.opnsense.org/releases/CE_26.1.html) (dnsmasq default DHCP, ISC moved to plugin).
- [pfSense docs (Netgate)](https://docs.netgate.com/pfsense/en/latest/) — CE and Plus configuration.
- [nftables wiki](https://wiki.nftables.org/) — syntax, families, NAT, atomic rule loading.
- [Unbound docs](https://unbound.docs.nlnetlabs.nl/) — recursive resolver configuration.
- [Kea DHCP docs (ISC)](https://kb.isc.org/docs/kea-administrator-reference-manual) — successor to ISC DHCP.
- [WireGuard](https://www.wireguard.com/) — protocol, quickstart, cross-platform tools.
- [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918), [RFC 6598](https://www.rfc-editor.org/rfc/rfc6598) (CGNAT), [RFC 4193](https://www.rfc-editor.org/rfc/rfc4193) (ULA), [RFC 8375](https://www.rfc-editor.org/rfc/rfc8375) (`home.arpa`).
- [RIPE NCC IPv6 address planning (BCOP 690)](https://www.ripe.net/publications/docs/ripe-690/) — prefix sizes for end users.
- [ARCEP: Wi-Fi 6 GHz band](https://www.arcep.fr/actualites/actualites-et-communiques/detail/n/bandes-libres-rlan-bande-6-ghz-131221.html) — French rules for 5945-6425 MHz (verify current).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Firewall/router OS | [OPNsense](https://opnsense.org/) | BSD-2; API, frequent releases |
| Firewall/router OS | [pfSense CE](https://www.pfsense.org/) | Apache-2.0; Netgate also sells Plus |
| Router firmware | [OpenWrt](https://openwrt.org/) | GPL-2; consumer hardware, APs |
| Mesh VPN | [Tailscale](https://tailscale.com/) / [Headscale](https://github.com/juanfont/headscale) | BSD-3 client, free personal tier / BSD-3 self-hosted control server |
| DNS filtering | [Pi-hole](https://pi-hole.net/) / [AdGuard Home](https://github.com/AdguardTeam/AdGuardHome) | EUPL-1.2 / GPL-3.0 |
| Reverse proxy | [Caddy](https://github.com/caddyserver/caddy) / [Traefik](https://github.com/traefik/traefik) / [Nginx Proxy Manager](https://github.com/NginxProxyManager/nginx-proxy-manager) | Apache-2.0 / MIT / MIT |
| SSO in front of apps | [Authelia](https://www.authelia.com/) / [Authentik](https://goauthentik.io/) | Apache-2.0 / MIT core |
| Network monitoring | [LibreNMS](https://github.com/librenms/librenms) | GPL-3.0; SNMP autodiscovery |
| Uptime checks | [Uptime Kuma](https://github.com/louislam/uptime-kuma) | MIT |
| Source of truth | [NetBox](https://github.com/netbox-community/netbox) | Apache-2.0; IPAM, DCIM |
| Subnet math | `ipcalc` / `sipcalc` | GPL; CLI |
| Wi-Fi survey | [WiFi Analyzer (open-source)](https://github.com/VREMSoftwareDevelopment/WiFiAnalyzer) / Ekahau (paid) | GPL-3.0 Android app / pro standard |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for OPNsense, pfSense, NetBox or Tailscale administration; use their REST APIs or CLIs (`tailscale status`, `nft list ruleset`) via shell, read-only first.

## Learning (books, courses, guides)
- [Home Network Guy](https://homenetworkguy.com/) — practical OPNsense, VLAN and DNS guides.
- [Professor Messer Network+](https://www.professormesser.com/network-plus/) — free fundamentals course.
- [Tailscale blog: how NAT traversal works](https://tailscale.com/blog/how-nat-traversal-works) — NAT and hole punching explained.

## Quick references
- [RIPE NCC IPv6 Info Centre](https://www.ripe.net/publications/ipv6-info-centre/) — address planning and deployment quick guides.

## Communities / where experts answer
- [OPNsense forum](https://forum.opnsense.org/) — maintainers answer.
- [r/homelab](https://www.reddit.com/r/homelab/) and [r/HomeNetworking](https://www.reddit.com/r/HomeNetworking/) — hardware and design questions.
- [Network Engineering Stack Exchange](https://networkengineering.stackexchange.com/) — professional (not home) networking.
