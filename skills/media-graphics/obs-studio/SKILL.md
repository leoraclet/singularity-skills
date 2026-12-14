---
name: obs-studio
description: OBS Studio for professional screen recording and live streaming - scenes, sources, scene collections and profiles, canvas vs output resolution, NVENC/QSV/AMF/x264/AV1 encoders and rate control, Hybrid MP4/MKV recording and remux, audio mixer, noise suppression/compressor/limiter filters and gain staging, multi-track audio, studio mode, hotkeys, obs-websocket 5 automation (obsws-python, obs-cmd, Streamer.bot), Move and Advanced Scene Switcher plugins. Use when setting up or tuning OBS, recording a screencast, tutorial or code demo, configuring a stream, scripting OBS from Python or the shell, fixing dropped frames, encoding overload, rendering lag, audio desync or bad mic sound, or running OBS on Wayland/Linux or alongside WSL2. Post-processing of the recordings is media-processing. Mots-clés FR — enregistrer l'écran, capture d'écran vidéo, diffusion en direct, streaming, scènes et sources, enregistrement de tutoriel, image perdue, micro, saccades, encodeur, raccourcis clavier.
license: MIT
---

# OBS Studio

## Version check

- Run `obs --version` (Linux/macOS) or Help > About. Current stable as of Nov 2026: **33.0.x**
  (33.0.3); check the GitHub releases page before giving version-specific advice.
- Recent breaking changes that bite:
  - **33**: plugin loading overhauled (first-party plugins in a `core` folder, new third-party
    location; legacy locations load only until 34, see the OBS KB "legacy plugin locations");
    Safe Mode no longer starts the WebSocket server; Ubuntu 24.04 packages dropped (use the Flathub
    build on older distros); plugins built against FFmpeg 6/7 or Qt below 6.10 need rebuilds.
  - **32**: Hybrid MP4/MOV is the default recording format for new profiles; basic plugin
    manager (Tools); default bitrate 6000 kbps. **32.1**: audio mixer overhauled; partial canvas
    support in obs-websocket.
  - **31**: NVENC rewritten, Kepler GPUs dropped; built-in Automatic Scene Switcher disabled on Wayland.
- obs-websocket 5.x ships inside OBS (Tools > WebSocket Server Settings, default port 4455).
  The old 4.x protocol and clients written for it (`obs-websocket-py` before v1) do not work.

## Setup for professional use

1. **One profile per output job** (Profile menu): "Record-Tutorial-1080p", "Stream-Twitch",
   "Record-Podcast". Profiles hold output, encoder, video and audio settings; **scene
   collections** hold scenes and sources. Switch independently; launch with
   `--profile "X" --collection "Y" --scene "Z"`.
2. Output mode **Advanced** (Settings > Output) to control encoder, tracks and rescale.
3. Settings > Video: **Base (canvas)** = the resolution you compose at; **Output (scaled)** = what
   gets encoded. Keep them equal for screen recordings (any downscale blurs text). Downscale
   filter Lanczos or Area when you must scale. Integer FPS (30 or 60), not 29.97, unless
   broadcast requires it.
4. Settings > Advanced: color format **NV12**, color space **Rec. 709**, range **Limited**. Full
   range or I444 looks right in OBS and wrong in browsers, editors and phones.
5. Settings > Audio: sample rate **48 kHz**, and set the Windows/PipeWire device to 48 kHz too;
   mismatches cause crackle and drift.
6. Recording path on a local SSD, never a synced cloud folder or network share. Filename
   formatting with `%CCYY-%MM-%DD_%hh-%mm-%ss` so files sort.
7. Version control: export scene collections (Scene Collection > Export) and profiles (Profile >
   Export) into the repo; they are JSON/INI. Live config is in `%APPDATA%\obs-studio`
   (Windows), `~/.config/obs-studio` (Linux), `~/.var/app/com.obsproject.Studio/config/obs-studio`
   (Flatpak). Never commit `basic.ini`/`service.json` from a streaming profile: they hold the
   stream key. Exported collections use absolute media paths; keep assets in one folder and fix
   paths on import.
8. Portable mode (`--portable`) for a self-contained, copyable recording rig.

## Encoder and rate control decisions

