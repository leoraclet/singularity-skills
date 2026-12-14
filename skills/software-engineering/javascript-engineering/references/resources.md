# JavaScript Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [ECMA-262 (ECMAScript spec, living draft)](https://tc39.es/ecma262/) — normative language semantics; yearly editions (17th = ES2026).
- [MDN JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript) — reference and guides for every built-in.
- [Node.js API docs](https://nodejs.org/docs/latest/api/) — modules, streams, `node:test`, [permission model](https://nodejs.org/api/permissions.html).
- [Node.js releases](https://nodejs.org/en/about/previous-releases) — LTS lines and end-of-life dates.
- [Deno docs](https://docs.deno.com/) / [Bun docs](https://bun.com/docs) — alternative runtimes.
- [npm docs](https://docs.npmjs.com/) — `npm ci`, [audit](https://docs.npmjs.com/cli/commands/npm-audit), [provenance](https://docs.npmjs.com/generating-provenance-statements).
- [WinterTC](https://wintertc.org/) — Ecma TC55, common API surface for server-side runtimes.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Package manager | [pnpm](https://pnpm.io/) / npm | MIT / Artistic-2.0; pnpm strict node_modules, build-script allowlist, `minimumReleaseAge` |
| Lint + format in one | [Biome](https://biomejs.dev/) | MIT/Apache-2.0; fast default for new repos |
| Lint (largest plugin ecosystem) | [ESLint](https://eslint.org/docs/latest/) + [Prettier](https://prettier.io/) | MIT; flat config |
| Fast linter | [Oxlint](https://oxc.rs/) | MIT; ESLint-compatible rules, run alongside or instead |
| Tests | [Vitest](https://vitest.dev/) / `node:test` | MIT; `node:test` needs no dependency |
| HTTP mocking | [MSW](https://github.com/mswjs/msw) | MIT; works in Node and browser |
| Property tests | [fast-check](https://github.com/dubzzz/fast-check) | MIT |
| Bundling / transpile | [esbuild](https://github.com/evanw/esbuild) / [Vite](https://github.com/vitejs/vite) | MIT |
| Dependency risk review | [npq](https://github.com/lirantal/npq) / [Socket](https://github.com/socketdev/socket-cli) | Apache-2.0 / free tier (paid plans); flags install scripts, typosquats |
| Repo security posture | [OpenSSF Scorecard](https://openssf.org/projects/scorecard/) | Apache-2.0 |
| ReDoS lint | [eslint-plugin-regexp](https://github.com/ota-meshi/eslint-plugin-regexp) | MIT; `no-super-linear-backtracking` flags catastrophic patterns |
| Feature support | [node.green](https://node.green/) / [caniuse](https://caniuse.com/) / [compat-table](https://compat-table.github.io/compat-table/es2016plus/) | Free |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Version-specific library docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; check the version it returns |
| Symbol navigation, references, renames | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); typescript-language-server covers JS; stdio |

No mature MCP server as of Nov 2026 for npm/pnpm, Biome, ESLint or Vitest; run them via shell.

## Learning (books, courses, guides)
- [javascript.info](https://javascript.info/) — thorough modern tutorial, language and browser.
- [Eloquent JavaScript](https://eloquentjavascript.net/) — free book, fundamentals to Node.
- [Exploring JS (Axel Rauschmayer)](https://exploringjs.com/) — free books on each ECMAScript edition.
- [You Don't Know JS Yet](https://github.com/getify/You-Dont-Know-JS) — scope, closures, `this`, types in depth.
- [OWASP Node.js Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Nodejs_Security_Cheat_Sheet.html) and [Prototype Pollution Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html).

## Quick references and cheat sheets
- [MDN JavaScript reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript) — per-method syntax and support tables.
- [e18e](https://e18e.dev/) — lighter, native replacements for common dependencies.

## Communities / where experts answer
- [OpenJS Foundation collaboration](https://openjsf.org/collaboration) — Node.js and project working groups.
- [Node.js Discord](https://discord.gg/nodejs) — help channels.
- [Stack Overflow `javascript` tag](https://stackoverflow.com/questions/tagged/javascript) — specific questions.
