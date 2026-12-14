---
name: local-llm-inference
description: Running open-weight LLMs locally or self-hosted — hardware sizing (VRAM by quantization, KV cache, bandwidth), runtimes (llama.cpp and GGUF, Ollama, LM Studio, vLLM, MLX), quant formats (Q4_K_M, AWQ, GPTQ), OpenAI-style servers, model choice by license, throughput and batching, local embeddings, LoRA/QLoRA fine-tuning (Unsloth, Axolotl), WSL2 GPU setup. Use when choosing a GPU or Mac for LLMs, picking a model or quant that fits, serving a model to an app or team, fine-tuning a small model, or keeping data on-premise for privacy. Also for whether a 70B model fits on one or several GPUs (3090, 4090) and tokens per second. Mots-clés FR — LLM en local, modèle open source, auto-hébergement, quantification, carte graphique, VRAM, Ollama, llama.cpp, vLLM, fine-tuning, LoRA, inférence locale, faire tourner un LLM sur son PC, sans cloud, données confidentielles, IA souveraine, serveur d'inférence, plusieurs GPU, tokens par seconde, modèle 70B, vitesse de génération
license: MIT
---

# Local LLM Inference

Scope: running and adapting open-weight models on your own hardware. Building the app on top
(prompts, RAG, tools, evals): `llm-application-development`. Securing it: `llm-security`.
Training methodology and eval hygiene: `ml-engineering`. Microcontrollers and NPUs:
`edge-ai-tinyml`. Versions and model names move monthly: check current docs and model cards.

## 1. Decide local vs API first

Go local when: data must not leave the premises (health, legal, client secrets, GDPR transfer
constraints), offline or air-gapped use, high steady volume where a GPU is cheaper than tokens,
or you need to fine-tune and own the weights. Stay on an API when you need frontier quality,
bursty low volume, or have no one to run the box. A local 8-30B model is good at extraction,
classification, summarizing, RAG over your docs, and code completion; it is clearly behind
frontier models on long multi-step agentic work. Measure on your eval before committing.

## 2. Size the hardware (do the arithmetic before buying or downloading)

**Weights** ≈ parameters × bits-per-weight / 8.

| Format | ~bits/weight | GB per billion params | 8B | 32B | 70B |
|---|---|---|---|---|---|
| FP16/BF16 | 16 | 2.0 | 16 | 64 | 140 |
| FP8 / Q8_0 | 8-8.5 | 1.0-1.07 | 8.5 | 34 | 75 |
| Q6_K | 6.6 | 0.82 | 6.6 | 26 | 58 |
| Q5_K_M | 5.7 | 0.71 | 5.7 | 23 | 50 |
| Q4_K_M / AWQ / GPTQ 4-bit | 4.5-4.9 | 0.6 | 4.9 | 19 | 42 |
| IQ3/Q3_K_M | 3.5-3.9 | 0.47 | 3.9 | 15 | 33 |

**KV cache** per token = 2 × layers × KV heads × head dim × bytes per element (read the values
from `config.json`). Llama-3.1-8B at FP16: 2×32×8×128×2 = 128 KiB/token, so 32k context = 4 GiB;
a 70B (80 layers) = 320 KiB/token, 32k = 10 GiB. Multiply by concurrent sequences when batching.
Quantizing the cache to Q8 halves it with little loss.

**Budget** = weights + KV cache × parallel slots + 1-2 GB runtime overhead + display use. Keep
10% headroom. Spilling layers to CPU RAM works (llama.cpp `-ngl`) but every offloaded layer runs
at system-RAM speed.

**Speed**: single-user decoding is memory-bandwidth bound. tokens/s ≈ 0.6-0.7 × bandwidth (GB/s)
÷ active weight size (GB). Prompt processing (prefill) is compute bound and dominates RAG and long
contexts. MoE models: total params set memory, **active** params set speed, so a 30B-A3B MoE in
Q4 decodes like a 3B but needs ~18 GB.

| Hardware class | Usable for | Notes |
|---|---|---|
| 8-12 GB GPU | 7-9B Q4-Q5, small embeddings | Context limited; fine for dev |
| 16-24 GB GPU (e.g. RTX 4090/5090 class) | 14-32B Q4, QLoRA of 7-14B | Best price/perf for one user |
| 2× 24 GB or 48 GB workstation card | 70B Q4, team serving of 30B | Tensor parallel in vLLM |
| Apple silicon 64-128 GB unified | 70B Q4, big MoEs | Bandwidth 400-800 GB/s on Max/Ultra; slow prefill; macOS lets the GPU use only part of RAM by default (`iogpu.wired_limit_mb` raises it) |
| Datacenter (H100/H200/B200, MI300) | Many users, FP8/FP4 serving | Rent hourly before buying |
| CPU only | ≤8B Q4, batch jobs | ~5-15 tok/s on DDR5; prefill painful |

