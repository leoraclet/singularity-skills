---
name: media-processing
description: Command-line audio, video and image processing with ffmpeg and ffprobe as the core - probing, remux vs transcode, codec and container choice (H.264, HEVC, AV1, AAC, Opus; MP4, MKV, WebM), CRF vs bitrate and two-pass, scaling and filter_complex graphs, frame-accurate cutting, concat, loudnorm, subtitles, GIF and animated WebP, NVENC/VAAPI, batch scripts; plus sox, ImageMagick, libvips and yt-dlp. Use when converting, compressing, trimming, joining, resizing or normalizing media files (.mp4, .mkv, .webm, .wav, .mp3, .gif, .png, .srt), preparing recordings for upload, batch-converting, extracting audio or frames, or debugging ffmpeg errors, A/V desync. Recording itself is obs-studio; interactive audio repair is audacity. Also for shrinking file size while keeping quality. Mots-clés FR — convertir une vidéo, compresser une vidéo, couper une vidéo, fusionner des vidéos, redimensionner des images, extraire l'audio, conversion par lots, encodage, réduire la taille, alléger un fichier
license: MIT
---

# Media Processing (ffmpeg first)

## Version check

- `ffmpeg -hide_banner -version`, then confirm the features you need exist in *this build*:
  `ffmpeg -hide_banner -encoders | grep -E 'nvenc|qsv|vaapi|amf|svtav1|x265|opus'`,
  `-filters | grep -E 'loudnorm|subtitles|whisper|libplacebo'`. Distro builds often lack
  nvenc, libfdk_aac, svt-av1 or whisper.
- Current as of Nov 2026: **FFmpeg 9.1** (stable branch 9.0.x also maintained). Relevant
  changes: 9.0 removed deprecated NVENC options and pre-11.1 NVENC SDK support (use `-preset
  p1..p7` with `-tune`); 9.1 has an extensively improved native AAC encoder; 8.0 added the
  `whisper` filter (needs a build with whisper.cpp). Old scripts using removed options fail
  with "Unrecognized option": check `ffmpeg -h encoder=NAME` for what this build accepts.
- Companions: ImageMagick **7** (`magick`; `convert` is the legacy v6 name), libvips 8.19 (Nov 2026),
  HandBrake 1.11, sox: the original 14.4.2 is unmaintained, the maintained fork is **sox_ng**.

## Core workflow

1. **Probe before touching**: `ffprobe -v error -show_entries
   format=duration,bit_rate:stream=index,codec_type,codec_name,profile,width,height,pix_fmt,r_frame_rate,channels,sample_rate
   -of json in.mp4`. Decide from facts: codecs, VFR vs CFR, pixel format, track count.
2. **Remux if the codecs are already right** (seconds, lossless): `ffmpeg -i in.mkv -map 0 -c
   copy out.mp4`. Transcode only what must change: `-c:v copy -c:a aac` re-encodes audio only.
3. **Pick codec and container** from the target:

| Target | Video | Audio | Container / flags |
|---|---|---|---|
| Universal playback, editors, upload | H.264 `libx264`, `yuv420p` | AAC 160-192k | MP4 `-movflags +faststart` |
| Smaller, modern devices | HEVC `libx265` / `hevc_nvenc` | AAC | MP4 + `-tag:v hvc1` (Apple) |
| Best compression, web, archive | AV1 `libsvtav1` / `av1_nvenc` | Opus 96-128k | WebM or MKV (MP4 ok for AV1+AAC) |
| Intermediate for editing | ProRes / DNxHR, or H.264 all-intra | PCM | MOV / MKV |
| Voice-only delivery | none | Opus 48-64k or AAC 96k, MP3 128k for podcasts | .opus/.m4a/.mp3 |

4. **Rate control**: CRF/CQ for files (quality target, size varies): x264 CRF 18-23, x265
   CRF 20-26, SVT-AV1 CRF 28-35; lower = better. Bitrate (two-pass for x264/x265) only when a
   size or bandwidth cap is given: bitrate = target size / duration minus audio. Hardware
   encoders: `-rc vbr -cq N -b:v 0` (NVENC), `-global_quality N` (QSV).
