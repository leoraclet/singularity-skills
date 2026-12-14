---
name: audacity
description: Audacity for voice, podcast and screencast audio - recording settings, clip editing, realtime and destructive effects, noise reduction, compressor and limiter, loudness normalization to -16 LUFS podcast, -14 LUFS streaming or EBU R128 -23 LUFS, spectral editing, labels and Export Multiple, macros for batch processing, mod-script-pipe scripting from Python, Nyquist (.ny), VST3 and LV2 plugins, .aup3 (SQLite) and .aup4 projects and backups, OpenVINO AI plugins, and the Audacity 3.7 vs 4.x split. Use when cleaning or mastering a voice recording, preparing a podcast or tutorial voiceover, batch-processing audio files, automating Audacity from Python, choosing loudness targets, recovering or backing up a project, or deciding between Audacity 3.7 and 4. Pure command-line batch audio work is media-processing. Mots-clés FR — enregistrement audio, montage audio, réduction de bruit, nettoyer une voix, podcast, voix off, normalisation du volume, niveau sonore, compresseur, export audio.
license: MIT
---

# Audacity

## Version check first: 3.7 and 4.x are different tools

Check Help > About. As of Nov 2026: **4.0.x** (4.0.2) is current; **3.7.x** (3.7.9) is still
maintained. Audacity 4 rebuilt the UI on Qt and changed the workflow:

| Need | Use |
|---|---|
| Macros, batch "Apply macro to files", mod-script-pipe scripting, any MCP/Python control | **3.7.x** (4.0 removed Macro Manager and the scripting pipe; promised for later 4.x, check current release notes) |
| VST2, LADSPA, Vamp plugins, MIDI/Note or Time tracks, Mixer, Play-at-speed | **3.7.x** |
| OpenVINO AI plugins | 3.7.x build they were compiled for (releases track specific 3.7 versions; check) |
| Interactive editing with the new clip model, high-DPI, grouped clips, workspaces | 4.x |

- 4.x saves **`.aup4`**. Opening an `.aup3` converts a copy; it cannot be saved back to `.aup3`.
  Keep projects that must stay in a 3.7 pipeline in 3.7.
- 4.x removed tool modes and Sync-Lock: envelopes are in Clip gain mode, hold `S` to split,
  cut/delete/paste have "leave gap" vs "ripple" variants. Some effects, analyzers and export
  options are not yet back in 4.0: verify the effect exists before writing steps for 4.x.
- The steps below name 3.7 menu paths; in 4.x find the same effect in the Effects menu or the
  track's realtime effects panel.

## Setup for professional use

1. Audio Setup: host **WASAPI** on Windows (also gives loopback capture of desktop audio),
   ALSA/PipeWire on Linux, Core Audio on macOS. Project rate **48 kHz** for video/screencasts,
   44.1 kHz only for music/CD targets. Sample format **32-bit float** (no clipping inside the
   chain).
2. Disable OS "audio enhancements" and AGC on the mic. Set input gain so speech peaks at
   -12 to -6 dBFS; leave headroom, never fix clipping later.
3. Turn off "Software playthrough" unless monitoring through Audacity; run a loopback test
   once and set latency compensation if overdubbing.
4. Projects: one folder per episode with `raw/` (original takes, read-only), the project file,
   `exports/`, `labels.txt`. The project file is a single SQLite DB (`.aup3`; `.aup4` in 4.x);
   while open it has `-wal`/`-shm` sidecar files: never copy, sync or back it up while
   Audacity has it open.
5. Version control: do not commit project files (large binary). Commit macros (`.txt` in the
   Macros folder of the settings dir: `%APPDATA%\audacity\Macros` on Windows), Nyquist plugins
   (`.ny`), label files, scripts and the processing notes; keep raw audio in Git LFS or storage.
6. Backups: File > Save Project > Backup Project (3.x) writes a standalone copy; Compact
   Project reclaims space from undo history (it discards undo states).

## Core workflow: voice track to delivery

1. **Import or record** into a fresh project; duplicate the raw track (Ctrl+D) and mute the
   copy as an undo-proof reference.
2. **Edit first, process later**: cut mistakes, breaths and long pauses (Truncate Silence with
   threshold around -40 dB, keep 0.3-0.5 s). Split at zero crossings (`Z`) to avoid clicks.
3. **Label** sections (Ctrl+B at selection, Ctrl+M during playback): chapters, retakes, ad
   slots. Labels drive Export Multiple and can be exported as a text file (tab-separated
   start, end, text in seconds) for show notes or video chapters.
4. **Noise reduction** (constant hiss/hum only): select 1-2 s of pure room tone > Get Noise
   Profile; select all > apply with 6-12 dB reduction, sensitivity default, frequency smoothing
   3-6 bands. More than ~12 dB gives "underwater" artifacts; fix the room instead. Non-constant
   noise (clicks, a dog): spectral editing or the AI noise suppression plugin.