| Job | Encoder | Rate control | Notes |
|---|---|---|---|
| Local recording, NVIDIA | NVENC H.264/HEVC/AV1 | CQP 18-22 (lower = better) | Preset P5-P7, multipass off or quarter res; edits easily |
| Local recording, Intel / AMD | QSV / AMF | ICQ or CQP ~20 | Same targets; check driver version |
| Local recording, no GPU encoder | x264 | CRF 18-20, preset veryfast-medium | Slower preset only if CPU stays under ~70% |
| Streaming (any) | Hardware encoder | **CBR**, platform bitrate | Keyframe interval **2 s**; check the platform's current ingest guidelines |
| Archive-grade master | HEVC/AV1 CQP or lossless | | Large files; transcode later with `media-processing` |

- Hardware encoders first: they cost almost no game/render performance. x264 only when it is
  the only option or for low-bitrate streams on a strong CPU.
- AV1 and HEVC recordings: confirm the editor and target platform decode them; H.264 is the
  safe interchange codec.
- Screen content (code, terminals, UIs) needs more bits than camera content at the same
  resolution: use CQP, not a fixed low bitrate, for recordings.

## Recording format

- **Hybrid MP4** (default in 32+): survives crashes like MKV and plays like MP4, supports
  chapter markers (hotkey "Add Chapter Marker" or websocket `CreateRecordChapter`). Use it.
- **MKV** when an older editor chokes on Hybrid MP4 or for odd codec/track combinations; then
  File > Remux Recordings, or `ffmpeg -i in.mkv -map 0 -c copy out.mp4` (`-map 0` keeps every
  audio track; plain `-i in -c copy` keeps only one).
- Plain (non-hybrid) MP4/MOV: avoid. A crash or full disk leaves an unplayable file.

## Audio chain (per mic source, Filters, top to bottom)

1. **Gain** so speech peaks around -12 to -6 dBFS on the meter before other filters.
2. **Noise Suppression**: RNNoise (good, cheap CPU) or NVIDIA Broadcast if installed; Speex
   only for weak machines.
3. Optional **Expander/Noise Gate** for keyboard noise between phrases (gentle; hard gates chop words).
4. **Compressor**: ratio 3:1-4:1, threshold where it reduces 3-6 dB on normal speech, attack
   ~6 ms, release ~60 ms, output gain to restore level.
5. **Limiter** last: threshold -1 to -2 dB to stop clipping.

Desktop/app audio: no limiter needed unless music; duck it with a compressor's sidechain set to
the mic. Monitor through headphones only (Advanced Audio Properties > Monitor), or you get
echo. Loudness for the final file is set in post (`audacity` or `media-processing`), not in OBS.

## Multi-track audio

Advanced output > Recording: tick tracks 1-6. Advanced Audio Properties: Track 1 = full mix,
Track 2 = mic only, Track 3 = desktop, Track 4 = guest/call. The stream uses one track
(Streaming tab); recordings keep all, so you can fix the mix in the editor. Extract one track:
`ffmpeg -i rec.mp4 -map 0:a:1 -c copy mic.m4a`.

## Screencasts and code demos at readable scale

1. Decide output first (usually 1920x1080 or 2560x1440). Canvas = output = the recorded area.
2. Record a region the size of the canvas: a dedicated monitor, or a window sized exactly to
   the canvas (Window Capture, or Display Capture with Crop/Pad filter). Never downscale a 4K
   desktop to 1080p.
3. Editor/terminal font so that body text is at least ~20 px tall in the output (often 18-22 pt
   at 100% scaling for 1080p); high-contrast theme; hide minimap, tabs, notifications, bookmarks bar.
4. Scenes: "Full screen", "Screen + webcam corner", "Webcam only", "BRB/Intro". Move
   transition plugin for smooth zooms between them; zoom-to-region via a second scene of the
   same source with a crop.
5. Mouse: enlarge cursor in the OS; a click-highlight tool helps viewers.
6. Use chapter markers or `Split File` at section boundaries; it makes editing fast.
7. Teaching structure (segmenting, narration over text): `educational-writing`.

## Studio mode and hotkeys

- Studio mode: edit Preview while Program stays live; Transition to cut. Use it for every live
  show; for solo recordings, scene hotkeys are faster.
- Bind hotkeys for: start/stop recording, pause, chapter marker, push-to-mute (mic), each
  scene, replay-buffer save. **Global hotkeys do not work under Wayland**: bind compositor
  shortcuts to `obs-cmd` commands instead.

## Automation (obs-websocket 5)

Enable Tools > WebSocket Server Settings, set a password. Python (`pip install obsws-python`,
GPL-3.0; methods are snake_case versions of the protocol request names):