5. **Preset**: slowest you can afford for final encodes (`-preset slow` x264, `-preset 4-6`
   SVT-AV1); `veryfast`/`p4` for drafts.
6. **Verify**: re-probe the output, play the start, middle and end, check duration matches,
   A/V in sync, and audio loudness (`ebur128`). Compare quality with `libvmaf` when tuning CRF.

## Decision rules that matter

- **Screen recordings and code**: keep 1:1 scale, x264 default tune or `-tune animation` for
  flat UI (not `stillimage`), CRF ~18-20; keep `yuv420p` unless the target supports 4:4:4.
  Never scale text-heavy video down; crop instead.
- **Variable frame rate** (OBS, phones) breaks some editors and concat: add `-fps_mode cfr -r 30`
  (or the source rate) when transcoding for editing.
- **Scaling**: `-vf "scale=-2:1080:flags=lanczos"` keeps aspect with an even width; add
  `format=yuv420p` at the end of the chain for compatibility.
- **Filter chains**: simple per-stream chains with `-vf`/`-af`; multiple inputs or outputs
  (overlay, picture-in-picture, mix, split) need `-filter_complex` with labeled pads and
  explicit `-map "[v]" -map "[a]"`.
- **Cutting**:
  - Frame-accurate: re-encode, `ffmpeg -ss 00:01:05.200 -i in.mp4 -t 30 -c:v libx264 -crf 18 -c:a aac out.mp4`
    (`-ss` before `-i` is fast and accurate when re-encoding; with input-side `-ss` use `-t`, not `-to`).
  - Lossless `-c copy`: starts at the previous keyframe (leading frozen/black frames or a
    short gap). List keyframes: `ffprobe -v error -select_streams v:0 -skip_frame nokey
    -show_entries frame=pts_time -of csv=p=0 in.mp4`, and cut on one.
- **Concat**: same codecs/params: concat demuxer (`-f concat -safe 0 -i list.txt -c copy`);
  different sources: `concat` filter in `-filter_complex` with re-encode.
- **Loudness**: two-pass `loudnorm` (measure, then apply with `measured_*` and `linear=true`),
  then force `-ar 48000` because loudnorm upsamples internally to 192 kHz. Targets: -16 LUFS
  podcasts, -14 LUFS streaming, -23 LUFS EBU R128; true peak -1 dBTP. Many files:
  `ffmpeg-normalize`.
- **Subtitles**: soft (selectable) `-c:s mov_text` in MP4, `-c:s srt`/`ass` in MKV; burned in
  `-vf subtitles=subs.srt` (needs libass; escape Windows paths). Auto captions: `whisper`
  filter if built, otherwise whisper.cpp/faster-whisper and mux the SRT.
- **Hardware acceleration**: faster, larger files at equal quality than x264/x265 slow
  presets. Use it for previews, bulk transcodes and when CPU-bound; use software encoders for
  final small-size masters. Full-GPU pipeline: `-hwaccel cuda -hwaccel_output_format cuda`
  plus `scale_cuda`; mixing CPU filters needs `hwdownload,format=nv12`.

Recipes (GIF/WebP, PiP overlay, audio extraction, thumbnails, two-pass, loudnorm script,
subtitles, HW encoders, image batches, sox): [references/ffmpeg-cookbook.md](references/ffmpeg-cookbook.md).
Read when writing a command beyond the one-liners above.

## Batch scripting

- Always `ffmpeg -nostdin -hide_banner -n` (or `-y` deliberately) in loops: without
  `-nostdin`, ffmpeg eats the loop's stdin and skips files.
- Write to a temp name, then rename on success; never overwrite the source in place.
- Quote every path; use `find -print0 | xargs -0 -P N` or GNU parallel; N ≈ cores / 2 for x264
  (it is already multithreaded), 1-3 for a single GPU encoder session limit.
