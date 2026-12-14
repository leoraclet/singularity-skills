---
name: windows-powershell
description: Windows administration and PowerShell scripting — PowerShell 7 vs Windows PowerShell 5.1, advanced functions with approved verbs, CmdletBinding, ShouldProcess and -WhatIf, error handling, modules and PSResourceGet, PSScriptAnalyzer, Pester, remoting over WinRM or SSH, package managers (winget, Chocolatey, Scoop), WSL2 administration, registry, services, Task Scheduler, and execution policy. Use when writing or reviewing a .ps1/.psm1/.psd1 file, automating Windows setup, a script works in one PowerShell edition but not the other, installing software with winget, configuring or debugging WSL2 networking, memory, disk, or USB passthrough, or scheduling a Windows task. Mots-clés FR — script PowerShell, administration Windows, automatisation, tâche planifiée, installation de logiciels, WSL2, sous-système Linux, registre Windows, politique d'exécution, accès à distance, gestion de parc, déploiement de postes, tests Pester
license: MIT
---

# Windows and PowerShell

Bash/POSIX scripting: `shell-scripting`. Windows security baselines (LAPS, BitLocker, ASR,
Defender): `system-hardening`. .NET code: `csharp-dotnet`. Editors: `vscode-and-zed`.
Linux inside WSL: `linux-troubleshooting`. Dev environments: `build-systems`.

## Editions

| | Windows PowerShell 5.1 | PowerShell 7 |
|---|---|---|
| Binary | `powershell.exe`, built in, frozen (security fixes only) | `pwsh.exe`, install separately (winget `Microsoft.PowerShell`) |
| Runtime | .NET Framework 4.x | .NET (7.6 LTS on .NET 10, supported to Nov 2028; 7.4 and 7.5 ended Nov 2026; check current) |
| Use for | Legacy modules that need it, default for unmanaged machines | Everything new; cross-platform |

- Target PowerShell 7 for new scripts; if a script must also run on 5.1, test both and avoid
  7-only syntax (`??`, `?.`, ternary, `&&`/`||`, `ForEach-Object -Parallel`, `-AsHashtable`
  defaults). Declare `#Requires -Version 7.4` (or 5.1) at the top.
- Encoding: 5.1 reads BOM-less scripts as ANSI and `Out-File` writes UTF-16LE by default;
  7 uses UTF-8 without BOM. Save scripts that must run on 5.1 with non-ASCII characters as
  UTF-8 **with BOM**; pass `-Encoding utf8` explicitly when writing files.
- Windows PowerShell 2.0 is removed from current Windows 11 and Server 2025; scripts calling
  `powershell -Version 2` fail.
- Modules that only work in 5.1: `Import-Module X -UseWindowsPowerShell` (implicit remoting
  shim) from 7, or run them in `powershell.exe`.

## Script standards

```powershell
function Remove-StaleLog {
    [CmdletBinding(SupportsShouldProcess, ConfirmImpact = 'Medium')]
    [OutputType([System.IO.FileInfo])]
    param(
        [Parameter(Mandatory, ValueFromPipelineByPropertyName)]
        [ValidateScript({ Test-Path $_ -PathType Container })]
        [string] $Path,
        [ValidateRange(1, 3650)] [int] $Days = 30
    )
    process {
        $cutoff = (Get-Date).AddDays(-$Days)
        Get-ChildItem -LiteralPath $Path -File -Filter *.log |
            Where-Object LastWriteTime -lt $cutoff |
            ForEach-Object {
                if ($PSCmdlet.ShouldProcess($_.FullName, 'Delete')) {
                    Remove-Item -LiteralPath $_.FullName -ErrorAction Stop
                    $_
                }
            }
    }
}
```

- **Verb-Noun with approved verbs** (`Get-Verb`), singular nouns, PascalCase. Unapproved verbs
  warn on import.
- `[CmdletBinding()]` on everything; `SupportsShouldProcess` on anything that changes state,
  so `-WhatIf` and `-Confirm` work; pass them down by calling cmdlets inside
  `ShouldProcess` blocks.
- **Output objects, not text.** Never `Write-Host` for data (it bypasses the pipeline); use
  `Write-Output`/implicit output for data, `Write-Verbose`/`Write-Information` for messages,
  `Write-Warning`, `Write-Error`. Use `[pscustomobject]@{...}` for results.
- Unwanted output pollutes return values: every uncaptured expression is returned. Discard
  with `$null = ...` (faster than `| Out-Null`).
- `-LiteralPath` for paths from data (`[` and `]` are wildcards for `-Path`).
- Parameters: types, `Mandatory`, `Validate*` attributes; `[switch]` not `[bool]` for flags;
  never `$args` in public functions.
- `Set-StrictMode -Version Latest` in modules and scripts; catches typos in variable names.
- Avoid aliases (`%`, `?`, `ls`, `curl`) in scripts: `curl`/`wget` were aliases for
  `Invoke-WebRequest` in 5.1, and `ls` differs on Linux.
- Array building with `+=` is O(n^2); use `$list = [System.Collections.Generic.List[object]]::new()`
  or assign the pipeline output directly (`$items = foreach (...) { ... }`).

