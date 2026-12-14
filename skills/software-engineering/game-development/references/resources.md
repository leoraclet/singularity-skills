# Game Development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Godot docs](https://docs.godotengine.org/en/stable/) — engine manual, GDScript, export.
- [Godot 4.6 release notes](https://godotengine.org/releases/4.6/) — Jolt default 3D physics for new projects.
- [Unity manual](https://docs.unity3d.com/Manual/index.html) and [Unity pricing updates](https://unity.com/products/pricing-updates) — plans and thresholds.
- [Unreal Engine docs](https://dev.epicgames.com/documentation/en-us/unreal-engine) and [UE license FAQ](https://www.unrealengine.com/en-US/faq) — royalties (site may block bots).
- [Bevy](https://bevy.org/learn/), [raylib cheatsheet](https://www.raylib.com/cheatsheet/cheatsheet.html), [LÖVE wiki](https://love2d.org/wiki/Main_Page).
- [Steamworks docs](https://partner.steamgames.com/doc/home) — Steam Direct fee, store page, release process, Steam Cloud.
- [itch.io creator docs](https://itch.io/docs/creators/getting-started) and [butler](https://itch.io/docs/butler/) — uploads and patching.
- [glTF 2.0 (Khronos)](https://www.khronos.org/gltf/) — 3D asset interchange.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Engine (open source) | [Godot](https://github.com/godotengine/godot) | MIT |
| Rust engine | [Bevy](https://github.com/bevyengine/bevy) | MIT/Apache-2.0 |
| C game library | [raylib](https://github.com/raysan5/raylib) | zlib |
| Frame profiler | [Tracy](https://github.com/wolfpld/tracy) | BSD-3; C/C++/Rust/Lua instrumentation |
| GPU frame capture | [RenderDoc](https://github.com/baldurk/renderdoc) | MIT |
| Rollback netcode | [GGPO](https://github.com/pond3r/ggpo), [GGRS](https://github.com/gschup/ggrs) | MIT, finished-stable (little recent activity); MIT/Apache-2.0 |
| ECS library (C/C++) | [flecs](https://github.com/SanderMertens/flecs), [EnTT](https://github.com/skypjack/entt) | MIT |
| Pixel art | [Aseprite](https://www.aseprite.org/) (paid), [LibreSprite](https://github.com/LibreSprite/LibreSprite) | Paid / GPL-2.0 |
| Level editor | [LDtk](https://github.com/deepnight/ldtk), [Tiled](https://github.com/mapeditor/tiled) | MIT / GPL-2.0 (maps you make are yours) |
| Sound effects | [jsfxr](https://sfxr.me/) | Free; retro SFX generator |
| Large binary assets | [Git LFS](https://git-lfs.com/) | MIT |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Run and inspect Godot projects, read debug output | [godot-mcp](https://github.com/Coding-Solo/godot-mcp) | Community, MIT; launches editor/project, captures output; review before use |
| Version-specific engine docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; still check the version it returns |

## Learning (books, courses, guides)
- [Game Programming Patterns](https://gameprogrammingpatterns.com/) — free online book (game loop, component, update method).
- [Fix Your Timestep! (Gaffer On Games)](https://gafferongames.com/post/fix_your_timestep/) — fixed timestep with interpolation.
- [Gabriel Gambetta: Fast-paced multiplayer](https://www.gabrielgambetta.com/client-server-game-architecture.html) — prediction, reconciliation, lag compensation.
- [Red Blob Games](https://www.redblobgames.com/) — pathfinding, hex grids, procedural generation.

## Quick references and cheat sheets
- [Steam hardware survey](https://store.steampowered.com/hwsurvey) — pick minimum-spec targets.
- [OpenGameArt](https://opengameart.org/) — free assets; check each asset's license.

## Communities
- [r/gamedev](https://www.reddit.com/r/gamedev/), [Godot forum](https://forum.godotengine.org/), [itch.io game jams](https://itch.io/jams).
