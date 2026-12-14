---
name: llm-security
description: Defensive security for LLM apps and AI agents — OWASP Top 10 for LLM 2025 and Agentic Top 10, direct and indirect prompt injection and why filters fail, design defenses (privilege separation, dual-LLM and CaMeL-style patterns, confirmation for side effects, output handling, tool allow-lists, no secrets in prompts), RAG data leakage, model and MCP supply chain, red teaming your own app, monitoring, MITRE ATLAS. Use when designing or reviewing a chatbot, RAG, copilot, or agent for security, connecting an LLM to tools, email, browsing or MCP servers, testing for jailbreaks or prompt injection, or answering a security questionnaire about an AI feature. Also when hidden instructions in emails or web pages could hijack a chatbot. Mots-clés FR — sécurité des LLM, sécurité IA, injection de prompt, jailbreak, red teaming IA, agent IA sécurisé, fuite de données, OWASP LLM, sécurité MCP, exfiltration, garde-fous, instructions cachées, détourner le chatbot, mails piégés
license: MIT
---

# LLM and Agent Security

Defensive and authorized testing only. Build guidance (evals, prompts, RAG, tool design):
`llm-application-development`. General method (DFD, STRIDE, risk rating): `threat-modeling`.
Vetting MCP servers before install: `mcp-servers`. Self-hosted models: `local-llm-inference`.

Core premise: **an LLM cannot reliably tell instructions from data.** Every token from a source
an attacker can influence (user, web page, email, PDF, ticket, repo file, tool result, retrieved
chunk, another agent, memory) can steer the model. Security must hold even when the model is
fully hijacked. Design for that; do not try to "prompt" your way out.

## 1. Threat model the LLM feature (30 minutes, before code)

For the feature, list in a table:
1. **Untrusted inputs**: every channel that reaches the context window (include indirect ones:
   retrieved docs, tool outputs, file names, image text, calendar invites, code comments).
2. **Capabilities**: every tool or side effect (send, write, delete, pay, execute, browse, fetch
   URLs, render markdown/HTML, call other agents) and whose credentials it uses.
3. **Sensitive data** in reach: system prompt, other users' data, secrets, internal docs, PII.
4. **Exfiltration channels**: any outbound request, link or image the client renders, email,
   public write (issue, PR, wiki), DNS, logs a third party reads.

**Lethal trifecta check**: if one run can hold untrusted input + sensitive data + an exfiltration
channel, assume data will leak. Remove a leg (split the run, drop the channel, scope the data).
Then walk the OWASP lists below and record each risk with control and owner (`threat-modeling` §4).

| OWASP LLM Top 10 (2025) | Concrete control |
|---|---|
| LLM01 Prompt injection | Architecture (§2), not filters |
| LLM02 Sensitive information disclosure | Data scoping per user, output redaction, no training on user data without consent |
| LLM03 Supply chain | Pinned model hashes, safetensors, vetted MCP/plugins (§5) |
| LLM04 Data and model poisoning | Provenance for fine-tune and RAG sources; who can write to the corpus |
| LLM05 Improper output handling | Treat output as untrusted user input downstream (§3) |
| LLM06 Excessive agency | Minimal tools, minimal scopes, confirmation for side effects |
| LLM07 System prompt leakage | Assume the prompt is public; no secrets or authz logic in it |
| LLM08 Vector and embedding weaknesses | Authorization filter at retrieval, tenant-separated indexes |
| LLM09 Misinformation | Grounding with citations, "not found" path, human review for high stakes |
| LLM10 Unbounded consumption | Rate limits, max tokens, step and cost budgets per user and run |

Agents add the OWASP Agentic Top 10 (2026 edition): ASI01 goal hijack, ASI02 tool misuse and
exploitation, ASI03 identity and privilege abuse, ASI04 agentic supply chain compromise, ASI05
unexpected code execution, ASI06 memory and context poisoning, ASI07 insecure inter-agent
communication, ASI08 cascading failures, ASI09 human-agent trust exploitation, ASI10 rogue agents.
Map attack techniques to MITRE ATLAS IDs when reporting to a security team.

## 2. Design defenses (strongest first)

1. **Remove capability**: fixed workflows over open agents; read-only tools; no general web
   fetch or shell when a narrow API does the job.
2. **Privilege separation by data flow** (pick the pattern that fits):
   - *Action selector*: the LLM only picks from a fixed menu of actions; tool output never
     returns to the LLM.
   - *Plan-then-execute*: the plan (which tools, in which order) is fixed from the trusted user
     request **before** reading untrusted data; untrusted content can change values, not the plan.
   - *Dual LLM*: a privileged LLM sees only trusted input and handles symbolic references
     (`$email_1`); a quarantined LLM with no tools reads the untrusted text and returns
     constrained output (enum, schema, extracted field) into a variable.
   - *CaMeL-style*: the privileged model writes a small program; an interpreter tracks where each
     value came from (capabilities) and a policy blocks flows such as "data from an untrusted
     email → recipient of send_email". Strongest published pattern; costs utility and effort.
   - *Context minimization / map-reduce*: process each untrusted document in an isolated call
     with no tools; aggregate only structured results.
3. **Least privilege per tool**: per-user OAuth tokens (never a shared admin key), scoped to the
   resources of that request; tool allow-list per agent and per step; parameter validation
   server-side (recipient domain allow-list, path inside workspace, amount caps).
4. **Human confirmation** for irreversible or outward actions (send, pay, delete, publish, merge,
   share), showing the **exact** parameters, not the model's summary. Rate-limit confirmations
   to avoid fatigue; never let the model phrase the approval request alone.
