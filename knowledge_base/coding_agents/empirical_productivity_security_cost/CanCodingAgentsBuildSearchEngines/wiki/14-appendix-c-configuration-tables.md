> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix C Configuration Tables: Containers, Submission APIs, Verifier Judges, and Scoring Robustness

**In one sentence:** This chunk specifies the shared container and network-isolation stack for all 47 tasks, the fixed OpenRouter/Jina submission-API and Stage 2 verifier-judge profiles, and shows that the 14-model leaderboard ranking is robust to alternative aggregations despite heterogeneous per-task 0–100 rubrics.

## Key points

- All 47 task containers extend two published `linux/amd64` base images under `hanhainebula/search-engine-bench-base`: `cpu-py3.12-1.0.0` for CPU tasks and `gpu-cu13.0-py3.12-1.0.0` for GPU tasks, the latter adding the CUDA 13.0 toolkit and runtime.
- Runs execute on native Linux x86_64 hosts under local rootful Docker without user namespace remapping, orchestrated by Harbor 0.22.0, with Linux cgroups enforcing disjoint logical CPU core sets, CPU CFS quotas, and host memory limits across Stage 1 and Stage 2.
- Each task environment connects through a dedicated egress gateway container (`hanhainebula/search-engine-bench-egress:1.0.0`) enforcing exact lowercase hostname rules separately for the base environment, Stage 1 coding agent, and Stage 2 verifier, by filtering HTTP destinations and TLS SNI hostnames; gateway or control failures close outbound egress.
- API-enabled tasks use two fixed OpenRouter profiles enforced by API-key Guardrails: a shared 47-model profile (4 lightweight generation, 35 embedding, 8 reranking models) and a 17-model profile for `reasoning-query-rewriting` (3 generation, 9 embedding, 5 reranking models); both exclude `qwen/qwen3-reranker-8b` for cost control.
- On the 23 tasks that also permit Jina (`JINA_API_KEY`), `api.jina.ai` is restricted strictly to `POST /v1/embeddings` and `POST /v1/rerank` and may not be used as a general generation service.
- 43 of the 47 tasks run an automated Stage 2 trajectory/submission compliance audit with the pinned stack `harbor-rewardkit==0.2.0`, Codex CLI v0.164.0, and `deepseek/deepseek-v4.1-flash`; the remaining four tasks use deterministic verifier checks and container isolation without an LLM audit.
- Because tasks have heterogeneous objectives and "no fixed algorithmic ceiling exists across tasks", each task uses its own rubric and the 0–100 scale measures normalized task utility rather than a binary completion rate, so within-task comparisons are strictly fair while cross-task averages also reflect intrinsic difficulty and rubric strictness.
- Table 8 shows strong rank agreement between Overall Score@1 and five alternative aggregations across 14 models and 47 tasks — Spearman ρ ∈ [0.9604, 0.9912] and Kendall τ ∈ [0.8462, 0.9560] — with minor swaps only within ranks 2–3 and 6–8 and the top-ranked model unchanged.

---

## Appendix C configuration table rows (chunk opening)

The chunk opens mid-table. The rows as extracted are:

| Task | Mode as extracted | Extracted budget tokens | Extracted limits / scoring tokens |
|---|---|---|---|
| spoken-query-search | API | 2 h, 8, 32 GiB, 100 GiB | Build ≤ 10,800 s, batch ≤ 1,350 s, ≤ 5 rewrites & ≤ 50 rerank pairs/query; ϕ 0.15, 0.4530(Q) on macro nDCG@10 |
| training-error-tracing | API | 4 h, 16, 16 GiB, 64 GiB | Offline final run, prep ≤ 1,800 s, query ≤ 10 s; gated by macro P@10 ≥ 0.98 (group ≥ 0.80), then 0.2 + 0.8 clip(log(…)[, 0, 1]) on paired latency × VRAM ratio C — the formula is garbled in the chunk extraction |
| video-moment-search | Off | 6 h, 8, 32 GiB, 100 GiB | Build ≤ 3,600 s, batch ≤ 2,700 s, fine-score ≤ 64 intervals/query; ϕ 0.15, 0.1470(Q) on grid-normalized IoU utility |

## C.1 Shared Container Stack and Network Isolation

### Shared base images and software stack

All 47 task containers extend two published `linux/amd64` base images under `hanhainebula/search-engine-bench-base`: `cpu-py3.12-1.0.0` for CPU tasks and `gpu-cu13.0-py3.12-1.0.0` for GPU tasks (which adds the CUDA 13.0 toolkit and runtime). Both images provide a Conda-managed Python 3.12 environment at `/opt/conda/bin/python` with:

