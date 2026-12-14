# Wireshark Lua dissectors: cookbook

For Wireshark 4.4/4.6 (Lua 5.4 in the official installers; 5.3 also accepted). API reference:
the "Lua Support in Wireshark" chapter of the Developer's Guide. Check `tshark -v` for the
Lua version actually linked.

## Contents
- [Layout and loading](#layout-and-loading)
- [Fields, value strings, bitfields](#fields-value-strings-bitfields)
- [Preferences and Decode As](#preferences-and-decode-as)
- [TCP: messages split or merged across segments](#tcp-messages-split-or-merged-across-segments)
- [Heuristic dissectors](#heuristic-dissectors)
- [Expert info](#expert-info)
- [Handing payload to other dissectors](#handing-payload-to-other-dissectors)
- [Post-dissectors](#post-dissectors)
- [Testing in CI](#testing-in-ci)
- [Traps](#traps)

## Layout and loading

- One file per protocol in the personal Lua plugins folder (path under Help → About →
  Folders; Linux usually `~/.local/lib/wireshark/plugins/`, Windows
  `%APPDATA%\Wireshark\plugins\`). Multi-file plugins: a main file plus modules loaded with
  `require`; print `package.path` once to confirm the module is findable on that install.
- Keep everything `local`; since 4.4 plugin globals land in the shared global table.
- Reload after edits: Analyze → Reload Lua Plugins (`Ctrl+Shift+L`). Headless:
  `tshark -X lua_script:myproto.lua ...` (repeat `-X` per script).
- `print()` output goes to stdout in tshark; in the GUI open the Lua console under the Tools menu.

## Fields, value strings, bitfields

```lua
local p = Proto("myproto", "My Protocol")
local types = { [1] = "PING", [2] = "DATA", [3] = "ACK" }
local f = {
  type  = ProtoField.uint8("myproto.type", "Type", base.HEX, types),
  flags = ProtoField.uint8("myproto.flags", "Flags", base.HEX),
  ack   = ProtoField.bool("myproto.flags.ack", "ACK", 8, nil, 0x01),   -- bit in an 8-bit field
  len   = ProtoField.uint16("myproto.len", "Length", base.DEC),
  seq   = ProtoField.uint32("myproto.seq", "Sequence", base.DEC),
  data  = ProtoField.bytes("myproto.data", "Data"),
  name  = ProtoField.string("myproto.name", "Name"),
}
p.fields = { f.type, f.flags, f.ack, f.len, f.seq, f.data, f.name }
```

- Abbreviations (`myproto.type`) are the display-filter names: keep them stable once shared.
- `tree:add(field, range)` is big-endian; `tree:add_le` for little-endian protocols.
- Add the flags field, then the bit fields under its item: `local fi = t:add(f.flags, tvb(1,1)); fi:add(f.ack, tvb(1,1))`.
- `tvb(offset, len)` returns a TvbRange: `:uint()`, `:le_uint()`, `:uint64()`, `:string()`,
  `:stringz()`, `:bytes()`. Reading past the end throws "Malformed packet", which is the
  intended behaviour for truncated frames.

## Preferences and Decode As

```lua
p.prefs.port = Pref.uint("UDP port", 5000, "UDP port for My Protocol")
local udp = DissectorTable.get("udp.port")
local current = p.prefs.port
udp:add(current, p)
function p.prefs_changed()
  if current ~= p.prefs.port then
    udp:remove(current, p); current = p.prefs.port; udp:add(current, p)
  end
end
```

Also register with `udp:add_for_decode_as(p)` so users can pick it in Decode As, and in tshark
`-d udp.port==6000,myproto` maps another port without editing the script.

## TCP: messages split or merged across segments

```lua
local HDR = 3
local function msg_len(tvb, pinfo, offset)
  return HDR + tvb(offset + 1, 2):uint()          -- total length of the message at offset
end
local function dissect_one(tvb, pinfo, tree)
  pinfo.cols.protocol = p.name
  local t = tree:add(p, tvb())
  t:add(f.type, tvb(0, 1)); t:add(f.len, tvb(1, 2))
  if tvb:len() > HDR then t:add(f.data, tvb(HDR)) end
  return tvb:len()
end
function p.dissector(tvb, pinfo, tree)
  dissect_tcp_pdus(tvb, tree, HDR, msg_len, dissect_one, true)
  return tvb:len()
end
DissectorTable.get("tcp.port"):add(7000, p)
```

`dissect_tcp_pdus` handles both one message across segments and many messages in one segment.
It needs TCP preference "Allow subdissector to reassemble TCP streams" on (default).
Hand-rolled alternative: set `pinfo.desegment_offset` and `pinfo.desegment_len`
(`DESEGMENT_ONE_MORE_SEGMENT` when the length is unknown) and return.

## Heuristic dissectors

```lua
local function heur(tvb, pinfo, tree)
  if tvb:len() < 4 or tvb(0, 2):uint() ~= 0xCAFE then return false end
  p.dissector(tvb, pinfo, tree)
  pinfo.conversation = p        -- rest of this conversation skips the heuristic
  return true
end
p:register_heuristic("udp", heur)
```

Keep the test strict (magic, version range, length consistent with `tvb:len()`): a loose
heuristic steals packets from other protocols. Heuristics can be toggled in Analyze → Enabled
Protocols.

## Expert info

```lua
local e_len = ProtoExpert.new("myproto.len.bad", "Length exceeds frame",
                              expert.group.MALFORMED, expert.severity.ERROR)
p.experts = { e_len }
-- in the dissector:
if declared > tvb:len() then t:add_proto_expert_info(e_len) end
```

Expert items show in Analyze → Expert Information and are filterable (`myproto.len.bad`).

## Handing payload to other dissectors

```lua
local json = Dissector.get("json")
json:call(tvb(HDR):tvb(), pinfo, tree)
```

Use `Dissector.get("data")` for opaque bytes. For protocols with a type field, create your own
table (`DissectorTable.new("myproto.type", "My Protocol type", ftypes.UINT8, base.HEX, p)`) so
other scripts can register sub-dissectors.

## Post-dissectors

Run after all dissectors, to add derived fields across protocols (latency tags, policy checks).

```lua
local post = Proto("latency_tag", "Latency tag")
local f_slow = ProtoField.bool("latency_tag.slow", "Slow response")
post.fields = { f_slow }
local http_time = Field.new("http.time")          -- Field.new only at load time
function post.dissector(tvb, pinfo, tree)
  local t = http_time()
  if t and t.value > 1.0 then
    tree:add(post, tvb()):add(f_slow, true):set_generated()
  end
end
register_postdissector(post)
```

`Field.new` returns an extractor; call it per packet (`{extractor()}` collects every
occurrence). Fields are only populated when a tree is built or the field is referenced, which
the extractor ensures.

## Testing in CI

1. Make fixtures from hex: `text2pcap -u 1234,5000 ping.hex ping.pcapng` (UDP header with
   ports), `-T` for TCP; or trim a real capture with `editcap -r in.pcapng out.pcapng 1-20`.
2. Golden output: `tshark -X lua_script:myproto.lua -r ping.pcapng -T fields -e myproto.type -e myproto.len > got.txt`
   then `diff expected.txt got.txt`.
3. Also run `tshark ... -V 2>&1 | grep -c 'Malformed\|Lua Error'` and require zero.
4. Pin the Wireshark version in the CI image; the Lua API grows between majors.

## Traps

| Trap | Fix |
|---|---|
| `Field.new` inside the dissector errors | Create extractors at file scope |
| Dissector never runs | Port registered on the wrong table (`tcp.port` vs `udp.port`), or another dissector claims the port first: Decode As to confirm |
| Fields missing in tshark `-T fields` | Abbreviation typo; `tshark -X lua_script:x.lua -G fields \| grep myproto` |
| Multi-message TCP segments show only the first message | Use `dissect_tcp_pdus`, not a single-pass dissector |
| Plugin worked in 4.2, breaks in 4.4+ | Lua 5.1/5.2 idioms (`unpack`, `bit32`, `setfenv`), or relied on globals; see `lua-engineering` |
| Slow on large captures | Avoid per-packet string building and table allocation; return early when `tree` is nil for work only needed for display |
