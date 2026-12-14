# Detection Engineering: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Sigma](https://sigmahq.io/) — specification, taxonomy (logsource, field names), and modifiers.
- [SigmaHQ rules](https://github.com/SigmaHQ/sigma) — community rule corpus; read before writing a duplicate.
- [YARA docs](https://yara.readthedocs.io/) — rule syntax and modules (`pe`, `math`, `elf`).
- [YARA-X](https://virustotal.github.io/yara-x/) — VirusTotal's Rust rewrite and successor to YARA; mostly rule-compatible.
- [Suricata docs](https://docs.suricata.io/) — rule keywords, sticky buffers, thresholds; [Snort 3](https://www.snort.org/) for Snort deployments.
- [MITRE ATT&CK](https://attack.mitre.org/) — technique IDs for tagging and coverage.
- [KQL reference](https://learn.microsoft.com/en-us/kusto/query/) — Sentinel/Defender queries; [Splunk SPL docs](https://docs.splunk.com/Documentation/Splunk/latest/SearchReference) for Splunk.
- [ATT&CK v18 release notes](https://attack.mitre.org/resources/updates/updates-october-2025/) — Detection Strategies and Analytics replace technique detections and Data Sources.
- [Sigma specification](https://github.com/SigmaHQ/sigma-specification) — rule, filter, and correlation rule formats (v2; correlation types: `event_count`, `value_count`, `temporal`, `temporal_ordered`; spec v2.1.0 also defines `value_sum`/`value_avg`/`value_percentile`).

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Convert/validate Sigma | [pySigma](https://github.com/SigmaHQ/pySigma) + [sigma-cli](https://github.com/SigmaHQ/sigma-cli) | LGPL-2.1; backends for Splunk, KQL, Elastic, etc. |
| Run Sigma on EVTX offline | [Hayabusa](https://github.com/Yamato-Security/hayabusa) (AGPL-3.0), [Chainsaw](https://github.com/WithSecureOpenSource/chainsaw) (GPL-3.0) | Quick TP checks against captured logs |
| True-positive generation | [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team) | MIT; small ATT&CK-mapped tests; lab hosts only |
| Recorded attack telemetry | [OTRF Security-Datasets](https://github.com/OTRF/Security-Datasets) | MIT; replayable logs when no lab; updates are rare |
| Coverage mapping | [ATT&CK Navigator](https://github.com/mitre-attack/attack-navigator) (Apache-2.0), [DeTT&CT](https://github.com/rabobank-cdc/DeTTECT) (GPL-3.0) | Data source quality and detection coverage layers |
| YARA string candidates | [yarGen](https://github.com/Neo23x0/yarGen) | Generates strings with goodware filtering; always hand-edit |
| Reference rules | [Elastic detection-rules](https://github.com/elastic/detection-rules), [Splunk Security Content](https://research.splunk.com/) | Elastic License 2.0 / Apache-2.0; tested rules with docs |
| Analytics ideas | [MITRE CAR](https://car.mitre.org/) | Pseudocode analytics mapped to ATT&CK |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Validate Sigma, pick logsources | [sigma-mcp-server](https://github.com/SigmaHQ/sigma-mcp-server) | Official (SigmaHQ), MIT; pySigma validators; new, small project |
| Splunk searches (SPL) | [MCP Server for Splunk Platform](https://help.splunk.com/en/splunk-cloud-platform/mcp-server-for-splunk-platform/2.2/about-splunk-mcp-server/about-mcp-server-for-splunk-platform) | Official (Splunk), [Splunkbase app](https://splunkbase.splunk.com/app/7931); Enterprise/Cloud (paid); token bound to a read-only role |
| Elastic queries (ES\|QL) | [Agent Builder MCP endpoint](https://www.elastic.co/docs/explore-analyze/ai-features/agent-builder/mcp-server) | Official (Elastic), Elastic 9.2+ or Serverless; replaces the deprecated mcp-server-elasticsearch |
| Sentinel KQL hunting | [Sentinel MCP server](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-overview) | Official (Microsoft), remote; Sentinel data lake (paid); Entra auth, least-privilege role |
| Google SecOps, SOAR, Threat Intelligence | [mcp-security](https://github.com/google/mcp-security) | Official (Google), Apache-2.0; Chronicle, SOAR, GTI, SCC servers, local or remote (paid products) |

## Learning (books, courses, guides)
- [Palantir Alerting and Detection Strategy framework](https://github.com/palantir/alerting-detection-strategy-framework) — template for documenting a detection (goal, blind spots, triage).
- [The Pyramid of Pain](https://detect-respond.blogspot.com/2013/03/the-pyramid-of-pain.html) (David Bianco) — original IOC durability model.
- [Detection Engineering Weekly](https://www.detectionengineering.net/) — newsletter on practice and tooling.
- *Practical Threat Detection Engineering* (Packt, 2023) — detection lifecycle and detection-as-code.

## Communities / where experts answer
- [SigmaHQ GitHub discussions](https://github.com/SigmaHQ/sigma/discussions) — rule and taxonomy questions.
- [Suricata forum](https://forum.suricata.io/) — signature writing and performance.