## Error handling

- Cmdlet errors are **non-terminating** by default: `try/catch` does not catch them unless
  `-ErrorAction Stop` (per call) or `$ErrorActionPreference = 'Stop'` (script top). Set it in
  scripts; note it does not affect native executables.
- Native commands: check `$LASTEXITCODE` after each call, or in 7.4+ set
  `$PSNativeCommandUseErrorActionPreference = $true` so non-zero exits throw.
- `catch` specific types first (`[System.UnauthorizedAccessException]`), use `$_.Exception`
  and `$_.ScriptStackTrace`; rethrow with `throw` (bare) to keep the original record.
- `finally` for cleanup (remove temp files, close sessions); `trap` is legacy.
- Exit codes for schedulers/CI: `exit 1` on failure from scripts (not from functions in
  modules; that closes the host).

## Modules, packages, quality

- Layout: `MyModule/MyModule.psd1` (manifest: `ModuleVersion`, `RootModule`,
  explicit `FunctionsToExport` list, never `'*'`, which slows auto-loading),
  `MyModule.psm1`, `Public/`, `Private/`, `Tests/`. Generate with `New-ModuleManifest`.
- **PSResourceGet** (`Microsoft.PowerShell.PSResourceGet`, ships with PowerShell 7.4+) replaces
  PowerShellGet v2: `Install-PSResource Pester -Scope CurrentUser`,
  `Find-PSResource`, `Publish-PSResource`, `Save-PSResource` for offline. Pin versions
  (`-Version '[5.7,6.0)'` NuGet range syntax) in automation; trust repositories explicitly.
- **PSScriptAnalyzer**: `Invoke-ScriptAnalyzer -Path . -Recurse -Settings PSGallery`; fail CI
  on Error and Warning; `Invoke-Formatter` for formatting; suppress with
  `[Diagnostics.CodeAnalysis.SuppressMessageAttribute()]` plus a justification.
- **Pester** (6.x current; 5.x syntax mostly compatible, check migration notes):
  `Describe`/`Context`/`It`, `BeforeAll` for setup (code outside blocks runs at discovery,
  not test time), `Mock` with `-ParameterFilter` and `Should -Invoke`, `TestDrive:` for
  files, `New-PesterConfiguration` for CI with NUnit/JUnit XML output and code coverage.

## Remoting

- WinRM (`Enable-PSRemoting`, `Invoke-Command -ComputerName`, `Enter-PSSession`) inside a
  domain uses Kerberos; outside a domain use HTTPS listeners or **SSH remoting** (PowerShell 7,
  `-HostName`/`-SSHTransport`, OpenSSH server is an optional Windows feature). Never add `*` to
  `TrustedHosts` or use CredSSP broadly (credential delegation risk).
- Double hop: a remote session cannot reach a third machine with your credentials; use
  resource-based Kerberos constrained delegation, pass `-Credential` explicitly, or JEA.
- JEA (Just Enough Administration) endpoints for delegated admin without full rights.
- `Invoke-Command` fans out in parallel (`-ThrottleLimit`); return objects, not formatted text.

## Package managers

| Tool | Use | Notes |
|---|---|---|
| winget | Default on Windows 10/11; GUI apps and tools | `winget install --id Git.Git -e --source winget`; `winget export/import` and `winget configure` (DSC YAML) for machine setup; `--scope user` where supported |
| Scoop | Portable CLI tools in user profile, no admin | Buckets; good for dev toolchains |
| Chocolatey | Older, large community repo, business edition | Community packages download from vendor URLs; review scripts; internalize for fleets |

Always `--id` with `-e` (exact) in scripts; names are ambiguous. Verify the publisher in
`winget show`.

## WSL2 administration

- Install/update: `wsl --install -d Ubuntu`, `wsl --update`, `wsl --version`, `wsl -l -v`,
  `wsl --shutdown`, `wsl --export/--import` for backup and moving distros. WSL is open source
  and updated through the Store/GitHub, not Windows Update.
- Config changes apply only after the VM stops: `wsl --shutdown` (all) or
  `wsl --terminate <distro>`, then wait for `wsl --list --running` to show none.
- `/etc/wsl.conf` (per distro): `[boot] systemd=true`, `[automount] options="metadata"`
  (Linux permissions on `/mnt/c`), `[interop] appendWindowsPath=false` (faster shell startup,
  fewer PATH surprises), `[user] default=name`, `[network] generateResolvConf=false` for a
  custom resolver.
- `%UserProfile%\.wslconfig` (global, `[wsl2]`): `memory=` (default 50% of host RAM),
  `processors=`, `swap=`, `networkingMode=mirrored` (Windows 11 22H2+: shares host
  interfaces, IPv6, LAN access to WSL services, works better with VPNs; `localhostForwarding`
  is ignored in this mode), `dnsTunneling=true`, `firewall=true` (Hyper-V firewall rules apply
  to WSL), `autoProxy=true`. `[experimental]`: `autoMemoryReclaim=gradual|dropCache`,
  `sparseVhd=true` (new VHDs shrink as files are deleted), `hostAddressLoopback=true`. The WSL
  Settings app edits the same file. Bridged mode is deprecated.