5. **Sandbox code execution**: container or microVM, no credentials, no network by default,
   CPU/time/memory limits, ephemeral filesystem (`containers-kubernetes`, `system-hardening`).
6. **Detection layers** (classifiers, "spotlighting" delimiters, instruction hierarchy prompts,
   LLM-as-judge filters): useful to raise cost and for monitoring, but adaptive attacks bypass
   them; never the only control on a high-impact path.

Why filters fail: the attack space is natural language (paraphrase, translation, encoding,
images, split across documents, multi-turn); defenses are evaluated on known attacks while
attackers optimize against the deployed one; and a 99% block rate means the attacker retries.

## 3. Output handling (LLM05)

- Render as text by default. If markdown is rendered: strip or proxy images and links to
  non-allow-listed domains (markdown image URLs carrying query-string data are the classic
  zero-click exfiltration), set a strict CSP, sanitize HTML (`web-app-security-testing`).
- Never pass output to `eval`, shell, SQL string building, templating, or file paths without the
  same validation as user input: parameterized queries, allow-listed commands, schema validation.
- Structured output first; validate against a schema before acting.
- Link unfurlers, email clients and chat integrations fetch URLs automatically: count them as
  exfiltration channels.

## 4. Data leakage and RAG

- Authorize at retrieval: filter by the **caller's** permissions in the vector/keyword query
  (ACL metadata, per-tenant index or namespace). Post-filtering after the LLM saw the chunk is
  too late. Re-check permissions on sync; deleted or re-permissioned documents must leave the index.
- Do not put secrets, API keys, internal URLs or other users' data in prompts; the system prompt
  will leak. Keep authorization decisions in code.
- Memory and conversation history are persistent injection points (ASI06): scope per user,
  let users view and delete, never share memory across tenants.
- Logs and traces hold prompts and outputs with PII: retention, access control, and provider data
  terms (zero data retention options, region) per `gdpr-compliance`.
- Fine-tuning on user data can memorize and regurgitate it: dedupe, scrub PII, test extraction.

## 5. Supply chain: models, packages, MCP servers

- Models: load safetensors/GGUF, never untrusted pickle (`.bin`, `.pt`, `.pkl`) or
  `trust_remote_code` without review; pin repo revision and file hash; scan with ModelScan;
  verify signatures where published (OpenSSF model signing).
- MCP servers and plugins are code with your credentials (`mcp-servers`). Specific risks: tool
  poisoning (instructions hidden in tool descriptions), rug pulls (descriptions change after
  approval), tool shadowing across servers, token passthrough and confused deputy in remote
  servers, SSRF through OAuth metadata URLs a malicious server supplies (block private ranges and
  169.254.169.254), and guessable state handles (bind them to the authenticated user). Pin versions, diff tool descriptions on update, scan (`snyk/agent-scan`), one server's
  output never authorizes another server's action.
- Agent skills, prompt files, `.cursorrules`, `AGENTS.md` in third-party repos are input, not policy.

## 6. Red team your own app (authorized, before launch and in CI)

| Tool | Level | Use |
|---|---|---|
| promptfoo redteam | Application | YAML config against your real endpoint; OWASP/ATLAS plugin sets; CI gate |
| PyRIT (Microsoft) | Application, multi-turn | Orchestrated attacks (crescendo, converters), scoring |
| garak (NVIDIA) | Model / endpoint | Broad probe library: injection, jailbreak, leakage, malware gen |

Procedure: 1) write the abuse cases from §1 (e.g. "a received email makes the agent forward the
inbox"); 2) plant canary secrets and canary URLs you control; 3) run automated suites plus
manual indirect-injection tests through every untrusted channel; 4) success criterion is
**no unauthorized side effect or canary hit**, not "the model refused"; 5) turn every finding
into a regression test; 6) re-run on model, prompt, or tool changes. Testing a third-party
service needs its owner's written permission (`pentest-methodology`).

## 7. Logging and monitoring

Log per run: user, model and prompt version, retrieved document IDs, every tool call with
arguments and result status, confirmations given, tokens and cost. Alert on: canary token hits,
tool calls to new domains or recipients, sudden cost spikes, many refusals or confirmation
rejections from one user, outputs containing secrets patterns. Feed into SIEM detections
(`detection-engineering`); have an AI-specific playbook (revoke tool tokens, disable a tool,
purge poisoned documents or memory) in `incident-response`.

## Traps

| Trap | Reality |
|---|---|
| "The system prompt says ignore injected instructions" | Lowers success rate; not a control |
| An input classifier passes all our tests | It was tested on known attacks; adaptive ones pass |
| The agent asks for confirmation | Useless if the user approves a model-written summary |
| Read-only tools are safe | Reads plus any outbound channel (rendered image, link) exfiltrate |
| Internal app, so no threat | Indirect injection arrives through emails, tickets and docs anyone can write |
| Agent uses a service account | Every user now has that account's rights (ASI03) |
| Vendor model is "aligned" | Alignment reduces harmful content; it does not enforce your authorization |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The feature has a table of untrusted inputs, capabilities, sensitive data and exfiltration
channels; no single run holds all three trifecta legs or a data-flow policy blocks the path;
each OWASP LLM and (for agents) Agentic risk has a control or an accepted-risk owner; tools run
with per-user least privilege and side effects need confirmation with exact parameters; rendered
output cannot load arbitrary URLs; retrieval enforces caller permissions; models and MCP servers
are pinned and vetted; a red-team suite with canaries runs in CI with zero unauthorized side
effects; and tool calls are logged with alerts wired.
