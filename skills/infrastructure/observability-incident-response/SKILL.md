---
name: observability-incident-response
description: Production reliability — instrumenting services with logs, metrics, and traces; SLOs and alerting that page on symptoms; and running incidents from triage through mitigation to blameless postmortem. Use when adding monitoring or alerts, defining SLOs, debugging a production issue, handling an outage, or writing a postmortem. Also when on-call gets paged at night by noisy alerts (CPU spikes) that don't matter. Mots-clés FR — supervision, observabilité, monitoring, métriques, journaux (logs), alerting, astreinte, incident en production, panne, post-mortem, objectifs de niveau de service (SLO), analyse de cause racine, gestion de crise, mise en production, alertes inutiles, trop d'alertes, réveillé la nuit, fatigue d'alerte, faux positifs
license: MIT
---

# Observability and Incident Response

## Instrument

- **Metrics**: RED for services (Rate, Errors, Duration histograms, not averages), USE for
  resources. Keep label cardinality bounded (no user IDs/URLs with IDs as labels).
- **Logs**: structured (JSON), with timestamp, level, service, request/trace ID, and the
  relevant entity IDs. Log decisions and failures, not every line. Never log secrets or PII.
- **Traces**: OpenTelemetry; propagate W3C `traceparent` across every hop (HTTP headers,
  queue message headers). Spans around external calls with their attributes.
- Follow OTel **semantic conventions** (`service.name`, `service.version`,
  `deployment.environment.name`, `http.request.method`, `http.response.status_code`) so
  dashboards and backends work without remapping. Put `trace_id`/`span_id` in every log line and
  attach exemplars to latency histograms to jump from a spike to a trace.
- Route telemetry through an **OTel Collector** (batching, retry, PII redaction, tail sampling).
  Head sampling in the SDK drops the rare errors you need; tail-sample to keep all error and
  slow traces plus a small share of the rest.
- Every external call has a timeout and emits latency/error metrics.

## SLOs and alerts

- SLI = good events / valid events (e.g. requests < 300 ms and non-5xx). SLO = target over a
  window (99.9% over 30 days → 43 min error budget).
- **Page on symptoms users feel** (SLO burn), not causes (CPU 90%). Multi-window burn-rate
  alerts (SRE Workbook; short window = 1/12 of long, both must fire):

  | Budget spent | Long / short window | Burn rate | Action |
  |---|---|---|---|
  | 2% | 1 h / 5 min | 14.4 | Page |
  | 5% | 6 h / 30 min | 6 | Page |
  | 10% | 3 d / 6 h | 1 | Ticket |

- Low-traffic services make burn alerts flap (one error = big %): add synthetic probes, require
  a minimum event count in the rule, or alert on longer windows.
- Every page must be actionable, link a runbook, and be rare. Alert fatigue destroys response
  quality. Delete or demote alerts nobody acts on.

## During an incident

1. **Declare** early; declare if any holds: a second team is needed, users can see it, or it
   is unresolved after ~1 h of focused work. Assign an incident commander (coordinates,
   doesn't debug), an ops lead (the only one changing production), and a comms owner. Hand
   off roles explicitly ("you are now IC"), never implicitly.
2. **Mitigate before root-causing**: roll back the last deploy/config/flag, fail over, shed
   load, scale up. "What changed?" is the first question: deploys, config, traffic, dependencies,
   certificates, quotas.
3. Scope impact: who/what is affected, since when (graphs), is it getting worse.
4. Keep a timestamped log of observations and actions in the incident channel.
5. Communicate status at a fixed cadence even if "no news".
6. Verify recovery on the SLI, not on "the error stopped in my terminal".

## Postmortem (blameless)

Write one when there was user-visible impact beyond the agreed threshold, any data loss, an
on-call intervention (rollback, traffic reroute), resolution time above target, or a monitoring
failure (humans noticed first). Agree these triggers before incidents happen.


Summary and impact (duration, users, SLO budget burned) → timeline → root cause(s) and
contributing factors (5 whys / causal analysis; usually several) → what went well/poorly →
detection (how was it found; could alerting have caught it sooner?) → action items, each with
owner, priority, and ticket, favoring systemic fixes (guardrails, automation, tests) over
"be more careful".

For dashboard layout and chart design, see `data-visualization`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Instrumentation: every service emits RED metrics, structured logs with trace IDs, and
propagated traces using semantic conventions. Alerting: each page maps to an SLO burn or a
clear user symptom, links a runbook, and was test-fired. Incident: recovery is verified on the
SLI, and the postmortem has owned, ticketed action items.
