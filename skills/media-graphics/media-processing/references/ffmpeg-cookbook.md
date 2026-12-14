# ffmpeg and companions: cookbook

Tested-pattern recipes; adjust CRF, sizes and paths. Check flags against `ffmpeg -h
encoder=NAME` / `-h filter=NAME` for the installed build.

## Contents
- Inspect
- Encode and compress
- Audio
- Compose and overlay
- GIF, WebP, thumbnails
- Subtitles
- Hardware encoders
- Batch loops
- Images and sox

## Inspect

```bash
ffprobe -v error -show_streams -show_format -of json in.mp4 > probe.json
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 in.mp4
ffmpeg -hide_banner -i in.mp4 -af ebur128=peak=true -f null -     # integrated LUFS, LRA, true peak (summary at end)
ffmpeg -hide_banner -i in.mp4 -vf "blackdetect=d=0.5" -af "silencedetect=n=-50dB:d=1" -f null -
```

## Encode and compress

```bash
# Upload master for screencasts (H.264, CRF, web-ready)
ffmpeg -i rec.mp4 -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out.mp4
# AV1 small file
ffmpeg -i in.mp4 -c:v libsvtav1 -preset 6 -crf 32 -c:a libopus -b:a 128k out.webm
# Two-pass to a size: bitrate_kbps = size_MB*8192/seconds - audio_kbps
ffmpeg -y -i in.mp4 -c:v libx264 -b:v 2500k -preset slow -pass 1 -an -f null -
ffmpeg    -i in.mp4 -c:v libx264 -b:v 2500k -preset slow -pass 2 -c:a aac -b:a 128k out.mp4
# Speed up 2x (video and audio)
ffmpeg -i in.mp4 -filter_complex "[0:v]setpts=PTS/2[v];[0:a]atempo=2.0[a]" -map "[v]" -map "[a]" fast.mp4
# Crop a region (w:h:x:y) and keep it sharp
ffmpeg -i in.mp4 -vf "crop=1280:720:320:180" -c:v libx264 -crf 18 -c:a copy crop.mp4
```

## Audio

```bash
ffmpeg -i rec.mp4 -map 0:a:1 -c copy mic.m4a          # extract 2nd audio track as-is
ffmpeg -i rec.mp4 -vn -c:a pcm_s24le voice.wav         # decode to WAV for editing
ffmpeg -i video.mp4 -i voice_master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4
ffmpeg -i in.wav -af "highpass=f=80,afftdn=nr=12,acompressor=threshold=-18dB:ratio=3:attack=10:release=150" clean.wav
```

Two-pass loudnorm (bash + jq; targets I=-16, TP=-1.5, LRA=11):

```bash
m=$(ffmpeg -hide_banner -nostdin -i "$1" -af loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ jq -r ".$1" <<<"$m"; }
ffmpeg -nostdin -i "$1" -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" -ar 48000 -c:v copy "${1%.*}_norm.${1##*.}"
```

If the second pass reports `normalization_type: dynamic`, the target was unreachable linearly
(true peak limit); lower I or raise TP, or accept dynamic mode.

## Compose and overlay

```bash
# Webcam picture-in-picture bottom-right, 1/4 width, 24 px margin
ffmpeg -i screen.mp4 -i cam.mp4 -filter_complex "[1:v]scale=iw/4:-2[c];[0:v][c]overlay=W-w-24:H-h-24[v]" -map "[v]" -map 0:a -c:a copy pip.mp4
# Concat different sources (re-encode); all inputs need video+audio
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" joined.mp4
# Concat identical encodes losslessly; list.txt lines: file 'part1.mp4'
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4
# Title card from image, 3 s, silent audio to keep concat happy
ffmpeg -loop 1 -t 3 -i card.png -f lavfi -t 3 -i anullsrc=r=48000:cl=stereo -c:v libx264 -pix_fmt yuv420p -r 30 -c:a aac -shortest card.mp4
```

## GIF, WebP, thumbnails

```bash
ffmpeg -ss 5 -t 6 -i in.mp4 -filter_complex "fps=12,scale=720:-1:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" -loop 0 out.gif
ffmpeg -ss 5 -t 6 -i in.mp4 -vf "fps=15,scale=720:-1:flags=lanczos" -c:v libwebp -q:v 70 -loop 0 -an out.webp
ffmpeg -ss 00:00:10 -i in.mp4 -frames:v 1 -q:v 2 thumb.jpg
ffmpeg -i in.mp4 -vf "fps=1/10,scale=320:-1,tile=5x4" -frames:v 1 contact.png
```

For docs pages, a muted looping MP4/WebM (`<video autoplay loop muted playsinline>`) is
10-20x smaller than a GIF.

## Subtitles

```bash
ffmpeg -i in.mp4 -i subs.srt -map 0 -map 1 -c copy -c:s mov_text -metadata:s:s:0 language=eng soft.mp4
ffmpeg -i in.mp4 -vf "subtitles=subs.srt:force_style='FontSize=24,Outline=2'" -c:a copy burned.mp4
ffmpeg -i in.mkv -map 0:s:0 out.srt                    # extract text subs
```

## Hardware encoders

```bash
ffmpeg -hwaccel cuda -hwaccel_output_format cuda -i in.mp4 -vf scale_cuda=-2:1080 -c:v hevc_nvenc -preset p5 -tune hq -rc vbr -cq 24 -b:v 0 -tag:v hvc1 -c:a copy out.mp4
ffmpeg -i in.mp4 -c:v h264_qsv -preset slower -global_quality 22 -c:a copy out.mp4
ffmpeg -i in.mp4 -c:v h264_amf -rc cqp -qp_i 20 -qp_p 22 -c:a copy out.mp4
ffmpeg -vaapi_device /dev/dri/renderD128 -i in.mp4 -vf "format=nv12,hwupload" -c:v hevc_vaapi -qp 24 -c:a copy out.mp4
```

## Batch loops

```bash
# Bash: every .mkv under rec/ to MP4 remux, 4 in parallel
find rec -name '*.mkv' -print0 | xargs -0 -P4 -I{} sh -c 'ffmpeg -nostdin -hide_banner -n -i "$1" -map 0 -c copy "${1%.mkv}.mp4"' _ {}
```

```powershell
# PowerShell equivalent
Get-ChildItem rec -Filter *.mkv -Recurse | ForEach-Object {
  ffmpeg -nostdin -hide_banner -n -i $_.FullName -map 0 -c copy ($_.FullName -replace '\.mkv$','.mp4')
  if ($LASTEXITCODE) { Write-Error "failed: $($_.Name)" } }
```

## Images and sox

```bash
magick in.png -resize 1600x1600\> -strip -quality 82 out.webp      # shrink only if larger
magick mogrify -path out -resize 50% -format jpg *.png             # batch; out/ must exist
vipsthumbnail *.jpg --size 800x -o "$PWD/thumbs/%s.webp[Q=80]"   # fast; relative -o is per input dir
sox in.wav out.wav highpass 80 compand 0.01,0.2 -60,-60,-30,-15,0,-8 -6 0 0.05 norm -1
sox in.wav -n stats                                                # peak, RMS, DC offset
```