## 3. Pick the runtime

| Need | Runtime | Why |
|---|---|---|
| One user, any OS/GPU, GGUF | **llama.cpp** (`llama-server`) | Reference GGUF engine; CUDA, ROCm, Vulkan, Metal, CPU; full control of flags |
| Easiest dev setup, model library | **Ollama** | Wraps llama.cpp-class engine; pull/run; OpenAI-compatible API on `:11434` |
| GUI, non-developers | **LM Studio** | Proprietary freeware; GGUF + MLX; local server; check its terms for business use |
| Many concurrent users, NVIDIA/AMD | **vLLM** | PagedAttention, continuous batching, prefix caching, tensor parallel, AWQ/GPTQ/FP8 |
| High-throughput structured output, agents with shared prefixes | **SGLang** | RadixAttention prefix reuse; fast constrained decoding |
| Apple silicon, best speed | **MLX** (`mlx-lm`) | Native Metal; often faster than GGUF on Mac; supports LoRA |
| Max NVIDIA throughput, fixed model | **TensorRT-LLM** (or vLLM/SGLang first) | Compiled engines; more ops work |

Rules: one user on a desktop → llama.cpp/Ollama/LM Studio. More than a few concurrent users →
vLLM or SGLang (GGUF engines serialize or split context per slot). Formats are engine-specific:
GGUF for llama.cpp/Ollama/LM Studio; safetensors (BF16, AWQ, GPTQ, FP8) for vLLM/SGLang/TRT-LLM.

## 4. Choose the model and quant

1. **License first** (commercial use, redistribution, fine-tune derivatives). Permissive:
   Apache-2.0 or MIT (e.g. most Qwen releases, many Mistral models, DeepSeek, gpt-oss, OLMo,
   Gemma 4 since April 2026). Custom licenses: Llama community license (MAU cap, attribution,
   naming of derivatives, acceptable use policy; some releases restricted EU entities on
   multimodal models), earlier Gemma terms, Mistral research licenses, "non-commercial" tags.
   Read the actual LICENSE file in the repo, not the leaderboard label.
2. **Size**: largest model whose Q4_K_M + needed context fits; a bigger model at Q4 usually beats
   a smaller one at Q8. Below ~4 bits quality drops fast on small models; 70B+ tolerates Q3.
3. **Language and task**: test French (or your language) explicitly; check tool-calling support
   and the chat template. Use instruct variants, not base, unless fine-tuning.
4. **Source**: official org or a known quantizer on Hugging Face; prefer safetensors/GGUF (no
   pickle `.bin`, no `trust_remote_code` without reading the code); verify hashes.

## 5. Serve it (OpenAI-compatible)

```bash
# llama.cpp: download a quant from Hugging Face and serve (jinja chat templates are on by default)
llama-server -hf ORG/MODEL-GGUF:Q4_K_M -c 16384 -ngl 99 -fa on \
  --cache-type-k q8_0 --cache-type-v q8_0 --host 127.0.0.1 --port 8080 --api-key "$LLAMA_API_KEY"
# vLLM: safetensors model, cap context so the KV cache fits, 2 GPUs
vllm serve ORG/MODEL-AWQ --max-model-len 32768 --gpu-memory-utilization 0.90 \
  --tensor-parallel-size 2 --api-key "$VLLM_API_KEY"
```

Then point any OpenAI SDK at `http://host:port/v1` (embeddings at `/v1/embeddings` when the
server supports them). Flags change between releases: check `--help` of the installed version.

- Set the context explicitly: Ollama's default context scales with VRAM (4k tokens under 24 GiB,
  32k at 24-48 GiB, verify current) and it **silently truncates** the prompt start (set `num_ctx`
  per request or `OLLAMA_CONTEXT_LENGTH`; `ollama ps` shows the allocated context).
- Bind to `127.0.0.1`. Ollama has no auth and llama-server none unless `--api-key` is set; thousands of
  `OLLAMA_HOST=0.0.0.0` instances are exposed on the internet. For a team, put a reverse proxy with
  TLS and auth (or vLLM `--api-key` plus network ACLs) in front: `web-servers-reverse-proxy`.
- Pin model file hash and runtime version so outputs stay reproducible; set temperature and seed.
- Front-end for users: Open WebUI (check its license terms for branding) or the app itself.

## 6. Throughput vs latency

