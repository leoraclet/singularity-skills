---
name: game-development
description: Making and shipping video games — engine choice (Godot 4, Unity 6 and its licensing, Unreal Engine 5 royalties, Bevy, raylib, LÖVE), game loop and fixed timestep, scene trees vs ECS, physics and collision, input mapping, asset pipeline, frame-time profiling, multiplayer basics (server authority, client prediction, rollback netcode), save systems and versioning, releasing on Steam and itch.io, and game jam scope control. Use when starting a game or prototype, choosing an engine, fixing jitter, tunneling, or frame drops, adding multiplayer or saves, preparing a Steam page or launch, or planning a jam entry. Mots-clés FR — développement de jeu vidéo, création de jeu, moteur de jeu, boucle de jeu, physique, multijoueur, sauvegarde, prototype, optimisation des images par seconde, publication sur Steam, game jam, framerate, collisions
license: MIT
---

# Game Development

Language idioms: `cpp-engineering` (Unreal, raylib), `csharp-dotnet` (Unity, Godot C#),
`rust-engineering` (Bevy), `lua-engineering` (LÖVE), `c-programming` (raylib). 3D assets:
`blender`; 2D vectors: `inkscape`; audio/video: `audacity`, `media-processing`. General
profiling method: `performance-optimization`.

## 1. Scope first (the main reason games fail)

1. Write the core loop in one sentence ("dodge, collect, upgrade, repeat"). If it needs two, cut.
2. Prototype the core loop with grey boxes in 1-3 days; play it daily. No art before it is fun.
3. Vertical slice (one level, final quality) before content production. Estimate content from
   the slice time x number of levels, then halve the content.
4. Jam rule: plan for 50% of the time; feature freeze at 75%; last 10% for build, upload, page.
   One mechanic, one level-or-arena, menus and restart working, audio volume slider.
5. Ship small first games (1-3 months). Unfinished big projects teach less than finished small ones.

## 2. Engine choice

| Need | Default | Notes (verify current terms) |
|---|---|---|
| 2D or modest 3D, free, open source, small builds | **Godot 4.x** | MIT, no royalties; GDScript or C#; C# web export limited (check status); Jolt is the default 3D physics in new projects since 4.6 |
| Mobile/console-heavy, asset store, large hiring pool | **Unity 6** | No runtime fee; Personal free up to USD 200k revenue+funding in prior 12 months, then Pro (about USD 2,310/seat/yr) and Enterprise above USD 25M |
| High-end 3D, AAA tooling, Nanite/Lumen | **Unreal Engine 5** | 5% royalty on gross revenue above USD 1M per product; Epic Games Store sales royalty-free; C++ and Blueprints; large builds |
| Code-first, Rust, data-oriented | **Bevy** | MIT/Apache-2.0; pre-1.0, breaking changes every release (~quarterly); no editor yet |
| Learning, tiny engines, C/C++ control | **raylib** | zlib; library, not an engine: you write the loop and tools |
| Quick 2D in Lua, jams | **LÖVE** | zlib; desktop first; mobile/web via community ports |

Pick by team skill and target platform first, features second. Consoles need the platform
holder's dev program and an engine with an approved console export (Unity, Unreal; Godot via
third-party porters). Read the engine EULA yourself before commercial release.

## 3. Game loop and timing

- Simulate physics/gameplay at a **fixed timestep** (e.g. 60 Hz) using an accumulator; render
  at display rate and interpolate between the last two simulation states by `alpha =
  accumulator / dt`. Clamp the frame delta (e.g. 0.25 s) to avoid the spiral of death.
- Engines: Godot `_physics_process` (fixed) vs `_process` (per frame) and enable physics
  interpolation; Unity `FixedUpdate` vs `Update` with Rigidbody interpolation; Unreal ticks
  variable by default (substepping or async physics for fixed); Bevy `FixedUpdate` schedule.
- Movement in variable-rate code multiplies by `delta`; in fixed-rate code use the fixed dt.
- Jitter with a smooth framerate usually means camera updated in a different step than the
  target, or no interpolation. Fix before tuning anything else.
- Determinism (needed for rollback and replays): fixed dt, seeded RNG owned by the simulation,
  no iteration over unordered containers, fixed-point or careful float across platforms.

## 4. Architecture: scene tree vs ECS

- Scene tree / GameObject + components (Godot, Unity, Unreal actors): best for most games; use
  composition (small reusable nodes/components), signals/events for decoupling, autoload/
  singletons only for true globals (audio, save, settings).
- ECS (Bevy, Unity DOTS/Entities, flecs, EnTT): when thousands of similar entities need
  cache-friendly iteration or when the codebase is data-driven. Not required for a typical
  indie game.
- Keep game rules in plain data + functions testable without the renderer. Data-drive tuning
  values (resources/ScriptableObjects/data tables) so designers iterate without code.
- State machines for player/AI states; behaviour trees or utility AI for complex AI.

## 5. Physics, collision, input

- Fast objects tunnel through thin walls: enable continuous collision detection (CCD) or
  raycast/shapecast the movement; keep colliders thicker than one step of travel.
