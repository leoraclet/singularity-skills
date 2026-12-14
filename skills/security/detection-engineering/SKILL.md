---
name: detection-engineering
description: Writing, testing, and maintaining threat detections — Sigma rules for SIEM, YARA rules for files and memory, Suricata/Snort network signatures, and EDR/KQL/SPL queries — mapped to MITRE ATT&CK with true/false-positive testing and tuning. Use when writing or reviewing a detection rule, YARA or Sigma signature, hunting query, IOC set, or alert tuning, or converting threat intel or incident findings into detections. Mots-clés FR — règle de détection, règle Sigma, règle YARA, supervision de sécurité (SOC), SIEM, chasse aux menaces (threat hunting), indicateurs de compromission, faux positifs, journaux, alerte de sécurité, signature réseau, MITRE ATT&CK
license: MIT
---

# Detection Engineering

A detection is code: it has requirements, tests, and a maintenance cost. A rule that was never
tested against both malicious and benign data is unverified.

## 1. Requirement

What behavior (ATT&CK technique/procedure), on what telemetry (log source + fields actually
collected in this environment: verify it exists), with what expected volume, triage action,
and severity. Prefer **behavioral** detections (technique-level: e.g. LSASS memory access by
non-system processes) over brittle atomic IOCs (hashes/IPs change daily).

IOC durability (Pyramid of Pain, high → low): TTPs/behaviors → tool-level signatures (code
strings/structure, imphash/TLSH families) → host/network artifacts (mutex names, PDB paths,
user-agents, registry keys) → domains → IPs → file hashes (exact sample only, trivially changed). Use IOCs for scoping a known incident; behaviors for lasting coverage.

## 2. Sigma (SIEM-agnostic logs)

```yaml
title: Suspicious Encoded PowerShell Command Line
id: <uuid>
status: experimental
logsource: {product: windows, category: process_creation}
detection:
  selection:
    Image|endswith: '\powershell.exe'
    CommandLine|contains: [' -enc ', ' -EncodedCommand ']
  filter_admin_tools:
    ParentImage|endswith: '\ManagementAgent.exe'   # known benign, documented
  condition: selection and not filter_admin_tools
falsepositives: [Software deployment tools]
level: medium
tags: [attack.execution, attack.t1059.001]
```

Use the correct `logsource` taxonomy and field names; modifiers (`|contains`, `|endswith`,
`|re`, `|all`); explicit, commented filters for known benign. Sigma spec v2: keep
environment-specific exclusions in separate filter rules (meta filters) so the base rule stays
shareable, and use correlation rules (`event_count`, `value_count`, `temporal`, `temporal_ordered` for
ordered sequences; v2.1 adds `value_sum`/`value_avg`/`value_percentile`) for thresholds and
sequences instead of backend-specific query code. `status` moves experimental → test → stable
only after FP review. Convert with pySigma backends
(`sigma convert -t splunk|kusto|lucene|esql ...`; list installed targets with `sigma list targets`) and review the generated query.

## 3. YARA (files, memory)

- Target **one family/tool**, not a broad category. Combine unique strings (≥ 4-byte good
  atoms; avoid common strings like `kernel32.dll`), byte patterns with limited wildcards,
  and structural conditions.
- Cheap conditions first for performance: `filesize < 2MB and uint16(0) == 0x5A4D and ...`
  then strings, then `pe`/`math` module checks.
- Include `meta`: author, date, description, reference, hash of samples.
- Test: matches all known samples; **zero hits on a goodware corpus** (OS files, common
  software); `yara -s` to see which strings matched. Beware rules that match on packer stubs
  only.

## 4. Network (Suricata/Snort)

Anchor on protocol fields (`http.uri`, `tls.sni`, `dns.query`) with `flow:established,to_server`;
fast pattern on the most unique content; thresholds for noisy rules. Test with PCAPs of the
malicious traffic and normal traffic.

## 5. Test and tune

- **True positive test**: generate the behavior (Atomic Red Team tests, replay of incident
  logs, malware sample in a lab) and confirm the alert fires with the expected fields.
- **False positive test**: run the query over ≥ 7-30 days of production data; review every hit
  category; add narrow, documented exclusions (specific parent + path, not entire users/hosts).
- Record expected alert volume; an alert nobody can triage is a broken detection.
- Detection-as-code: rules in git, CI validation (`sigma check`, `yara` compile, unit tests
  with sample events), versioning, ownership, and periodic review for decay (log source changes
  break rules silently: monitor rule hit rates and data source health).

## 6. Coverage

Map rules to ATT&CK (DeTT&CT/ATT&CK Navigator) to see gaps by tactic. Since ATT&CK v18,
techniques carry Detection Strategies and platform-specific Analytics (Data Sources are
deprecated): start a new rule from the technique's analytics and the log sources they name; prioritize techniques used
by relevant threat actors and seen in your incidents.

Enabling the telemetry first (auditd, Sysmon, PowerShell logging) per baseline: see `system-hardening`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Each rule has a true-positive test that fires, a false-positive review over production
data with documented exclusions, an ATT&CK mapping, expected volume, and a triage action,
and it is validated in CI.
