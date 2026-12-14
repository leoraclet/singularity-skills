# System Hardening: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) — free PDF download after registration; L1/L2 profiles.
- [ANSSI BP-028 v2.0: configuration recommendations of a GNU/Linux system](https://cyber.gouv.fr/sites/default/files/document/linux_configuration-en-v2.pdf) — French national guide (FR and EN).
- [ANSSI guide d'hygiène informatique](https://cyber.gouv.fr/publications/guide-dhygiene-informatique) — 42 measures for organizations.
- [DISA STIGs (Cyber Exchange)](https://public.cyber.mil/stigs/) — STIGs, SRG, STIG Viewer.
- [Microsoft Security Compliance Toolkit](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/security-compliance-toolkit-10) — baselines, Policy Analyzer, LGPO.
- [Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) and [ASR rules reference](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-rules-reference) — official docs.
- [Secure Boot certificate expiration (KB 5062710)](https://support.microsoft.com/help/5062710) — 2011 CA expiry and 2023 CA rollout.
- [Built-in Sysmon](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/how-to-enable-sysmon) — enabling the Windows optional feature.
- [macOS Security Compliance Project](https://github.com/usnistgov/macos_security) — NIST-led baselines and generators.
- [OpenSSH release notes](https://www.openssh.com/releasenotes.html) and [post-quantum KEX](https://www.openssh.com/pq.html) — current defaults.
- [cybermalveillance.gouv.fr](https://www.cybermalveillance.gouv.fr/) — French assistance and guides for individuals and SMBs.
- [systemd-cryptenroll(1)](https://www.freedesktop.org/software/systemd/man/systemd-cryptenroll.html) and [openSUSE: FDE rogue devices (2025)](https://news.opensuse.org/2025/07/18/fde-rogue-devices/) — PCR-only TPM2 unlock is bypassable with physical access; use TPM2+PIN.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Linux/macOS audit | [Lynis](https://github.com/CISOfy/lynis) | GPL-3.0; agentless, suggestions list |
| SCAP scan and remediation | [OpenSCAP](https://github.com/OpenSCAP/openscap) + [SCAP Security Guide](https://github.com/ComplianceAsCode/content) | LGPL-2.1 / BSD-3; CIS, ANSSI, STIG profiles, Ansible fixes |
| Ansible hardening roles | [ansible-lockdown](https://github.com/ansible-lockdown) | MIT; CIS and STIG roles per OS |
| SSH config audit | [ssh-audit](https://github.com/jtesta/ssh-audit) | MIT; server and client algorithms |
| Linux audit rules | [Neo23x0 auditd rules](https://github.com/Neo23x0/auditd) | Apache-2.0; maintained starting rule set |
| Sysmon configs | [sysmon-modular](https://github.com/olafhartong/sysmon-modular) | MIT; maintained, modular starting config |
| Windows baseline check | [HardeningKitty](https://github.com/scipag/HardeningKitty) | MIT; audit against CIS/MS lists |
| File integrity | [AIDE](https://aide.github.io/) | GPL-2.0 |
| CIS assessment | CIS-CAT Lite / Pro (paid) | Official CIS scanner |
| Password manager | [Bitwarden](https://bitwarden.com/) / [KeePassXC](https://keepassxc.org/) | GPL/AGPL; free tiers |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for Lynis, OpenSCAP or baseline compliance; run the scanners via shell and parse their reports.

## Learning (books, courses, guides)
- [Red Hat: ANSSI BP-028 in SCAP Security Guide](https://www.redhat.com/en/blog/anssi-bp-028-security-recommendations-updated-version-2.0) — applying the ANSSI profile.
- [Arch Wiki: Security](https://wiki.archlinux.org/title/Security) — broad, current Linux hardening notes.

## Quick references
- [Mozilla OpenSSH guidelines](https://infosec.mozilla.org/guidelines/openssh) — sshd settings rationale (compare with current OpenSSH defaults).

## Communities / where experts answer
- [Information Security Stack Exchange](https://security.stackexchange.com/) — hardening trade-offs.
- [r/sysadmin](https://www.reddit.com/r/sysadmin/) — Windows fleet practice, Secure Boot rollover reports.
