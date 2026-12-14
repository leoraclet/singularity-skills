---
name: threat-modeling
description: Structured threat modeling of systems, features, and architectures — scoping, data-flow diagrams and trust boundaries, STRIDE per element, attacker profiles, risk rating, mitigations, and keeping the model current — grounded in real code and configs. Use when designing a new system or feature, doing a security design review, preparing for an audit or certification, analyzing attack surface, or modeling threats for web, cloud, embedded/IoT, ML/LLM, or CI/CD systems. Also when asking what could go wrong security-wise with a new service or microservice design. Mots-clés FR — modélisation des menaces, analyse de risques, scénarios d'attaque, surface d'attaque, schéma de flux de données, revue d'architecture de sécurité, sécurité dès la conception, homologation, mesures de sécurité, EBIOS, évaluation des risques, qu'est-ce qui pourrait mal tourner, sécurité d'un nouveau service, conception sécurisée
license: MIT
---

# Threat Modeling

Four questions (Shostack): **What are we working on? What can go wrong? What are we going to
do about it? Did we do a good job?**

## 1. Model the system

- Scope: what's in, what's out, assumptions (e.g. "cloud provider is trusted").
- **Assets**: data (classify: credentials, PII, payment, IP, keys), capabilities (send money,
  deploy code, actuate hardware), availability needs.
- **Data-flow diagram**: external entities, processes, data stores, data flows, and **trust
  boundaries** (where privilege or control changes: internet → API, app → DB, tenant A → shared
  service, firmware → radio, CI → production).
- Ground it: for each component, cite the code/config that defines it (file:line, IaC
  resource). Record what you read, what you only skimmed, and boundaries you couldn't map.
  Those are coverage gaps, reported as such.

## 2. Identify threats

- **Attackers**: pick 2-4 realistic profiles from what the system holds and how exposed it
  is (anonymous internet user, authenticated malicious tenant, insider with read access,
  compromised dependency, attacker with physical access to the device, nation-state only if
  the assets warrant it).
- **STRIDE per element / per flow crossing a boundary**:

| Threat | Property violated | Typical question |
|---|---|---|
| Spoofing | Authentication | Can someone pretend to be this user/service/device? |
| Tampering | Integrity | Can data/code/config be modified in transit, at rest, in the update path? |
| Repudiation | Non-repudiation | Can an action be denied for lack of audit trail? |
| Information disclosure | Confidentiality | Can data leak via API, logs, errors, side channels, backups? |
| Denial of service | Availability | Can someone exhaust resources, lock accounts, brick the device? |
| Elevation of privilege | Authorization | Can someone gain rights they shouldn't have? |

- Add domain lenses where relevant: **LINDDUN** for privacy; attack trees for high-value goals;
  for **embedded/IoT**: debug ports, firmware extraction, update signing, physical tampering,
  radio interfaces; for **ML/LLM**: prompt injection via retrieved content, training data
  poisoning, model exfiltration, tool-use authority (OWASP Top 10 for LLM Applications, MITRE
  ATLAS). An agent that combines private data access, untrusted content, and an outbound
  channel ("lethal trifecta") can be steered to exfiltrate: rate it high unless one leg is removed; for **CI/CD**: build injection, secrets in
  pipelines, artifact provenance.
- Each threat is written as **"An attacker with [capability] can [action] on [component] to
  achieve [impact]"**, with the evidence (file:line or design element).

## 3. Challenge before keeping

For each threat: look for the existing control (grep for it, read it; don't list a control
you haven't confirmed) and for counter-evidence. A threat about a missing control is labeled
"absence of control" explicitly. Verify mechanism semantics rather than assuming (e.g. what a
YAML permission mode or a transaction decorator actually does). Merge duplicates only after
checking they really share a root cause.

## 4. Rate and decide

Rate likelihood (attacker capability needed, exposure, existing controls) × impact (asset
value, blast radius). Use a simple High/Medium/Low matrix, or CVSS/DREAD if the organization
requires it. For each threat decide: **mitigate** (specific control + owner), **eliminate**
(remove the feature/data), **transfer**, or **accept** (named risk owner, recorded reason).

Prefer mitigations at the boundary and by design: least privilege, input validation at
trust boundaries, authenticated encryption, signed updates, tenant isolation, secure defaults.

## 5. Output and upkeep

Deliverable: scope and assumptions · DFD (Mermaid or diagram) · assets · attacker profiles ·
threat table (ID, STRIDE category, description, evidence, existing controls, rating,
decision, owner) · coverage gaps · top recommendations.

Keep it alive: a short `SECURITY_MODEL.md` with numbered invariants ("INV-3: every object
fetch is scoped by tenant_id; enforced by `TenantQuerySet`"), accepted risks, and out-of-scope
items gives reviewers and tools a fixed reference. Revisit it when architecture, trust
boundaries, or dependencies change (drift review: stale threats, invalidated assumptions, new
surfaces).

IoT device credentials, MQTT ACLs and EU IoT security rules (EN 303 645, RED, CRA): see `iot-connectivity`.
Turning threats into an ISMS risk register, SoA and audit evidence (ISO 27001, EBIOS RM, NIS2): `security-compliance`.

When attacks can cause physical harm, pair the threat model with `functional-safety` (HARA) and the domain standards in `automotive-electronics` (ISO/SAE 21434) or `industrial-automation-plc` (IEC 62443).
LLM and agent threats in depth (OWASP LLM and Agentic Top 10, design patterns, red teaming): see `llm-security`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Every trust boundary in scope is on the DFD with cited code/config, each kept threat has a
confirmed control or a decision with an owner, coverage gaps are listed, and the model has a
named trigger for its next review.