- Use collision layers/masks from day one; character controllers (kinematic) for player
  movement, rigid bodies for props. Never scale physics bodies non-uniformly.
- Platformer feel: coyote time (~0.1 s), jump buffering (~0.1 s), variable jump height.
- Input through an action map (Godot Input Map, Unity Input System, Unreal Enhanced Input),
  never hard-coded keys; support gamepad and rebinding (also an accessibility need).

## 6. Assets pipeline

- Source files (`.blend`, `.kra`, `.aseprite`, `.psd`) in Git LFS or separate storage;
  exported assets via a scripted, repeatable export. glTF 2.0 for 3D interchange.
- Texture budgets per platform; power-of-two for mipmapped/compressed textures; GPU formats
  (BCn desktop, ASTC/ETC2 mobile; KTX2 + Basis Universal for portable).
- Atlas sprites; set pixel art to nearest filtering and integer scaling.
- Audio: OGG/Opus for music (streamed), WAV or short OGG for SFX (loaded); normalize loudness.
- Version-control the project, not the import cache (`.godot/`, Unity `Library/`, Unreal
  `DerivedDataCache`/`Intermediate` in `.gitignore`).

## 7. Performance profiling

- Budget in **milliseconds**: 16.7 ms at 60 fps, 8.3 ms at 120; split CPU (game, physics,
  scripts) vs GPU. Find which side is bound before optimizing.
- Tools: engine profiler (Godot Profiler/Monitors, Unity Profiler + Frame Debugger, Unreal
  Insights + `stat unit`), RenderDoc for GPU frames, Tracy for custom C/C++/Rust instrumentation.
- Common wins: object pooling to stop GC spikes (C#/GDScript), fewer draw calls (batching,
  instancing, atlases), LODs and occlusion, avoid per-frame allocation and node lookups, move
  heavy scripts to compiled code only after profiling.
- Test on the minimum-spec target (Steam Deck is a good PC baseline) with frame-time graphs,
  not average FPS; look at 1% lows.

## 8. Multiplayer basics

Open [references/multiplayer-netcode.md](references/multiplayer-netcode.md) before building any
networked mode. Defaults:
- Server-authoritative for anything competitive; clients send inputs, not positions.
- Client-side prediction + reconciliation for own character; interpolation (~100 ms buffer) for others.
- Rollback netcode (GGPO-style) for fighting/1v1 action with deterministic simulation.
- Lockstep for RTS with thousands of units.
- Co-op among friends: peer-hosted with Steam networking relays (no port forwarding).
- Add multiplayer at the start of the project or not at all; retrofitting is a rewrite.

## 9. Save systems

- Save a versioned, explicit data structure (JSON for small, binary/MessagePack for large),
  never serialized engine objects or scene trees. Include `save_version`; write migrations.
- Write atomically: write to temp file, flush, rename over the old save; keep one backup.
- Save to the platform user directory (Godot `user://`, Unity `Application.persistentDataPath`)
  and support Steam Cloud (configure Auto-Cloud paths).
- Never `load`/deserialize untrusted files with code-executing formats (Godot `Resource` files
  can embed scripts; .NET BinaryFormatter). Shared/downloaded saves are untrusted input.

## 10. Shipping

- **Steam**: Steam Direct fee USD 100 per app, recoupable after USD 1,000 adjusted gross revenue;
  store page and build both reviewed by Valve (submit review at least 7 business days ahead);
  "Coming Soon" page live at least 2 weeks before release. Put the page up early: wishlists drive
  launch visibility. Steam Next Fest demo is the main free marketing event. Test on Steam Deck
  and apply for Deck Verified. Verify current rules in Steamworks docs.
- **itch.io**: free, developer chooses revenue share (default 10%); use `butler` for uploads and
  delta patches; ideal for jams, demos, and early versions.
- Builds: CI exports for each platform; sign/notarize macOS builds (see
  `desktop-gui-development`); ship Linux or at least test Proton.
- Launch checklist: settings (resolution, vsync, volume per bus, key rebinding, subtitles),
  pause on focus loss, controller hot-plug, crash logs written to disk, credits and licenses
  of all third-party assets and code (fonts and audio packs often require attribution).

## Traps

| Trap | Fix |
|---|---|
| "Fun later, content now" | Grey-box the core loop until fun; then produce content |
| Physics in `_process`/`Update` | Fixed step for physics, interpolate rendering |
| Bullets pass through walls | CCD or raycast movement |
| GC stutter every few seconds | Pool objects, avoid allocations in per-frame code |
| Asset store assets with incompatible licenses | Keep a license sheet per asset; check redistribution and AI-training terms |
| Saves break on every update | Versioned save schema with migrations, tested against old saves |
| Adding online multiplayer late | Decide authority model in week one |
| Steam page posted a week before launch | Page up months early; collect wishlists |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- The core loop is fun in a grey-box build that a non-developer played without explanation.
- Simulation runs on a fixed timestep with interpolation; no tunneling at max speed.
- Frame time stays within budget on the minimum-spec target, checked in the profiler (1% lows).
- Saves are versioned, written atomically, and old saves load after an update.
- Release builds for each target platform come from CI; store page, settings menu, and
  third-party license credits are complete.
