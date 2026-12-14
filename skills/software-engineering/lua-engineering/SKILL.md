---
name: lua-engineering
description: Production Lua - Lua 5.4 and 5.5 (global declarations, read-only for-loop variables), LuaJIT and Lua 5.1 differences, embedded Lua in hosts (Wireshark dissectors, Neovim plugins and config, Redis and Valkey scripts, nginx/OpenResty, game engines such as LOVE, Defold, Roblox Luau), tables and metatables, modules and require, error handling with pcall/xpcall/error, coroutines, LuaRocks and rockspecs, StyLua, luacheck or selene, lua-language-server annotations, busted tests, language traps, and the C API. Use when writing, reviewing, testing or debugging .lua files or .rockspec packages, writing a Neovim plugin, Wireshark Lua dissector, Redis script, OpenResty handler or game script, embedding Lua in a C or C++ program, or porting code between Lua versions and LuaJIT. Mots-clés FR — programmation en Lua, script Lua, plugin Neovim, LuaJIT, coroutines, tables et métatables, scripts de jeu, Redis, OpenResty, tests unitaires Lua, débogage Lua, portage de code, langage embarqué
license: MIT
---

# Lua Engineering

Lua is almost always embedded: **the host decides the dialect, the standard library and the
rules.** Identify the host and its Lua version before writing a line; follow the repo's
existing style, formatter and test runner first.

## 1. Version and dialect check (do first)

- Standalone: `lua -v`, `luajit -v`. Embedded: ask the host (`print(_VERSION)`, plus
  `jit and jit.version` for LuaJIT). Current as of Nov 2026: **Lua 5.5.1** (5.5.0 released
  Dec 2025; check lua.org), Lua 5.4.x still the most deployed PUC version; **LuaJIT 2.1** is a
  rolling release from git (no tarballs: pin a commit).
- Lua 5.5 incompatibilities: `global` is a reserved word; `for` loop control variables are
  read-only (copy to a local to modify); a nil error object becomes a string message; GC
  tuning uses `collectgarbage("param", ...)` instead of the "incremental"/"generational"
  argument lists; C API `lua_newstate` takes a seed argument. Tooling (StyLua, luacheck,
  lua-language-server) may lag 5.5 syntax: check before adopting `global` declarations.

| Host | Dialect | Notes |
|---|---|---|
| Wireshark 4.4+ | Lua 5.4 (5.3 accepted) | Dissector API: `wireshark` skill |
| Neovim 0.12 | LuaJIT (5.1 + extensions) | `vim.api`, `vim.uv`, `vim.keymap`; LuaLS with `runtime.version = "LuaJIT"` |
| Redis / Valkey `EVAL`, `FUNCTION` | Lua 5.1 sandbox | Deterministic, keys only via `KEYS`/`ARGV`, no globals, short scripts block the server |
| nginx / OpenResty, Kong, APISIX | LuaJIT (OpenResty fork) | Never block: cosockets only, no `io`/luasocket in request phases |
| LOVE, Defold, Solar2D | LuaJIT / 5.1 semantics | Per-platform: check the engine docs |
| Roblox | Luau | Gradual types, different stdlib; not drop-in Lua |
| Pandoc filters, HAProxy, tio, Nmap NSE | PUC Lua 5.3/5.4 | Depends on the build: check the host's `_VERSION` |

Version feature map: 5.2 added `goto`, `_ENV` (no `setfenv`), `table.unpack`, `load` with env;
5.3 integers, `//`, bitwise operators, `utf8`, `string.pack`; 5.4 `<const>`, `<close>`,
`warn`, generational GC, `coroutine.close`; 5.5 `global` declarations, `table.create`.
LuaJIT is 5.1 plus `goto`, `bit` library, FFI, some 5.2 features; no integers, no `//`, no
`&|~` operators, no `utf8`. Cross-version code: lua-compat-5.3 or stick to the 5.1 subset.

## 2. Project setup

