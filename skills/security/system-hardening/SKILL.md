---
name: system-hardening
description: Defensive hardening of Linux, Windows, and macOS servers, workstations, and personal devices — baselines (CIS Benchmarks, ANSSI BP-028, STIG, Microsoft baselines), patching, accounts and sudo, SSH hardening, host firewalls, service minimization, disk encryption (LUKS, BitLocker, FileVault), Secure Boot and its 2026 certificate rollover, auditing (auditd, Sysmon), Lynis and OpenSCAP scans, Windows LAPS, ASR rules, MFA, backups. Use when hardening or locking down a fresh server, VPS, or laptop before going online, applying or auditing against a CIS/ANSSI/STIG baseline, locking down SSH, enabling disk encryption, configuring audit logging, reviewing a Lynis report, securing an office fleet, or personal-device hygiene advice. Mots-clés FR — durcissement, sécurisation de serveur, durcissement Linux, durcissement Windows, guide ANSSI, chiffrement de disque, pare-feu, sécurité SSH, correctifs, audit de configuration, hygiène informatique, sécuriser un serveur, VPS neuf, avant mise en ligne
license: MIT
---

# System Hardening

Defensive and authorized use only: harden systems you own or administer. Related:
`detection-engineering` (writing detections on the logs this produces), `incident-response`,
`authentication-authorization` (app-level auth), `cloud-security-review` (cloud IAM/network),
`network-engineering` (segmentation, firewall appliances), `backup-disaster-recovery`,
`linux-troubleshooting`, `windows-powershell`, `firmware-security`.

## Workflow

1. **Scope and threat model** (briefly, see `threat-modeling`): role of the machine (server,
   admin workstation, laptop that travels, family PC), who logs in, what data, exposure
   (internet-facing, LAN only).
2. **Pick one baseline** and a profile: CIS Level 1 for general use, Level 2 / ANSSI
   "renforcé" / STIG for high-value or regulated systems. Do not mix three baselines by hand.
3. **Scan before changing** (Lynis, OpenSCAP, Microsoft Security Compliance Toolkit / Policy
   Analyzer, mSCP) and save the report as the "before".
4. **Apply in config management**, not by hand: Ansible roles (e.g. ComplianceAsCode-generated
   playbooks, `ansible-lockdown`), Group Policy / Intune, MDM profiles on macOS. Stage on one
   test machine, then a pilot group.
5. **Rescan, record exceptions** (each deviation: control ID, reason, compensating control,
   owner, review date) and schedule the next scan.

Order of value when time is short: patching → MFA and no shared admin accounts → disk
encryption → backups tested → remove exposed services → firewall default deny inbound →
logging shipped off-host → the rest of the baseline.

## Baselines

| Baseline | Scope | Tooling |
|---|---|---|
| CIS Benchmarks | Most OSes and apps; L1/L2 | CIS-CAT Lite (free) / Pro (paid), OpenSCAP `cis` profiles, Lynis maps partially |
| ANSSI BP-028 v2.0 | GNU/Linux; levels minimal / intermediary / enhanced / high | OpenSCAP `anssi_bp28_*` profiles in SCAP Security Guide |
| DISA STIG | US DoD; very prescriptive | STIG Viewer, OpenSCAP `stig` profiles, Evaluate-STIG |
| Microsoft baselines | Windows client/server, Edge, M365 | Security Compliance Toolkit (GPO backups, Policy Analyzer, LGPO) |
| macOS Security Compliance Project (mSCP) | macOS, maps to CIS/NIST/STIG | Generates profiles and compliance scripts |
| ANSSI hygiene guide (42 measures) | Organization-level basics, France | Checklist; good for SMB |

Baselines break things (CIS L2 disables USB storage, some STIG rules kill usability). Read
each rule's impact before enforcing; prefer audit mode first where available.

## Linux

- **Patching**: unattended security updates (`unattended-upgrades` on Debian/Ubuntu,
  `dnf-automatic` on RHEL family); live kernel patching for servers that cannot reboot
  often; reboot when `needrestart` or `/var/run/reboot-required` says so. Monitor that it
  actually runs.
- **Accounts**: no direct root login; named admin accounts in a `sudo`/`wheel` group; sudo
  rules in `/etc/sudoers.d/` edited with `visudo -f`; no `NOPASSWD: ALL` for humans; lock
  unused system accounts; `faillock` for lockout; password quality via `pam_pwquality`.
