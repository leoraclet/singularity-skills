# Observability and Incident Response: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OpenTelemetry docs](https://opentelemetry.io/docs/) — SDKs, context propagation, semantic conventions, Collector.
- [Prometheus docs](https://prometheus.io/docs/) — metric types, naming, [histograms](https://prometheus.io/docs/practices/histograms/), alerting rules.
- [Google SRE books](https://sre.google/books/) — SRE Book and Workbook online; SLOs, monitoring, incident management, postmortems.
- [SRE Workbook: Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) — multi-window, multi-burn-rate alerts.
- [OpenTelemetry semantic conventions](https://opentelemetry.io/docs/specs/semconv/) — standard attribute names for HTTP, DB, messaging, resources.
- [OpenTelemetry: sampling](https://opentelemetry.io/docs/concepts/sampling/) — head vs tail sampling trade-offs.
- [SRE Book: Managing Incidents](https://sre.google/sre-book/managing-incidents/) and [Postmortem Culture](https://sre.google/sre-book/postmortem-culture/) — roles, declare criteria, postmortem triggers.
- [OpenSLO](https://openslo.com/) — vendor-neutral SLO specification.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Metrics | Prometheus, [VictoriaMetrics](https://victoriametrics.com/) | Apache-2.0; VictoriaMetrics for scale/long retention |
| Dashboards, logs, traces | [Grafana](https://grafana.com/docs/), Loki, Tempo | AGPL-3; free cloud tier |
| Tracing backend | [Jaeger](https://www.jaegertracing.io/) | Apache-2.0; OTLP native |
| SLO rule generation | [Sloth](https://sloth.dev/), [Pyrra](https://pyrra.dev/) | Apache-2.0; burn-rate alerts from an SLO spec |
| Error tracking | [Sentry](https://sentry.io/) | FSL source-available self-host, free tier |
| Hosted observability | Datadog (paid), [Honeycomb](https://www.honeycomb.io/) (free tier) | Industry standard / high-cardinality event analysis |
| Paging and on-call | PagerDuty, Grafana OnCall, incident.io | (paid, free tiers) |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Prometheus, Loki, dashboards, Grafana incidents and OnCall | [mcp-grafana](https://github.com/grafana/mcp-grafana) | Official (Grafana Labs), Apache-2.0; scope with a Viewer service-account token; stdio or HTTP |
| MetricsQL / PromQL on VictoriaMetrics | [mcp-victoriametrics](https://github.com/VictoriaMetrics/mcp-victoriametrics) | Official (VictoriaMetrics), Apache-2.0; read-only queries |
| Errors, issues, releases | [Sentry MCP](https://docs.sentry.io/product/sentry-mcp/) | Official (Sentry); remote with OAuth; free tier |
| Incidents, on-call, services | [PagerDuty MCP](https://support.pagerduty.com/main/docs/pagerduty-mcp-server-integration-guide) | Official (PagerDuty), (paid); remote; old self-hosted repo is archived |
| Datadog metrics, logs, monitors | [Datadog MCP server](https://docs.datadoghq.com/mcp_server/) | Official (Datadog), (paid); remote |

## Learning (books, courses, guides)
- [PagerDuty Incident Response guide](https://response.pagerduty.com/) — free; incident commander, roles, comms cadence.
- [Postmortem templates collection](https://github.com/dastergon/postmortem-templates) — real-world templates from Google, Atlassian, others (stable, low activity).
- Majors, Fong-Jones, Miranda, *Observability Engineering* (O'Reilly) — events, high cardinality, SLO-driven debugging.
- [Brendan Gregg: USE method](https://www.brendangregg.com/usemethod.html) — resource metrics; pair with RED for services.
- [Atlassian incident management handbook](https://www.atlassian.com/incident-management) — process, severity levels, blameless postmortems.

## Communities / where experts answer
- [CNCF Slack](https://slack.cncf.io/) — `#opentelemetry`, `#prometheus` channels.
- [Grafana Community](https://community.grafana.com/) — dashboards, Loki, Tempo questions.