```bash
luarocks init --lua-version=5.4        # project-local tree in ./lua_modules + ./luarocks wrapper
./luarocks install --deps-only myproj-dev-1.rockspec
./luarocks test                        # runs busted per the rockspec test section
```

- Commit: `*.rockspec` (pin dependency ranges, e.g. `"penlight >= 1.14, < 2"`), `.luarc.json`
  (LuaLS: runtime version, globals such as `vim`), `.luacheckrc` (`std = "lua54"` or
  `"luajit"`, `globals`, `max_line_length`), `.stylua.toml` (`syntax = "Lua54"` or
  `"LuaJIT"`), `.busted`. Ignore `lua_modules/`, `luarocks`, `luacov.*.out`.
- Layout: `src/myproj/init.lua` + submodules, `spec/*_spec.lua`, `rockspec` mapping module
  names to files. `require("myproj.util")` resolves via `package.path` (`?.lua;?/init.lua`);
  `LUA_PATH="./src/?.lua;./src/?/init.lua;;"` (`;;` keeps the default).
- Gates in CI: `stylua --check .`, `luacheck .` (or `selene .`),
  `lua-language-server --check=. --checklevel=Warning`, `busted --coverage` (luacov).
  Run the matrix of Lua versions the host can embed (`leafo/gh-actions-lua` + `gh-actions-luarocks`).
- Annotations (`---@class`, `---@param x integer`, `---@return string|nil, string? err`) give
  LuaLS type checks without a compile step; Teal adds a real typed dialect if wanted.

## 3. Idioms

- Everything `local`: functions, module tables, cached library functions in hot paths
  (`local insert = table.insert`). Modules return a table (`local M = {} ... return M`), never
  set globals. Strict mode in development: a `__newindex`/`__index` guard on `_G` or luacheck.
- Classes: a metatable with `__index` pointing at the method table;
  `function Class.new(...) return setmetatable({...}, Class) end`; call methods with `:`.
  Inheritance one level deep at most; prefer composition.
- Expected failures return `nil, err` (like `io.open`); programmer errors call `error`.
  Wrap at boundaries: `local ok, err = xpcall(fn, debug.traceback, ...)`. Error objects can be
  tables (`error({code = "ENOENT", msg = ...}, 2)`); level 2 blames the caller.
- Resources: 5.4+ `local f <close> = assert(io.open(p))` (needs a `__close` metamethod, files
  have one); 5.1/LuaJIT: `pcall` + explicit close.
- Build strings with a buffer table and `table.concat`, not `..` in a loop (strings are
  immutable; each `..` copies). Use `string.format("%q", s)` to serialize strings safely.
- Coroutines for generators (`coroutine.wrap`) and for async on an event loop (luv, OpenResty
  cosockets, Neovim `vim.uv` callbacks resumed into coroutines). "attempt to yield across a
  C-call boundary": PUC 5.1 cannot yield through `pcall` or metamethods (5.2+ and LuaJIT can);
  C functions must use `lua_callk`/`lua_pcallk`/`lua_yieldk` continuations to be yieldable.
- Varargs with nils: `select("#", ...)` and `table.pack(...)` (`.n`), not `#{...}`.

## 4. Traps

