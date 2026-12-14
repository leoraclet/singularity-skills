# Windows and PowerShell: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [PowerShell documentation](https://learn.microsoft.com/en-us/powershell/) — language reference, about_ topics.
- [PowerShell support lifecycle](https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-support-lifecycle) — LTS and stable end-of-support dates.
- [Approved verbs](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands) — the `Get-Verb` list with meanings.
- [PSResourceGet docs](https://learn.microsoft.com/en-us/powershell/gallery/powershellget/overview) — replacement for PowerShellGet v2.
- [about_Execution_Policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies) — what it does and does not protect.
- [WSL docs](https://learn.microsoft.com/en-us/windows/wsl/) — incl. [wsl.conf and .wslconfig](https://learn.microsoft.com/en-us/windows/wsl/wsl-config) and [networking modes](https://learn.microsoft.com/en-us/windows/wsl/networking).
- [WinGet docs](https://learn.microsoft.com/en-us/windows/package-manager/winget/) — commands and `winget configure`.
- [Windows Terminal docs](https://learn.microsoft.com/en-us/windows/terminal/) — settings.json schema.
- [PowerShell 2.0 removal (KB 5065506)](https://support.microsoft.com/help/5065506) — affected Windows versions.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Shell | [PowerShell 7](https://github.com/PowerShell/PowerShell) | MIT; 7.6 LTS, 7.7 stable (Nov 2026) |
| Module install/publish | [PSResourceGet](https://github.com/PowerShell/PSResourceGet) | MIT; ships with PowerShell 7.4+ |
| Lint and format | [PSScriptAnalyzer](https://github.com/PowerShell/PSScriptAnalyzer) | MIT; CI gate |
| Tests | [Pester](https://github.com/pester/Pester) | Apache-2.0; 6.x current |
| Packages | [winget-cli](https://github.com/microsoft/winget-cli) / [Scoop](https://github.com/ScoopInstaller/Scoop) / [Chocolatey](https://chocolatey.org/) | MIT / Unlicense+MIT / Apache-2.0 (business edition paid) |
| WSL | [microsoft/WSL](https://github.com/microsoft/WSL) | MIT; open source since 2025 |
| USB into WSL | [usbipd-win](https://github.com/dorssel/usbipd-win) | GPL-3.0 |
| Terminal | [Windows Terminal](https://github.com/microsoft/terminal) | MIT |
| Editor | [VS Code PowerShell extension](https://github.com/PowerShell/vscode-powershell) | MIT; debugger, analyzer integration |
| Prompt | [Oh My Posh](https://ohmyposh.dev/) / [Starship](https://starship.rs/) | MIT / ISC |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature, vendor-maintained MCP server as of Nov 2026 for PowerShell or WSL administration; run `pwsh -NoProfile -Command ...` and `wsl.exe` via shell, with `-WhatIf` for state changes.

## Learning (books, courses, guides)
- [PowerShell Practice and Style Guide](https://poshcode.gitbook.io/powershell-practice-and-style) — community conventions.
- [Learn PowerShell in a Month of Lunches](https://www.manning.com/books/learn-powershell-in-a-month-of-lunches) (paid) — standard beginner book.
- [Pester docs](https://pester.dev/docs/quick-start) — quick start and migration notes.

## Quick references
- [about_CommonParameters](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters) — `-WhatIf`, `-ErrorAction`, `-Verbose`.
- [usbipd-win WSL guide](https://learn.microsoft.com/en-us/windows/wsl/connect-usb) — bind and attach steps.

## Communities / where experts answer
- [r/PowerShell](https://www.reddit.com/r/PowerShell/) — scripting help.
- [PowerShell Discord / community](https://learn.microsoft.com/en-us/powershell/scripting/community/community-support) — official community support list.
- [WSL GitHub issues](https://github.com/microsoft/WSL/issues) — bugs and known networking issues.