- **SSH** (`/etc/ssh/sshd_config.d/10-hardening.conf`, checked with `sshd -t` and kept open
  in a second session while testing):
  `PermitRootLogin no`, `PasswordAuthentication no`, `KbdInteractiveAuthentication no`
  (unless using TOTP via PAM), `PubkeyAuthentication yes`, `AllowGroups ssh-users`,
  `MaxAuthTries 3`, `LoginGraceTime 30`, `X11Forwarding no`, `AllowAgentForwarding no` unless
  needed. Keys: Ed25519 or FIDO2 hardware keys (`ed25519-sk`, `-O verify-required`). OpenSSH
  10 defaults to the post-quantum hybrid `mlkem768x25519-sha256` key exchange and removed DSA:
  don't override `KexAlgorithms` with an old copied list that drops it. Check with `ssh-audit`.
  For fleets, SSH certificates (step-ca, Vault, or `ssh-keygen -s`) beat scattered
  `authorized_keys`. Fail2ban or sshguard only reduces log noise; keys-only auth is the fix.
- **Firewall**: nftables (or firewalld/ufw front-ends) default drop inbound, allow only listed
  services; remember Docker publishes ports by inserting its own rules ahead of ufw (bind
  containers to `127.0.0.1` or use the `DOCKER-USER` chain).
- **Services**: `systemctl list-unit-files --state=enabled` and `ss -tulpn`; disable what you
  cannot justify; bind internal services to localhost or a management interface. Use systemd
  sandboxing for your own units (`ProtectSystem=strict`, `ProtectHome=yes`,
  `NoNewPrivileges=yes`, `PrivateTmp=yes`; score with `systemd-analyze security unit`).
- **Kernel and filesystem**: sysctl (`kernel.kptr_restrict=2`, `kernel.dmesg_restrict=1`,
  `kernel.unprivileged_bpf_disabled=1`, `net.ipv4.conf.all.rp_filter=1`, no ICMP redirects,
  `fs.protected_*`), `nodev,nosuid,noexec` on `/tmp` and removable media where compatible;
  keep SELinux enforcing / AppArmor enabled (fix the policy, never `setenforce 0` as a fix).
- **Disk encryption**: LUKS2 with Argon2id at install; TPM2 auto-unlock
  (`systemd-cryptenroll --tpm2-device=auto --tpm2-pcrs=7`) only together with a strong
  recovery key stored offline; PCR 7 alone without a PIN is bypassable by an attacker with
  physical access (swapped-filesystem attack on the initrd): add `--tpm2-with-pin=yes` on
  laptops; servers in data centers may need network unlock (Clevis/Tang).
- **Secure Boot**: keep it on; MOK enrollment for DKMS modules (NVIDIA, VirtualBox). Distro
  shims are signed by the Microsoft UEFI CA; firmware DB updates (fwupd / LVFS) are needed
  for the 2023 CA (below).
