---
name: typescript-engineering
description: Production TypeScript and Node.js practice — strict tsconfig, modeling data with discriminated unions and narrowing instead of casts, runtime validation at boundaries (zod, valibot), ESM and module resolution, error handling, async and promise pitfalls, linting and formatting, and testing with Vitest. Use when writing, reviewing, or configuring TypeScript or Node.js code, fixing type errors, setting up tsconfig or a package build, or debugging module resolution and async bugs. Mots-clés FR — développement TypeScript, programmation en TypeScript, erreurs de typage, configuration tsconfig, Node.js, validation de données, asynchrone, tests unitaires, module ESM, débogage, typage strict, build
license: MIT
---

# TypeScript Engineering

Follow the repo's existing tools and conventions first; defaults below are for new code.

## tsconfig essentials

```jsonc
{ "compilerOptions": {
    "strict": true, "noUncheckedIndexedAccess": true, "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true, "verbatimModuleSyntax": true, "isolatedModules": true,
    "module": "NodeNext", "moduleResolution": "NodeNext",   // Node apps/libs; "bundler" for bundled frontends
    "target": "ES2022", "types": ["node"], "skipLibCheck": true } }
```

Type-check in CI with `tsc --noEmit` (bundlers like esbuild/Vite strip types without checking).
Set `target`, `module`, `types`, and `rootDir` explicitly; defaults changed in 6.0.

## TypeScript 6 and 7

TS 6.0 is the last JavaScript-based compiler; TS 7 (`typescript` on npm, `tsc`) is the native Go
port, ~10x faster. Upgrade path: move to 6.0, clear every deprecation (`ignoreDeprecations`
is a stopgap only), then 7.

| 6.0 change | Action |
|---|---|
| Defaults: `strict` true, `module` esnext, `target` latest ES, `types` `[]`, `rootDir` = tsconfig dir, `noUncheckedSideEffectImports` true | List `"types": ["node", ...]` (globals vanish otherwise); set `rootDir` if output paths moved |
| Deprecated in 6, errors in 7: `target: es5`, `downlevelIteration`, `moduleResolution: node`/`node10`, `baseUrl`, `esModuleInterop: false`, `alwaysStrict: false`, `module Foo {}` namespaces, import `asserts` | ES2015+ target; `nodenext` or `bundler`; `paths` with relative targets instead of `baseUrl`; `namespace`; import `with` |
| Removed: `outFile`, `moduleResolution: classic`, `module: amd`/`umd`/`system`/`none` | ESM output; a bundler for single-file or legacy formats |
| `tsc file.ts` with a tsconfig present errors | Use the config, or `--ignoreConfig` |

TS 7.0 has **no programmatic API** (planned for 7.1): tools that import `typescript`
(typescript-eslint, ts-morph, framework template checkers for Vue/Svelte/Astro/Angular) keep
6.0 alongside via the `@typescript/typescript6` alias. Type-checking runs in parallel
(`--checkers`, default 4); pin the value across machines if diagnostics differ.

## Types that catch bugs

- Model states as **discriminated unions** (`{ status: "ok"; data: T } | { status: "error"; error: E }`)
  and narrow with `switch`; add an exhaustive check (`const _: never = x`).
- `unknown` over `any`; narrow with type guards. `as` casts and `!` are claims the compiler can't
  check. Each one needs a reason. Prefer `satisfies` to check literals without widening.
- Branded types for IDs/units that must not mix (`type UserId = string & { __brand: "UserId" }`).
- Types vanish at runtime: validate external data (HTTP, env, files, `JSON.parse`) with zod /
  valibot / ArkType and derive the type from the schema (`z.infer`).

## Async pitfalls

| Pitfall | Fix |
|---|---|
| Floating promise (not awaited) | Await it, or `void` it deliberately; lint `@typescript-eslint/no-floating-promises` |
| `forEach(async …)` | `for…of` with await (sequential) or `Promise.all(map(...))` (parallel) |
| `Promise.all` fails fast, others keep running | `Promise.allSettled` when you need every result; `AbortController` to cancel |
| Unbounded parallelism over big lists | Limit concurrency (p-limit or batching) |
| Unhandled rejection crashes Node | Handle at the top level; don't swallow |

## Errors

Throw `Error` subclasses (never strings); `catch (e)` is `unknown`, so narrow before use;
`new Error(msg, { cause: e })` to keep the chain. For expected failures in domain code, a
`Result`-style union is clearer than exceptions.

## Modules and packaging

- ESM by default (`"type": "module"`); with NodeNext, relative imports need `.js` extensions.
- Libraries: `exports` map in package.json with `types`; build with tsc or tsup; check with
  `publint` and `@arethetypeswrong/cli`.
- Node ≥ 22.18 runs `.ts` files directly by type stripping (no type check): fine for scripts;
  set `"erasableSyntaxOnly": true` so `enum`, `namespace`, and parameter properties are rejected
  at compile time; `tsx` for older Node.
- Run production on Node Active or Maintenance LTS only (nodejs.org/en/about/previous-releases;
  e.g. Nov 2026: 22, 24, 26; from Node 27, one major per year).

## Tooling and tests

ESLint with typescript-eslint (type-aware rules) + Prettier, or Biome for both. Tests: Vitest
(or `node:test`); `expectTypeOf` for type-level tests of library APIs.

Libraries and frameworks by domain: see `javascript-engineering` [ecosystem](../javascript-engineering/references/ecosystem.md).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

`tsc --noEmit`, the linter, and tests pass in CI; no new `any`, `as`, or `!` without a stated
reason; external inputs are schema-validated; the build passes without `ignoreDeprecations`.
