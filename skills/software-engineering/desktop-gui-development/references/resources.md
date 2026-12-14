# Desktop GUI Development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Qt 6 documentation](https://doc.qt.io/qt-6/) and [Qt licensing (LGPL obligations)](https://www.qt.io/licensing/open-source-lgpl-obligations).
- [Tauri 2](https://v2.tauri.app/) — guides, security capabilities, distribution, updater.
- [Electron security checklist](https://www.electronjs.org/docs/latest/tutorial/security) and [release timelines](https://www.electronjs.org/docs/latest/tutorial/electron-timelines).
- [Avalonia docs](https://docs.avaloniaui.net/), [Windows App SDK / WinUI 3](https://learn.microsoft.com/windows/apps/windows-app-sdk/).
- [GNOME Human Interface Guidelines](https://developer.gnome.org/hig/) and [libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/).
- [Apple HIG for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos) and [Notarizing macOS software](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution).
- [MSIX documentation](https://learn.microsoft.com/windows/msix/) and [High DPI desktop apps on Windows](https://learn.microsoft.com/windows/win32/hidpi/high-dpi-desktop-application-development-on-windows).
- [Azure Artifact Signing](https://learn.microsoft.com/azure/artifact-signing/overview) — eligibility and setup.
- [Flathub requirements](https://docs.flathub.org/docs/for-app-authors/requirements) and [XDG Desktop Portal](https://flatpak.github.io/xdg-desktop-portal/).
- [CA/Browser Forum Code Signing Baseline Requirements](https://cabforum.org/working-groups/code-signing/requirements/) — key storage in HSMs, 460-day maximum validity since March 2026 (ballot CSC-31).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Web-UI desktop shell | [Tauri](https://github.com/tauri-apps/tauri), [Electron](https://github.com/electron/electron) | MIT/Apache-2.0; MIT |
| Electron packaging | [Electron Forge](https://github.com/electron/forge), [electron-builder](https://github.com/electron-userland/electron-builder) | MIT |
| .NET cross-platform UI | [Avalonia](https://github.com/AvaloniaUI/Avalonia) | MIT |
| Rust GUI | [egui](https://github.com/emilk/egui), [Slint](https://github.com/slint-ui/slint) | MIT/Apache-2.0; GPLv3 / royalty-free / commercial |
| Immediate-mode tool UI | [Dear ImGui](https://github.com/ocornut/imgui) | MIT |
| Accessibility for custom UIs | [AccessKit](https://github.com/AccessKit/accesskit) | Permissive (see repo LICENSE) |
| Windows installers | [WiX Toolset](https://github.com/wixtoolset/wix), [NSIS](https://nsis.sourceforge.io/), [Inno Setup](https://jrsoftware.org/isinfo.php) | MS-RL / zlib / free |
| Cross-platform installer + updater | [Velopack](https://github.com/velopack/velopack) | MIT; delta updates |
| macOS updater | [Sparkle](https://github.com/sparkle-project/Sparkle) | MIT; EdDSA-signed appcasts |
| AppImage builder | [appimagetool](https://github.com/AppImage/appimagetool) | MIT |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

None mature and widely adopted for driving native desktop GUIs at the time of writing; for
Electron/Tauri web UIs use [Playwright MCP](https://github.com/microsoft/playwright-mcp)
(Official Microsoft, Apache-2.0) against the dev server, and the CLI tools above for packaging.

## Learning (books, courses, guides)
- [Qt for Python (PySide6) tutorials](https://doc.qt.io/qtforpython-6/tutorials/index.html).
- [Tauri security model](https://v2.tauri.app/security/) — capabilities, permissions, scopes.

## Quick references and cheat sheets
- [XDG Base Directory spec](https://specifications.freedesktop.org/basedir-spec/latest/) — where Linux apps store files.
- [codesign and notarization troubleshooting](https://developer.apple.com/documentation/security/resolving-common-notarization-issues).

## Communities
- [Qt Forum](https://forum.qt.io/), [Tauri Discord via site](https://tauri.app/), [GNOME Discourse](https://discourse.gnome.org/).
