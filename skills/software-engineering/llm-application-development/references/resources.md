# LLM Application Development: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid). Provider APIs change often: check the provider's current docs.

## Official docs and standards
- [Anthropic docs](https://platform.claude.com/docs/) — prompt engineering, tool use, structured outputs, prompt caching, batch API.
- [Claude structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) and [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — supported JSON Schema subset; cache prefix order, minimum lengths, usage fields.
- [OpenAI platform docs](https://platform.openai.com/docs) — structured outputs, function calling, evals, batch.
- [Google Gemini API docs](https://ai.google.dev/gemini-api/docs) — same topics for Gemini.
- [Model Context Protocol](https://modelcontextprotocol.io/) — open standard for exposing tools and data to LLM apps.
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) — 2025 list: prompt injection, sensitive data disclosure, improper output handling, excessive agency, system prompt leakage, vector/embedding weaknesses, unbounded consumption.
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — risks specific to autonomous, tool-using agents.
- [OpenTelemetry GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/) — standard attributes for tracing LLM calls.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Schema validation | [Pydantic](https://docs.pydantic.dev/), [Zod](https://zod.dev/) | MIT |
| Structured output wrapper | [Instructor](https://python.useinstructor.com/) | MIT; pydantic models + retry on validation error |
| Evals / regression tests | [promptfoo](https://www.promptfoo.dev/docs/intro/) | MIT; CLI evals and red-teaming in CI |
| Evals (Python) | [Inspect](https://inspect.aisi.org.uk/) | MIT; UK AISI framework for model and agent evals |
| RAG metrics | [Ragas](https://docs.ragas.io/) | Apache-2.0; faithfulness, context recall |
| Tracing and eval observability | [Langfuse](https://langfuse.com/docs) | MIT core, self-hostable; cloud free tier |
| Tracing (OTel-native) | [Arize Phoenix](https://arize.com/docs/phoenix) | Elastic License 2.0; self-hosted free |
| Vector search in Postgres | [pgvector](https://github.com/pgvector/pgvector) | PostgreSQL license; hybrid with full-text search |
| Vector databases | [Qdrant](https://qdrant.tech/documentation/), [Weaviate](https://docs.weaviate.io/) | Apache-2.0 / BSD-3; built-in hybrid search |
| Lexical search (BM25) | [OpenSearch](https://docs.opensearch.org/), [Tantivy](https://github.com/quickwit-oss/tantivy) | Apache-2.0 / MIT |
| Rerankers and embeddings | [Sentence Transformers](https://sbert.net/) | Apache-2.0; open cross-encoder rerankers |
| Multi-provider client / routing | [LiteLLM](https://docs.litellm.ai/) | MIT core; one API across providers |
| Local models for dev | [Ollama](https://ollama.com/), [vLLM](https://docs.vllm.ai/) | MIT / Apache-2.0 |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Current SDK and framework docs | [Context7](https://github.com/upstash/context7) | Official (Upstash), MIT; still check the version it returns |
| Prompts and traces | [Langfuse MCP](https://langfuse.com/docs/api-and-data-platform/features/mcp-server) | Official (Langfuse), MIT core; built in at `/api/public/mcp`; old standalone repo archived |
| Traces, datasets, experiments | [Phoenix MCP](https://arize.com/docs/phoenix/integrations/phoenix-mcp-server) | Official (Arize), Elastic-2.0; self-hosted Phoenix |
| Run evals and red-team scans | [promptfoo MCP](https://www.promptfoo.dev/docs/integrations/mcp-server/) | Official (promptfoo), MIT; `promptfoo mcp` |
| Vector store and semantic memory | [mcp-server-qdrant](https://github.com/qdrant/mcp-server-qdrant) | Official (Qdrant), Apache-2.0; stdio or HTTP |

## Learning (books, courses, guides)
- [Building effective agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) — workflows vs agents, when to use each.
- [Anthropic prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) — role, examples, XML tags, long-context placement.
- [Demystifying evals for AI agents (Anthropic)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — grader types, pass@k vs pass^k, capability vs regression suites.
- [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — consolidation, namespacing, response shaping, tool evals.
- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — context rot, just-in-time retrieval, compaction, notes.
- [Contextual Retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval) — chunk context, hybrid BM25, reranking, with measured gains.
- [The lethal trifecta (Simon Willison)](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) — private data + untrusted content + exfiltration channel.
- *AI Engineering*, Chip Huyen (O'Reilly, 2025) — evals, RAG, agents, and inference cost end to end.
- [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) — building eval sets from real traces.
- [Simon Willison on prompt injection](https://simonwillison.net/tags/prompt-injection/) — running catalog of injection and exfiltration attacks.
- [Pinecone learning center: RAG and hybrid search](https://www.pinecone.io/learn/) — chunking, hybrid search, reranking explainers.

## Quick references and cheat sheets
- [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) — defensive checklist.
