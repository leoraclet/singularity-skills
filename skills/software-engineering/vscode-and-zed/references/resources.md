# VS Code and Zed: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [VS Code docs](https://code.visualstudio.com/docs) — settings, profiles, debugging, tasks, remote, agents; [release notes](https://code.visualstudio.com/updates) for what changed each month.
- [VS Code variables reference](https://code.visualstudio.com/docs/reference/variables-reference) — `${workspaceFolder}`, `${input:...}` and friends for launch/tasks.
- [VS Code tasks](https://code.visualstudio.com/docs/debugtest/tasks) and [debugging configuration](https://code.visualstudio.com/docs/debugtest/debugging-configuration) — schema for tasks.json and launch.json.
- [VS Code MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) — `.mcp.json` vs `.vscode/mcp.json`, inputs, sandbox.
- [Workspace Trust](https://code.visualstudio.com/docs/editing/workspaces/workspace-trust) and [extension runtime security](https://code.visualstudio.com/docs/configure/extensions/extension-runtime-security).
- [Dev Container specification](https://containers.dev/) — `devcontainer.json` reference, shared by VS Code and Zed.
- [Zed docs](https://zed.dev/docs) — settings, key bindings, tasks, debugger, remote development, AI; [stable releases](https://zed.dev/releases/stable).
- [Zed worktree trust](https://zed.dev/docs/worktree-trust) and [Zed MCP](https://zed.dev/docs/ai/mcp).
- [Debug Adapter Protocol](https://microsoft.github.io/debug-adapter-protocol/) and [Language Server Protocol](https://microsoft.github.io/language-server-protocol/) — what both editors speak.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Editor | [VS Code](https://github.com/microsoft/vscode) | MIT source (Code - OSS); the Microsoft build is free under a proprietary license; [VSCodium](https://vscodium.com/) is the telemetry-free FOSS build (Open VSX, no MS remote extensions) |
| Editor | [Zed](https://github.com/zed-industries/zed) | GPL-3.0 editor (AGPL server, Apache-2.0 GPUI); free, paid AI plans |
| Embedded debug | [Cortex-Debug](https://github.com/Marus/cortex-debug) | MIT; OpenOCD, J-Link, ST-Link, pyOCD, SVD views, RTOS, SWO/RTT |
| C/C++ | [C/C++ extension](https://github.com/microsoft/vscode-cpptools) / [clangd extension](https://marketplace.visualstudio.com/items?itemName=llvm-vs-code-extensions.vscode-clangd) | proprietary-licensed binaries / Apache-2.0; pick one IntelliSense engine |
| Remote | [Remote Development pack](https://github.com/microsoft/vscode-remote-release) | proprietary, free; WSL, SSH, Dev Containers, Tunnels |
| Git | [GitLens](https://github.com/gitkraken/vscode-gitlens) | MIT core, some Pro features paid |
| Embedded projects | [PlatformIO IDE](https://github.com/platformio/platformio-vscode-ide) | Apache-2.0; stable, low activity; see `platformio` |
| Zed extensions | [zed-industries/extensions](https://github.com/zed-industries/extensions) | registry of published extensions; check an extension's own repo license |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Repo, PR, issue context for the in-editor agent | [github-mcp-server](https://github.com/github/github-mcp-server) | Official (GitHub), MIT; built into Copilot in VS Code; `--read-only` for review work |
| Symbol navigation for agents via language servers | [Serena](https://github.com/oraios/serena) | Community (Oraios), GPL-3.0-or-later (SolidLSP part MIT); runs LSPs headless |

No mature MCP server drives the VS Code or Zed UI itself as of Nov 2026; both editors are MCP clients, and agents act through their built-in tools and the terminal.

## Learning (books, courses, guides)
- [VS Code tips and tricks](https://code.visualstudio.com/docs/getstarted/tips-and-tricks) — the official power-user tour.
- [VS Code remote development tutorials](https://code.visualstudio.com/docs/remote/remote-overview) — WSL, SSH, containers end to end.
- [Zed blog](https://zed.dev/blog) — design posts on dev containers, the debugger, agents, ACP.

## Quick references and cheat sheets
- [VS Code keyboard shortcuts for Windows (PDF)](https://code.visualstudio.com/shortcuts/keyboard-shortcuts-windows.pdf) — also macOS and Linux versions.
- [Zed key bindings](https://zed.dev/docs/key-bindings) — contexts, `null` unbinding, base keymaps.
- [shortcuts.md](shortcuts.md) — the curated set for both editors.

## Communities / where experts answer
- [VS Code issues](https://github.com/microsoft/vscode/issues) and [Stack Overflow `visual-studio-code`](https://stackoverflow.com/questions/tagged/visual-studio-code).
- [Zed discussions](https://github.com/zed-industries/zed/discussions) — maintainers answer config and feature questions.