- Inbound from LAN in NAT mode needs a `netsh interface portproxy` rule plus a firewall rule;
  mirrored mode avoids that but needs a Hyper-V firewall rule
  (`New-NetFirewallHyperVRule`) for inbound.
- **Filesystem performance**: keep project files in the Linux filesystem (`~/src`, accessed
  from Windows as `\\wsl.localhost\<distro>\...`); building on `/mnt/c` is several times
  slower and breaks file watchers. Exclude the WSL VHD and dev folders from real-time AV scan
  only if policy allows (Dev Drive for Windows-side repos).
- Disk: the distro VHDX grows but does not shrink by itself; `sparseVhd`, or
  `wsl --manage <distro> --set-sparse true`, or compact with `Optimize-VHD` (Hyper-V module)
  after `wsl --shutdown`.
- **USB** (serial adapters, JTAG probes, YubiKeys): usbipd-win.
  `usbipd list`, `usbipd bind --busid 1-4` (admin, once), `usbipd attach --wsl --busid 1-4`
  (each time; `--auto-attach` to follow reconnects). Device appears in `lsusb`; add udev
  rules for non-root access.
- GPU compute (CUDA, DirectML) works through the Windows driver: never install a Linux GPU
  driver inside WSL.
- Clock drift after host sleep: `sudo hwclock -s` or restart WSL.

## Windows Terminal

Settings in `settings.json` (open via Settings > Open JSON): set default profile to PowerShell
7, `startingDirectory` for WSL profiles to `//wsl.localhost/<distro>/home/<user>` (or `~`),
a Nerd Font for prompts (oh-my-posh or Starship). Set it as the default terminal application
so console apps open in it.

## Registry, services, Task Scheduler

- Registry via provider: `Get-ItemProperty HKLM:\...`, `New-ItemProperty -PropertyType DWord`,
  `Set-ItemProperty`; back up with `reg export` before changes; HKCU of other users needs
  loading their `NTUSER.DAT` (`reg load`). Prefer Group Policy/Intune for fleet settings.
- Services: `Get-Service`, `Set-Service -StartupType`, `Restart-Service`; recovery actions and
  delayed start via `sc.exe failure` / `sc.exe config` (in PowerShell, write `sc.exe`, since
  `sc` is the `Set-Content` alias).
- Scheduled tasks: `New-ScheduledTaskAction -Execute 'pwsh.exe' -Argument '-NoProfile
  -NonInteractive -File "C:\Scripts\job.ps1"'`, `New-ScheduledTaskTrigger`,
  `New-ScheduledTaskPrincipal -UserId 'SYSTEM' -RunLevel Highest` or a gMSA, then
  `Register-ScheduledTask`. Log to a file; tasks run without a profile, a different working
  directory (`C:\Windows\System32`), and without mapped drives: use full UNC paths. Check
  `LastTaskResult` with `Get-ScheduledTaskInfo`.

## Execution policy reality

Execution policy is a safety switch against accidental runs, **not a security boundary**
(`-ExecutionPolicy Bypass` or piping to `iex` skips it). Set `RemoteSigned` for users
(default on Windows Server; clients default to `Restricted`, check current), `AllSigned` only with real code-signing infrastructure. For
actual control, use App Control for Business / AppLocker, which puts PowerShell into
Constrained Language Mode. Downloaded scripts carry Mark of the Web: `Unblock-File` after
review. Never ship `Set-ExecutionPolicy Unrestricted` in setup docs; use
`-Scope Process` for a one-off.

## Traps

| Trap | Fix |
|---|---|
| `try/catch` never fires | `-ErrorAction Stop` / `$ErrorActionPreference = 'Stop'` |
| Function returns an array with extra junk | Uncaptured output; `$null =` on noisy calls |
| Script with accents breaks on 5.1 | Save as UTF-8 with BOM or stay ASCII |
| `Remove-Item -Path $p` deletes wrong files or nothing | Wildcard chars in names; use `-LiteralPath` |
| Comparison with `$null` misbehaves on arrays | Put `$null` on the left: `$null -eq $x` |
| Task works by hand, fails as scheduled task | Working dir, profile, mapped drives, user rights |
| WSL `.wslconfig` change ignored | VM still running; `wsl --shutdown` and wait |
| Slow `git status`/builds in WSL | Repo on `/mnt/c`; move to Linux filesystem |
| winget installs wrong package | Use `--id ... -e --source winget` |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- `Invoke-ScriptAnalyzer -Recurse` reports no Errors or Warnings (or each is suppressed with a
  justification).
- Pester tests pass in CI on every edition the script declares in `#Requires`, and
  state-changing functions are exercised with `-WhatIf`.
- The script exits non-zero on failure (checked by forcing an error), including failures of
  native commands.
- Package installs in automation use exact IDs and pinned versions where reproducibility
  matters.
- For WSL changes: after `wsl --shutdown`, `wsl --version` and the setting's effect (for
  example `free -h`, `ip addr`, `lsusb`) confirm the new config.