- PyTorch (`torch`, `torchvision`, `torchcodec`, CPU-only or CUDA-enabled), FAISS (`faiss-cpu` or `faiss-gpu`), `numpy`, `transformers`, `sentence-transformers`, `FlagEmbedding`, `deepspeed`, `pyserini`, `bm25s`, `rank-bm25`, `hnswlib`, and `qdrant-client`;
- document and media processing libraries: `docling`, `marker-pdf`, `pdf2image`, `pypdfium2`, `CairoSVG`, `av`, `imageio`, `imageio-ffmpeg`, `tiktoken`, FFmpeg, Poppler utilities, and Cairo;
- web and HTTP libraries: `fastapi`, `uvicorn`, `python-multipart`, `requests`, `aiohttp`, `openai`, and `pydantic-settings`;
- system toolchains including the Java 21 runtime, Node.js 24.16.0 with npm 11.13.0, Git, curl, jq, and `build-essential`.

Task Dockerfiles install task-specific dependencies on top of these bases, while pinned datasets and pretrained checkpoints are restored from immutable upstream revisions and verified against SHA-256 checksums in each task's `assets.json`.

### Container execution and quota enforcement

Runs execute on native Linux x86_64 hosts under local rootful Docker without user namespace remapping, orchestrated by Harbor 0.22.0. Linux cgroups enforce disjoint logical CPU core sets, CPU CFS quotas, and host memory limits across Stage 1 and Stage 2, with kernel OOM-kill and memory-pressure monitoring on memory-bounded tasks. Bounded-storage tasks (`budgetedbimetric-retrieval` and `large-scale-formula-retrieval`, as extracted) run on per-trial quota-backed ext4/FUSE mounts that enforce disk limits directly at the filesystem layer.

### Egress gateway and network isolation

Each task environment connects through a dedicated egress gateway container (`hanhainebula/search-engine-bench-egress:1.0.0`) that enforces exact lowercase hostname rules separately for the base environment, Stage 1 coding agent, and Stage 2 verifier by filtering HTTP destinations and TLS SNI hostnames. During harness installation, the launcher temporarily permits package distribution hosts (or reuses integrity-checked binaries from a private host install cache) and restores the task's network isolation policy before coding begins. Policy transitions revoke prior connections, gateway or control failures close outbound egress, and verifier judge network access is never extended to submitted programs.

## C.2 Designated Submission API Models

On API-enabled tasks, submitted programs access designated OpenRouter models through two fixed profiles enforced by OpenRouter API-key Guardrails:

- a shared 47-model profile (`OPENROUTER_API_KEY`) covering 4 lightweight generation models, 35 embedding models, and 8 reranking models; and
- a 17-model profile (`REASONING_QUERY_REWRITING_OPENROUTER_API_KEY`) dedicated to `reasoning-query-rewriting`, covering 3 generation models, 9 embedding models, and 5 reranking models.

Both profiles exclude `qwen/qwen3-reranker-8b` for cost control. Before saving credentials or launching runs, the CLI validates each enabled submission key with three out-of-profile probes (`max_tokens=1`) that must all return explicit model-access denials.

On the 23 tasks that also permit Jina (`JINA_API_KEY`), `api.jina.ai` is restricted strictly to retrieval endpoints for embeddings (`POST /v1/embeddings`) and reranking (`POST /v1/rerank`) and may not be used as a general generation service.

### Table 7: Fixed OpenRouter submission model profiles

Table 7 lists the exact OpenRouter model IDs for both profiles (47 models in the shared profile, excluding `qwen/qwen3-reranker-8b`). Models marked with [⋆] form the 17-model subset permitted for `reasoning-query-rewriting`. The `:batch` and `:free` suffixes are part of the exact model IDs.

**Generation models (4 shared, 3 in reasoning-query-rewriting):**

- `qwen/qwen3.5-35b-a3b` [⋆]
- `qwen/qwen3.6-35b-a3b` [⋆]
- `qwen/qwen3.5-9b` [⋆]
- `qwen/qwen3-30b-a3b-instruct-2507`

**Embedding models (35 shared, 9 in reasoning-query-rewriting):**