- Latency (one user): smaller/faster quant, full GPU offload, flash attention, speculative
  decoding with a small draft model of the same family (gains 1.5-2.5× on predictable text).
- Throughput (many users): vLLM/SGLang continuous batching; raise `--max-num-seqs` until p95
  latency breaks the SLO; enable prefix caching for shared system prompts; FP8 on Ada/Hopper,
  FP4 on Blackwell where quality holds.
- Measure time-to-first-token, tokens/s per user, aggregate tokens/s and p95 under a load test
  (`vllm bench serve`, `llama-bench` for single stream) with your real prompt lengths.

## 7. Embeddings and rerankers locally

Serve with Hugging Face TEI, Infinity, Ollama, or sentence-transformers. Choose from the MTEB
leaderboard filtered to your language and task, then check recall@k on your own query→document
pairs. Multilingual retrieval: bge-m3, multilingual-e5, Qwen3-Embedding class models; rerank
with a cross-encoder (bge-reranker class). Re-embed the whole corpus when you change the model;
store model name and version next to each vector.

## 8. Fine-tune only when prompting and RAG fail

Fine-tuning teaches format, style, and narrow task behaviour; it is a poor way to add facts
(use RAG). Steps:
1. Baseline: eval the base instruct model with a good prompt (and RAG). Keep that number.
2. Data: 500-5,000 clean examples in the model's **exact chat template**; dedupe; hold out a
   test split (`ml-engineering` §2); train on completions only (mask the prompt).
3. Method: QLoRA (4-bit base + LoRA adapters) fits a 7-8B model in ~8-12 GB, 14B in ~16-24 GB
   with Unsloth. Full fine-tune needs ~16 bytes/param with Adam: rent GPUs. Tools: Unsloth
   (fastest single-GPU), Axolotl (YAML configs, multi-GPU), TRL (SFT, DPO, GRPO building blocks).
4. Starting hyperparameters: LoRA r 16, alpha 16-32, all linear layers, lr 1e-4 to 2e-4,
   1-3 epochs; watch eval loss for overfitting.
5. Export: merge adapters, convert to GGUF (`convert_hf_to_gguf.py` then `llama-quantize`) or
   serve adapters directly in vLLM (multi-LoRA). Re-run the eval on the **quantized** artifact.

## 9. Evaluate what you actually run

Quantization, templates, and runtime change outputs. Run your task eval against the served
endpoint, not the HF checkpoint. Compare quants with KL divergence or perplexity against the
FP16 model (`llama-perplexity --kl-divergence`) and on task accuracy. Standard benchmarks:
lm-evaluation-harness; custom tasks: Inspect or promptfoo.

## 10. Windows and WSL2

- Install only the NVIDIA Windows driver; never install a Linux NVIDIA driver inside WSL2. Use
  the CUDA toolkit "WSL-Ubuntu" package if you build; `nvidia-smi` must work inside WSL first.
- Keep models on the WSL ext4 filesystem, not `/mnt/c` (cross-OS file access is many times slower).
- WSL2 gets a share of host RAM by default (set `memory=` in `.wslconfig` for CPU offload).
- AMD on Windows: llama.cpp Vulkan build or LM Studio; ROCm on Linux for vLLM.
- Docker GPU access: NVIDIA Container Toolkit (`docker run --gpus all`).

## Traps

| Symptom | Likely cause | Fix |
|---|---|---|
| Garbage, repeated tokens, never stops | Wrong chat template or stop tokens | Use the GGUF's embedded jinja template (default in recent llama.cpp) or the HF tokenizer template |
| Answers ignore start of a long document | Context truncated (Ollama default, `--max-model-len`) | Raise context; check token count of the prompt |
| Out of memory at load in vLLM | Default max length × KV cache too large | Lower `--max-model-len` or `--gpu-memory-utilization`, use a quant |
| Speed collapses at some model size | Layers spilled to CPU/shared memory | Smaller quant, fewer context tokens, or check `-ngl` |
| Tool calls come back as plain text | Template or parser not enabled | llama.cpp: keep jinja on, update the build; vLLM `--enable-auto-tool-choice --tool-call-parser ...` |
| Fine-tune great in notebook, bad served | Template mismatch or quant damage | Same template at train and serve; eval the GGUF |
| "Open source" model blocked by legal | Custom license or AUP | Check license before building on it |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

The memory budget (weights + KV × slots + overhead) is written down and fits with headroom; the
license is checked from the model repo; the server is bound to localhost or behind auth and TLS;
context length is set explicitly and verified with a long prompt; the task eval has been run
against the served quantized endpoint and compared with the baseline; and latency/throughput were
measured with realistic prompt lengths and concurrency.