5. **High-pass** at 80-100 Hz (rumble), optional EQ.
6. **Compressor**: threshold about -20 to -18 dB, ratio 3:1, attack ~10 ms, release ~100-150
   ms, make-up gain on. Prefer applying it as a realtime effect while tuning, then render.
7. **Loudness Normalization** to the delivery target (table below), dual-mono on for mono
   voice tracks.
8. **Limiter** last: threshold and output ceiling at -1.0 dB (-1.5 for lossy delivery headroom), then
   **re-measure**: the limiter changes integrated loudness slightly; repeat 7-8 if off by more
   than 0.5 LU.
9. **Export**: master WAV 24-bit/48 kHz, then delivery formats (MP3 128-192 kbps CBR for
   podcasts, or let `media-processing` encode AAC/Opus and mux into the video).

| Delivery | Integrated loudness | True peak |
|---|---|---|
| Podcast (Apple/most hosts) | -16 LUFS (stereo); mono with dual-mono on reads ~-19 on a mono meter | -1 dBTP |
| Streaming platforms (Spotify, YouTube reference) | -14 LUFS | -1 dBTP |
| Broadcast EBU R128 | -23 LUFS ±0.5 | -1 dBTP |
| Screencast voiceover | match platform: -14 for YouTube, -16 for course platforms unless specified | -1 dBTP |

Audacity's Loudness Normalization does not limit true peak: always follow it with the limiter
and verify true peak with `ffmpeg -af ebur128=peak=true` (`media-processing`).

## Advanced techniques

- **Realtime effects** (3.2+, per track and master): non-destructive, stack and reorder, A/B by
  bypass. Render (or export) when final. Destructive effects only for repairs that must happen
  before everything else (noise reduction, click removal).
- **Clip editing**: clips keep hidden audio beyond their edges (drag to trim and recover);
  clip stretching changes tempo without pitch (3.4+); Detach at Silences to split a take into
  phrases; multi-clip selection and grouping in 4.x.
- **Spectral editing** (3.x): track menu > Spectrogram view, enable spectral selection, draw a
  time-frequency box around a cough, chair squeak or tone, then Spectral Delete or Spectral
  Edit Multi Tool. Use a log frequency scale and window size 2048-4096 for voice.
- **Export Multiple** (Ctrl+Shift+L, 3.x): one file per label or per track; name by label text
  with numbering. Use it for splitting a long session into chapters.
- **Punch-and-roll recording** to re-record a fluffed phrase in place with pre-roll.
- **Room tone track**: keep 10 s of silence from the session; paste it under hard cuts so
  edits do not drop to digital silence.

## Automation (3.7.x)

**Macros** (Tools > Macro Manager): a text list of scripting commands; "Apply to Files" runs
them over a folder and writes to a `macro-output` folder (in Documents unless a
macro output directory is set in Preferences > Directories). Noise Reduction
cannot be scripted; put it in a plugin or do it in `media-processing` (`afftdn`/`arnndn`).

**mod-script-pipe** from Python: enable Edit > Preferences > Modules > mod-script-pipe,
restart Audacity, leave it running. Commands use the same syntax as macros; booleans are 1/0.

```python
import os, sys
if sys.platform == "win32":
    TO, FROM, EOL = r"\\.\pipe\ToSrvPipe", r"\\.\pipe\FromSrvPipe", "\r\n\0"
else:
    uid = os.getuid()
    TO, FROM, EOL = f"/tmp/audacity_script_pipe.to.{uid}", f"/tmp/audacity_script_pipe.from.{uid}", "\n"
to, frm = open(TO, "w"), open(FROM, "r")

def cmd(c):
    to.write(c + EOL); to.flush()
    out = ""
    while (line := frm.readline()) != "\n" or not out:   # reply ends with a blank line
        out += line
    if "BatchCommand finished: OK" not in out:
        raise RuntimeError(f"{c!r} -> {out}")
    return out

for f in sys.argv[1:]:
    cmd(f'Import2: Filename="{os.path.abspath(f)}"')
    cmd("SelectAll:")
    # 3.6+ Compressor/Limiter (the old ones are LegacyCompressor/LegacyLimiter, old param names)
    cmd("Compressor: thresholdDb=-18 compressionRatio=3 attackMs=10 releaseMs=150 makeupGainDb=0")
    cmd("LoudnessNormalization: LUFSLevel=-16 NormalizeTo=0 DualMono=1")
    cmd("Limiter: thresholdDb=-1 makeupTargetDb=-1")
    cmd(f'Export2: Filename="{os.path.splitext(os.path.abspath(f))[0]}_master.wav" NumChannels=1')
    cmd("SelectAll:"); cmd("RemoveTracks:")
```

