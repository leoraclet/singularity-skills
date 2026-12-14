---
name: javascript-engineering
description: Modern JavaScript practice across runtimes — current ECMAScript features, ESM, Node.js LTS, Deno and Bun, npm and pnpm with lockfiles, Biome or ESLint plus Prettier, Vitest and node:test, JSDoc type checking without a TS build, event-loop and async traps, language gotchas (coercion, number precision, sort, this), and JS security traps (prototype pollution, eval and vm, ReDoS, command injection, npm supply chain). Use when writing, reviewing, or setting up plain JS or a Node.js, Deno, or Bun project, choosing a runtime or package manager, hardening dependencies, debugging a JS-specific gotcha, or picking a JS library for a domain. Also for unhandled promise rejections crashing a Node app. Mots-clés FR — développement JavaScript, programmation JS, Node.js, gestionnaire de paquets, npm, tests unitaires JS, asynchrone, promesses, sécurité des dépendances, débogage JavaScript, chaîne d'approvisionnement, module ESM, promesse non gérée, plantage Node
license: MIT
---

# JavaScript Engineering

Follow the repo's existing runtime, package manager, and tools first; defaults below are for new
code. TypeScript-specific rules (tsconfig, narrowing, `exports` maps, async pitfalls table, Result
unions): `typescript-engineering`. Browser UI, state, rendering: `frontend-engineering`.

## Project setup

```bash
pnpm init && pnpm pkg set type=module          # ESM; or npm, follow the lockfile already present
pnpm add -D @biomejs/biome vitest              # or eslint + prettier if the repo uses them
pnpm exec biome init ; pnpm exec biome check --write . ; pnpm exec vitest run
node --run test ; node --watch src/main.js ; node --env-file=.env src/main.js
```

- Runtime: **Node.js active LTS** for production (even majors; check
  nodejs.org/en/about/previous-releases). Pin it (`engines`, `.nvmrc` / `.node-version`, CI matrix).
  Deno 2 (secure-by-default permissions, built-in fmt/lint/test) and Bun (fast installs, test runner)
  are fine when the team chooses them; verify Node-API and native-addon compatibility first.
- One package manager per repo, set by `packageManager` in package.json; commit the lockfile; CI
  installs with `npm ci` / `pnpm install --frozen-lockfile`.
- Plain JS that should stay plain: add `// @ts-check` or `checkJs` + JSDoc types and run
  `tsc --noEmit` in CI. Anything larger than scripts: prefer TypeScript.
- Prefer built-ins over packages: `fetch`, `AbortSignal.timeout()`, `structuredClone`,
  `node:util` `parseArgs` / `styleText`, `node:test`, `crypto.randomUUID()`, `URL`, `Intl`.

## Language idioms (current ECMAScript)

- `const` by default, `let` when reassigned, never `var`. `===` always (only `== null` is idiomatic).
- `?.`, `??` (not `||` when `0`/`""` are valid), `??=`, `Object.hasOwn`, `.at(-1)`, `Object.groupBy`,
  `toSorted`/`toReversed`/`with` (non-mutating), `Array.fromAsync`, `Promise.withResolvers`,
  Set methods (`union`, `intersection`), iterator helpers (`.map/.filter/.take` on iterators).
- Classes with `#private` fields; modules over namespaces; named exports over default exports.
- Check feature support for your target (node.green, caniuse); new editions are mostly library
  additions, so a polyfill or a newer runtime is usually the fix, not a transpiler.

## Correctness traps

| Trap | Fix |
|---|---|
| `[10, 9, 1].sort()` sorts as strings | `toSorted((a, b) => a - b)`; `localeCompare` / `Intl.Collator` for text |
| `0.1 + 0.2 !== 0.3`; money in floats | Integer minor units or a decimal library; `Number.isSafeInteger` checks |
| IDs above 2^53 lose digits in `JSON.parse` | Send as strings, or `BigInt` with a reviver (source-text access) |
| `parseInt("08")`, `Number("")` is `0` | `Number.parseInt(s, 10)`; validate with a schema at the boundary |
| `this` lost when passing `obj.method` | Arrow function or `.bind`; class fields as arrows for callbacks |
| `typeof null === "object"`, `NaN !== NaN` | `x === null`, `Number.isNaN`, `Array.isArray` |
| `for…in` walks inherited keys | `for…of Object.entries(o)` |
| `Date` months 0-based, local-time parsing | Store UTC ISO strings; Temporal where supported, else date-fns / Luxon |
| Shallow copy via spread mutates nested data | `structuredClone` |
| Blocking the event loop (sync crypto/fs, huge `JSON.parse`, tight loops) | Async APIs, `worker_threads` / piscina for CPU work; watch event-loop lag |
| `await` in a loop where order doesn't matter | `Promise.all` with a concurrency limit (see `typescript-engineering`) |
| Fire-and-forget timers/listeners leak | `AbortSignal` on `addEventListener`, `fetch`, `setTimeout` (`timers/promises`); remove on teardown |

