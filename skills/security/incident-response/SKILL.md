---
name: incident-response
description: Security incident response and digital forensics — preparation, triage, scoping, evidence collection with chain of custody, containment, eradication, recovery, and lessons learned (SANS PICERL; NIST SP 800-61 Rev. 3, aligned to CSF 2.0), for endpoints, cloud, and identity compromises. Use when investigating a suspected breach, compromised host, account, or credential, malware infection, ransomware, or cloud security alert, collecting forensic evidence, or writing an incident report. Also when a server or account was hacked and you need to know what to do first. Mots-clés FR — réponse à incident, incident de sécurité, analyse forensique, investigation numérique, compromission, rançongiciel, confinement, chaîne de custody, rapport d'incident, retour d'expérience, CERT-FR, notification CNIL, ANSSI, PRA, serveur piraté, piratage, intrusion, on a été hacké, que faire en premier
license: MIT
---

# Security Incident Response

## Evidence contract (applies throughout)

- Keep **observed** facts, **inferences**, and **unverified** claims separate in notes and
  reports.
- For every artifact: SHA-256, source, collection time (UTC), collector, method. Work on
  copies; preserve originals read-only.
- Maintain a timestamped action log: what was done, by whom, on which system.
- Act within authorization: who declared the incident and approved containment actions.

## 1. Triage and scope

- What triggered it (alert, user report, third-party notification)? Validate it's real.
- Initial classification: type (malware, credential compromise, data exposure, insider, DoS,
  ransomware), severity (data/system criticality, spread, ongoing activity), and whether
  legal/regulatory clocks start: notify legal/privacy early and record the awareness time.
  Common clocks (verify current; information, not legal advice): GDPR personal-data breach 72 h
  to the supervisory authority (CNIL in France); NIS2 essential/important entities 24 h early
  warning, 72 h notification, 1-month final report (ANSSI in France); DORA financial entities
  initial report within 4 h of classifying a major incident and at most 24 h after awareness;
  CRA product manufacturers 24 h / 72 h for actively exploited vulnerabilities; US public
  companies SEC Form 8-K within 4 business days of a materiality decision.
- Communicate out of band (phone bridge, separate tenant) if email, chat, or identity may be
  compromised; assume the attacker reads the main channels.
- Scope with indicators: from the first known IOC, pivot (same hash, account, IP, technique)
  across EDR, SIEM, identity logs, cloud audit logs to find all affected systems and the
  earliest activity (**patient zero / initial access**).

## 2. Collect evidence (before changing systems)

Order of volatility: memory → network connections/processes → disk → logs → backups.

- Memory: WinPmem/DumpIt, LiME/AVML (Linux); analyze with Volatility 3.
- Triage collection: KAPE, Velociraptor, CyLR, UAC (Unix-like) for artifacts (event logs,
  registry, prefetch, amcache/shimcache, browser, shell history, cron/systemd units, auth logs).
- Disk images when warranted (write blocker / cloud snapshot of volumes).
- Cloud: CloudTrail/Azure Activity/GCP Audit Logs, IAM changes, access keys created, new
  resources in unusual regions; snapshot affected instances; preserve logs beyond retention.
- Identity: sign-in logs, MFA changes, OAuth app consents, mailbox rules (forwarding).
- Don't run untrusted tools on the evidence host; don't power off before capturing memory
  unless destruction is ongoing.

## 3. Analyze

Build a **timeline** (Plaso/log2timeline, Timesketch, or a spreadsheet): initial access →
execution → persistence → privilege escalation → lateral movement → collection → exfiltration
/impact. Map to MITRE ATT&CK techniques. Find persistence thoroughly (services, scheduled
tasks/cron, run keys, startup items, WMI subscriptions, SSH keys, new accounts, cloud IAM
users/roles/keys, OAuth apps, web shells). Determine what data was accessed or exfiltrated.

## 4. Contain

- Short-term: isolate hosts (EDR network containment preserves forensic access), disable/
  reset compromised accounts and **revoke sessions and tokens** (a password reset alone leaves
  refresh tokens, OAuth grants, app passwords, and registered MFA devices valid), rotate exposed keys,
  block IOCs at egress, restrict security groups.
- Coordinate timing: tipping off an active attacker with partial containment can trigger
  destruction. For an active, capable intruder, plan containment of all footholds at once.
- Ransomware: isolate, protect backups (offline/immutable), identify strain, don't pay
  decisions alone (legal, leadership, law enforcement).

## 5. Eradicate and recover

Remove all persistence (from the analysis list), patch the initial-access vector, rebuild
from known-good images rather than "cleaning" where trust is lost, rotate all credentials
reachable from compromised systems (including service accounts and secrets on those hosts).
Restore from backups verified clean (from before the earliest compromise time). Monitor
closely for re-entry.

## 6. Post-incident

Report: executive summary, timeline, root cause, scope (systems, data, users), actions taken,
evidence list with hashes, remaining risks, recommendations (with owners and dates).
Feed detections back: new rules for observed techniques (`detection-engineering`), update
playbooks, close gaps in logging found during the investigation.

For recognizing phishing and CEO fraud (BEC/FOVI) in received mail and second-channel verification, see `email-reading-triage`.

External communication, holding statements and media during an incident: `public-relations` §6.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Scope covers every affected system and account back to initial access, each containment
action is logged with time and approver, all persistence from the analysis is removed and
credentials reachable from it rotated, regulatory clocks were assessed with legal, and new
detections exist for the observed techniques.
