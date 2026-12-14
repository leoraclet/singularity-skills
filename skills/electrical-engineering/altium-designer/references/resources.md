# Altium Designer: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Altium Designer documentation](https://www.altium.com/documentation/altium-designer) — current-version user manual (paid product, free docs).
- [Release notes](https://www.altium.com/documentation/altium-designer/release-notes-for-altium-designer) and [New in Altium Designer](https://www.altium.com/documentation/altium-designer/new) — monthly builds, open-beta flags.
- [System requirements](https://www.altium.com/documentation/altium-designer/system-requirements) — Windows 11, GPU, RAM.
- [PCB query functions](https://www.altium.com/documentation/altium-designer/pcb/query-functions) and [Query Language Reference](https://altium.com/documentation/altium-designer/query-language-reference-ad) — keyword pages by category.
- [Constraint Manager](https://www.altium.com/documentation/altium-designer/constraint-manager) — rules front-end for newer projects.
- [Defining the layer stack](https://www.altium.com/documentation/altium-designer/defining-the-layer-stack-ad) and [managing xSignals](https://www.altium.com/documentation/altium-designer/pcb/high-speed-design/xsignals/managing).
- [Design variants](https://www.altium.com/documentation/altium-designer/design-variants), [Draftsman](https://www.altium.com/documentation/altium-designer/draftsman), [ActiveBOM](https://www.altium.com/documentation/altium-designer/activebom).
- [Preparing for manufacture](https://www.altium.com/documentation/altium-designer/preparing-for-manufacture) and [Project Releaser](https://www.altium.com/documentation/altium-designer/design-project-release) — OutJobs and releases.
- [Scripting](https://www.altium.com/documentation/altium-designer/scripting): [setup](https://www.altium.com/documentation/altium-designer/scripting/overview-setup), [running scripts](https://www.altium.com/documentation/altium-designer/scripting/running-scripts), [examples reference](https://www.altium.com/documentation/altium-designer/scripting/examples-reference).
- [Importing from KiCad](https://www.altium.com/documentation/altium-designer/kicad-import) and [interfacing to other tools](https://www.altium.com/documentation/altium-designer/design-tools-interfacing).
- [Altium Develop](https://www.altium.com/develop) and [subscription plans](https://www.altium.com/altium-designer/subscription) — tiers and pricing (paid).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Schematic + layout | Altium Designer (paid) | Industry standard; Windows only |
| Data management, review | Altium 365 (paid; included with Develop) | Workspaces, managed components, web review |
| Data API | [Nexar API](https://nexar.com/api) / [Altium Developer Center](https://developer.altium.com/) | GraphQL for Altium 365 and Octopart data; free tier, check limits |
| Script collection | [scripts-libraries](https://github.com/Altium-Designer-addons/scripts-libraries) | Community; no license declared; last push 2025-08, many scripts target older builds |
| FOSS alternative | [KiCad](https://www.kicad.org/download/) | GPL-3.0; imports Altium projects and libraries (`kicad`) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Edit .SchLib/.PcbLib files without Altium running | [altium-designer-mcp](https://github.com/embedded-society/altium-designer-mcp) | Community, GPL-3.0; Rust; file I/O on libraries, back up first |
| Drive a running Altium via scripting bridge | [altium-mcp](https://github.com/coffeenmusic/altium-mcp) | Community, MIT; needs Altium open (Windows) |
| Live editor control (Altium, KiCad, EasyEDA Pro) | [eda-agent](https://github.com/salitronic/eda-agent) | Community, Apache-2.0; experimental, can crash the DelphiScript engine |

Altium's developer portal lists an official MCP server as "coming soon" (Nov 2026); none is mature.

## Learning (books, courses, guides)
- [Altium training](https://www.altium.com/training) — official courses and certification (paid and free modules).
- [Altium Academy (YouTube)](https://www.youtube.com/@AltiumAcademy) — feature walkthroughs and design talks.
- [Altium resources](https://resources.altium.com/) — articles, e.g. [OutJob vs Project Release](https://resources.altium.com/p/altium-outjob-files-vs-project-release-whats-difference), [moving from KiCad](https://resources.altium.com/p/moving-altium-designer-kicad).
- [Robert Feranec (YouTube)](https://www.youtube.com/@RobertFeranec) — high-speed layout in Altium with expert guests.

## Quick references and cheat sheets
- In-app: `View > Toolbars > Customize` lists every command with its shortcut; `Shift+F1` during a command shows its keys.
- [InxSignalClass keyword page](https://altium.com/documentation/altium-designer/query-lang-pcbfunctions-membershipchecks-inxsignalclassinxsignalclass-ad) — pattern for all membership-check keyword pages.

## Communities / where experts answer
- [Altium forum](https://forum.live.altium.com/) — official community, staff replies.
- r/Altium on Reddit — practical tips (Reddit blocks automated link checks).
- [EEVblog forum](https://www.eevblog.com/forum/) — tool comparisons and migration experiences.
