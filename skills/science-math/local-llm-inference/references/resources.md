# Local LLM Inference: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [llama.cpp build guide](https://github.com/ggml-org/llama.cpp/blob/master/docs/build.md) — CUDA, ROCm/HIP, Vulkan, Metal, SYCL builds.
- [llama.cpp server](https://github.com/ggml-org/llama.cpp/tree/master/tools/server) — `llama-server` flags, OpenAI-compatible endpoints.
- [Ollama docs](https://docs.ollama.com/) — install, API, context length, Modelfile.
- [Ollama: context length](https://docs.ollama.com/context-length) — VRAM-based default (4k/32k/256k), `OLLAMA_CONTEXT_LENGTH`.
- [Google Open Source Blog: Gemma 4 under Apache 2.0](https://opensource.googleblog.com/2026/03/gemma-4-expanding-the-gemmaverse-with-apache-20.html) — licence change from Gemma terms.
- [vLLM docs](https://docs.vllm.ai/en/latest/) — serving, engine args, tool calling; [quantization support matrix](https://docs.vllm.ai/en/latest/features/quantization/).
- [SGLang docs](https://docs.sglang.ai/) — server args, structured outputs, prefix caching.
- [LM Studio docs](https://lmstudio.ai/docs) — local server, MLX and GGUF engines.
- [Hugging Face: GGUF on the Hub](https://huggingface.co/docs/hub/gguf) — quant types, metadata viewer.
- [NVIDIA CUDA on WSL user guide](https://docs.nvidia.com/cuda/wsl-user-guide/index.html) — driver model, what not to install.
- [Gemma terms](https://ai.google.dev/gemma/terms) and [Llama 4 license](https://www.llama.com/llama4/license/) — examples of custom model licenses to read before use.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| GGUF inference, any hardware | [llama.cpp](https://github.com/ggml-org/llama.cpp) | MIT; reference engine, `llama-bench`, `llama-perplexity` |
| Easy local runner | [Ollama](https://github.com/ollama/ollama) | MIT; model library, REST + OpenAI API |
| GUI runner | [LM Studio](https://lmstudio.ai/) | Proprietary freeware; check terms for business use; [lms CLI](https://github.com/lmstudio-ai/lms) is MIT |
| Multi-user serving | [vLLM](https://github.com/vllm-project/vllm) | Apache-2.0; PagedAttention, multi-LoRA |
| Multi-user serving, prefix-heavy | [SGLang](https://github.com/sgl-project/sglang) | Apache-2.0; RadixAttention |
| Apple silicon | [mlx-lm](https://github.com/ml-explore/mlx-lm) | MIT; generate, server, LoRA |
| NVIDIA compiled engines | [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) | Apache-2.0 code (check per-component); max throughput |
| OpenAI-compatible multi-backend | [LocalAI](https://github.com/mudler/LocalAI) | MIT; LLM, embeddings, audio behind one API |
| Quantize for vLLM (AWQ, GPTQ, FP8) | [llm-compressor](https://github.com/vllm-project/llm-compressor) | Apache-2.0; AutoAWQ is archived |
| Embeddings and rerankers | [text-embeddings-inference](https://github.com/huggingface/text-embeddings-inference), [Infinity](https://github.com/michaelfeil/infinity) | Apache-2.0 / MIT |
| Fine-tuning, single GPU | [Unsloth](https://github.com/unslothai/unsloth) ([docs](https://docs.unsloth.ai/)) | Apache-2.0; QLoRA, GGUF export |
| Fine-tuning, configs, multi-GPU | [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | Apache-2.0 |
| SFT/DPO/GRPO building blocks | [TRL](https://huggingface.co/docs/trl/index), [PEFT](https://huggingface.co/docs/peft/index) | Apache-2.0 |
| Chat front-end | [Open WebUI](https://github.com/open-webui/open-webui) | Custom license (branding clause); check before rebranding |
| Benchmarks | [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness), [Inspect](https://github.com/UKGovernmentBEIS/inspect_ai) | MIT |
| Speech to text locally | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Find models, quants, licenses | [hf-mcp-server](https://github.com/huggingface/hf-mcp-server) | Official (Hugging Face), MIT; read-only token is enough |

No mature MCP server as of Nov 2026 for driving llama.cpp/vLLM themselves; use their HTTP APIs and CLIs.

## Learning (books, courses, guides)
- [Hugging Face docs: text generation inference concepts and quantization](https://huggingface.co/docs) — KV cache, quantization methods.
- [Unsloth docs](https://docs.unsloth.ai/) — practical QLoRA recipes, chat templates, GGUF export.

## Quick references and cheat sheets
- [MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard) — embedding models by language and task.
- KV cache bytes/token = 2 × layers × KV heads × head dim × bytes (from `config.json`).

## Communities / where experts answer
- r/LocalLLaMA (reddit.com/r/LocalLLaMA) — hardware builds, quant comparisons, new model reports (bot-blocked for link checks).
- [llama.cpp discussions](https://github.com/ggml-org/llama.cpp/discussions) — quant formats, performance.
- [Hugging Face Forums](https://discuss.huggingface.co/) — fine-tuning and serving questions.
