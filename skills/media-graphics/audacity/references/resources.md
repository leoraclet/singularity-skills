# Audacity: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Audacity Support](https://support.audacityteam.org/) — current how-tos for 3.x, with an [Audacity 4 section](https://support.audacityteam.org/au4).
- [Audacity releases](https://github.com/audacity/audacity/releases) — 4.x notes list what is not yet back (macros, scripting pipe, LADSPA/Vamp, MIDI).
- [Scripting (mod-script-pipe)](https://manual.audacityteam.org/man/scripting.html) and [Scripting Reference](https://manual.audacityteam.org/man/scripting_reference.html) — every command and parameter (3.x).
- [Macros](https://manual.audacityteam.org/man/macros.html) and [Macros guide](https://support.audacityteam.org/audio-editing/macros) — batch processing, output folder, file locations.
- [Loudness Normalization](https://support.audacityteam.org/audio-editing/loudness-normalization) and [Noise reduction](https://support.audacityteam.org/repairing-audio/noise-reduction-removal) — official workflows.
- [Audacity changelog](https://www.audacityteam.org/changelog/) — release dates (4.0.2 Nov 2026; 3.7.9 Sept 2026).
- [Audacity source: DynamicRangeProcessorTypes.h](https://github.com/audacity/audacity/blob/master/au3/libraries/au3-dynamic-range-processor/DynamicRangeProcessorTypes.h) — 3.6+ Compressor/Limiter parameter names (`thresholdDb`, `compressionRatio`, `makeupTargetDb`…); the Scripting Reference still shows the legacy ones.
- [Legacy Compressor](https://manual.audacityteam.org/man/legacy_compressor.html) and [Legacy Limiter](https://manual.audacityteam.org/man/legacy_limiter.html) — pre-3.6 effects restored in 3.6.2.
- EBU R128 (loudness -23 LUFS, true peak -1 dBTP): tech.ebu.ch/publications/r128 (bot-blocks automated checks).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Editor | [Audacity](https://www.audacityteam.org/download/) | GPL-3.0 (many files GPL-2.0-or-later); keep 3.7.x for automation |
| AI plugins | [OpenVINO AI plugins](https://github.com/intel/openvino-plugins-ai-audacity) | GPL-3.0, Intel; denoise, stem separation, Whisper transcription; builds pinned to 3.7.x |
| Realtime denoise | [noise-suppression-for-voice](https://github.com/werman/noise-suppression-for-voice) | GPL-3.0; RNNoise as VST3/LV2 |
| Free pro plugins | [LSP plugins](https://lsp-plug.in/) | LGPL-3.0; compressor, limiter, EQ, loudness meter (LV2/VST3) |
| More plugins | [Airwindows](https://github.com/airwindows/airwindows) | MIT; hundreds of small VST/AU processors |
| Plugin directory | [Audacity plugins](https://plugins.audacityteam.org/) and [MuseHub](https://muse-hub.com/) | Official listings; MuseHub also ships paid effects |
| Plugin standard | [LV2](https://lv2plug.in/) | ISC; Linux-native plugin format |
| Batch loudness instead of GUI | [ffmpeg-normalize](https://github.com/slhck/ffmpeg-normalize) | MIT; EBU R128 two-pass over many files |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Drive Audacity (effects, export, labels) | [AudacityMCP](https://github.com/xDarkzx/Audacity-MCP) | Community, Apache-2.0; uses mod-script-pipe, so **3.x only** (cannot control 4.x); local stdio |
| Search official docs | Audacity Support GitBook MCP endpoint (support.audacityteam.org/~gitbook/mcp) | Official docs host; read-only; answers POST only |

## Learning (books, courses, guides)
- [Audacity Support tutorials](https://support.audacityteam.org/) — recording, editing, repair.
- [Audacity blog](https://www.audacityteam.org/blog/) — release walkthroughs including the 4.0 changes.

## Quick references and cheat sheets
- [Keyboard shortcuts](https://support.audacityteam.org/basics/keyboard-shortcuts) — full 3.x list (Standard vs Full sets).
- [Scripting Reference](https://manual.audacityteam.org/man/scripting_reference.html) — parameter names and enum values (pre-3.6 names for Compressor/Limiter).

## Communities / where experts answer
- [Audacity forum](https://forum.audacityteam.org/) — official; Nyquist and macro experts active.
- [Audacity GitHub issues](https://github.com/audacity/audacity/issues) — check open issues before reporting 4.x regressions.
