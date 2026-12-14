---
name: software-architecture
description: Designing systems and modules — eliciting requirements and quality attributes, choosing boundaries and data flow, evaluating trade-offs, and recording decisions in design docs and ADRs. Use when designing a new system or major feature, choosing between architectures or technologies, writing a design doc or RFC, or evaluating whether a design will scale or be maintainable. Also for monolith vs microservices and whether to split an app into services. Mots-clés FR — architecture logicielle, conception de système, dossier de conception, choix technique, compromis, exigences non fonctionnelles, évolutivité, montée en charge, maintenabilité, décisions d'architecture, découpage en modules, nouveau projet, monolithe ou microservices, découper en services, peser les compromis
license: MIT
---

# Software Architecture

Architecture is the set of decisions that are expensive to change. Spend effort in proportion
to that cost; keep everything else easy to change.

## 1. Requirements first

- **Functional**: the 3-7 core use cases, written as actor → action → outcome.
- **Quality attributes, quantified**: latency (p99 target), throughput, availability (SLO),
  data volume and growth, consistency needs, security/compliance, cost ceiling, team size and
  skills. "Fast" and "scalable" are not requirements; "p99 < 200 ms at 2k rps" is.
- **Constraints**: existing systems, languages, deadlines, regulations.
- Rank the quality attributes. Designs trade them against each other, so you need the order.
- Write each top attribute as a **scenario** (SEI form): source → stimulus → environment →
  artifact → response → **response measure**. E.g. "a node crash (stimulus) during peak
  (environment) on the order service (artifact): requests fail over (response) with < 1% errors
  for < 30 s (measure)". Unmeasurable scenarios can't be evaluated; fix them first.

## 2. Design

- Start with the **simplest architecture that meets the ranked requirements**: usually a
  modular monolith with one database. Distribute only for a stated reason (independent scaling,
  team autonomy, fault isolation, regulatory boundary).
- Draw the **data flow**: where data is created, stored (source of truth), transformed, cached,
  and read. Most architecture bugs are ownership/consistency bugs in this picture.
- Define **module boundaries by change**: things that change together live together; hide each
  volatile decision (DB choice, vendor, format) behind one interface.
- Specify each boundary contract: API shape, error semantics, idempotency, versioning, timeouts.
- Design failure explicitly: what happens when each dependency is slow, down, or returns
  garbage? (timeouts, retries with backoff + jitter, circuit breaking, idempotency keys,
  backpressure, graceful degradation).

## 3. Evaluate

- Walk each core use case and each quality-attribute scenario through the design
  ("at 10× load, what saturates first?", "region down: what's lost?").
- Compare ≥2 alternatives (including the boring one) on the ranked attributes. Name the
  trade-off you're accepting.
- Back-of-envelope capacity math: requests/s × payload, storage/year, connection counts.

## 4. Record

Design doc: context → goals/non-goals → design (diagram + data flow + contracts) →
alternatives considered → cross-cutting concerns (security, privacy, observability, cost) →
risks and mitigations → rollout/migration plan → open questions. A few pages; longer docs
don't get read. Long-lived system documentation: arc42 sections, filled only where useful.

Diagrams (C4): system context + container views cover most needs; add component views only
for complex containers. Every diagram has a title naming type and scope, a legend, each
element's type, responsibility, and technology, and one-way arrows labeled with intent and
protocol ("publishes OrderPlaced via Kafka", never just "uses"). Keep them as code next to the
docs (Structurizr DSL, Mermaid).

ADR for each one-way-door decision (one page): **Context, Options considered, Decision,
Consequences** (good and bad), Status (proposed → accepted → superseded by NNNN). One decision
per ADR; an accepted ADR is not edited, a new ADR supersedes it and both link to each other.
Store next to the code (`docs/adr/NNNN-title.md`).

## Smells

Distributed monolith (services that must deploy together) · shared database written by many
services · synchronous call chains >3 deep · "generic platform" with one user · no stated
non-goals · no failure modes section · resume-driven technology choices.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Top quality attributes are ranked and written as measurable scenarios, every core use case and
scenario has been walked through the design, at least two alternatives were compared with the
accepted trade-off named, failure modes are designed per dependency, and each one-way-door
decision has an ADR.
