---
name: desktop-gui-development
description: Building, packaging, and shipping desktop GUI apps for Windows, macOS, and Linux — choosing a stack (Qt/QML, Tauri, Electron, Avalonia, WinUI 3, SwiftUI/AppKit, GTK4/libadwaita, Flutter desktop, Compose Multiplatform, egui, Slint, Dear ImGui for internal tools), UI/backend separation and IPC, installers and package formats (MSIX, MSI/WiX, DMG/pkg with notarization, AppImage, Flatpak, Snap), code signing, auto-update, HiDPI scaling, accessibility, native look and platform conventions. Use when starting a desktop app, picking a GUI framework, fixing blurry scaling or SmartScreen/Gatekeeper warnings, setting up installers, signing, notarization or auto-update, or porting a desktop app to another OS. Mots-clés FR — application de bureau, interface graphique, IHM, logiciel multiplateforme, installateur, signature de code, mise à jour automatique, notarisation, packaging, choix d'un framework, écran haute résolution, portage Windows macOS Linux
license: MIT
---

# Desktop GUI Development

Language idioms: `cpp-engineering` (Qt, ImGui), `rust-engineering` (Tauri, egui, Slint),
`csharp-dotnet` (Avalonia, WinUI, MAUI), `swift-engineering` (SwiftUI/AppKit),
`typescript-engineering` / `frontend-engineering` (Electron/Tauri web UI), `python-engineering`
(PySide6). UX: `ux-ui-design`. Release process: `release-and-dependencies`, `ci-cd-pipelines`.

## 1. Choose the stack

| Situation | Default | Watch out |
|---|---|---|
| Cross-platform, native performance, complex UI, long life | **Qt 6** (Widgets for dense desktop UIs, QML for fluid ones); PySide6 for Python | LGPLv3 needs dynamic linking and relinkability, or buy commercial; use the current LTS |
| Web team, small download, Rust backend | **Tauri 2** | System webview differs per OS (WebView2, WKWebView, WebKitGTK): test all three |
| Web team, identical rendering everywhere, rich ecosystem | **Electron** | ~100+ MB installs, RAM; keep Electron within its supported majors (new major ~every 8 weeks) |
| .NET, cross-platform including Linux | **Avalonia** | MIT; XAML; WPF-like |
| Windows only, modern Fluent UI | **WinUI 3 / Windows App SDK** (WPF still fine for existing apps) | Windows-only |
| macOS only | **SwiftUI**, AppKit where SwiftUI lacks control | Mac App Store sandbox limits |
| Linux/GNOME first | **GTK4 + libadwaita** (Rust gtk-rs, Python PyGObject, C, Vala) | Looks foreign on Windows/macOS |
| Already have a Flutter or KMP mobile app | **Flutter desktop** / **Compose Multiplatform** | Desktop plugins thinner than mobile |
| Rust, simple tool UI | **egui** (immediate mode) or **Slint** (declarative, also embedded) | Slint: GPLv3, royalty-free, or commercial license; check terms |
| Internal dev/debug tool, game editor overlay | **Dear ImGui** | Not for end-user apps: weak accessibility and native feel |

Rules: if the team already knows the web, Tauri first, Electron when a Node backend or
consistent Chromium matters. Choose a native toolkit when accessibility, low memory, or
platform integration (menus, file dialogs, drag-drop, tray) matter most.

## 2. Architecture: separate the UI from the core

- Core logic (domain, file formats, network, DB) in a UI-free library with its own tests; the
  GUI is a thin shell. Lets you add a CLI, swap toolkits, and test headless.
- Never block the UI thread: file I/O, network, and heavy compute on workers; marshal results
  back (Qt signals/slots queued connections, `Dispatcher`, `@MainActor`, `glib::spawn_future_local`).
- Electron: `contextIsolation: true`, `sandbox: true`, `nodeIntegration: false`, expose a
  minimal typed API via `contextBridge` in preload; validate every IPC message in main; set a
  strict CSP; never load remote content with privileges. Tauri: allow only needed commands via
  capabilities/permissions; scope filesystem and shell plugins.
- Settings in the platform location (`%APPDATA%`, `~/Library/Application Support`,
  `$XDG_CONFIG_HOME`); caches in the cache dir; never next to the executable.
- Single-instance + file-association/URL-scheme handling forwarded to the running instance.

## 3. Platform conventions (native look)

