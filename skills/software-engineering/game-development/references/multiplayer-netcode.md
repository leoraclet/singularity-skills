# Multiplayer and netcode

Open before building any networked mode. Pick the model from the genre, then the transport.

## Choose the authority model

| Genre | Model | Why |
|---|---|---|
| Competitive shooter, action, MMO | Dedicated server, server-authoritative, client prediction + lag compensation | Cheating resistance, fairness |
| Fighting game, 1v1 or small-N precise action | Rollback (GGPO-style) peer-to-peer, deterministic sim | Input latency hidden, no server cost |
| RTS with many units | Deterministic lockstep (inputs only) | Bandwidth independent of unit count |
| Co-op, friends | Listen server (one player hosts) via platform relay | Cheap; cheating less relevant |
| Turn-based, async | HTTP/WebSocket backend with server-validated moves | Simple, no realtime needed |

## Server-authoritative essentials

- Clients send **inputs** with a sequence number at the fixed tick rate (e.g. 30-60 Hz).
- Server simulates, sends snapshots (state + last processed input sequence) at 10-30 Hz,
  delta-compressed against the last acknowledged snapshot.
- Own character: predict locally, keep a buffer of unacknowledged inputs; on snapshot, reset to
  server state and replay pending inputs (reconciliation). Smooth small corrections.
- Remote entities: render about 2 snapshots behind (interpolation buffer, ~100 ms).
- Hit detection: server rewinds hitboxes to the shooter's view time (lag compensation), capped
  (e.g. 200 ms) so high-ping players can't shoot into the past indefinitely.
- Validate everything server-side: movement speed, cooldowns, inventory, line of sight.

## Rollback essentials

- Simulation must be deterministic and able to save/load full state quickly (every frame).
- Each frame: predict remote input (repeat last), simulate; when real input arrives late,
  load the state at that frame and resimulate to now. Budget: resimulating ~8 frames must fit
  in one frame's time.
- Add a small input delay (1-3 frames) to cut rollback frequency.
- Desync detection: exchange state checksums periodically; log the frame and dump state.
- Libraries: GGPO (C++, MIT), GGRS (Rust; `bevy_ggrs`), Godot rollback addons (check maintenance).

## Transport and services

- UDP with a reliability layer for realtime; never raw TCP for fast action. Engine options: Godot
  ENet / `MultiplayerAPI`, Unity Netcode for GameObjects or Netcode for Entities, Unreal
  replication, Mirror/FishNet (Unity community), `lightyear`/`renet` (Bevy).
- NAT traversal: Steam Networking Sockets (relay, free on Steam), Epic Online Services (free,
  cross-store), or your own relay. Don't ask players to port-forward.
- Simulate bad networks during development: 100-200 ms latency, 1-5% loss, jitter (engine
  network simulators, `tc netem` on Linux, Clumsy on Windows).

## Security basics

- Never trust client values; rate-limit messages; size-check every packet before parsing.
- Don't expose players' IPs in P2P where harassment is likely: use relays.
- Anti-cheat on clients is a deterrent only; server authority is the real defence.
