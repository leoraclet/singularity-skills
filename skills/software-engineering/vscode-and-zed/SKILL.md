---
name: vscode-and-zed
description: Expert use of the VS Code and Zed editors — settings scopes and profiles, which .vscode/ and .zed/ files to commit (settings.json, extensions.json, launch.json, tasks.json, debug.json, mcp.json), debug configurations (Python, Node, C++, embedded), tasks and problem matchers, multi-root .code-workspace files, Remote WSL, SSH, Dev Containers and Tunnels, Copilot agents and MCP config, Zed agent panel, language server config, workspace trust and extension security, extension bisect and performance, and the code and zed CLIs. Use when setting up or debugging an editor workspace, writing launch.json or tasks.json, a debugger or language server misbehaves, VS Code is slow, choosing VS Code vs Zed, or configuring an AI agent or MCP server inside the editor. Mots-clés FR — éditeur de code, configuration de VS Code, Visual Studio Code, éditeur Zed, extensions, débogueur, launch.json, tâches, espace de travail, développement à distance, WSL, VS Code lent, serveur de langage, paramètres
license: MIT
---

# VS Code and Zed

Editor config is project infrastructure: commit what makes the repo build, debug and lint the
same for everyone; keep personal taste in user settings. Language and build rules live in the
language skills (`python-engineering`, `cpp-engineering`, `typescript-engineering`,
`embedded-c-firmware`); this skill is how to drive the editors.

## Version check

- Ask for or check the installed version: `code --version`, `zed --version` (or Help > About).
  Under WSL, `code` runs the Windows binary and may first install or update the VS Code Server
  in WSL; that is expected, not an error.