- Menus: macOS global menu bar with App menu (About, Settings `Cmd+,`, Quit `Cmd+Q`);
  Windows/Linux in-window menu or header bar. Shortcuts `Cmd` on macOS, `Ctrl` elsewhere.
- Dialog button order differs (macOS/GNOME: affirmative right; Windows: OK then Cancel); use
  the toolkit's standard dialog boxes rather than custom ones.
- Use native file pickers (Linux: XDG Desktop Portal, required inside Flatpak).
- Follow system dark mode and accent colour; restore window size/position per monitor.

## 4. HiDPI and rendering

- Declare per-monitor DPI awareness v2 on Windows (app manifest; most modern toolkits do it);
  test at 100%, 150%, 200%, and with two monitors at different scales, moving windows between them.
- Layout in logical units, never raw pixels; ship vector icons or @1x/@2x/@3x rasters.
- Linux: Wayland is the default session on major distros: test native Wayland, fractional
  scaling, and XWayland fallback. Electron/Chromium: `--ozone-platform-hint=auto` where needed.

## 5. Accessibility

- Every control exposes name, role, state to the platform API (UI Automation, NSAccessibility,
  AT-SPI). Qt, WinUI, Avalonia, GTK, SwiftUI do this for standard widgets; custom-drawn
  widgets need explicit implementation; egui/Slint via AccessKit (check coverage); ImGui none.
- Full keyboard operation with visible focus and logical tab order; respect system text scale,
  high contrast, reduced motion. Test with Narrator/NVDA, VoiceOver, Orca. See `web-accessibility`
  for WCAG criteria (apply to desktop by analogy; EN 301 549 in EU procurement).

## 6. Packaging, signing, notarization

Open [references/packaging-signing.md](references/packaging-signing.md) when building
installers, setting up signing, or diagnosing SmartScreen/Gatekeeper warnings. Summary:

| OS | Format default | Signing |
|---|---|---|
| Windows | MSIX (Store or sideload) or MSI (WiX) / NSIS / Inno Setup EXE | Authenticode via Azure Artifact Signing (eligible orgs and US/CA individuals) or an OV/EV cert in an HSM/cloud key; Store signs Store MSIX for you |
| macOS | DMG (or pkg) with Developer ID signature, hardened runtime, **notarized and stapled** | Developer ID Application cert; `xcrun notarytool` |
| Linux | Flatpak on Flathub (sandboxed, portals); AppImage for portable; Snap for Ubuntu; distro .deb/.rpm when users expect them | Flathub signs; GPG for repos and AppImage |

Unsigned or unnotarized builds are blocked or scary-warned on Windows and macOS: budget for
signing from the first public build.

## 7. Auto-update

- Use the framework's updater: Sparkle 2 (macOS, EdDSA-signed appcast), electron-updater or
  Squirrel, Tauri updater plugin (signature mandatory), Velopack (cross-platform, delta updates),
  MSIX App Installer / Store, Flatpak/Snap/distros update themselves (don't self-update there).
- Updates are signed and verified before install; served over HTTPS; versioned with a channel
  (stable/beta); staged rollout by percentage if the updater supports it.
- Never overwrite a running binary in place; let the updater swap on restart. Keep a way to
  skip a bad version and to force a minimum version for security fixes.

## Traps

| Trap | Fix |
|---|---|
| Electron app with `nodeIntegration` in a renderer loading remote content | Context isolation, sandbox, preload bridge |
| Blurry UI on Windows at 150% | Per-monitor v2 DPI awareness in manifest |
| macOS "app is damaged / can't be opened" | Sign with hardened runtime, notarize, staple; don't zip-strip extended attributes |
| SmartScreen warning even with an EV cert | Reputation builds per file/cert over time; EV no longer bypasses it; Store distribution avoids it |
| Qt app statically linked under LGPL | Dynamic linking (or provide relinkable objects), or commercial license |
| Flatpak can't open files | Use portals (FileChooser) instead of raw paths; minimal `--filesystem` permissions |
| Settings lost on update | Store in user config dir, migrate by schema version |
| UI freezes on large file open | Move I/O to a worker with progress and cancel |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- Stack choice recorded with license implications checked (Qt LGPL, Slint, commercial SDKs).
- Core logic tested without the GUI; no blocking work on the UI thread.
- Installers for each target OS are built by CI, signed, and on macOS notarized and stapled;
  a fresh VM installs and launches each without security warnings beyond expected reputation.
- Auto-update verified end to end from the previous release to the new one.
- Tested at 100/150/200% scaling, light/dark, keyboard-only, and with one screen reader per OS.
