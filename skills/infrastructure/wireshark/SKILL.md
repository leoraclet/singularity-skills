---
name: wireshark
description: Expert Wireshark, tshark and dumpcap workflow - capture vs display filters, Statistics (Protocol Hierarchy, Conversations, I/O Graphs), TCP analysis flags, TLS/QUIC decryption with SSLKEYLOGFILE, Follow Stream, tshark -T fields extraction, editcap/mergecap, ring-buffer and remote SSH capture, USB (USBPcap, usbmon), Bluetooth and SocketCAN capture, Lua dissectors, and pyshark/scapy integration. Use when opening or analyzing .pcap or .pcapng files, capturing traffic, writing a display filter, decrypting TLS in a capture, extracting fields to CSV, splitting or merging captures, writing a Wireshark Lua dissector for a custom protocol, or capturing USB/Bluetooth/CAN traffic. Mots-clés FR — capture réseau, analyse de trafic, analyse de paquets, filtre d'affichage, fichier pcap, déchiffrement TLS, extraction de champs, dissecteur Lua, capture USB, capture Bluetooth, analyse de protocole, diagnostic réseau, tshark
license: MIT
---

# Wireshark

Capture only on networks and hosts you own or are explicitly authorized to monitor; captures
hold credentials and personal data, so store, share and delete them accordingly. Layered
network diagnosis (DNS, TCP, TLS, HTTP with curl/dig/openssl) is `network-debugging`; this
skill is how to get the answer out of a capture fast.

## 1. Version check (do first)

- Run `tshark -v` (or Help → About Wireshark, which also shows the Lua version and the
  **Folders** tab with every config and plugin path). Current as of Nov 2026: **4.6.x** stable
  (4.6.10 seen), **4.4.x** old stable; check wireshark.org/download for newer.
- 4.4 changes that bite: Lua 5.3/5.4 only (5.1/5.2 plugins may break; installers ship 5.4);
  plugin globals are deprecated style; display filter macros file renamed `dmacros`; field
  references written `$frame.number`; dumpcap gained `-F` and ring-buffer limit 2 TB.
- 4.6 changes: WinPcap and AirPcap support removed (use Npcap); bare `tshark -G` removed
  (use `-G fields`); `-T json` absolute times are ISO 8601 UTC; extcap binaries moved (third
  party extcaps may need reinstall); Lua gained a `Conversation` object and Libgcrypt ciphers.
- Since 3.6, `a != b` means "all not equal" (same as `!(a == b)`); `a ~= b` is "any not equal".
  Old advice to write `!(ip.addr == x)` still works.

## 2. Setup for professional use

- Windows: Npcap (from the installer; tick loopback support), optionally USBPcap. Linux:
  install, allow non-root capture (`sudo dpkg-reconfigure wireshark-common`, then
  `sudo usermod -aG wireshark $USER`); never run the GUI as root, only `dumpcap` captures.
- One **configuration profile per job** (Edit → Configuration Profiles, `Ctrl+Shift+A`):
  `tcp-perf`, `tls-web`, `voip`, `usb`, `custom-proto`. Each holds its own columns, coloring
  rules, filter buttons, macros and protocol prefs. Profiles export/import as zip; keep a
  team copy in git (`preferences`, `colorfilters`, `dfilter_buttons`, `dfilters`, `cfilters`,
  `dmacros`, `io_graphs`) and leave out `recent` (per-user window state).
- Preferences worth setting in the analysis profile: time format UTC date-time or "since
  previous displayed packet" per task; `tcp.calculate_timestamps: TRUE` (enables
  `tcp.time_delta`); network name resolution off (DNS lookups leak and slow), MAC OUI on.
- Columns to add (right-click a field → Apply as Column): `tcp.stream`, `tcp.time_delta`,
  `tcp.analysis.ack_rtt`, `tcp.len`, `tcp.window_size`, `tcp.analysis.bytes_in_flight`,
  `tls.handshake.extensions_server_name`, `dns.time`, `http.time`.
- Coloring rules: put a few bright rules first (`tcp.analysis.flags && !tcp.analysis.window_update`,
  `tcp.flags.reset == 1`, `tls.alert_message`, `dns.flags.rcode != 0`); disable the rest
  when they distract (View → Colorize Packet List toggles all).
