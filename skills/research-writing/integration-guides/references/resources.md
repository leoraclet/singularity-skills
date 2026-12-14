# Integration Guides and Interface Documents: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html) — HTTP API interface definitions
- [AsyncAPI](https://www.asyncapi.com/) — event and message-driven interface definitions (MQTT, Kafka, AMQP)
- [Protocol Buffers](https://protobuf.dev/) — schema-first message formats with compatibility rules
- [JSON Schema](https://json-schema.org/) — data contracts with types, units, and ranges
- [SystemRDL 2.0 (Accellera)](https://www.accellera.org/downloads/standards/systemrdl) — register map source of truth
- [IP-XACT, IEEE 1685](https://www.accellera.org/downloads/ieee) — standard XML for IP blocks and registers (free via IEEE GET program)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) — interface management and ICD practice
- [RFC 2119 / RFC 8174](https://www.rfc-editor.org/rfc/rfc8174) — MUST/SHOULD/MAY wording in specifications
- [Semantic Versioning](https://semver.org/) — interface version and compatibility rules

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Timing diagrams | [WaveDrom](https://wavedrom.com/) | MIT; text-based, renders in docs |
| Register map generation (docs + C headers + HDL) | [PeakRDL](https://peakrdl.readthedocs.io/) | LGPL/GPL by module; from SystemRDL |
| Register maps from YAML/JSON | [Corsair](https://github.com/esynr3z/corsair) | MIT; lighter alternative, archived (1.x frozen): prefer PeakRDL for new work |
| Sequence and state diagrams | [Mermaid](https://mermaid.js.org/) / [PlantUML](https://plantuml.com/) | MIT / GPL; versioned with the doc |
| API reference rendering | [Redoc](https://github.com/Redocly/redoc) / [Swagger UI](https://swagger.io/tools/swagger-ui/) | MIT / Apache-2.0 |
| Contract breaking-change checks | [oasdiff](https://github.com/oasdiff/oasdiff) / [buf breaking](https://buf.build/docs/breaking/) | Apache-2.0; fail CI on incompatible changes |
| Contract tests between teams | [Pact](https://docs.pact.io/) | MIT; consumer-driven contract testing |
| Protocol traces for troubleshooting | [Wireshark](https://www.wireshark.org/) / [sigrok PulseView](https://sigrok.org/) | GPL; network and logic-analyzer decodes |
| Pinout and wiring diagrams | [WireViz](https://github.com/wireviz/WireViz) | GPL-3.0; harness/cable docs from YAML |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Sequence and state diagrams | [mcp-mermaid](https://github.com/hustcc/mcp-mermaid) | Community, MIT; local render to SVG/PNG; stdio |
| Editable block and wiring diagrams | [draw.io MCP](https://github.com/jgraph/drawio-mcp) | Official (JGraph), Apache-2.0; XML, CSV or Mermaid in, editable .drawio out; hosted app server or local tool server |
| Guides kept in Confluence | [Atlassian Remote MCP](https://support.atlassian.com/rovo/docs/getting-started-with-the-atlassian-remote-mcp-server/) | Official (Atlassian), remote OAuth; Confluence and Jira; (paid) Atlassian Cloud |

No mature MCP server as of Nov 2026 for WaveDrom, PeakRDL, oasdiff, Pact or WireViz; run their CLIs.

## Learning (books, courses, guides)
- [Stripe API docs](https://docs.stripe.com/) — widely cited model of quickstart, concepts, and reference integration docs
- [Zephyr porting guides](https://docs.zephyrproject.org/latest/hardware/porting/index.html) — model of a HAL/board porting guide
- [Google API Design Guide](https://cloud.google.com/apis/design) — consistent resource, error, and versioning conventions
- *Docs for Developers* (Bhatti et al.) — integration-focused developer documentation

## Communities / where experts answer
- [Write the Docs Slack](https://www.writethedocs.org/slack/) — API documentation channel
- [EEVblog forum](https://www.eevblog.com/forum/) — hardware interface and bring-up questions
