---
name: manim
description: Manim (Community edition, or 3b1b ManimGL) for programmatic math and technical animations in Python — uv project setup, Scene structure, Mobjects and VMobjects, animations and rate functions, updaters and ValueTracker, MathTex/Tex and LaTeX dependencies vs Text/MarkupText and Typst, camera and 3D scenes, Axes, manim.cfg and quality/format flags, render speed, voiceover, manim-slides, Jupyter, and fixing LaTeX/dvisvgm errors. Use when writing or debugging a manim scene (.py with `from manim import *`), running `manim render` / `manimgl`, animating equations, graphs, or algorithms for a video, lecture, or talk, or migrating scripts across Manim versions. Also for animating proofs and theorems for YouTube explainer videos. Mots-clés FR — animation mathématique, vidéo pédagogique, animer des équations, animation de graphes, scène Manim, rendu vidéo, cours en vidéo, présentation animée, voix off, erreur LaTeX, courbes, algorithmes animés, animer une démonstration, vidéo YouTube
license: MIT
---

# Manim

Two incompatible projects share the name. Decide first, then never mix their docs or snippets.

| Use | When |
|---|---|
| **Manim Community** (`manim`, `from manim import *`) | Default: documented, tested, versioned releases, plugins (voiceover, slides), Windows-friendly |
| **ManimGL** (`manimgl`, `from manimlib import *`) | You follow 3b1b's own videos/code, want his interactive `self.embed()` workflow, or need his GL shaders; few releases, sparse docs |

Tell-tales of ManimGL code: `from manimlib`, `TexText`, `ShowCreation`, `self.embed()`. Porting
needs renames, not just an import change.

## Version check

Run `uv run manim --version` (or `manim checkhealth`). As of Nov 2026: Manim Community **0.22.x**
is stable (Python 3.11+); **0.30.0** is in alpha preview (`--pre`); ManimGL is 1.7.x. Recent breaking
changes agents trip on:

- **0.22**: one `--format` option (`auto|mp4|mov|webm|gif|png|png-sequence|none`) replaced
  `--write_to_movie`, `-g/--save_pngs`, `-i/--save_as_gif`, `--force_window`; `-l` is now
  `--live-preview` (OpenGL window), `-f` became `--show_in_file_browser`; `--custom_folders` is gone
  (set `media_dir`, `video_dir`, ... in `[CLI]`); `--flush_cache` became `manim cache clear`;
  new `--video-codec`, `--pixel-format`, `--encoder-option KEY=VALUE`.
- **0.21**: optional Typst text (`Typst`, `MathTypst`; `uv add "manim[typst]"`), faster Cairo renderer.
- **0.30 (preview)**: every camera gets an animatable `camera.frame`, so `MovingCameraScene` is
  deprecated; renderer/camera modules moved; pydub audio API removed (plugins may break; check
  their compatibility before upgrading). Pin `manim` in `pyproject.toml` and upgrade deliberately.

Old tutorials (pre-0.18) use `manim -pql file.py Scene` with `-i` for GIF or `--save_pngs`;
translate to `--format`.

## Setup for professional use

```bash
uv init anim && cd anim && uv add manim        # pins manim in pyproject.toml + uv.lock
uv run manim checkhealth                          # LaTeX, dvisvgm, fonts check
uv run manim render -pql scenes/intro.py Intro    # -p preview, -ql = 480p15
```

- LaTeX is optional (only for `Tex`/`MathTex`). Windows: MiKTeX; macOS: MacTeX; Linux/WSL2:
  TeX Live (`texlive-full`, or a smaller scheme plus the packages from the install docs incl.
  `dvisvgm`, `standalone`, `preview`, `cm-super`). Typst needs no TeX install.
- Windows native: if the build asks for MSVC, install "Desktop development with C++" build tools.
  WSL2: render inside WSL, open results from Windows (`explorer.exe .`); `-p` needs a Linux
  viewer or WSLg. Keep the project on the Linux filesystem, not `/mnt/c` (slow I/O, cache misses).
- Layout that reproduces:

```
pyproject.toml uv.lock manim.cfg     # commit all three
scenes/ 01_intro.py 02_proof.py       # one file per section, one Scene class per shot
lib/ style.py components.py           # shared colors, fonts, reusable VGroups
assets/ *.svg *.png *.wav             # sources, committed
media/                                # output and caches: gitignore
```

- `manim.cfg` (folder-wide, beside the scenes or passed with `--config_file`):

```ini
[CLI]
media_dir = media
background_color = #1e1e1e
frame_rate = 30
```

Precedence: library defaults, then user config (`~/.config/manim/manim.cfg`,
`%APPDATA%\Manim\manim.cfg`), then folder config, then CLI flags, then code (`config.x = ...`).