- Save captures as pcapng (keeps interface info, comments, and embedded TLS secrets).

## 3. Core workflow

1. **Capture where the problem is**, both ends if possible. A switch port only shows your own
   traffic; use a SPAN/mirror port or TAP for others, monitor mode for Wi-Fi. Use a **capture
   filter** (BPF) only to limit volume (`host 10.0.0.5 and port 443`); everything else is a
   display filter, because what a capture filter drops is gone.
2. Long or busy captures: `dumpcap`, not the GUI or tshark (they dissect and grow memory):
   `dumpcap -i eth0 -f "port 443" -B 64 -b filesize:102400 -b files:20 -w /var/tmp/c.pcapng`
   (filesize in kB; 20 x 100 MB ring). Check the "Dropped" count when stopping.
3. Orient before filtering: `capinfos -A file` (duration, drops, link type), Statistics →
   Protocol Hierarchy, Conversations (sort by bytes and duration; "Limit to display filter"),
   Endpoints.
4. Expert Information (Analyze menu): sort by severity, open each Warning/Error group, jump to
   the first packet; for TCP use the flags table below.
5. Narrow to one conversation: right-click → Conversation Filter, or `tcp.stream eq N`;
   Follow Stream to read the payload.
6. Measure time: I/O Graphs (interval down to 1 ms for microbursts; plot
   `tcp.analysis.bytes_in_flight` MAX and retransmission COUNT), TCP Stream Graphs
   (Stevens/tcptrace for throughput and window stalls; window scaling graph).
7. Export the evidence: File → Export Specified Packets (displayed only) to a small pcapng,
   add packet comments, and a screenshot or `tshark` table for the report.

## 4. Filters that earn their keep

| Question | Display filter |
|---|---|
| Any TCP trouble | `tcp.analysis.flags && !tcp.analysis.window_update` |
| Resets / who sent them | `tcp.flags.reset == 1` (then look at `ip.src`, TTL) |
| Slow handshakes | `tcp.flags.syn == 1 && tcp.flags.ack == 1 && tcp.time_delta > 0.2` |
| TLS handshake to a host | `tls.handshake.type == 1 && tls.handshake.extensions_server_name contains "api"` |
| TLS failures | `tls.alert_message` |
| DNS errors or slow answers | `dns.flags.rcode != 0 \|\| dns.time > 0.5` |
| HTTP errors | `http.response.code >= 500` |
| Gaps in a conversation | `frame.time_delta_displayed > 1` (after filtering one stream) |
| Payload contains bytes | `tcp.payload contains 7b:22` or `frame matches "(?i)password"` |
| Exclude noise | `!(arp \|\| mdns \|\| ssdp \|\| llmnr \|\| nbns)` |

Capture filter equivalents use BPF: `host`, `net 10.0.0.0/8`, `port 53`, `tcp[tcpflags] & tcp-rst != 0`.

## 5. TCP analysis flags

| Flag (`tcp.analysis.*`) | Usually means |
|---|---|
| `retransmission` / `fast_retransmission` | Loss between sender and receiver; check where the original was seen (capture both ends) |
| `spurious_retransmission` | Data already ACKed was resent: RTO too short or ACK lost on the way back |
| `duplicate_ack` | Receiver saw a gap; 3 dup ACKs trigger fast retransmit |
| `lost_segment` ("previous segment not captured") | Real loss, or capture drops/started mid-stream: check dumpcap drops first |
| `ack_lost_segment` | Capture missed packets the peer received: capture-point problem |
| `out_of_order` | Multipath/ECMP or reordering; small amounts are harmless |
| `zero_window` / `window_full` | Receiver application is not reading (server side, not network) |
| `keep_alive` | Idle keepalives; correlate with idle timeouts in `network-debugging` |
| `reused_ports` | New SYN on a 4-tuple still known: fast port reuse, NAT, load testers |

Sender-side captures with TSO/GSO show giant segments and bad checksums: this is offload, not
the wire. Disable for accurate views (`ethtool -K eth0 tso off gso off gro off`) or capture on
a middle box.

## 6. TLS and QUIC decryption