## Security traps

| Trap | Fix |
|---|---|
| Prototype pollution: deep merge / `obj[key] = v` with user keys (`__proto__`, `constructor`) | Use `Map` or `Object.create(null)` for dictionaries; reject those keys; schema-validate; `--disable-proto=delete` on Node |
| `eval`, `new Function`, `setTimeout("string")` | Never on untrusted input; CSP without `unsafe-eval` in browsers |
| `node:vm` used as a sandbox | It is not a security boundary; use a separate process/isolate with OS limits |
| ReDoS: nested quantifiers `(a+)+` on user input | Linear regexes, input length caps, lint for unsafe regex; avoid building regex from input |
| `child_process.exec` with interpolated input | `execFile`/`spawn` with an args array, no shell |
| Path traversal from `path.join(root, userPath)` | `path.resolve` then verify the result starts with `root + path.sep` |
| `Math.random()` for tokens; `===` on secrets | `crypto.getRandomValues` / `randomUUID`; `crypto.timingSafeEqual` |
| `innerHTML` / `dangerouslySetInnerHTML` with user data | `textContent`; DOMPurify when HTML is required (see `frontend-engineering`) |

**Supply chain:** commit the lockfile and install frozen in CI; keep dependency install scripts
off by default (`npm ci --ignore-scripts`, pnpm `allowBuilds` allowlist); delay brand-new versions
(pnpm `minimumReleaseAge`); run `npm audit` / `pnpm audit` or OSV-Scanner in CI; review new
dependencies before adding (maintainers, install scripts, size; `tool-selection`); publish with
npm provenance / trusted publishing; scope tokens. Deno and Node `--permission` restrict fs/net
for scripts that don't need them. Deeper review: `secure-code-review`, `release-and-dependencies`.

## Errors and logging

`throw new Error(msg, { cause })`, subclass for domain errors, never throw strings. Handle
`unhandledRejection` / `uncaughtException` only to log and exit (state is unknown). Structured
JSON logs with pino in services; no `console.log` left in libraries. Graceful shutdown on
`SIGTERM`: stop accepting, drain, close pools, then exit.

## Testing

Vitest for apps and libraries (fast, ESM-native, watch mode, coverage via `--coverage`);
`node:test` + `node:assert/strict` for zero-dependency packages and scripts. Mock the network at
the HTTP layer (MSW, undici `MockAgent`), use fake timers for time, fast-check for property tests.
Browser flows: Playwright. Strategy and what to test: `testing-strategy`, `test-driven-development`.

## Performance

Measure first (`node --cpu-prof`, `--heap-prof`, Chrome DevTools flame graphs):
`performance-optimization`. Keep object shapes stable (initialize all fields in the constructor),
avoid `delete` on hot objects, stream large files (`node:stream/promises` `pipeline`), and prefer
`for…of` over chains that allocate on hot paths only after profiling says so.

## Interop

Native code: Node-API via napi-rs (Rust) or node-addon-api (C++); WebAssembly for portable
compute (wasm-bindgen from Rust). CommonJS interop: Node can `require()` synchronous ESM;
`import` of CJS gives `module.exports` as the default export. Publish ESM-only unless a consumer
requires CJS.

Libraries and frameworks by domain (GUI, graphics, simulation, data, AI, networking, security, ...): [references/ecosystem.md](references/ecosystem.md).

Regex flags (u, v, g lastIndex), escaping and ReDoS: `regular-expressions`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Lockfile committed and CI installs frozen with scripts restricted; `biome check` (or ESLint +
`prettier --check`) and the tests pass on the pinned Node LTS; `tsc --noEmit` passes if
`checkJs`/TS is used; `npm audit` / OSV shows no unaddressed high-severity issues; no `eval`,
shell-interpolated commands, or user-keyed object writes without a guard.
