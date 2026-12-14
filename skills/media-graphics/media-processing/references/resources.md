# Media Processing: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [FFmpeg documentation](https://ffmpeg.org/documentation.html) — [ffmpeg](https://ffmpeg.org/ffmpeg.html), [ffprobe](https://ffmpeg.org/ffprobe.html), [filters](https://ffmpeg.org/ffmpeg-filters.html), [codecs](https://ffmpeg.org/ffmpeg-codecs.html), [formats](https://ffmpeg.org/ffmpeg-formats.html); match the docs to your version.
- [FFmpeg Changelog](https://github.com/FFmpeg/FFmpeg/blob/master/Changelog) and [news](https://ffmpeg.org/index.html#news) — 9.1 (20 Nov 2026) AAC encoder, 9.0 NVENC option removals, 8.0 whisper filter.
- ITU-R BS.1770 / EBU R128 — loudness measurement (LUFS, true peak) used by `loudnorm`/`ebur128`.
- FFmpeg wiki (trac.ffmpeg.org: Encode/H.264, Encode/AV1, HWAccelIntro) — encoding guides with recommended CRF/preset ranges (behind a bot challenge).
- [HandBrake docs](https://handbrake.fr/docs/) — including [CLI options](https://handbrake.fr/docs/en/latest/cli/cli-options.html).
- [ImageMagick command-line processing](https://imagemagick.org/script/command-line-processing.php) and [libvips API](https://www.libvips.org/API/current/).
- EBU R128 loudness (-23 LUFS, -1 dBTP): tech.ebu.ch/publications/r128 (bot-blocks automated checks).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Transcode, filter, probe | FFmpeg ([source mirror](https://github.com/FFmpeg/FFmpeg)) | LGPL-2.1+ / GPL-2.0+ depending on build options |
| Windows builds | [gyan.dev builds](https://www.gyan.dev/ffmpeg/builds/) / [BtbN builds](https://github.com/BtbN/FFmpeg-Builds) | Full builds include nvenc, qsv, amf, svt-av1, libass |
| Linux static builds | [johnvansickle.com](https://johnvansickle.com/ffmpeg/) / BtbN | When the distro package lacks encoders |
| Batch loudness | [ffmpeg-normalize](https://github.com/slhck/ffmpeg-normalize) | MIT; EBU R128 two-pass, many files, keeps video |
| Quality metric | [VMAF](https://github.com/Netflix/vmaf) | BSD-2-Clause-Patent; `libvmaf` filter to pick CRF objectively |
| GUI/preset transcode | [HandBrake](https://handbrake.fr/) | GPL-2.0; HandBrakeCLI for scripts |
| Audio CLI | [sox_ng](https://codeberg.org/sox_ng/sox_ng) | GPL-2.0+/LGPL; maintained fork of SoX 14.4.2 |
| Images | [ImageMagick 7](https://imagemagick.org/) / [libvips](https://www.libvips.org/) | ImageMagick license (Apache-style) / LGPL-2.1; vips for speed and huge images |
| Transcription to SRT | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) / [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT; or ffmpeg's `whisper` filter when built in |
| Download (permitted content only) | [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense; respect site terms and copyright |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Clip, concat, scale, overlay via chat | [ffmpeg-mcp](https://github.com/video-creator/ffmpeg-mcp) | Community, MIT; thin wrapper over the ffmpeg CLI with fixed recipes; direct ffmpeg commands are more precise |

## Learning (books, courses, guides)
- [ffmpeg by example](https://www.ffmpegbyexample.com/) — annotated real commands.
- [ffmpeg explorer](https://ffmpeg.lav.io/) — build filter graphs visually and see the command.
- [loudnorm two-pass explained](http://k.ylo.ph/2016/04/04/loudnorm.html) — by the filter's author; still the reference for `measured_*`.

## Quick references and cheat sheets
- `ffmpeg -h encoder=libx264`, `-h filter=loudnorm`, `-h full` — authoritative for the installed build.
- [ffmpeg filters index](https://ffmpeg.org/ffmpeg-filters.html) — every filter and option.

## Communities / where experts answer
- [Super User `ffmpeg` tag](https://superuser.com/questions/tagged/ffmpeg) and [Stack Overflow `ffmpeg` tag](https://stackoverflow.com/questions/tagged/ffmpeg) — most answered recipes (bot-block checks).
- [FFmpeg contact page](https://ffmpeg.org/contact.html) — ffmpeg-user mailing list and IRC.
- [r/ffmpeg](https://www.reddit.com/r/ffmpeg/) — community help (bot-blocks checks).
