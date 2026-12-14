# Wireshark: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/) — capture, filters, statistics, profiles, TLS.
- [Display filter reference](https://www.wireshark.org/docs/dfref/) — every field name by protocol and version.
- [wireshark-filter man page](https://www.wireshark.org/docs/man-pages/wireshark-filter.html) — display filter syntax, operators, functions.
- [Man pages](https://www.wireshark.org/docs/man-pages/) — tshark, dumpcap, editcap, mergecap, capinfos, text2pcap, sshdump.
- [Lua support in Wireshark (Developer's Guide)](https://www.wireshark.org/docs/wsdg_html_chunked/wsluarm.html) — Lua API reference.
- [Release notes](https://www.wireshark.org/docs/relnotes/) — per-version changes and removed features.
- [pcap-filter(7)](https://www.tcpdump.org/manpages/pcap-filter.7.html) — capture (BPF) filter syntax.
- [TLS page on the Wireshark wiki](https://wiki.wireshark.org/TLS) — key log and RSA decryption details.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| GUI analysis, tshark, dumpcap, editcap family | [Wireshark](https://www.wireshark.org/) | GPL-2.0 |
| Windows capture driver | [Npcap](https://npcap.com/) | Npcap License (not OSI); free as shipped with Wireshark within its terms, redistribution and larger deployments need Npcap OEM (paid) |
| Windows USB capture | [USBPcap](https://desowin.org/usbpcap/) | Open source (check the repo licence per component); optional in the Wireshark installer |
| Headless capture on servers | [tcpdump](https://www.tcpdump.org/) | BSD-3; feed files to Wireshark |
| Python over tshark | [pyshark](https://github.com/KimiNewt/pyshark) | MIT; slow but simple |
| Packet crafting and parsing | [Scapy](https://github.com/secdev/scapy) | GPL-2.0 |
| Long-term capture and search | [Arkime](https://github.com/arkime/arkime) | Apache-2.0; indexed full packet capture |
| Flow-level analysis | [Zeek](https://github.com/zeek/zeek) | BSD-3; protocol logs from pcaps |
| BLE sniffing | [nRF Sniffer for Bluetooth LE](https://www.nordicsemi.com/Products/Development-tools/nRF-Sniffer-for-Bluetooth-LE) | Free with Nordic hardware; Wireshark extcap |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Analyze pcaps through tshark (stats, streams, filters) | [Wireshark-MCP](https://github.com/bx33661/Wireshark-MCP) | Community, MIT; wraps tshark, read-only analysis is the safe use; pin the version |
| Same, Go implementation | [sharkline](https://github.com/inovacc/sharkline) | Community, MIT; wraps tshark, capinfos, editcap, mergecap |

No official Wireshark Foundation MCP server as of Nov 2026. `tshark -T fields`/`-z` via shell
usually costs less context; never give an MCP server live-capture rights on shared hosts.

## Learning (books, courses, guides)
- *Practical Packet Analysis*, 3rd ed. (Chris Sanders) — workflow-oriented, TCP and common protocols.
- *Wireshark Network Analysis* (Laura Chappell, paid) — the long-form reference for analysts.
- [SharkFest presentations](https://sharkfest.wireshark.org/) — expert talks, retrospective archives with slides and pcaps.
- [Sample captures](https://wiki.wireshark.org/SampleCaptures) — known-good pcaps per protocol for practice and tests.

## Quick references and cheat sheets
- [Display filter reference](https://www.wireshark.org/docs/dfref/) — search a protocol, copy the field.
- [Wireshark wiki: Capture setup](https://wiki.wireshark.org/CaptureSetup) — where to capture (SPAN, TAP, Wi-Fi, loopback, USB).

## Communities / where experts answer
- [Wireshark Q&A](https://ask.wireshark.org/) — official Q&A, core developers answer.
- [Wireshark on GitLab](https://gitlab.com/wireshark/wireshark) — source and issue tracker: dissector bugs and feature requests.
- [r/wireshark](https://www.reddit.com/r/wireshark/) — analysis help.