- Log `-progress pipe:1 -stats_period 5` or capture stderr per file; check the exit code.
- From Python call ffmpeg with `subprocess.run([...], check=True)` (list args, no shell);
  wrappers like ffmpeg-python are unmaintained.
- Shell style and safety: `shell-scripting`.

## Other tools, when to switch

| Job | Tool |
|---|---|
| GUI or preset-based batch transcode for non-experts | HandBrake / `HandBrakeCLI -i in -o out --preset "Fast 1080p30"` (check `--preset-list`) |
| Audio effects chains, resampling, quick stats on WAV/FLAC | sox_ng (`sox in.wav out.wav highpass 80 norm -1`, `sox in.wav -n stats`) |
| Image convert/compose/annotate | ImageMagick 7 `magick` (`magick in.png -resize 50% -quality 85 out.webp`) |
| Large images or thousands of thumbnails (fast, low memory) | libvips `vipsthumbnail` / `vips` |
| Downloading online media | yt-dlp, **only** for content you own, is openly licensed, or the site's terms allow; never to bypass DRM or paywalls |
| Interactive voice repair | `audacity` |
| Recording | `obs-studio` |

## Traps and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Plays in VLC, not in browser/QuickTime/phone | `yuv444p`/`yuv422p` or 10-bit H.264 | `-pix_fmt yuv420p` (`-profile:v high`) |
| HEVC MP4 not recognized on Apple | `hev1` tag | `-tag:v hvc1` |
| Web video waits to start | moov atom at end | `-movflags +faststart` |
| Only one audio track in output | Default stream selection | `-map 0` or explicit `-map 0:v -map 0:a` |
| A/V drift after concat or cut | VFR, mismatched timebases, copy cut off keyframe | Re-encode with `-fps_mode cfr`, `aresample=async=1` |
| Black/frozen start after `-c copy` cut | Cut not on a keyframe | Re-encode the cut or cut at a keyframe |
| "height not divisible by 2" | Odd dimensions with 4:2:0 | `scale=-2:H` or `crop=trunc(iw/2)*2:trunc(ih/2)*2` |
| Muddy, banded GIF | Default 256-color palette | `palettegen`/`paletteuse` (cookbook) or animated WebP/MP4 instead |
| loudnorm output at 192 kHz | Internal upsampling | `-ar 48000` |
| Batch loop skips files | ffmpeg reads stdin | `-nostdin` |
| `subtitles` filter fails on Windows path | `:` and `\` need escaping | Relative path, or escape as `C\\:/path/subs.srt` |
| NVENC "OpenEncodeSessionEx failed" | Session limit, old driver, or no GPU in WSL | Fewer parallel jobs; update driver; check `nvidia-smi` |

## Platform notes

- **Windows + WSL2**: Linux ffmpeg in WSL is fine for CPU encodes; NVENC works in WSL with the
  Windows NVIDIA driver only if the ffmpeg build includes nvenc (distro builds may not: check
  `-encoders`). QSV/AMF are generally Windows-only: use Windows ffmpeg for them. Work on files
  inside the Linux filesystem (`~/`), not `/mnt/c`, which is many times slower for large I/O.
  Null output is `-f null -` on all platforms (avoid `/dev/null` vs `NUL` differences).
- **Linux**: VAAPI for Intel/AMD (`-vaapi_device /dev/dri/renderD128 -vf
  'format=nv12,hwupload' -c:v h264_vaapi`).
- **macOS**: VideoToolbox (`h264_videotoolbox`, `hevc_videotoolbox`, `-q:v 50-65`).

Short-video formats and captions for social platforms: `social-media-marketing`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `ffprobe` of each output shows the intended codecs, pixel format, resolution, frame rate,
  track count and a duration matching the source (within a frame for cuts).
- Output plays on the actual target (browser, phone, editor, platform upload preview) with
  audio in sync at start, middle and end.
- Audio measured with `ebur128=peak=true` is within ±1 LU of target, true peak at or below -1 dBTP.
- Batch runs: input and output counts match, every ffmpeg exit code was 0, sources untouched.
