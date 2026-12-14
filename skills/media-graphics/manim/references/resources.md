# Manim: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Manim Community docs](https://docs.manim.community/en/stable/) — tutorials, reference manual, example gallery.
- [Installation with uv](https://docs.manim.community/en/stable/installation/uv.html) — current setup path and the TinyTeX package list.
- [Configuration guide](https://docs.manim.community/en/stable/guides/configuration.html) — flags, `manim.cfg`, precedence.
- [Changelogs](https://docs.manim.community/en/stable/changelog.html) — read the Breaking Changes section before upgrading.
- [Manim Community on GitHub](https://github.com/ManimCommunity/manim) — MIT; releases and issues.
- [ManimGL (3b1b/manim)](https://github.com/3b1b/manim) — MIT; the 3Blue1Brown fork, separate API.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Narration | [manim-voiceover](https://github.com/ManimCommunity/manim-voiceover) | MIT; TTS or recorded voice synced to animations ([docs](https://voiceover.manim.community/en/latest/)) |
| Presentations | [manim-slides](https://github.com/jeertmans/manim-slides) | MIT; present scenes as slides, export reveal.js HTML |
| Environments | [uv](https://docs.astral.sh/uv/) | Apache-2.0/MIT; recommended installer, lockfile |
| LaTeX | [TeX Live](https://tug.org/texlive/) / [MiKTeX](https://miktex.org/) | Free; needed only for `Tex`/`MathTex` |
| Typst text | [Typst](https://typst.app/) | Apache-2.0; `manim[typst]` extra bundles the compiler |
| Vector assets | Inkscape (`inkscape`) | GPL; plain SVG for `SVGMobject` |
| Edit and mix | FFmpeg, Kdenlive, DaVinci Resolve (free tier) | Stitch shots, add audio (`media-processing`) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for Manim (the best-known one has had no commits since May 2025); run `manim render` via shell and read the output files.

## Learning (books, courses, guides)
- [Manim Community quickstart](https://docs.manim.community/en/stable/tutorials/quickstart.html) — official first scenes.
- [Example gallery](https://docs.manim.community/en/stable/examples.html) — idiomatic patterns for updaters, plots, 3D, camera.
- [3Blue1Brown videos code](https://github.com/3b1b/videos) — real production scenes (ManimGL API).
- [Theorem of Beethoven Manim tutorials](https://www.youtube.com/@TheoremofBeethoven) — long-running video series (older versions; translate flags).

## Quick references and cheat sheets
- [Reference manual index](https://docs.manim.community/en/stable/reference.html) — every Mobject, Animation, rate function.
- [Rate functions](https://docs.manim.community/en/stable/reference/manim.utils.rate_functions.html) — curves plotted.

## Communities / where experts answer
- [Manim Community Discord](https://www.manim.community/discord/) — most active help channel.
- [GitHub Discussions](https://github.com/ManimCommunity/manim/discussions) — design questions and Q&A.
- [r/manim](https://www.reddit.com/r/manim/) — showcase and help.