- **Auditing**: auditd with a maintained rule set (e.g. Neo23x0 / Florian Roth
  `auditd` rules or the baseline's rules), immutable mode `-e 2` last; journald persistent;
  ship logs off-host (rsyslog/Vector/Fluent Bit to a SIEM) because an attacker with root
  deletes local logs. File integrity: AIDE.
- **Scan**: `lynis audit system` (hardening index plus suggestions; treat it as a to-do list,
  not a score to game), `oscap xccdf eval --profile <id> --report report.html
  /usr/share/xml/scap/ssg/content/ssg-<distro>-ds.xml`; OpenSCAP can also generate
  remediation (`oscap xccdf generate fix --fix-type ansible`).

## Windows

- **Support status first**: Windows 10 reached end of support in Oct 2025 (consumer ESU ran to
  Oct 2026; commercial ESU is paid, check current); unsupported OSes get no patches, so
  upgrade or isolate.
- **Patching**: Windows Update for Business / Intune / WSUS rings (pilot then broad);
  third-party apps via winget or a patch tool; firmware and drivers from OEM tools.
- **Accounts**: standard user for daily work, separate admin account; **Windows LAPS** (built
  into Windows since April 2023 updates) for unique, rotated local admin passwords backed up to
  Entra ID or AD; disable or rename built-in Administrator per baseline; Credential Guard on
  (default on eligible Windows 11 Enterprise); LSA protection (RunAsPPL).
- **Encryption**: BitLocker with TPM (+PIN for laptops at high risk); escrow recovery keys to
  Entra ID/AD or print/store offline; check `manage-bde -status`. Device Encryption on Home
  edition escrows to the Microsoft account: verify the key is there before trusting it.
- **Secure Boot certificate rollover**: the Microsoft 2011 Secure Boot CAs (KEK CA 2011, UEFI
  CA 2011, Windows Production PCA 2011) expired June-Oct 2026. Devices without the 2023
  certificates keep booting but cannot receive new pre-boot security fixes; updating DB/KEK can
  trigger BitLocker recovery, so have keys escrowed first, apply OEM firmware updates, and
  follow Microsoft's KB 5062710 guidance (check current status).
- **Defender and ASR**: Microsoft Defender Antivirus with cloud protection and tamper
  protection on; **Attack Surface Reduction rules** in audit mode first, review events
  (Event ID 1121/1122), then block (start with the standard protection rules: block credential
  stealing from LSASS, block abuse of exploited vulnerable signed drivers, block persistence via
  WMI event subscription); Controlled Folder Access for ransomware-prone users; SmartScreen on;
  Smart App Control or App Control for Business / AppLocker where feasible.
- **Office/macros**: block macros from the internet (default in current Office), ASR rule for
  Office child processes.
- **Logging**: enable PowerShell script block logging and module logging, process creation
  with command line (Event 4688), and **Sysmon** (built-in optional feature on supported Windows 11:
  `Enable-WindowsOptionalFeature -Online -FeatureName Sysmon`, then `sysmon -i config.xml`;
  cannot coexist with standalone Sysinternals Sysmon, uninstall it first) with a maintained config
  (e.g. Olaf Hartong sysmon-modular). Forward with Windows Event Forwarding or an
  agent. PowerShell 2.0 is removed from current Windows 11/Server 2025 (closes a logging
  downgrade path); remove it on older builds.
- **Network**: Windows Firewall on for all profiles with inbound default block; disable SMBv1,
  LLMNR and NetBIOS-NS (spoofing targets), require SMB signing; RDP only via VPN/gateway with
  NLA.

## macOS

FileVault on (escrow key to MDM or store it offline); automatic updates for OS and background
security responses; Gatekeeper and SIP left on (`csrutil status`); firewall on with stealth
mode; standard user daily; Lockdown Mode for high-risk people; MDM (Jamf, Kandji, Mosyle,
or open-source NanoMDM/MicroMDM) with mSCP-generated profiles for fleets.

## Small office and personal devices

- Password manager for everyone (Bitwarden/Vaultwarden, KeePassXC, 1Password); **MFA on email,
  password manager, bank, cloud, and admin accounts**, phishing-resistant (passkeys, FIDO2
  keys) for admins; never SMS where better exists.
- Email account is the master key (password resets): secure it first.
- Automatic updates on all devices including router, NAS, phones; replace devices without
  security updates.
- Backups 3-2-1 with one offline/immutable copy, restore tested (`backup-disaster-recovery`);
  ransomware deletes online backups reachable with the same credentials.
- Separate admin accounts, no daily-driver admin; full-disk encryption on every laptop/phone;
  screen lock short timeout; find-my/remote wipe enabled.
- France: ANSSI and cybermalveillance.gouv.fr guides for TPE/PME and individuals; report
  incidents there.

## Traps

| Trap | Consequence | Do instead |
|---|---|---|
| Hardening SSH in the only open session | Locked out | Keep a second session, `sshd -t`, console access ready |
| Enabling BitLocker / TPM changes without escrowed key | Data loss at next recovery prompt | Escrow and test key retrieval first |
| Applying CIS L2 / STIG wholesale to desktops | Broken apps, users disable controls | L1 first, L2 per role, exceptions documented |
| ASR rules straight to block | Line-of-business apps break | Audit mode, review events, then block |
| Logging only locally | Attacker wipes evidence | Ship logs off-host |
| `ufw` "on" but Docker exposes ports | Services reachable from internet | Bind to localhost / `DOCKER-USER` rules, verify with external scan |
| Score-chasing Lynis/CIS percentage | Effort on low-value controls | Prioritize by threat model and the order above |
| Copying an old `KexAlgorithms`/`Ciphers` list | Drops post-quantum KEX, keeps weak ones | Use OpenSSH defaults; check with ssh-audit |

Mail domain authentication (SPF, DKIM, DMARC) and bulk-sender rules: `email-tools-automation`.

Individuals and families (password manager rollout, passkeys, SIM swap, scams, parental controls, French victim resources): `personal-cybersecurity`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

- A named baseline and profile are chosen, and before/after scan reports (Lynis, OpenSCAP,
  Policy Analyzer, or mSCP) are saved with remaining deviations listed as documented
  exceptions.
- Patching is automatic and verified running (last update timestamp is recent).
- Remote admin needs keys or MFA: `ssh -o PubkeyAuthentication=no host` is refused, and
  `ssh-audit` shows no failures.
- Disk encryption is on (`cryptsetup status`, `manage-bde -status`, `fdesetup status`) and the
  recovery key has been retrieved once from where it is escrowed.
- Only intended ports are listening (`ss -tulpn` / `Get-NetTCPConnection -State Listen`) and
  an external scan matches.
- Security logs reach an off-host collector, and a test event (failed login) shows up there.
- A backup restore was tested.
