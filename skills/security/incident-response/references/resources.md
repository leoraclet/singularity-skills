# Security Incident Response: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — incident response recommendations aligned to CSF 2.0 (2025; supersedes Rev. 2).
- [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227) — evidence collection and order of volatility.
- [CISA incident and vulnerability response playbooks](https://www.cisa.gov/resources-tools/resources/federal-government-cybersecurity-incident-and-vulnerability-response-playbooks) — step-by-step playbook structure.
- [MITRE ATT&CK](https://attack.mitre.org/) — mapping observed activity to techniques.
- [CNIL: notifier une violation de données](https://www.cnil.fr/fr/notifier-une-violation-de-donnees-personnelles) — GDPR 72 h breach notification in France; other EU DPAs publish equivalents.
- [CERT-FR](https://www.cert.ssi.gouv.fr/) — French national CERT advisories and incident reporting.
- [NIS2 Directive (EU) 2022/2555](https://eur-lex.europa.eu/eli/dir/2022/2555/oj/eng) — Article 23 incident reporting stages.
- [DORA Regulation (EU) 2022/2554](https://eur-lex.europa.eu/eli/reg/2022/2554/oj/eng) — ICT incident classification and reporting for financial entities.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Memory acquisition (Linux) | [AVML](https://github.com/microsoft/avml) (MIT), [LiME](https://github.com/jtsylve/LiME) (GPL-2.0) | AVML needs no kernel module |
| Memory acquisition (Windows) | [WinPmem](https://github.com/Velocidex/WinPmem) | Apache-2.0 |
| Memory analysis | [Volatility 3](https://github.com/volatilityfoundation/volatility3) | Volatility Software License; Volatility 2 is retired |
| Fleet triage and collection | [Velociraptor](https://docs.velociraptor.app/) | AGPL-3.0; live hunting and artifact collection at scale |
| Windows triage collection | KAPE (Kroll) | Free, proprietary; commercial use needs a license |
| Unix-like triage collection | [UAC](https://github.com/tclahr/uac) | Apache-2.0; prefer over CyLR (unmaintained since 2022) |
| Windows artifact parsing | [Eric Zimmerman's tools](https://ericzimmerman.github.io/) | Free (MIT); registry, MFT, amcache, shimcache, event logs |
| EVTX fast triage | [Hayabusa](https://github.com/Yamato-Security/hayabusa) (AGPL-3.0), [Chainsaw](https://github.com/WithSecureOpenSource/chainsaw) (GPL-3.0) | Sigma-based hunting on exported logs |
| Microsoft 365 / Entra evidence | [Microsoft-Extractor-Suite](https://github.com/invictus-ir/Microsoft-Extractor-Suite) | GPL-2.0; unified audit log, sign-ins, mailbox rules |
| Super-timelines | [Plaso](https://plaso.readthedocs.io/) | Apache-2.0; log2timeline/psort |
| Timeline analysis | [Timesketch](https://timesketch.org/) | Apache-2.0; collaborative timeline review |
| Case management | [DFIR-IRIS](https://dfir-iris.org/) | LGPL-3.0; evidence, IOCs, timeline, action log |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| SIEM search, SOAR cases, threat intel | [mcp-security](https://github.com/google/mcp-security) | Official (Google), Apache-2.0; Chronicle, SOAR, GTI, SCC servers, local or remote (paid products) |
| Microsoft Sentinel hunting | [Sentinel MCP server](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-overview) | Official (Microsoft), remote; Sentinel data lake (paid); Entra auth, least-privilege role |
| Hash, domain, IP reputation | [virustotal-mcp](https://github.com/VirusTotal/virustotal-mcp) | Official (VirusTotal), Apache-2.0; local or remote, API key; look up hashes, never upload case samples without approval |
| Velociraptor hunts and collections | [velociraptor-mcp-server](https://github.com/socfortress/velociraptor-mcp-server) | Community (SOCFortress), AGPL-3.0; small community project; API cert with minimal ACLs, can run collections on endpoints |

Volatility MCP servers are inactive since mid-2025; run Volatility 3 via shell and keep its output as evidence.

## Learning (books, courses, guides)
- [The DFIR Report](https://thedfirreport.com/) — real intrusion timelines with ATT&CK mapping and detections.
- [SANS DFIR posters](https://www.sans.org/posters/) — Windows forensic artifacts, Hunt Evil, memory forensics (free with registration).
- *Incident Response & Computer Forensics, 3rd ed.* (Luttgens, Pepe, Mandia) — end-to-end IR process.

## Communities / where experts answer
- [FIRST](https://www.first.org/) — global CSIRT community, CSIRT Services Framework.
- [r/computerforensics](https://www.reddit.com/r/computerforensics/) and the Digital Forensics Discord — practitioner Q&A.