## Core workflow

1. **Storyboard in shots**: one `Scene` per 5-30 s shot, named for content. Render shots
   separately; stitch in the editor (`media-processing`). Use `self.next_section("name")` and
   `--save_sections` when one scene must be cut later.
2. **Build static first**: add mobjects with `self.add(...)` and render `-s` (last frame PNG)
   until layout is right. Position relative to others (`next_to`, `align_to`, `arrange`,
   `to_edge`), never by absolute coordinates sprinkled through the code. Frame is 14.22 x 8
   units, origin center.
3. **Animate**: `self.play(Create(a), Write(eq), run_time=2)`; `a.animate.shift(RIGHT).scale(2)`
   chains into one interpolated animation. Combine with `AnimationGroup`, `LaggedStart`
   (`lag_ratio`), `Succession`. Pace with `self.wait()`.
4. **Iterate at `-ql`**, jump into the middle with `-n 5,8` (animation index range), check the
   final at `-qh` (1080p60) or `-qk` (4K) only at the end.
5. **Export** with the right `--format`: `mp4` for editing, `mov`/`webm` with `-t` for
   transparent overlays, `gif` for docs, `png` for a thumbnail.

Rules that prevent most bugs:

- `Transform(a, b)` morphs `a` and keeps `a` on screen (b never added); `ReplacementTransform(a, b)`
  leaves `b`. Use `TransformMatchingTex`/`TransformMatchingShapes` for equation edits.
- `.animate` interpolates start and end states linearly: rotations by 180 degrees collapse; use
  `Rotate(m, angle=PI)` instead. Use `path_arc=` to move along arcs.
- Mobjects are mutable; `copy()` before transforming something you still need.
- Rate functions: `smooth` (default), `linear` for constant motion, `there_and_back`,
  `rush_into`/`rush_from`, `ease_in_out_cubic`, etc. Pass as `rate_func=`.

## Mobjects, text, and math

- `VMobject` = Bezier paths (stroke, fill, morphable); `VGroup` groups them; `Group` for mixed
  types (`ImageMobject`). Index sub-parts (`eq[0][3:5]`) only after printing `index_labels(eq[0])`.
- `MathTex(r"e^{i\pi} + 1 = 0")` is math mode; `Tex` is text mode. Split into parts by passing
  several strings or using `substrings_to_isolate=`; color with `set_color_by_tex` or
  `tex_to_color_map`. Custom preamble: `TexTemplate()` with `add_to_preamble`, pass `tex_template=`.
- `Text("...", font="Inter")` and `MarkupText` (Pango markup) need no LaTeX; use them for
  labels and non-Latin scripts. Check the font is installed (`manimpango.list_fonts()`).
- `Typst` / `MathTypst` (0.21+) are a fast alternative when the project already uses `typst`.
- `SVGMobject("assets/x.svg")` imports vector art; export it from Inkscape as plain SVG with text
  converted to paths (`inkscape`, `svg-vector-graphics`).

## Advanced techniques

- **Updaters**: `m.add_updater(lambda m: m.next_to(dot, UP))`; `always_redraw(lambda: ...)`
  rebuilds each frame (fine for small objects, slow for big ones). Remove with
  `clear_updaters()` before transforming the object or it fights the animation.
- **ValueTracker**: `t = ValueTracker(0)`; drive everything from `t.get_value()` in updaters,
  then `self.play(t.animate.set_value(5))`. `DecimalNumber` + updater shows live values.
- **Axes and plots**: `ax = Axes(x_range=[0, 10, 1], y_range=[-1, 1, 0.5], tips=False)`,
  `ax.plot(np.sin, color=BLUE)`, `ax.get_area`, `ax.get_riemann_rectangles`,
  `ax.c2p(x, y)` (coords to point) for placing anything on the graph. `NumberPlane` for grids,
  `ParametricFunction`, `ImplicitFunction`, `Graph`/`DiGraph` for networks (layout via networkx).
