# OBS Studio: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OBS Knowledge Base](https://obsproject.com/kb) — official guides; start with [encoding performance troubleshooting](https://obsproject.com/kb/encoding-performance-troubleshooting), [stream connection troubleshooting](https://obsproject.com/kb/stream-connection-troubleshooting), [Hybrid MP4](https://obsproject.com/kb/hybrid-mp4), [launch parameters](https://obsproject.com/kb/launch-parameters), [legacy plugin locations](https://obsproject.com/kb/legacy-plugin-locations).
- [OBS Studio releases](https://github.com/obsproject/obs-studio/releases) — release notes; read before upgrading a production rig.
- [obs-websocket 5 protocol](https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.md) — every request, event and field name.
- [OBS scripting docs](https://docs.obsproject.com/scripting) — Python/Lua scripts inside OBS; the rest of docs.obsproject.com covers the C plugin API.
- [YouTube live encoder settings](https://support.google.com/youtube/answer/2853702) and [Twitch broadcasting guidelines](https://help.twitch.tv/s/article/broadcasting-guidelines) — current bitrate/codec/keyframe limits.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Recorder/streamer | [OBS Studio](https://obsproject.com/download) | GPL-2.0; Flathub build preferred on Linux |
| Python control | [obsws-python](https://github.com/aatikturk/obsws-python) | GPL-3.0; websocket 5, snake_case request methods, event client |
| Shell control | [obs-cmd](https://github.com/grigio/obs-cmd) | MIT; Rust CLI for scenes, recording, chapters; good for Wayland key bindings |
| JS control | [obs-websocket-js](https://github.com/obs-websocket-community-projects/obs-websocket-js) | MIT; Node and browser |
| Trigger automation | [Streamer.bot](https://streamer.bot) | Free, closed source, Windows; chat/timer/Stream Deck actions, [docs](https://docs.streamer.bot/) |
| Smooth moves/zooms | [Move transition](https://github.com/exeldro/obs-move-transition) | GPL-2.0; Move transition + filters; [forum page](https://obsproject.com/forum/resources/move.913/) |
| Rule-based switching | [Advanced Scene Switcher](https://github.com/WarmUpTill/SceneSwitcher) | GPL-2.0; macros on window, time, audio, media, websocket; [forum page](https://obsproject.com/forum/resources/advanced-scene-switcher.395/) |
| Extra noise suppression | [noise-suppression-for-voice](https://github.com/werman/noise-suppression-for-voice) | GPL-3.0; RNNoise as VST/LV2/LADSPA for other hosts (OBS has RNNoise built in) |
| Live captions | [LocalVocal](https://github.com/royshil/obs-localvocal) | GPL-2.0; on-device Whisper captions/translation |
| Plugin catalog | [OBS forum plugins](https://obsproject.com/forum/resources/categories/obs-studio-plugins.6/) | Check "supported OBS version" before installing on 33 |
| Log diagnosis | [OBS log analyzer](https://obsproject.com/tools/analyzer) | Official; paste the uploaded log URL |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026: the most-starred OBS one (royshil/obs-mcp) has had no push since Aug 2025. Drive OBS with `obs-cmd` or a short obsws-python script instead.

## Learning (books, courses, guides)
- [OBS Quick Start Guide](https://obsproject.com/kb/quick-start-guide) — official walkthrough of scenes, sources, outputs.
- [OBS forum guides](https://obsproject.com/forum/) — "Guides" section has encoder and audio deep dives by maintainers.

## Quick references and cheat sheets
- [Launch parameters](https://obsproject.com/kb/launch-parameters) — `--profile`, `--collection`, `--scene`, `--startrecording`, `--portable`, `--safe-mode`.
- [obs-websocket protocol](https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.md) — searchable request table.

## Communities / where experts answer
- [OBS forum](https://obsproject.com/forum/) — support threads; post the log URL.
- [OBS Discord](https://discord.gg/obsproject) — official, fast support.
- [r/obs](https://www.reddit.com/r/obs/) — community tips (bot-blocks automated checks).
