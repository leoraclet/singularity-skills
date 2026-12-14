# Lua ecosystem: libraries and frameworks by domain

Prefer what the host or repo already uses. Install through LuaRocks (check the rock supports
your Lua version: many C rocks lag new releases) or the host's own package manager (Neovim
plugin manager, OpenResty `opm`, engine asset stores). Pure-Lua libraries are easiest to vendor
into sandboxed hosts that cannot load C modules.

## Contents
- [Foundations](#foundations)
- [Embedding hosts and runtimes](#embedding-hosts-and-runtimes)
- [Web and networking](#web-and-networking)
- [Games and graphics](#games-and-graphics)
- [Editors and developer tools](#editors-and-developer-tools)
- [Data, text and parsing](#data-text-and-parsing)
- [Databases](#databases)
- [Systems, async and concurrency](#systems-async-and-concurrency)
- [Security and network tooling](#security-and-network-tooling)
- [Embedded and IoT](#embedded-and-iot)
- [Testing and quality](#testing-and-quality)
- [Typed and alternative dialects](#typed-and-alternative-dialects)
- [Interop/FFI](#interopffi)
- [Poor fits](#poor-fits)

## Foundations
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| General utilities (strings, tables, paths, classes) | [Penlight](https://github.com/lunarmodules/Penlight) | [lua-stdlib](https://github.com/lua-stdlib/lua-stdlib) | MIT; the de facto batteries |
| Classes | Plain metatables | [middleclass](https://github.com/kikito/middleclass), [classic](https://github.com/rxi/classic) | MIT; small, finished-stable |
| Debug printing of tables | [inspect.lua](https://github.com/kikito/inspect.lua) | `vim.inspect` in Neovim | MIT |
| CLI argument parsing | [argparse](https://github.com/luarocks/argparse) | | MIT; maintained under the LuaRocks org |
| Logging | [LuaLogging](https://github.com/lunarmodules/lualogging) | Host logger (`ngx.log`, `vim.notify`) | MIT |
| Date and time | [date](https://github.com/Tieske/date) | `os.date`/`os.time` | MIT |
| Cross-version compatibility | [lua-compat-5.3](https://github.com/lunarmodules/lua-compat-5.3) | | MIT; 5.3 APIs on 5.1/5.2/LuaJIT |
| Functional helpers | [luafun](https://github.com/luafun/luafun) | | MIT-style; tuned for LuaJIT |

## Embedding hosts and runtimes
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Reference interpreter | [PUC Lua](https://www.lua.org/) 5.4/5.5 | | MIT |
| JIT | [LuaJIT 2.1](https://luajit.org/) | | MIT; 5.1 semantics, FFI; pin a git commit |
| Standalone async runtime | [Luvit](https://github.com/luvit/luvit) | [luv](https://github.com/luvit/luv) (libuv bindings only) | Apache-2.0; Node-like |
| Database/app server with Lua | [Tarantool](https://github.com/tarantool/tarantool) | | BSD-2; LuaJIT application server |
| Lua in the browser | [Fengari](https://github.com/fengari-lua/fengari) | [wasmoon](https://github.com/ceifa/wasmoon) (Lua 5.4 in Wasm) | MIT |
| Single-file binaries | [luastatic](https://github.com/ers35/luastatic) | | CC0; finished-stable |

## Web and networking
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| High-performance HTTP in nginx | [OpenResty](https://openresty.org/) ([lua-nginx-module](https://github.com/openresty/lua-nginx-module)) | | BSD-2; LuaJIT, non-blocking cosockets |
| API gateway with Lua plugins | [Kong](https://github.com/Kong/kong) | [Apache APISIX](https://github.com/apache/apisix) | Apache-2.0; both on OpenResty |
| Web framework | [Lapis](https://github.com/leafo/lapis) | | MIT; OpenResty or cqueues |
| OpenResty clients | [lua-resty-redis](https://github.com/openresty/lua-resty-redis), [lua-resty-core](https://github.com/openresty/lua-resty-core) | | BSD-2 |
| HTTP client/server outside nginx | [lua-http](https://github.com/daurnimator/lua-http) | LuaSocket `socket.http` | MIT; HTTP/2, TLS, cqueues |
| Sockets | [LuaSocket](https://github.com/lunarmodules/luasocket) | | MIT; blocking unless used with copas |
| TLS | [LuaSec](https://github.com/lunarmodules/luasec) | | MIT-style; OpenSSL binding for LuaSocket |
| Coroutine-based socket scheduler | [Copas](https://github.com/lunarmodules/copas) | | MIT |
| Lua in an L7 proxy | [HAProxy](https://github.com/haproxy/haproxy) Lua actions/services | | GPL-2.0 host |

## Games and graphics
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| 2D framework | [LOVE](https://github.com/love2d/love) | [Solar2D](https://github.com/coronalabs/corona) (mobile) | zlib / MIT; LuaJIT |
| Full engine, 2D/3D, consoles | [Defold](https://github.com/defold/defold) | | Defold License (source-available, free); LuaJIT |
| Roblox experiences | [Luau](https://github.com/luau-lang/luau) | | MIT; typed Lua derivative |
| Engine scripting from C++ | [sol2](https://github.com/ThePhD/sol2) | [LuaBridge3](https://github.com/kunitoki/LuaBridge3) | MIT; sol2 slow-moving since 2025, LuaBridge3 active |
| Server-side game/actor framework | [skynet](https://github.com/cloudwu/skynet) | | MIT; actor model in C + Lua |

## Editors and developer tools
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Neovim plugin manager | [lazy.nvim](https://github.com/folke/lazy.nvim) | built-in `vim.pack` (check your Neovim version) | Apache-2.0 |
| Neovim utility and test libs | [mini.nvim](https://github.com/nvim-mini/mini.nvim) (`mini.test`) | [plenary.nvim](https://github.com/nvim-lua/plenary.nvim) | MIT |
| Run busted inside Neovim | [nlua](https://github.com/mfussenegger/nlua) | | GPL-3.0 |
| Language server | [lua-language-server](https://github.com/LuaLS/lua-language-server) | [EmmyLua analyzer](https://github.com/EmmyLuaLs/emmylua-analyzer-rust) | MIT |
| Debugger | [lua-debug](https://github.com/actboy168/lua-debug) (VS Code) | [ZeroBrane Studio](https://github.com/pkulchenko/ZeroBraneStudio) | MIT |

## Data, text and parsing
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Grammars and parsing | [LPeg](https://www.inf.puc-rio.br/~roberto/lpeg/) | | MIT; by Lua's author, far beyond Lua patterns |
| JSON (C, fast) | [lua-cjson (OpenResty fork)](https://github.com/openresty/lua-cjson) | | MIT; bundled in OpenResty and Redis |
| JSON (pure Lua) | [json.lua](https://github.com/rxi/json.lua) | dkjson | MIT; finished-stable |
| XML | [LuaExpat](https://github.com/lunarmodules/luaexpat) | | MIT |
| Document filters | [Pandoc Lua filters](https://pandoc.org/lua-filters.html) | | GPL-2.0 host; Lua 5.4 |

## Databases
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| SQL drivers | [LuaSQL](https://github.com/lunarmodules/luasql) | lsqlite3 | MIT |
| Server-side scripting in the database | [Redis](https://github.com/redis/redis) / [Valkey](https://github.com/valkey-io/valkey) `EVAL` and Functions | | Redis RSALv2/SSPLv1/AGPLv3 (check) / BSD-3; Lua 5.1 sandbox |

## Systems, async and concurrency
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| File system | [LuaFileSystem](https://github.com/lunarmodules/luafilesystem) | `vim.fs`, `ngx` APIs in hosts | MIT |
| POSIX APIs | [luaposix](https://github.com/luaposix/luaposix) | | MIT |
| Event loop | [luv](https://github.com/luvit/luv) | cqueues | Apache-2.0; also Neovim's `vim.uv` |
| OS threads | [Lanes](https://github.com/LuaLanes/lanes) | | MIT; separate Lua states with message passing |

## Security and network tooling
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Protocol dissectors | Wireshark Lua API (`wireshark` skill) | | GPL-2.0 host |
| Network scanning scripts | [Nmap NSE](https://nmap.org/book/nse.html) | | Nmap Public Source License |
| IDS rules with logic | [Suricata Lua](https://github.com/OISF/suricata) | Snort 3 Lua config | GPL-2.0 |

## Embedded and IoT
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| ESP8266/ESP32 firmware in Lua | [NodeMCU](https://github.com/nodemcu/nodemcu-firmware) | [Lua-RTOS-ESP32](https://github.com/whitecatboard/Lua-RTOS-ESP32) | MIT; hobby/prototype scale |
| Scripting inside your firmware | PUC Lua 5.4 built with reduced libs | eLua (stale) | MIT; budget roughly 100+ KB flash and tens of KB RAM, measure on target |

## Testing and quality
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Unit tests | [busted](https://github.com/lunarmodules/busted) + [luassert](https://github.com/lunarmodules/luassert) | `mini.test` (Neovim) | MIT |
| Coverage | [LuaCov](https://github.com/lunarmodules/luacov) | | MIT |
| Lint | [luacheck](https://github.com/lunarmodules/luacheck) | [selene](https://github.com/Kampfkarren/selene) | MIT / MPL-2.0 |
| Format | [StyLua](https://github.com/JohnnyMorganz/StyLua) | | MPL-2.0 |

## Typed and alternative dialects
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Static types compiling to Lua | [Teal](https://github.com/teal-language/tl) | LuaLS annotations only | MIT |
| Lisp on Lua | [Fennel](https://github.com/bakpakin/Fennel) | | MIT; popular for Neovim configs |
| Terser syntax | [MoonScript](https://github.com/leafo/moonscript) | | MIT; slow-moving |

## Interop/FFI
| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| Call C from Lua | LuaJIT FFI | C API modules | MIT |
| Lua in Rust | [mlua](https://github.com/mlua-rs/mlua) | | MIT; 5.1-5.4, LuaJIT, Luau |
| Lua in Go | [gopher-lua](https://github.com/yuin/gopher-lua) | | MIT; Lua 5.1 VM in Go |
| Lua in Python | [lupa](https://github.com/scoder/lupa) | | MIT; LuaJIT or PUC Lua |
| Lua in C++ | [sol2](https://github.com/ThePhD/sol2) | [LuaBridge3](https://github.com/kunitoki/LuaBridge3) | MIT; sol2 slow-moving since 2025, LuaBridge3 active |

## Poor fits
- Machine learning and numeric computing (Torch7 is dead): use Python (`python-engineering`).
- Large standalone applications with many C dependencies: rock availability across Lua versions
  is uneven; pick Python, Go or Rust unless a Lua host is the point.
- CPU-heavy work in PUC Lua without a JIT: move hot loops to C or use LuaJIT.
