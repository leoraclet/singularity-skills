# TypeScript Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html) — narrowing, unions, generics.
- [TSConfig reference](https://www.typescriptlang.org/tsconfig/) — every compiler option explained.
- [Announcing TypeScript 6.0](https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) — new defaults, deprecations removed in 7.0, migration notes.
- [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) — native Go compiler, `@typescript/typescript6` side-by-side setup, missing API until 7.1.
- [TypeScript: Modules reference](https://www.typescriptlang.org/docs/handbook/modules/reference.html) — NodeNext vs bundler resolution.
- [Node.js docs](https://nodejs.org/docs/latest/api/) — ESM, `node:test`, type stripping (`typescript.md`).
- [Node.js releases](https://nodejs.org/en/about/previous-releases) — LTS schedule and supported versions.
- [Node.js packages: exports](https://nodejs.org/api/packages.html) — `exports` map and conditional exports.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Lint (type-aware) | [typescript-eslint](https://typescript-eslint.io/) | MIT; `no-floating-promises`, strict configs |
| Format | [Prettier](https://prettier.io/) | MIT |
| Lint + format in one | [Biome](https://biomejs.dev/) | MIT/Apache-2.0; fast, fewer type-aware rules |
| Tests | [Vitest](https://vitest.dev/) | MIT; `expectTypeOf` for type tests |
| Runtime validation | [Zod](https://zod.dev/) / [Valibot](https://valibot.dev/) / [ArkType](https://arktype.io/) | MIT; Valibot smallest bundle |
| Run TS directly | [tsx](https://github.com/privatenumber/tsx) | MIT; for Node without type stripping |
| Library build | [tsup](https://tsup.egoist.dev/) / tsc | MIT; tsup in maintenance, [tsdown](https://tsdown.dev/) is its successor |
| Package checks | [publint](https://publint.dev/) / [Are the types wrong?](https://arethetypeswrong.github.io/) | MIT; exports and types resolution |
| Concurrency limiting | [p-limit](https://github.com/sindresorhus/p-limit) | MIT |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); LSP-backed, typescript-language-server for TS/JS; stdio |

No mature MCP server as of Nov 2026 for tsc, ESLint or Vitest; run them via shell.

## Learning (books, courses, guides)
- [Total TypeScript](https://www.totaltypescript.com/) — free tutorials plus paid workshops on advanced types.
- *Effective TypeScript*, 2nd ed. (Dan Vanderkam) — 80+ specific items on using the type system well.
- [Type Challenges](https://github.com/type-challenges/type-challenges) — exercises for type-level programming.
- [MDN: Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises) — async semantics, `Promise.allSettled`, `AbortController`.

## Quick references and cheat sheets
- [TypeScript cheat sheets](https://www.typescriptlang.org/cheatsheets/) — official one-page references.
- [TypeScript Playground](https://www.typescriptlang.org/play) — reproduce and share type errors.

## Communities / where experts answer
- [TypeScript Community Discord](https://discord.com/invite/typescript) — active help channels.
- [Stack Overflow `typescript` tag](https://stackoverflow.com/questions/tagged/typescript) — specific type errors.