Check exact parameter names and enum values with `GetInfo: Type=Commands Format=JSON` (or
`Help: Command=Compressor`) before relying on them; they change between versions. 3.6 replaced
Compressor and Limiter (new names above); the online Scripting Reference still lists the old
parameters (`Threshold`, `Ratio`, `thresh`, `type=HardLimit`), which now belong to
`LegacyCompressor`/`LegacyLimiter` (Effect > Legacy). Macros written before 3.6 break on them. Pipe scripting fails silently if two Audacity instances run.

**Nyquist plugins** (`.ny`, work in 3.x and 4.x): Lisp in a text file with header lines
(`;nyquist plug-in`, `;version 4`, `;type process`, `;name "…"`, `;control …`); install via
Tools > Nyquist Plugin Installer (3.x) or the plugin folder, then enable in Plugin Manager.
Good for small custom processors and analyzers that macros cannot express.

**Headless/CI**: Audacity has no headless mode. For CI or servers, do the same chain with
ffmpeg/sox (`media-processing`); keep Audacity for interactive repair.

## Plugins

3.7: VST2, VST3, LV2, LADSPA, Nyquist, Vamp, AU (macOS). 4.0: VST3, Nyquist, LV2 (Linux), AU
(macOS). Free and good: LSP plugins (LV2/VST3; Linux-first), Airwindows (VST/AU), RNNoise as a
VST/LV2 for realtime denoise. After installing, Plugin Manager > rescan and enable. A plugin
that crashes the scan is disabled automatically; re-enable only after updating it.
OpenVINO AI plugins (Intel; GPL-3.0): noise suppression, music separation, Whisper
transcription to labels, and more; runs on CPU, faster on Intel GPU/NPU.

## Integration

- Voice track from an OBS multi-track recording: extract track 2 with ffmpeg, process here,
  export WAV, re-mux with `media-processing` (`-map 0:v -map 1:a -c:v copy`). Recording side: `obs-studio`.
- Labels text to YouTube chapters or show notes: convert seconds to `hh:mm:ss` in a script.
- Batch loudness on hundreds of files: `media-processing` (ffmpeg loudnorm two-pass or
  `ffmpeg-normalize`) beats driving the GUI.

## Traps and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Script hangs on open() | Pipe not enabled, Audacity not running, or 4.x | Enable mod-script-pipe in 3.7 and restart |
| Macro works in GUI, fails in "Apply to Files" | Command needs a selection or project state | Start macro with `SelectAll:`; end with export |
| Noise reduction "underwater" or warbly | Reduction too strong or profile from non-noise | Re-profile from pure room tone; under 12 dB |
| Export louder/quieter than target | Measured before limiter, or mono vs dual-mono confusion | Limiter then re-measure with ebur128 |
| Project huge | Undo history stored in the DB | Compact Project after a session (loses undo) |
| Project corrupt or will not open | Copied while open, cloud sync, full disk | Restore backup; open a copy; never sync the open project |
| `.aup3` no longer opens in 3.7 | Saved as `.aup4` by 4.x | Keep the original `.aup3`; 4.x does not overwrite it but cannot save back |
| Crackles in recording | Sample rate mismatch or buffer too small | 48 kHz in OS and project; raise latency/buffer |
| Desktop audio not recordable | Wrong host | Windows WASAPI loopback device; Linux PipeWire monitor source |

## High-value shortcuts (3.7 defaults)

Space play/stop, R record, Shift+R record new track, Ctrl+B label, Ctrl+M label at playhead,
Ctrl+I split, Ctrl+D duplicate, Ctrl+K delete, Ctrl+L silence, Ctrl+T trim to selection,
Ctrl+R repeat last effect, Z snap to zero crossings, Ctrl+E zoom to selection, Ctrl+F fit,
Ctrl+Shift+E export, Ctrl+Shift+L export multiple. In 4.x several changed (hold `S` to split):
check the Keyboard preferences.

## Platform notes

- **Windows + WSL2**: run Audacity on Windows; WSLg audio input is unreliable for recording.
  Scripts in WSL cannot reach the Windows named pipe; run the Python script with Windows Python.
- **Linux**: AppImage or Flatpak; if the pipe files do not appear in `/tmp` under Flatpak,
  use the AppImage for scripting.
- **macOS**: grant microphone permission; desktop audio needs a loopback driver (BlackHole).

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Delivered file measures within ±0.5 LU of the target and true peak at or below -1 dBTP
  (checked with ffmpeg ebur128 or a loudness meter, not by eye).
- No clipped samples, no audible noise pumping or underwater artifacts on headphones.
- Raw takes untouched; a backup copy of the project and the WAV master exist outside the
  working folder.
- Batch runs: every input produced an output, and the script raised no command errors.