| Trap | Fix |
|---|---|
| Typo assigns a new global (`lenght = 1`) | `local` by default; luacheck/selene in CI; 5.5 `global` declarations |
| `#t` on a table with holes is any border, not the count | Track `n` explicitly or use `table.pack`; never store `nil` in arrays |
| `ipairs` stops at the first `nil` | Keep arrays dense; use `for i = 1, t.n` |
| 1-based indexing; `string.sub(s, 0)` treats 0 as 1 | Write `1, #t`; off-by-one checks in tests for both ends |
| `0` and `""` are truthy | Compare explicitly (`if n ~= 0`) |
| `a and b or c` returns `c` when `b` is false/nil | Use a plain `if` |
| `.` vs `:` mixed up (`obj.method()` loses `self`) | `:` for methods; LuaLS flags it |
| `/` always yields a float (5.3+): `10/2 == 5.0`, `tostring` shows `5.0` | `//` for integer division; `math.tointeger` |
| `string.find(s, ".")` treats `.` as a pattern | `string.find(s, ".", 1, true)` for plain search; escape `%` patterns |
| Lua patterns are not regex (no `\|`, no `{n}`) | LPeg or `lrexlib` for real grammars |
| Shared mutable default via upvalue or module table | Copy tables you return; document ownership |
| `pairs` order is unspecified | Sort keys before output or comparison |
| Float table keys: `t[1.0]` is `t[1]` (5.3+), NaN key errors | Normalize keys; never key by float measurements |
| Comparing numbers and strings: `1 == "1"` is false, `1 < "2"` errors | `tonumber` at input boundaries |
| LuaJIT: code runs but slow (trace aborts, NYI functions) | `luajit -jv` / `-jdump`; avoid NYI built-ins in hot loops; keep FFI cdata alive while C uses it |
| 5.1/LuaJIT `unpack`, `loadstring`, `setfenv` vs 5.2+ `table.unpack`, `load`, `_ENV` | `local unpack = table.unpack or unpack`; pick one dialect per codebase |

## 5. Testing

busted (`describe`/`it`, `assert.are.same` for deep equality, `spy`, `stub`, `mock`,
`finally` for cleanup) with luacov coverage. Keep host APIs behind thin adapters so tests run
on plain Lua: Neovim plugins run busted under Neovim with `nlua` or use `mini.test`/plenary;
Wireshark dissectors test through `tshark` golden files (`wireshark` skill); OpenResty with
`Test::Nginx`. Strategy: `testing-strategy`.

## 6. C API basics (embedding and extending)

```c
lua_State *L = luaL_newstate();
luaL_openlibs(L);                        /* or open only the libraries the sandbox allows */
if (luaL_loadfile(L, "init.lua") || lua_pcall(L, 0, 0, 0)) {
    fprintf(stderr, "%s\n", lua_tostring(L, -1)); lua_pop(L, 1);
}
```

- The stack is the interface: check arguments with `luaL_checkinteger`/`luaL_checkstring`,
  keep it balanced (assert `lua_gettop` in debug builds), push results and return their count.
- Modules: `int luaopen_mymod(lua_State *L) { luaL_newlib(L, funcs); return 1; }`.
- Userdata: `luaL_newmetatable` + `luaL_setmetatable` + `luaL_checkudata`; free in `__gc` (and
  `__close` on 5.4+); keep Lua references in the registry (`luaL_ref`), never raw pointers to
  Lua strings past the stack slot's life.
- Always run untrusted or host-facing code through `lua_pcall` with a message handler; Lua
  errors `longjmp` through C++ frames (skipping destructors) unless Lua is compiled as C++.
  C++ bindings: sol2 or LuaBridge3. Rust: mlua. Go: gopher-lua. Python: lupa.
- Sandboxing: load untrusted chunks with a restricted environment table (`load(code, name,
  "t", env)`; mode `"t"` rejects precompiled bytecode, which can crash the VM), and limit
  time with `lua_sethook` count hooks. Bytecode is not portable across versions.
- Binaries are not ABI-compatible across Lua versions; recompile C modules per version.

Libraries and frameworks by domain (web, games, editors, data, networking, security, embedded,
interop): [references/ecosystem.md](references/ecosystem.md).

For game design, loops, and shipping (LÖVE and others), see `game-development`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The target host and its Lua dialect are stated, and the code runs on that exact version
  (CI matrix covers every version the code claims to support).
- `stylua --check`, luacheck or selene, and the lua-language-server check pass with no new
  globals.
- busted tests pass with coverage on the changed modules; host-specific code is tested in its
  host (tshark, Neovim, OpenResty) at least once.
- C API code keeps the stack balanced, protects every call with `lua_pcall`, and loads
  untrusted code in text mode with a restricted environment.
