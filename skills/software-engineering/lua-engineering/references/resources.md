# Lua Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Lua 5.5 reference manual](https://www.lua.org/manual/5.5/) — language, standard library, C API; section 8 lists incompatibilities.
- [Lua 5.4 reference manual](https://www.lua.org/manual/5.4/) — still the version most hosts embed.
- [Lua version history](https://www.lua.org/versions.html) — what changed in each release.
- [LuaJIT documentation](https://luajit.org/extensions.html) — extensions, FFI, `jit.*`, and [status](https://luajit.org/status.html).
- [LuaRocks documentation](https://github.com/luarocks/luarocks/blob/main/docs/index.md) — rockspec format, `luarocks init`, project trees.
- [Neovim Lua guide](https://neovim.io/doc/user/lua-guide.html) — `vim.api`, `vim.uv`, plugin structure.
- [Redis Lua scripting](https://redis.io/docs/latest/develop/programmability/eval-intro/) — `EVAL`, Functions, sandbox rules.
- [OpenResty lua-nginx-module docs](https://github.com/openresty/lua-nginx-module#readme) — phases, cosockets, `ngx.*` API.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Package manager | [LuaRocks](https://github.com/luarocks/luarocks) | MIT; project-local trees with `luarocks init` |
| Version manager | [hererocks](https://github.com/luarocks/hererocks) | MIT; installs any PUC Lua/LuaJIT + LuaRocks side by side |
| Language server, type checks | [lua-language-server](https://github.com/LuaLS/lua-language-server) | MIT; `---@` annotations, `--check` for CI |
| Lint | [luacheck](https://github.com/lunarmodules/luacheck) / [selene](https://github.com/Kampfkarren/selene) | MIT / MPL-2.0 |
| Format | [StyLua](https://github.com/JohnnyMorganz/StyLua) | MPL-2.0; `--check` in CI |
| Tests and coverage | [busted](https://github.com/lunarmodules/busted) + [LuaCov](https://github.com/lunarmodules/luacov) | MIT |
| Debugger | [lua-debug](https://github.com/actboy168/lua-debug) | MIT; VS Code debug adapter, 5.1-5.4 and LuaJIT |
| CI setup | [gh-actions-lua](https://github.com/leafo/gh-actions-lua) + [gh-actions-luarocks](https://github.com/leafo/gh-actions-luarocks) | MIT; version matrix on GitHub Actions |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); Lua via lua-language-server; stdio |
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |

No mature MCP server as of Nov 2026 for LuaRocks, busted, luacheck or StyLua; run them via shell.

## Learning (books, courses, guides)
- *Programming in Lua*, 4th ed. (Roberto Ierusalimschy, paid) — by Lua's author, covers 5.3; the first edition (5.0) is [free online](https://www.lua.org/pil/contents.html).
- [Lua Programming Gems](https://www.lua.org/gems/) — idioms and performance chapters (paid book, free sample chapters).
- [Lua-users wiki](http://lua-users.org/wiki/) — patterns, sample code, library catalog (older pages predate 5.3).
- [Learn X in Y minutes: Lua](https://learnxinyminutes.com/lua/) — quick syntax refresher.

## Quick references and cheat sheets
- [Lua 5.4 short reference (manual index)](https://www.lua.org/manual/5.4/#index) — every function and C API entry.
- [LuaLS annotations](https://luals.github.io/wiki/annotations/) — `---@class`, `---@param`, generics.

## Communities / where experts answer
- [lua-l mailing list](https://www.lua.org/lua-l.html) — the authors and core users.
- [Stack Overflow `lua` tag](https://stackoverflow.com/questions/tagged/lua) — specific questions.
- [r/lua](https://www.reddit.com/r/lua/) and [r/neovim](https://www.reddit.com/r/neovim/) — news and plugin help.