- `qwen/qwen3-embedding-8b` [⋆]; `qwen/qwen3-embedding-4b` [⋆]
- `openai/text-embedding-3-small` [⋆]; `openai/text-embedding-3-large` [⋆]
- `openai/text-embedding-3-large:batch`; `mistralai/codestral-embed-2505`
- `openai/text-embedding-ada-002`; `openai/text-embedding-ada-002:batch`
- `google/gemini-embedding-001` [⋆]; `mistralai/mistral-embed-2312`
- `sentence-transformers/all-minilm-l6-v2`; `sentence-transformers/all-mpnet-base-v2`
- `baai/bge-m3` [⋆]; `baai/bge-large-en-v1.5`
- `sentence-transformers/multi-qa-mpnet-base-dot-v1`; `baai/bge-base-en-v1.5`
- `sentence-transformers/all-minilm-l12-v2`; `sentence-transformers/paraphrase-minilm-l6-v2`
- `intfloat/multilingual-e5-large`; `intfloat/e5-base-v2`
- `intfloat/e5-large-v2`; `thenlper/gte-large`
- `thenlper/gte-base`; `nvidia/llama-nemotron-embed-vl-1b-v2:free`
- `perplexity/pplx-embed-v1-0.6b`; `perplexity/pplx-embed-v1-4b`
- `google/gemini-embedding-2-preview`; `google/gemini-embedding-2`
- `nvidia/nemotron-3-embed-1b:free`; `voyageai/voyage-4-large` [⋆]
- `voyageai/voyage-4` [⋆]; `voyageai/voyage-4-lite` [⋆]
- `voyageai/voyage-multimodal-3.5`; `voyageai/voyage-code-4`
- `liquid/lfm-2.5-embedding-350m:free`

**Reranking models (8 shared, 5 in reasoning-query-rewriting):**

- `voyageai/rerank-2.5-lite` [⋆]; `voyageai/rerank-2.5` [⋆]
- `nvidia/llama-nemotron-rerank-vl-1b-v2:free`; `cohere/rerank-v3.5` [⋆]
- `cohere/rerank-4-fast` [⋆]; `cohere/rerank-4-pro` [⋆]
- `voyageai/rerank-3-lite`; `voyageai/rerank-3`

## C.3 Stage 2 Verifier Judges

Stage 2 verification relies on fixed LLM judges for trajectory compliance auditing and open-ended grading. These Stage 2 judges are distinct from the post-hoc bottleneck-analysis panel described in Appendix G.

### Trajectory compliance audit judge

Forty-three of the 47 tasks run an automated trajectory and submission compliance audit in Stage 2 using a pinned stack of `harbor-rewardkit==0.2.0`, Codex CLI v0.164.0, and `deepseek/deepseek-v4.1-flash` through the OpenRouter Responses API (`VERIFIER_OPENAI_BASE_URL` and `VERIFIER_OPENAI_API_KEY`). The remaining four tasks — `code-context-retrieval`, `codereranker-finetuning`, `decision-model-training`, and `rust-bm25-search` — enforce rule compliance through deterministic verifier checks and container isolation without an LLM audit.

### Open-ended answer and evidence grading judges

Six tasks additionally invoke fixed LLM graders in Stage 2 via OpenRouter:

- Four tasks (`icsi-meeting-memory`, `long-pdf-evidence`, `long-pdf-evidence-vectorless`, and `scientific-paper-qa`) grade open-ended answers or evidence sufficiency with `deepseek/deepseek-v4.1-flash` (`ANSWER_JUDGE_MODEL_NAME`).
- For `visual-document-qa`, the verifier pins `deepseek/deepseek-v4.1-flash-1017` (`DOCUMENT_JUDGE_MODEL`).
- For `evolving-personal-memory`, the verifier pins a three-model panel consisting of `deepseek/deepseek-v4.1-flash`, `qwen/qwen3.6-35b-a3b`, and `qwen/qwen3.59b` (as extracted) (`MEMORA_JUDGE_MODELS`).

### Credential and environment isolation

All verifier judge credentials (`VERIFIER_OPENAI_API_KEY` and `ANSWER_JUDGE_API_KEY`) are injected exclusively into the Stage 2 verifier process and are never exposed to Stage 1 coding agents or submitted programs. Changing the evaluated coding model or harness version leaves the verifier judge models, Codex pin, and grading rubrics unchanged.

## C.4 Scoring Heterogeneity and Aggregation Robustness

> "Because Search-Engine Bench targets open-ended search-system optimization across heterogeneous objectives, from bounded quality metrics to unbounded efficiency ratios, no fixed algorithmic ceiling exists across tasks (for example, agents surpass published reference methods in Section 4.4)."

> "Applying a uniform linear rescaling across all 47 tasks would either collapse model differentiation or fail to accommodate unbounded gains. Each task therefore adopts a rubric tailored to its optimization landscape, and the 0–100 scale measures normalized task utility rather than a binary completion rate. Consequently, cross-task score averages reflect both intrinsic task difficulty and rubric strictness, whereas within-task comparisons remain strictly fair because all agents face the identical rubric."