- **Camera**: `MovingCameraScene` + `self.camera.frame.animate.scale(0.5).move_to(x)` (0.22;
  in 0.30 every scene's camera has `frame`). `ZoomedScene` for inset magnifiers.
- **3D**: `ThreeDScene`, `ThreeDAxes`, `Surface`, `self.set_camera_orientation(phi=, theta=)`,
  `begin_ambient_camera_rotation`; keep labels flat with `add_fixed_in_frame_mobjects`.
  3D with Cairo is slow; try `--renderer=opengl` and compare output.
- **Custom animation**: subclass `Animation` and override `interpolate_mobject(alpha)`, or use
  `UpdateFromAlphaFunc` for one-offs.
- **Reusable components**: subclass `VGroup` in `lib/`; keep colors and font sizes in one style module.

## Rendering performance and caching

- Each `play` is hashed and cached as a partial movie in `media/videos/.../partial_movie_files`;
  unchanged plays are reused. Random values without a fixed seed, or updaters reading time,
  defeat the cache. Clear with `uv run manim cache clear`; bypass with `--disable_caching`
  (manim-voiceover needs it).
- Thousands of small mobjects is the main slowdown: merge static ones into one `VMobject`,
  avoid `always_redraw` on large groups, lower `-r`/`--fps` while iterating.
- Many plays in one scene: split into scenes so failures and re-renders stay local.
- High-quality encode: `--video-codec libx264 --encoder-option crf=18` (0.22+).

## Automation and integrations

- Batch: `uv run manim render -qh -a scenes/02_proof.py` renders all scenes in a file; a
  Makefile/justfile loop over files gives CI renders. In CI install TeX only if `MathTex` is used,
  and render `-ql --format png` (or `--dry_run`) as a smoke test.
- Programmatic: `with tempconfig({"quality": "low_quality", "format": "png"}): MyScene().render()`
  (construct the scene inside the block).
- **Jupyter**: `%%manim -qm -v WARNING MyScene` cell magic, after `from manim import *` (shows
  the video inline; good for exploring, not for the final project).
- **manim-voiceover** (`uv add "manim-voiceover[gtts]"`): base class `VoiceoverScene`,
  `self.set_speech_service(GTTSService())`, then
  `with self.voiceover(text="...") as tracker: self.play(..., run_time=tracker.duration)`.
  Services include gTTS, Azure, OpenAI, ElevenLabs, Gemini, pyttsx3 and a microphone recorder;
  bookmarks in the text sync animations to words. Draft with a TTS service, swap in recordings.
- **manim-slides** (`uv add manim-slides`): base class `Slide`/`ThreeDSlide`,
  `self.next_slide()` between steps (`loop=True` for looping), then
  `manim-slides render file.py Talk`, `manim-slides present Talk`, or
  `manim-slides convert Talk talk.html` (reveal.js; PPTX/PDF conversions exist, check current options).
- Figures from Inkscape or LaTeX: `inkscape` for SVG prep, `latex` for TeX templates, `typst`
  for MathTypst; for the cut and audio mix use `media-processing`; 3D renders in `blender`.

## Traps and fixes

| Symptom | Fix |
|---|---|
| `LaTeX error converting to dvi` / `latex not found` | Install a TeX distribution, open a new shell, `manim checkhealth`; read the `.log` in `media/Tex/` for the missing package |
| `dvisvgm` errors or empty glyphs | Install `dvisvgm` (TinyTeX/MiKTeX package, or distro package); old dvisvgm lacks needed features, update it |
| MiKTeX hangs during render | It is prompting to install a package; enable "install missing packages on the fly" or render once interactively |
| `Text` shows wrong font | Font not visible to Pango; install system-wide, check `manimpango.list_fonts()` |
| Equation part indexing breaks after editing the TeX | Isolate with `substrings_to_isolate`/separate strings instead of numeric indices |
| Object jumps back or ignores animation | An updater is still attached; `clear_updaters()` or `suspend_updating()` |
| `Transform` then later animation targets the wrong object | Use `ReplacementTransform`, or keep animating the original |
| Unknown flag `--save_as_gif`, `-i`, `--custom_folders` | 0.22 removed them; use `--format` and `[CLI]` dirs |
| Scene renders but nothing changes after edits | Stale cache from nondeterminism or plugin; `manim cache clear` |
| Snippet with `ShowCreation`/`TexText` fails | ManimGL code; port to `Create`/`Tex` or run with `manimgl` |
| Slow 3D or particle scenes | Fewer mobjects, OpenGL renderer, lower `-ql` while iterating |

## High-value commands

| Command | Purpose |
|---|---|
| `manim render -pql f.py S` | Fast preview |
| `manim render -s f.py S` | Last frame PNG for layout |
| `manim render -n 3,6 f.py S` | Render only animations 3-6 |
| `manim render -qh -t --format mov f.py S` | Transparent overlay |
| `manim render -a f.py` | All scenes in file |
| `manim checkhealth` / `manim cache clear` | Diagnose install / reset cache |
| `manim cfg show` | Show effective config |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `uv run manim checkhealth` passes and `manim` is pinned in `pyproject.toml` plus `uv.lock`.
- Every shot renders from a clean checkout with `manim cache clear` then `-qh`, no warnings about
  missing fonts or TeX packages; `media/` is gitignored.
- Final files have the intended format, resolution, fps and (if needed) alpha; voiceover and
  slides builds run end to end.
