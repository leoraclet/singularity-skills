# LLM and Agent Security: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/llm-top-10/) — LLM01-LLM10 with mitigations.
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) — ASI01-ASI10 (released Dec 2025).
- [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) — practical controls.
- [OWASP AI Exchange](https://owaspai.org/) — broad AI security and privacy guidance, feeds ISO/CEN standards.
- [MITRE ATLAS](https://atlas.mitre.org/) — adversarial ML/LLM tactics and techniques, case studies.
- [NIST AI 600-1, Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) — GenAI risks and actions under the AI RMF.
- [ANSSI, recommandations de sécurité pour un système d'IA générative](https://cyber.gouv.fr/publications/recommandations-de-securite-pour-un-systeme-dia-generative) — French agency guidance (architecture, hosting, admin).
- [MCP security best practices](https://modelcontextprotocol.io/specification/latest/basic/security_best_practices) — confused deputy, token passthrough, SSRF in OAuth discovery, state-handle hijacking, local server compromise, scope minimization (spec 2026-07-28).
- [Hugging Face: pickle scanning and safetensors](https://huggingface.co/docs/hub/security-pickle) — why untrusted pickle is code execution.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| App red teaming in CI | [promptfoo](https://github.com/promptfoo/promptfoo) ([red-team docs](https://www.promptfoo.dev/docs/red-team/)) | MIT; OpenAI announced its acquisition in March 2026 and pledged to keep it open source; verify current |
| Multi-turn attack orchestration | [PyRIT](https://github.com/microsoft/PyRIT) ([docs](https://azure.github.io/PyRIT/)) | MIT; moved from `Azure/PyRIT` (archived) to `microsoft/PyRIT` |
| Model/endpoint vulnerability probes | [garak](https://github.com/NVIDIA/garak) ([reference](https://reference.garak.ai/)) | Apache-2.0 |
| Guardrail rails (detection layer) | [NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails) | NVIDIA license (check); input/output/dialog rails |
| Injection and safety classifiers, CyberSecEval | [PurpleLlama](https://github.com/meta-llama/PurpleLlama) | Mixed licenses per component; Prompt Guard, Llama Guard |
| MCP server and agent scanning | [agent-scan](https://github.com/snyk/agent-scan) | Apache-2.0; formerly invariantlabs `mcp-scan`; tool poisoning, rug pulls |
| Model file scanning | [ModelScan](https://github.com/protectai/modelscan) | Apache-2.0; unsafe pickle/Keras ops |
| Model signing | [model-transparency (OpenSSF model signing)](https://github.com/sigstore/model-transparency) | Apache-2.0; sign and verify model artifacts |
| Reference capability-tracking design | [CaMeL code](https://github.com/google-research/camel-prompt-injection) | Apache-2.0; research prototype, not production |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

No mature MCP server as of Nov 2026 for LLM red teaming; run promptfoo, PyRIT or garak from the shell. Use `snyk/agent-scan` to audit the MCP servers you already have.

## Learning (books, courses, guides)
- [Beurer-Kellner et al., Design Patterns for Securing LLM Agents against Prompt Injections (2025)](https://arxiv.org/abs/2506.08837) — action selector, plan-then-execute, dual LLM, map-reduce, code-then-execute.
- [Debenedetti et al., Defeating Prompt Injections by Design (CaMeL, 2025)](https://arxiv.org/abs/2503.18813) — capabilities and data-flow policies.
- [Simon Willison, The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) and [the dual LLM pattern](https://simonwillison.net/2023/Apr/25/dual-llm-pattern/) — the framing used in this skill.

## Quick references and cheat sheets
- Trifecta test: untrusted input + private data + outbound channel in one run = assume leak.
- Red-team pass criterion: zero unauthorized side effects and zero canary hits, not refusal rate.

## Communities / where experts answer
- [OWASP GenAI Security Project](https://genai.owasp.org/) — working groups, Slack, threat intel.
- [simonwillison.net prompt injection tag](https://simonwillison.net/tags/prompt-injection/) — running log of real-world injection incidents.