- Late Nov 2026: VS Code **1.148** (weekly stable releases), Zed **1.30.x** (weekly stable). Check
  current: [VS Code updates](https://code.visualstudio.com/updates),
  [Zed releases](https://zed.dev/releases/stable).
- Recent breaking points: VS Code's **Local** agent harness is deprecated (removal planned Feb
  2027) in favor of the Copilot harness, so `.vscode/mcp.json` is the legacy MCP location and the
  portable workspace-root `.mcp.json` (`mcpServers` key) is the new one. Zed removed agent
  checkpoints (1.27) and changed `file_finder.prefill_query_from_selection` to default `false`
  (1.30). Docs URLs move often: search the official site rather than trusting old links.

## Setup for professional use

**VS Code settings precedence** (later wins): Default, User, Remote (per host/WSL/container),
Workspace (`.vscode/settings.json` or the `.code-workspace` file), Workspace Folder (in
multi-root). Language blocks (`"[python]": {...}`) override within each scope. Machine-scoped
settings (paths to tools) never sync; set them per host.

- **Profiles** (Python, Embedded, Writing...) isolate extensions, settings, keybindings and
  snippets. One profile per stack keeps startup fast and avoids extension conflicts; associate a
  folder with a profile, or `code --profile "Embedded" .`.
- **Settings Sync** (Microsoft or GitHub account) syncs per profile; exclude host-specific keys
  with `settingsSync.ignoredSettings`. Zed has no built-in sync: keep `~/.config/zed/`
  (`%APPDATA%\Zed\` on Windows) in a dotfiles repo.
- **Zed** files: user `settings.json` and `keymap.json`; project `.zed/settings.json`,
  `.zed/tasks.json`, `.zed/debug.json`. Keymap entries are `{ "context": ..., "bindings": {...} }`.

**What to commit** (VS Code `.gitignore` pattern below; for Zed commit all three `.zed/` files):

| File | Commit? | Contents |
|---|---|---|
| `.vscode/settings.json` | Yes, project-only keys | formatter, `files.exclude`, `search.exclude`, rulers, test framework, `files.associations`. No themes, fonts, absolute paths |
| `.vscode/extensions.json` | Yes | `recommendations` and `unwantedRecommendations` by extension ID |
| `.vscode/launch.json`, `tasks.json` | Yes | use `${workspaceFolder}`, never absolute paths or secrets |
| `.vscode/mcp.json` / `.mcp.json` | Yes if no secrets | secrets via `inputs` (`${input:id}`) or env, never literal tokens |
| `*.code-workspace` | Team choice | multi-root layouts (firmware + host tool + docs) |
| `.devcontainer/` | Yes | `devcontainer.json`, Dockerfile |

```gitignore
.vscode/*
!.vscode/settings.json
!.vscode/extensions.json
!.vscode/launch.json
!.vscode/tasks.json
!.vscode/mcp.json
```

## Core workflow: make a repo editor-ready

1. Open the folder (not single files). In WSL, keep the repo on the Linux filesystem (`~/src`),
   never `/mnt/c`: file watching, git and language servers are many times slower across the 9P
   boundary.
2. Workspace trust: open unknown repos in **Restricted Mode** (VS Code) or keep Zed's worktree
   untrusted until you have read `.vscode/`, `.zed/`, `.devcontainer/` and any MCP config.
   Tasks, debug configs, MCP servers and some extensions execute code from the repo.
3. Language server first: confirm one server per language is active (VS Code: Output panel,
   pick the server; Zed: `dev: open language server logs`). In Zed pick servers explicitly:
   `"languages": { "Python": { "language_servers": ["basedpyright", "!pylsp", "..."] } }`
   (`!` disables, `"..."` keeps the rest). C/C++ needs `compile_commands.json` for clangd.
4. Build task wired to the problem matcher, so errors land in Problems and are clickable.
5. Debug config that builds first (`preLaunchTask` in VS Code, `build` in Zed `debug.json`).
6. Commit the shared files; put recommended extensions in `extensions.json`.
7. Check: fresh clone, open, accept recommendations, run the default build task and start
   debugging without editing anything.

## Debug configurations (VS Code `launch.json`)

Read [references/launch-recipes.md](references/launch-recipes.md) when writing a Python, Node,
C++ (cppdbg, CodeLLDB, MSVC) or embedded (cortex-debug with OpenOCD, J-Link, ST-Link, pyOCD)
config, or a matching task with a background problem matcher. Rules that matter:

- `preLaunchTask` with a watch task hangs forever unless the task has `isBackground: true` and a
  problem matcher with `background.beginsPattern`/`endsPattern`.
- Embedded: point `executable` at the ELF with debug info (not .bin/.hex), add `svdFile` for
  peripheral registers, and set `runToEntryPoint: "main"`. For PlatformIO projects use the
  PlatformIO IDE's generated config (`platformio`).
- Zed's debugger (DAP) reads `.zed/debug.json` and falls back to `.vscode/launch.json`.
  Built-in adapters: C, C++, Go, JavaScript/TypeScript, PHP, Python, Rust; Java, Ruby, Swift via
  extensions. No cortex-debug equivalent with SVD views: use VS Code for embedded debugging.

## Tasks

- VS Code: `"group": { "kind": "build", "isDefault": true }` makes Ctrl+Shift+B run it;
  `dependsOn` + `dependsOrder: "sequence"` chains steps. Built-in matchers: `$gcc`, `$tsc`,
  `$eslint-stylish`, `$msCompile`; write a custom `pattern` regex for others (avr-gcc, KiCad
  ERC/DRC output, LaTeX logs).
- Zed: `.zed/tasks.json` entries (`label`, `command`, `args`, `cwd`, `env`, `reveal`,
  `use_new_terminal`) with `$ZED_FILE`, `$ZED_WORKTREE_ROOT`, `$ZED_SYMBOL`... Zed also imports
  `.vscode/tasks.json`. Bind one: `"alt-g": ["task::Spawn", { "task_name": "flash" }]`.
  `task::Rerun` repeats the last one.

## Remote development

| Need | VS Code | Zed |
|---|---|---|
| Linux toolchain on Windows | Remote - WSL: `code .` from the WSL shell | `zed --wsl user@Distro path`, or `projects: open wsl` |
| Server or lab PC | Remote - SSH (reads `~/.ssh/config`) | `zed ssh://user@host/path`; saved in `ssh_connections` |
| Reproducible toolchain | Dev Containers (`.devcontainer/devcontainer.json`) | Dev containers supported (no `forwardPorts` yet; check current) |
| Machine behind NAT, browser access | `code tunnel` (GitHub/Microsoft login) | none |

Extensions are split: UI extensions run locally, workspace extensions (language servers,
debuggers) must be installed **in** the remote ("Install in WSL/SSH"). List defaults in
`remote.SSH.defaultExtensions` or the container's `customizations.vscode.extensions`. USB
debug probes in WSL need `usbipd-win` to attach the device; in containers, pass the device.
Zed needs its headless server on the host (`~/.zed_server`); offline hosts: set
`"upload_binary_over_ssh": true`.

## AI agents and MCP inside the editor

- **VS Code**: Chat view and Agents window run a harness (Copilot, Claude or Codex). Project
  instructions: `AGENTS.md` or `.github/copilot-instructions.md`; scoped rules:
  `.github/instructions/*.instructions.md` with `applyTo` globs; prompt files
  `.github/prompts/*.prompt.md`; custom agents `.github/agents/*.agent.md`.
- VS Code MCP: workspace-root `.mcp.json` with `mcpServers` (portable, read by Copilot CLI too)
  or legacy `.vscode/mcp.json` with `servers`, optional `inputs` (`promptString`,
  `password: true`) and per-server `sandboxEnabled` + `sandbox` (filesystem, network allow
  lists; macOS/Linux only). Inputs are not supported in `.mcp.json`.
- **Zed**: agent panel runs the Zed Agent or external agents over ACP (Claude, Codex, Gemini
  CLI and more from `zed: acp registry`; custom ones in `agent_servers`). MCP servers go in
  `context_servers` (`command`/`args`/`env`, or `url` + `headers`; OAuth if no header). Tool
  approval: `agent.tool_permissions.default` (`confirm` default), per-tool keys like
  `mcp:github:create_issue`. Instructions: first match of `.rules`, `.cursorrules`, ...,
  `AGENTS.md`, `CLAUDE.md`; personal `~/.config/zed/AGENTS.md`.
- Both: keep MCP servers least-privilege and vetted (`mcp-servers`); never auto-approve shell or
  write tools in untrusted repos.

## Extension security and performance

- Install only from verified publishers (blue check = domain proven) with a public repo; an
  extension runs with your full user rights. The Marketplace signs packages and remote-uninstalls
  known-malicious ones, but typosquats get through: check the exact ID. Enterprises pin with the
  `extensions.allowed` policy (see the enterprise docs).
- Zed extensions are WASM (Rust, `wasm32-wasip2`) and sandboxed, but the language servers and
  binaries they download are not.
- VS Code slow: `Developer: Show Running Extensions` (activation times),
  `Developer: Startup Performance`, then **`Help: Start Extension Bisect`** to find the culprit
  by halving. Exclude build trees in `files.watcherExclude` and `search.exclude`. Test clean with
  `code --disable-extensions` or a temporary profile.
- Zed slow: exclude big generated trees with `file_scan_exclusions`, check
  `zed: open log`, and disable unused language servers per language.

## Automation: the CLIs

```bash
code -g src/main.c:120:5           # open at line:col; -r reuse window, -n new window, --add folder
code -d a.txt b.txt                # diff;  code -m ours theirs base result  (3-way merge)
code --list-extensions --show-versions > exts.txt    # snapshot a profile's extensions
code --install-extension publisher.name@1.2.3       # pin an exact extension version
code --profile "Embedded" .        # open with a profile
code tunnel                        # expose this machine to vscode.dev / a remote VS Code
git config --global core.editor "code --wait"        # or "zed --wait"
zed -w file ; zed -n . ; zed --diff old new         # zed CLI: wait, new window, diff
zed ssh://user@host/~/proj ; zed --wsl user@Ubuntu ~/proj ; zed --dev-container .
```

Git tooling inside both editors (GitLens, Zed git panel, difftools): see
`git-advanced` and its references/git-tooling.md.

## Which editor when

| Situation | Pick | Why |
|---|---|---|
| Embedded debugging (SVD, RTOS views, probes), PlatformIO | VS Code | cortex-debug, PlatformIO IDE, vendor extensions |
| Jupyter notebooks, data science | VS Code | mature notebook UI |
| Dev Containers, Tunnels, niche language extensions | VS Code | largest ecosystem |
| Large Rust/Go/TS codebases, fast editing, low RAM | Zed | native GPU UI, fast startup and search |
| Pair programming with voice and shared cursors | Zed | channels and shared projects built in |
| Running an external CLI agent (Claude Code, Codex) in the editor | Either | Zed via ACP; VS Code via harnesses or the terminal |
| LaTeX | VS Code (LaTeX Workshop) | see `latex` |

## Traps and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Breakpoints grey/unbound | Build without debug info or path mismatch | `-g`/Debug build; `sourceFileMap` (cppdbg) or `pathMappings` (Python remote) |
| Language server shows phantom errors (C/C++) | No or stale `compile_commands.json`; two servers (cpptools + clangd) | Export compile DB; disable cpptools IntelliSense when using clangd |
| Debug never starts after build | Background `preLaunchTask` without background matcher | Add `isBackground` + begin/end patterns |
| Extension "works locally, not in WSL" | Installed on Windows side only | Install in WSL; check the Remote indicator |
| Everything slow in WSL | Repo on `/mnt/c` | Move to `~/` in WSL |
| Wrong Python interpreter | Interpreter chosen per workspace | `Python: Select Interpreter`; commit `python.defaultInterpreterPath` as a relative venv path |
| Format on save fights teammates | Different formatters | Commit `editor.defaultFormatter` per language plus the tool's config file |
| Zed ignores `.zed/settings.json` | Worktree in Restricted Mode | Trust it via the title bar icon after review |
| MCP server token leaked in git | Literal secret in `mcp.json` | Rotate; use `inputs` or env vars |

## High-value shortcuts

Full tables for both editors (Windows/Linux, macOS mapping, multi-cursor, refactors, Zed vim
mode): read [references/shortcuts.md](references/shortcuts.md) when tuning keybindings.
Top five in both: command palette `Ctrl+Shift+P`, file `Ctrl+P`, symbol in project `Ctrl+T`,
select next match `Ctrl+D`, rename `F2`.

## Platform notes

- Windows + WSL2: install both editors on Windows; open Linux repos through the WSL remote. Line
  endings: set `files.eol: "\n"` per repo and `.gitattributes` (see `git-advanced`).
- macOS replaces Ctrl with Cmd in almost every binding. Linux Zed needs Vulkan; Windows Zed
  uses DirectX 11 (old GPUs or RDP sessions may render slowly).

Devcontainer and Nix environment design: see `build-systems`; WSL2 setup: see `windows-powershell`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- A fresh clone opens with no manual setup: recommended extensions prompt, default build task
  runs and populates Problems, F5 builds and stops at a breakpoint.
- Committed editor files contain no absolute paths, personal settings or secrets
  (`git grep -nE '(/home/|C:\\\\|token|apikey)' .vscode .zed` finds nothing unexpected).
- The language server is the intended one and shows no false errors on a known-good file.
- Unknown repos were opened in Restricted Mode until their tasks, debug and MCP configs were read.
