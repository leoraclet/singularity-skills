---
name: llm-application-development
description: Building reliable applications on large language models — prompt and context design, structured outputs, tool use and agent loops, retrieval-augmented generation (chunking, hybrid search, reranking), evaluation sets and regression testing, guardrails against prompt injection, cost and latency control (caching, model routing), and observability. Use when building a chatbot, RAG system, agent, extraction or classification pipeline on an LLM API, debugging bad or inconsistent model outputs, or designing LLM evals. Also for judging the quality of answers from a GPT, Claude, or open-model agent. Mots-clés FR — application LLM, grand modèle de langage, IA générative, agent IA, chatbot, agent conversationnel, RAG, génération augmentée par récupération, ingénierie des prompts, évaluation de modèle, injection de prompt, coût et latence, sorties structurées, évaluer les réponses, agent basé sur GPT, qualité des réponses
license: MIT
---

# LLM Application Development

Provider-neutral. For a specific provider's API parameters, model names, and limits, read that
provider's current docs (`source-driven-development`); they change often.
Evaluation method details: `ml-engineering` §6.

## 1. Start from an eval, not a prompt

Collect 20-50 real inputs (real failures first) with expected outputs or gradable properties
before tuning; grow to hundreds. Every change (prompt, model, retrieval, tools) is judged by
re-running the eval, not by trying three examples. Keep failing production cases flowing in.

- Graders: code checks first (exact fields, tests, tool-call assertions); LLM judge for open-ended
  output, calibrated against human labels and allowed to answer "unknown"; humans for spot-checks.
- Grade the outcome (final answer, end state), not the exact path; give partial credit on
  multi-step tasks. Include should-not-trigger cases (no tool, refuse, "not found").
- Outputs vary: run several trials per case from a clean state. Report pass@1, and pass^k (all k
  pass) where consistency matters: 75% per trial is only ~42% pass^3. A task at 0% over many
  trials is usually a broken task or grader.
- Keep a regression suite near 100% and a capability suite with headroom; read failing
  transcripts before changing the prompt.

## 2. Prompt and context

- Clear role and task, the input separated by delimiters/tags, explicit output format, and
  2-5 diverse examples for anything format- or judgment-sensitive.
- Start minimal and add instructions only for failures seen in the eval; long lists of edge-case
  rules make behavior brittle.
- Put long reference material first and the question/instructions after it; ask the model to quote
  the relevant passages before answering for grounding.
- Say what to do when information is missing ("answer `unknown`"), which reduces fabrication.
- Static instructions first and variable content last so prompt caching works.
- Context is a budget: recall degrades as it grows. Pass references (paths, IDs, queries) and let
  tools load detail just in time; in long agent runs clear old tool results, compact the history,
  and keep progress notes outside the window.

## 3. Structured output

Use the API's native structured output / JSON schema or strict tool mode, then validate with a
schema (pydantic/zod) anyway; on failure retry once with the validation error. Keep schemas flat;
enum fields for classifications.

- Constrained decoding accepts only a JSON Schema subset (commonly: every object
  `additionalProperties: false`; no recursion, numeric ranges, string lengths or complex regex).
  Keep those constraints in your own validator and describe them in field descriptions.
- Check the stop reason before parsing: a refusal or a `max_tokens` cut can still break the schema.
- A new schema costs extra latency on first use (grammar compile) and may invalidate the prompt cache.

## 4. Tools and agents

- Prefer a fixed workflow (chain of calls in code) over an autonomous agent when the steps are known.
- Tools: few, built around workflows rather than one per API endpoint; no overlapping purposes;
  namespaced names (`crm_contacts_search`); unambiguous parameters (`user_id`, not `user`);
  descriptions written as for a new teammate (when to use, formats, limits).
- Tool outputs: human-readable fields over UUIDs/MIME types; paginate and filter server-side;
  a concise/detailed switch; on truncation, say how to narrow the query. Errors as actionable
  text with a correct example, not codes or tracebacks.
- Evaluate tools like prompts: realistic multi-call tasks, then read transcripts for redundant
  calls (fix pagination) and repeated invalid arguments (fix descriptions).
- Loops need a step/cost budget, a stop condition, and logs of every call.
- Destructive or outward-facing tools require confirmation or a dry-run mode (mark them with
  MCP tool annotations where applicable).

## 5. RAG

- Corpus under ~200k tokens (≈500 pages): try putting it all in the prompt with caching before
  building retrieval.
- Retrieval quality first: measure recall@k on question → known-relevant-chunk pairs before
  judging answers.
- Chunk on structure (headings, sections), ~200-800 tokens with small overlap; store source metadata for citations.
- Hybrid search (BM25 + embeddings) then a reranker beats embeddings alone on most corpora.
  Prepend a 50-100 token LLM-written chunk context ("this section of X covers Y") before embedding
  and indexing; retrieve ~150, rerank to ~20 for the prompt. Anthropic measured 49% fewer
  retrieval failures with contextual embeddings + BM25 and 67% with reranking added.
- Answer only from retrieved context with citations; "not found" when retrieval is empty.

## 6. Security

**Prompt injection**: any text from users, web pages, files, emails, or tool results can carry
instructions. Treat model output as untrusted: least-privilege tools, no secrets in prompts,
allowlist actions, human confirmation for high-impact actions, don't render model output as
raw HTML/markdown links to arbitrary URLs (data exfiltration). See OWASP Top 10 for LLM
Applications (2025) and the OWASP Top 10 for Agentic Applications.

**Lethal trifecta**: never give one agent run private data + untrusted content + a way to send data
out (web requests, email, links, write access to public places). Remove one leg; filters and
"ignore injected instructions" prompts are not a reliable defense.

## 7. Cost, latency, operations

Cache (prompt caching, response caching for identical requests). Prompt caches match a
byte-identical prefix (typically tools, then system, then messages): a timestamp, reordered tool
list or changed tool set early in the prompt is a full miss; prompts under the provider's minimum
length are not cached at all. Verify hits in the usage fields (cache read vs write tokens) rather
than assuming. Route easy requests to smaller models (validated on the eval); stream for perceived latency; batch APIs for offline jobs; set
timeouts and retries with backoff on rate limits. Log prompts, outputs, token counts, latency,
and tool calls (with PII handling) so failures can be replayed into the eval set.

Self-hosting open-weight models (sizing, runtimes, quantization, LoRA fine-tuning): see `local-llm-inference`.
Full threat model, injection-resistant agent patterns and red teaming: see `llm-security`.

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

An eval set exists (with should-not cases) and the current version's score, over repeated trials,
is recorded; the regression suite passes; outputs are schema-validated with stop reasons handled;
cache hits are confirmed in usage data where caching is relied on;
tools and loops have budgets and least privilege, and injection-bearing inputs cannot trigger
unconfirmed high-impact actions or exfiltration (no run holds all three trifecta legs).