1. Export key logs from the client before it connects: `SSLKEYLOGFILE=/tmp/keys.log` for
   Firefox, Chrome (start a fresh browser process), curl and many OpenSSL/NSS apps; Python
   `ssl` contexts honor the env var; Go `tls.Config.KeyLogWriter`; Node `--tls-keylog=file`;
   Java needs an agent such as jSSLKeyLog.
2. Point Wireshark at it: Preferences → Protocols → TLS → (Pre)-Master-Secret log filename,
   or `tshark -o tls.keylog_file:/tmp/keys.log -r c.pcapng`.
3. Capture must include the full handshake; resumed sessions need the earlier secrets too.
   An RSA private key works only for TLS 1.2 and older with RSA key exchange (no PFS); TLS 1.3
   always needs the key log. QUIC/HTTP3 decrypt from the same file.
4. Share one self-contained file: `editcap --inject-secrets tls,keys.log in.pcapng out.pcapng`.
   That file now contains the secrets: treat it as sensitive.

## 7. CLI and automation

```bash
# Fields to CSV (one row per packet; first occurrence only)
tshark -r c.pcapng -Y 'http.request' -T fields -e frame.time_epoch -e ip.src \
  -e http.host -e http.request.uri -E header=y -E separator=, -E quote=d -E occurrence=f > req.csv
# Stats without per-packet output
tshark -r c.pcapng -q -z conv,tcp -z expert -z io,stat,1,'COUNT(tcp.analysis.retransmission)tcp.analysis.retransmission'
tshark -r c.pcapng -q -z follow,tcp,ascii,3          # stream 3 as text
tshark -r c.pcapng --export-objects http,./objects   # files carried over HTTP
tshark -r c.pcapng -2 -R 'tcp.analysis.retransmission' -w retrans.pcapng  # two-pass read filter
tshark -G fields | grep -i '^F.*\btls\.handshake'   # discover field names
```

- `-Y` display filter on read, `-f` capture filter on live capture, `-R` needs `-2`.
  `-T json`/`-T ek` for structured output, `-l` line-buffered for pipes, `-n` no name lookups,
  `-C profile` to use a profile's prefs, `-o pref:value` to override one, `-X lua_script:x.lua`
  to load a Lua script.
- `editcap -A '2026-11-28 10:00:00' -B '2026-11-28 10:05:00' in out` (time slice), `-c 100000`
  or `-i 60` (split by count/seconds), `-D 1000` (dedupe), `-s 128` (truncate payload before
  sharing; headers remain), `-t 0.35` (shift time). `mergecap -w all.pcapng a b` merges by
  timestamp (`-a` concatenates). `capinfos -T -m *.pcapng` gives a table for many files.
- CI: run `tshark` with `-Q`/`-q`, assert on `-z` or field output (count retransmissions,
  check a handshake happened), fail the job on non-zero; keep capture files as artifacts with
  a retention limit.
- Remote capture over SSH (needs non-interactive sudo or capture rights on the remote):
  `ssh host 'sudo tcpdump -U -s0 -w - -i eth0 not port 22' | wireshark -k -i -`, or the
  `sshdump` extcap from the Capture interfaces list. Always exclude your own SSH session.

## 8. Lua dissectors (custom protocols)

```lua
local p = Proto("myproto", "My Protocol")
local f_type = ProtoField.uint8("myproto.type", "Type", base.HEX, { [1] = "PING", [2] = "DATA" })
local f_len  = ProtoField.uint16("myproto.len", "Length", base.DEC)
p.fields = { f_type, f_len }
function p.dissector(tvb, pinfo, tree)
  if tvb:len() < 3 then return 0 end
  pinfo.cols.protocol = p.name
  local t = tree:add(p, tvb(0, 3 + tvb(1, 2):uint()))
  t:add(f_type, tvb(0, 1))
  t:add(f_len, tvb(1, 2))         -- big-endian; use t:add_le for little-endian fields
  return tvb:len()
end
DissectorTable.get("udp.port"):add(5000, p)
```

Drop it in the personal Lua plugins folder (Help → About → Folders), reload with
`Ctrl+Shift+L`, test headless with `tshark -X lua_script:myproto.lua -r sample.pcapng -V`.
TCP reassembly (`dissect_tcp_pdus`), heuristics, preferences, expert info, post-dissectors
and unit tests: read [references/lua-dissectors.md](references/lua-dissectors.md) before
writing anything beyond a fixed-layout UDP protocol. Lua language traps: `lua-engineering`.

