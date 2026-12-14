# Threat Modeling: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/) — values, principles, and anti-patterns.
- [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) — the four-question process in practice.
- [LINDDUN](https://linddun.org/) — privacy threat categories and threat trees.
- [MITRE CAPEC](https://capec.mitre.org/) — attack patterns to seed "what can go wrong".
- [MITRE ATT&CK](https://attack.mitre.org/) — real adversary techniques for realistic attacker profiles.
- [OWASP GenAI Security Project](https://genai.owasp.org/) — Top 10 for LLM applications and agentic AI threats.
- [MITRE ATLAS](https://atlas.mitre.org/) — adversarial ML tactics and case studies.
- [SLSA](https://slsa.dev/) — supply-chain threats and build provenance levels for CI/CD models.
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — current LLM risk list to seed ML/LLM threats.
- [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) — Simon Willison; private data + untrusted content + exfiltration channel.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| DFD and STRIDE diagrams | [OWASP Threat Dragon](https://www.threatdragon.com/) | Apache-2.0; web/desktop, threats attached to elements |
| Threat model as code (Python) | [pytm](https://github.com/OWASP/pytm) | OWASP; generates DFDs and threat lists from code |
| Threat model as code (YAML) | [Threagile](https://threagile.io/) | MIT; risk rules over a YAML architecture model |
| Windows-centric DFD + STRIDE | Microsoft Threat Modeling Tool | Free, proprietary, Windows only |
| Diagrams in docs | [Mermaid](https://mermaid.js.org/) | MIT; DFDs that live next to `SECURITY_MODEL.md` |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Guided STRIDE model with code checks | [threat-modeling-mcp-server](https://github.com/awslabs/threat-modeling-mcp-server) | AWS Labs, Apache-2.0; writes model files locally |

Threat Dragon, pytm and Threagile have no MCP server; generate their models as code.

## Learning (books, courses, guides)
- *Threat Modeling: Designing for Security* (Shostack, Wiley, 2014) — the reference text for STRIDE and the four questions.
- *Threats: What Every Engineer Should Learn from Star Wars* (Shostack, Wiley, 2023) — threat categories explained for engineers.
- *Threat Modeling: A Practical Guide for Development Teams* (Tarandach, Coles; O'Reilly, 2020) — methodologies compared, continuous threat modeling.
- [Shostack + Associates resources](https://shostack.org/resources/threat-modeling) — free guides, Elevation of Privilege card game.

## Communities / where experts answer
- [Threat Modeling Connect](https://www.threatmodelingconnect.com/) — practitioner community and events.
- OWASP Slack `#threat-modeling` channel — tool and method questions.