```python
import obsws_python as obs
cl = obs.ReqClient(host="localhost", port=4455, password="…", timeout=3)
cl.set_current_program_scene("Screen + Cam")
cl.start_record()
cl.create_record_chapter("Part 2")        # Hybrid MP4 only
resp = cl.stop_record(); print(resp.output_path)
stats = cl.get_stats()                    # render/output skipped frames, cpu, disk
```

Shell: `obs-cmd` (Rust, MIT): `obs-cmd recording start`, `obs-cmd scene switch "BRB"`,
`obs-cmd recording create-chapter "Intro"`; connection via `OBS_WEBSOCKET_URL=obsws://host:4455/password`.
JS: `obs-websocket-js`. GUI automation with triggers (chat, timers, Stream Deck): Streamer.bot
(free, closed source, Windows). In-app scripting: Tools > Scripts (Python `obspython` or Lua).
Event-driven switching inside OBS (window focus, time, audio level, media end): Advanced Scene Switcher.

CI/headless: OBS needs a GPU context and a display; for unattended capture on Linux use a
virtual display plus `--startrecording --minimize-to-tray --profile … --collection …`, or skip
OBS and capture with `ffmpeg` (`media-processing`).

## Integration

- Post-production: trim, concat, loudnorm, transcode for upload: `media-processing`.
- Voice cleanup on the extracted mic track: `audacity`.
- Animated explanations to drop in as media sources: `manim`; 3D: `blender`.
- Batch wrappers around obs-cmd/ffmpeg: `shell-scripting`.

## Traps and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Stats: "skipped frames due to encoding lag" | Encoder overloaded | Switch to hardware encoder, faster preset, lower output res/FPS |
| "frames missed due to rendering lag" | GPU saturated | Cap game FPS, remove heavy browser sources/filters; on Windows run OBS as administrator (GPU priority) |
| "dropped frames (network)" | Upload path | Lower bitrate, wired connection, nearer ingest, enable Dynamic Bitrate |
| Black Display/Window Capture on Windows laptops | Hybrid GPU: OBS on wrong GPU | Windows Graphics settings: OBS on the GPU driving that display; try the other capture method in the source properties |
| Blurry text in recording | Downscaled canvas or low bitrate | Canvas = output, CQP, larger fonts |
| Washed-out or crushed colors | Full range / non-709 | NV12, Rec. 709, Limited |
| Audio drifts or crackles | 44.1/48 kHz mismatch, Bluetooth headset | 48 kHz everywhere; wired mic |
| Echo of your own voice | Monitoring to speakers | Monitor Off or headphones |
| Plugin missing after upgrade to 33 | New plugin folder layout | Reinstall plugin build for 33; check KB legacy plugin locations |
| Editor imports only one audio track | Remux without `-map 0` or editor limitation | Remux with `-map 0`; check editor's multi-track import |

Upload the log (Help > Log Files > Upload Current Log) to the official log analyzer before
guessing.

## Platform notes

- **Windows + WSL2**: run OBS on Windows, not inside WSL. Capture WSLg app windows with Window
  Capture (WGC method). To drive Windows OBS from WSL scripts: with WSL mirrored networking
  `localhost:4455` works; otherwise use the Windows host IP and allow port 4455 in the firewall.
- **Linux**: prefer the official Flathub build; Wayland capture goes through PipeWire Screen
  Capture (xdg-desktop-portal asks per session; tick "remember" where offered). NVENC needs the
  proprietary driver; VAAPI for Intel/AMD.
- **macOS**: grant Screen Recording and Microphone permissions; macOS Screen Capture source;
  desktop audio capture via the app/screen capture source, not a virtual device.

## Old patterns

obs-websocket 4.x protocol (port 4444), `obs-websocket-py` pre-1.0, `obs-cli` (unmaintained),
FTL streaming, and the built-in Automatic Scene Switcher on Wayland: replace with websocket 5
clients, RTMP/SRT/WHIP, and Advanced Scene Switcher.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- A 30-second test recording plays in the target editor/player with correct colors, all audio
  tracks present, and text readable at 100% zoom on the target display.
- Stats dock shows 0 skipped (encoding) and 0 missed (rendering) frames during a full-length
  rehearsal; streams show under 0.5% network drops.
- Mic peaks below -1 dBFS with the limiter engaged and no audible noise floor between phrases.
- Profiles and scene collections are exported to the project folder without stream keys.