## 9. USB, Bluetooth, CAN

- USB: Windows USBPcap interfaces (`USBPcap1`...; pick the root hub the device is on);
  Linux `sudo modprobe usbmon`, capture `usbmonN` where N is the bus from `lsusb`. Filter
  `usb.device_address == 7`, `usb.transfer_type == 0x03` (interrupt), `usbhid`, CDC serial
  data as bulk transfers. Capture enumeration too: start before plugging the device in to
  get descriptors decoded.
- Bluetooth: Linux `bluetooth0` interface (BlueZ monitor); Android "Bluetooth HCI snoop log"
  files (`btsnoop_hci.log`) open directly; BLE over-the-air needs a sniffer extcap (e.g. Nordic
  nRF Sniffer). Filter `btatt`, `bthci_evt`, `btle`.
- CAN: Linux SocketCAN (`ip link set can0 up type can bitrate 500000`), capture `can0`;
  decode application payloads (J1939, CANopen are built in, others via a Lua dissector on the
  `can.id` / `can.extended_id` tables or the `can` heuristic list).

## 10. Python integration

- Bulk analysis: `tshark -T fields ... > x.csv` then pandas; 10-100x faster than per-packet
  Python. pyshark (`FileCapture(path, display_filter=..., keep_packets=False)`) wraps tshark
  and is fine for small files and prototypes.
- scapy: `PcapReader` streams (avoid `rdpcap` on big files, it loads everything); craft test
  traffic only against systems you are authorized to test.
- Serial and USB-CDC protocol work pairs with `serial-terminals`.

## 11. Traps

| Trap | Fix |
|---|---|
| BPF typed in the display filter bar (or the reverse) | Display: `ip.addr == 1.2.3.4`; capture: `host 1.2.3.4` |
| Drops at capture time read as network loss | Check dumpcap/status-bar drops; bigger `-B`, capture filter, faster disk |
| Two captures merged with skewed clocks | NTP/PTP on capture hosts; `editcap -t` to align before `mergecap` |
| GUI freezes on a multi-GB file | Pre-filter with `tshark -Y ... -w small.pcapng` or split with `editcap -c` |
| HTTP time columns odd with reassembly | Reassembly marks the last segment; compare `frame.time_relative` of first and last segments |
| Loopback or container traffic missing | Windows: Npcap loopback adapter; containers: capture inside the netns (`nsenter -t PID -n`) |
| WSL2 traffic not on the Windows NIC (NAT mode) | Capture `eth0` inside WSL, or the `vEthernet (WSL...)` adapter on Windows; mirrored mode shares host NICs |
| Sharing a capture leaks secrets | Strip with `editcap -s`, filter out unrelated hosts, never share key logs casually |

## 12. High-value shortcuts

`Ctrl+E` start/stop capture · `Ctrl+K` capture options · `Ctrl+/` focus display filter ·
`Ctrl+.` / `Ctrl+,` next/previous packet in conversation · `Ctrl+Alt+Shift+T` follow TCP
stream · `Ctrl+G` go to packet · `Ctrl+M` mark · `Ctrl+Shift+A` profiles · `Ctrl+Shift+L`
reload Lua plugins · `Ctrl+Right` expand all details.

## 13. Platform and licensing

Wireshark, tshark, dumpcap and the editcap family are GPL-2.0, free on all platforms. Windows
WSL2: run the Windows GUI and pipe from WSL (`wsl -u root tcpdump -U -w - -i eth0 | Wireshark.exe -k -i -`
from `cmd.exe`; Windows PowerShell 5 corrupts binary pipes). macOS: install the ChmodBPF
helper from the installer for non-root capture.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The capture came from an authorized point and its drop count is known (zero or stated).
- The finding is backed by specific frames (numbers, filter, stream index) and, for timing
  claims, an I/O or stream graph or a `tshark -z` table.
- Any decryption used a key log scoped to the test session, and shared files were trimmed to
  the relevant packets with secrets and unrelated hosts removed.
- Automated checks run `tshark` headless with an explicit profile or `-o` prefs and fail on
  the asserted condition.