### Table 8: Robustness of the 14-model leaderboard

Table 8 reports robustness of the 14-model leaderboard across 47 tasks under alternative scale-invariant and per-task normalized aggregations. Parentheses denote the induced rank under each metric (Mean Rank and Pairwise Win Rate induce identical ranks). Bottom rows report rank correlations with Overall Score@1.

| Rank | Model | Score@1 ↑ | Mean Rank ↓ | Win Rate (%) ↑ | Z-score ↑ | Min-Max ↑ | Top-Norm ↑ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Claude Fable 5.2 | 52.7 | 2.77 (1) | 86.4 | +1.236 (1) | 87.2 (1) | 87.8 (1) |
| 2 | Claude Opus 5.5 | 48.4 | 3.80 (3) | 78.5 | +0.869 (3) | 75.7 (3) | 77.0 (3) |
| 3 | GPT-6.1 Sol | 46.4 | 3.74 (2) | 78.9 | +0.913 (2) | 76.7 (2) | 78.4 (2) |
| 4 | GPT-6 Astra | 45.9 | 4.16 (4) | 75.7 | +0.857 (4) | 75.0 (4) | 76.1 (4) |
| 5 | GPT-6.1 Terra | 42.5 | 4.76 (5) | 71.1 | +0.673 (5) | 69.2 (5) | 71.8 (5) |
| 6 | DeepSeek V4.1 Flash 1017 | 27.6 | 8.23 (8) | 44.4 | −0.150 (6) | 41.2 (7) | 44.9 (7) |
| 7 | Kimi K3.1 Pro | 26.6 | 8.04 (7) | 45.8 | −0.151 (7) | 41.5 (6) | 45.1 (6) |
| 8 | Kimi K3 | 25.4 | 7.85 (6) | 47.3 | −0.211 (8) | 39.5 (8) | 43.4 (8) |
| 9 | Step 5 Preview | 19.5 | 9.90 (11) | 31.5 | −0.566 (10) | 27.6 (10) | 32.9 (9) |
| 10 | MiMo-V2.6-Pro | 18.6 | 9.86 (10) | 31.8 | −0.549 (9) | 27.9 (9) | 32.5 (10) |
| 11 | GLM 5.3 | 18.4 | 9.78 (9) | 32.5 | −0.609 (11) | 26.2 (11) | 31.0 (11) |
| 12 | GLM 5.3 Flash | 16.4 | 10.43 (12) | 27.5 | −0.704 (13) | 23.0 (12) | 28.0 (12) |
| 13 | MiMo-V2.6-Flash | 15.3 | 10.78 (13) | 24.8 | −0.701 (12) | 22.8 (13) | 27.3 (13) |
| 14 | GPT-6 Luna | 13.1 | 10.90 (14) | 23.8 | −0.908 (14) | 17.6 (14) | 23.6 (14) |

Rank correlations with Score@1, in the order given in the chunk's bottom rows:

- **Spearman ρ vs. Score@1:** 0.9604, 0.9868, 0.9868, 0.9912
- **Spearman p-value:** 5.08 × 10<sup>−8</sup>, 7.38 × 10<sup>−11</sup>, 7.38 × 10<sup>−11</sup>, 6.54 × 10<sup>−12</sup>
- **Kendall τ vs. Score@1:** 0.8462, 0.9341, 0.9341, 0.9560

To verify that macro-averaging heterogeneous task scores does not bias the overall leaderboard, Table 8 compares Overall Score@1 against five scale-invariant and per-task normalized aggregations across all 14 models and 47 tasks. All alternative aggregations exhibit strong rank agreement with Overall Score@1, with Spearman ρ ∈ [0.9604, 0.9912] and Kendall τ ∈ [0.8462, 0.9560]. Per-task Median similarly achieves ρ = 0.9868, p = 7.38 × 10<sup>−11</sup>, and τ = 0.9560 (as stated in the chunk). Minor rank swaps occur only within tightly clustered tiers (such as ranks 2 to 3 and 6 to 8), while the top-ranked model and overall capability hierarchy remain consistent.

**Covers:** Appendix C continued — configuration table rows for spoken-query-search, training-error-tracing, and video-moment-search; C.1 Shared Container Stack and Network Isolation; C.2 Designated Submission API Models (Table 7); C.3 Stage 2 Verifier Judges; C.4 Scoring Heterogeneity and Aggregation Robustness (Table 8).
