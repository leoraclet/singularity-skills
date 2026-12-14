# JavaScript / TypeScript ecosystem by domain

Defaults are the common, well-maintained choice as of late 2026 (all checked active); follow the
repo's existing stack first. FOSS unless marked (paid). Libraries listed here work from both JS and
TS; most ship their own types.

## Contents
Web backend · Web frontend · CLI/TUI · GUI desktop · Mobile · Graphics/rendering & games · Audio/media · Data visualization · Data science & scientific computing · AI/ML & LLM clients · Networking & communication · Cybersecurity & cryptography · Databases/ORM · Concurrency/async · Testing · Build & tooling · Interop/FFI · Embedded/systems

## Web backend

| Need | Default pick | Alternatives | Notes (license, maturity, why) |
|---|---|---|---|
| HTTP API on Node | [Fastify](https://github.com/fastify/fastify) | [Express](https://github.com/expressjs/express) 5 | MIT; Fastify faster, schema-based validation and serialization; Express is the most known |
| Multi-runtime / edge (Workers, Deno, Bun, Node) | [Hono](https://github.com/honojs/hono) | — | MIT; Web-standard `Request`/`Response`, small |
| Opinionated, DI, large teams | [NestJS](https://github.com/nestjs/nest) | — | MIT; Angular-style modules; heavier |
| Type-safe client-server RPC (TS monorepo) | [tRPC](https://github.com/trpc/trpc) | Hono RPC, oRPC | MIT; no codegen; use OpenAPI when clients are not TS |
| Full-stack meta-framework | [Next.js](https://github.com/vercel/next.js) | [Nuxt](https://github.com/nuxt/nuxt), [SvelteKit](https://github.com/sveltejs/kit), [React Router](https://github.com/remix-run/react-router) framework mode | MIT; pick the one matching the UI framework |
| Auth | [Better Auth](https://github.com/better-auth/better-auth) | [openid-client](https://github.com/panva/openid-client) for plain OIDC | MIT; self-hosted sessions, OAuth, passkeys |
| Security headers | [helmet](https://github.com/helmetjs/helmet) | `@fastify/helmet` | MIT |
| Logging | [pino](https://github.com/pinojs/pino) | — | MIT; fast structured JSON logs |
| Job queues | [BullMQ](https://github.com/taskforcesh/bullmq) | pg-boss (Postgres) | MIT; Redis-backed |
| Observability | [OpenTelemetry JS](https://opentelemetry.io/docs/languages/js/) | — | Apache-2.0; traces, metrics, logs |

API design itself: `api-design`.

## Web frontend

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| UI framework | [React](https://github.com/facebook/react) | [Vue](https://github.com/vuejs/core), [Svelte](https://github.com/sveltejs/svelte), [Angular](https://github.com/angular/angular), [Solid](https://github.com/solidjs/solid) | MIT; React has the largest ecosystem; follow the team |
| Content sites, islands | [Astro](https://github.com/withastro/astro) | — | MIT; ships little JS by default |
| Dev server / app bundler | [Vite](https://github.com/vitejs/vite) | — | MIT; de facto standard |

State, rendering, forms, performance: `frontend-engineering`; accessibility: `web-accessibility`.

## CLI/TUI

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Argument parsing | `node:util` `parseArgs` | [Commander](https://github.com/tj/commander.js), [yargs](https://github.com/yargs/yargs) | Built-in for small tools; Commander for subcommands and help |
| Interactive prompts | [Clack](https://github.com/bombshell-dev/clack) | Inquirer | MIT |
| Rich TUI | [Ink](https://github.com/vadimdemedes/ink) | — | MIT; React components in the terminal |
| Colors | `node:util` `styleText` | chalk | Built-in respects `NO_COLOR` |
| Running subprocesses | `node:child_process` `execFile` | [execa](https://github.com/sindresorhus/execa) | MIT; no shell, args array |

## GUI desktop

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Cross-platform desktop app, small binary | [Tauri](https://github.com/tauri-apps/tauri) 2 | — | Apache-2.0/MIT; system webview + Rust backend; also targets mobile |
| Full Node in the app, identical Chromium everywhere | [Electron](https://github.com/electron/electron) | — | MIT; large binaries; enable `contextIsolation`, sandbox, no `nodeIntegration` in renderers |

## Mobile

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Native UI from React | [React Native](https://github.com/facebook/react-native) + [Expo](https://github.com/expo/expo) | — | MIT; Expo is the recommended way to start, EAS builds (paid tiers) |
| Wrap an existing web app | [Capacitor](https://github.com/ionic-team/capacitor) | Tauri mobile | MIT; webview + native plugins |

## Graphics/rendering & games

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| General 3D on the web | [three.js](https://github.com/mrdoob/three.js) | [Babylon.js](https://github.com/BabylonJS/Babylon.js) | MIT / Apache-2.0; three.js largest community, WebGPU renderer; Babylon more batteries (physics, editor) |
| 3D in React | [react-three-fiber](https://github.com/pmndrs/react-three-fiber) | — | MIT; declarative three.js |
| 2D rendering | [PixiJS](https://github.com/pixijs/pixijs) | — | MIT; WebGL/WebGPU 2D |
| 2D games | [Phaser](https://github.com/phaserjs/phaser) | — | MIT; scenes, physics, input |
| Game engine with editor | [PlayCanvas](https://github.com/playcanvas/engine) | — | MIT engine; hosted editor (paid tiers) |
| Low-level GPU | [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API) | WebGL2 | Compute shaders; check browser support per target |

## Audio/media

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Audio graph, synthesis | [Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) | [Tone.js](https://github.com/Tonejs/Tone.js) | Tone.js (MIT) for music scheduling |
| Video transcoding in browser | [ffmpeg.wasm](https://github.com/ffmpegwasm/ffmpeg.wasm) | WebCodecs API | MIT wrapper, FFmpeg is LGPL/GPL; server side, call `ffmpeg` via `execFile` |

## Data visualization

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Quick exploratory and report charts | [Observable Plot](https://github.com/observablehq/plot) | [Vega-Lite](https://github.com/vega/vega-lite) | ISC / BSD-3; concise grammar of graphics |
| Bespoke, interactive visuals | [D3](https://github.com/d3/d3) | — | ISC; low-level, maximum control |
| Dashboards, many chart types | [Apache ECharts](https://github.com/apache/echarts) | [Chart.js](https://github.com/chartjs/Chart.js) | Apache-2.0 / MIT; canvas, handles large series |
| Large geospatial / point data | [deck.gl](https://github.com/visgl/deck.gl) | — | MIT; GPU layers |

Honest chart and figure rules: `technical-diagrams`, `data-analysis-statistics`.

## Data science & scientific computing

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| SQL analytics in browser/Node | [DuckDB-Wasm](https://github.com/duckdb/duckdb-wasm) | `@duckdb/node-api` | MIT; query Parquet/CSV/Arrow |
| Columnar data interchange | [Apache Arrow JS](https://github.com/apache/arrow-js) | — | Apache-2.0 |
| Math expressions, matrices, units, bignumbers | [math.js](https://github.com/josdejong/mathjs) | — | Apache-2.0; symbolic simplify, unit conversion |

Heavy numerics, dataframes, simulation, ML training: JS is a poor fit; use Python
(`python-engineering`) or Julia and expose results over an API or Arrow/Parquet.

## AI/ML & LLM clients

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Provider-agnostic LLM calls, streaming, tools, UI hooks | [Vercel AI SDK](https://github.com/vercel/ai) | [LangChain.js](https://github.com/langchain-ai/langchainjs) | Apache-2.0 / MIT; AI SDK thinner; LangChain for its integrations |
| Official provider SDKs | [Anthropic](https://github.com/anthropics/anthropic-sdk-typescript), [OpenAI](https://github.com/openai/openai-node), [Google Gen AI](https://github.com/googleapis/js-genai) | — | Apache-2.0; use when you need provider-specific features first |
| MCP servers/clients | [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) | — | Official; see `mcp-servers` |
| Local inference (Hugging Face models) | [Transformers.js](https://github.com/huggingface/transformers.js) | [ONNX Runtime Web](https://onnxruntime.ai/docs/tutorials/web/) | Apache-2.0 / MIT; WebGPU or WASM, browser and Node |
| LLMs in the browser | [WebLLM](https://github.com/mlc-ai/web-llm) | — | Apache-2.0; WebGPU required |
| Custom model training in JS | [TensorFlow.js](https://github.com/tensorflow/tfjs) | — | Apache-2.0; slower release cadence; train in Python when possible |

App patterns (RAG, evals, prompts): `llm-application-development`.

## Networking & communication

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| HTTP client | built-in `fetch` (undici in Node) | [undici](https://github.com/nodejs/undici) direct, [ky](https://github.com/sindresorhus/ky) | MIT; always set `AbortSignal.timeout()` |
| WebSocket server (Node) | [ws](https://github.com/websockets/ws) | [Socket.IO](https://github.com/socketio/socket.io) | MIT; Socket.IO adds rooms, reconnection, fallbacks (own protocol) |
| gRPC | [Connect-ES](https://github.com/connectrpc/connect-es) + [protobuf-es](https://github.com/bufbuild/protobuf-es) | [grpc-js](https://github.com/grpc/grpc-node) | Apache-2.0; Connect works in browsers too |
| Protobuf without gRPC | protobuf-es | [protobuf.js](https://github.com/protobufjs/protobuf.js) | protobuf-es conforms to the spec, ES modules |
| MQTT | [MQTT.js](https://github.com/mqttjs/MQTT.js) | — | MIT; Node and browser (over WebSocket) |
| MessagePack | [@msgpack/msgpack](https://github.com/msgpack/msgpack-javascript) | — | ISC |

## Cybersecurity & cryptography

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Hashing, HMAC, AES-GCM, ECDSA, key derivation | [Web Crypto API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Crypto_API) (`crypto.subtle`) | `node:crypto` | Same API in browsers, Node, Deno, Bun, Workers |
| JWT / JWS / JWE / JWKS | [jose](https://github.com/panva/jose) | — | MIT; zero deps, all runtimes; pin allowed `alg` |
| Pure-JS primitives (audited) | [noble-hashes](https://github.com/paulmillr/noble-hashes), [noble-curves](https://github.com/paulmillr/noble-curves) | — | MIT; when Web Crypto lacks an algorithm (secp256k1, BLAKE3) |
| Password hashing | [argon2](https://github.com/ranisalt/node-argon2) | `node:crypto` `scrypt` | MIT; Argon2id |
| HTML sanitizing | [DOMPurify](https://github.com/cure53/DOMPurify) | — | Apache-2.0/MPL-2.0 |

Never roll your own crypto protocol; threat review: `secure-code-review`.

## Databases/ORM

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Typed SQL, close to SQL | [Drizzle ORM](https://github.com/drizzle-team/drizzle-orm) | [Kysely](https://github.com/kysely-org/kysely) (query builder) | Apache-2.0 / MIT; migrations included |
| Schema-first ORM | [Prisma](https://github.com/prisma/prisma) | [MikroORM](https://github.com/mikro-orm/mikro-orm) | Apache-2.0 / MIT; Prisma's generated client, MikroORM unit of work |
| PostgreSQL driver | [node-postgres (pg)](https://github.com/brianc/node-postgres) | [postgres.js](https://github.com/porsager/postgres) | MIT / Unlicense; parameterized queries only |
| MySQL | [mysql2](https://github.com/sidorares/node-mysql2) | — | MIT |
| SQLite | `node:sqlite` (built-in) | [better-sqlite3](https://github.com/WiseLibs/better-sqlite3), `bun:sqlite` | Check built-in's stability level; better-sqlite3 is synchronous and fast |
| MongoDB | [Official driver](https://github.com/mongodb/node-mongodb-native) | Mongoose | Apache-2.0 |
| Redis | [node-redis](https://github.com/redis/node-redis) | [ioredis](https://github.com/redis/ioredis) | MIT; both under the Redis org |

Schema and query design: `databases-sql`.

## Concurrency/async

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| CPU work off the event loop | [Piscina](https://github.com/piscinajs/piscina) worker pool | raw `worker_threads` | MIT |
| Limit parallel promises | [p-limit](https://github.com/sindresorhus/p-limit) | — | MIT |
| Cancellation, timeouts | `AbortController` / `AbortSignal.timeout` / `AbortSignal.any` | — | Built-in everywhere |
| Durable background jobs | BullMQ | — | See Web backend |

Shared-memory and model details: `concurrency-programming`.

## Testing

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Unit/integration | [Vitest](https://github.com/vitest-dev/vitest) | `node:test`, [Jest](https://github.com/jestjs/jest) | MIT; Jest for existing suites |
| End-to-end browser | [Playwright](https://github.com/microsoft/playwright) | Cypress | Apache-2.0; multi-browser, parallel |
| Component tests | [Testing Library](https://github.com/testing-library/dom-testing-library) | Vitest browser mode | MIT; query by role |
| Network mocking | [MSW](https://github.com/mswjs/msw) | undici `MockAgent` | MIT |
| Property-based | [fast-check](https://github.com/dubzzz/fast-check) | — | MIT |
| Mutation testing | [StrykerJS](https://github.com/stryker-mutator/stryker-js) | — | Apache-2.0 |

## Build & tooling

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Lint + format | [Biome](https://github.com/biomejs/biome) | [ESLint](https://github.com/eslint/eslint) + [Prettier](https://github.com/prettier/prettier), [Oxlint](https://github.com/oxc-project/oxc) | MIT |
| Transpile/bundle libraries and scripts | [esbuild](https://github.com/evanw/esbuild) | [Rolldown](https://github.com/rolldown/rolldown), tsdown | MIT; Rolldown powers newer Vite |

## Interop/FFI

| Need | Default pick | Alternatives | Notes |
|---|---|---|---|
| Native addon in Rust | [napi-rs](https://github.com/napi-rs/napi-rs) | — | MIT; Node-API, prebuilt binaries per platform |
| Native addon in C++ | [node-addon-api](https://github.com/nodejs/node-addon-api) | — | MIT; ABI-stable Node-API |
| Call a C library without compiling | [Koffi](https://github.com/Koromix/koffi) | `bun:ffi`, `Deno.dlopen` | MIT |
| Portable compute module | WebAssembly via [wasm-bindgen](https://github.com/wasm-bindgen/wasm-bindgen) | Emscripten (C/C++) | MIT/Apache-2.0; `rust-engineering` |

## Embedded/systems

Poor fit: JS needs a runtime and GC. Use C or Rust for firmware (`embedded-c-firmware`,
`rust-engineering`); JS is fine on the host side (Web Serial, MQTT dashboards).
