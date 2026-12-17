> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 3 Experimental Setup
**In one sentence:** Frontier coding agents are evaluated on all 47 Search-Engine Bench tasks in isolated, containerized Docker environments with strict network and credential controls, using 14 model–harness configurations run once per task (658 runs, Score@1, 1–6-hour budget).
## Key points
- All 47 Search-Engine Bench tasks are run in a standardized containerized environment, described in Section 3.1 (evaluation environment) and Section 3.2 (agent configurations).
- Tasks run in isolated Docker containers orchestrated by Harbor, built from shared CPU and GPU base images (Python, PyTorch, FAISS, and standard retrieval, reranking, and document libraries) plus task-specific dependencies, corpora, and checkpoints, under isolated compute, memory, and storage quotas.
- All 23 GPU tasks in the 14 configurations evaluated here ran on a single NVIDIA A100-SXM4 40GB GPU across Stages 1 and 2, even though Search-Engine Bench accepts any single GPU with leaderboard disclosure.
- A per-container egress gateway blocks general internet access during both development and verification; offline submissions have no outbound access, while API-enabled tasks permit only openrouter.ai, api.jina.ai, or a task-defined subset.
- API-enabled submissions use designated OpenRouter and Jina endpoints via isolated keys separate from agent and verifier credentials, with no call, token, or spend quotas — usage is bounded only by each task's development budget, runtime limits, and per-query constraints.
- 14 models at maximum supported reasoning effort are evaluated: 6 proprietary and 8 open-weight, run via Codex CLI (the four GPT models) or Claude Code (both Claude models and all eight open-weight models) across 14 configurations and 658 runs.
- Each configuration runs once per task under Score@1 within a 1–6 hour budget, because multi-run replication is prohibitively costly: one pass totals 658 runs and up to $1,339 in API spend for a single leading model.
- Results are reported with 10,000-resample bootstrap 95% confidence intervals (Table 1) and paired bootstrap and permutation tests (Miller, 2024) in Appendix C.5, and fixed verifier LLM judges audit Stage 2 files and trajectories under isolated credentials.
---
## 3 Experimental Setup

> "We evaluate frontier coding agents across all 47 Search-Engine Bench tasks in a standardized containerized environment. We describe the evaluation environment in Section 3.1 and the agent configurations in Section 3.2."

## 3.1 Evaluation Environment

### Container Runtime

Tasks run in isolated Docker containers orchestrated by Harbor (Merrill et al., 2026), extending shared CPU and GPU base images (Python, PyTorch, FAISS, and standard retrieval, reranking, and document libraries) with task-specific dependencies, corpora, and checkpoints (Appendix C.1), under isolated compute, memory, and storage quotas (Appendix C).

| Aspect | Detail |
|---|---|
| Orchestration | Harbor (Merrill et al., 2026), isolated Docker containers |
| Shared base images | CPU and GPU images with Python, PyTorch, FAISS, and standard retrieval, reranking, and document libraries |
| Task-specific additions | Task-specific dependencies, corpora, and checkpoints (Appendix C.1) |
| Resource isolation | Isolated compute, memory, and storage quotas (Appendix C) |
| GPU hardware in this evaluation | All 23 GPU tasks on a single NVIDIA A100-SXM4 40GB GPU across Stages 1 and 2 (Appendix D), for the 14 configurations evaluated here |

While Search-Engine Bench accepts any single GPU with leaderboard disclosure, the hardware above is what the 14 configurations evaluated here actually used.

### Network Isolation

A per-container egress gateway enforces hostname rules separately for Stage 1 and Stage 2 and blocks general internet access during both development and verification (Appendix C.1).

| Task type | Outbound network access |
|---|---|
| Offline tasks | No outbound network access for submissions |
| API-enabled tasks | Only openrouter.ai, api.jina.ai, or a task-defined subset |
| Several API-enabled tasks | Offline final execution is required during verification (Appendix C), even though development may use the permitted APIs |

### Submission APIs

On API-enabled tasks, submissions access designated OpenRouter and Jina endpoints via isolated keys separate from agent and verifier credentials.

| Endpoint | What it serves (Appendix C.2) |
|---|---|
| OpenRouter | Fixed pools of lightweight generation, embedding, and reranking models |
| Jina | Retrieval-only embedding and reranking endpoints |

To avoid constraining system design, the authors impose no call, token, or spend quotas on permitted APIs; usage is bounded only by each task's development budget, runtime limits, and per-query constraints.

### Verifier Judges

Where required in Stage 2, fixed verifier LLM judges audit files and trajectories for compliance and grade open-ended answers or evidence against task rubrics under isolated credentials inaccessible to submitted programs (Appendix C.3).

## 3.2 Evaluated Coding Agents

### Models

We evaluate 14 models at maximum supported reasoning effort.

| Group | Count | Models |
|---|---|---|
| Proprietary — OpenAI, 2026b | 4 | GPT-6 Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Luna |
| Proprietary — Anthropic, 2026b | 2 | Claude Fable 5.2, Claude Opus 5.5 |
| Open-weight — DeepSeek-AI, 2026 | 1 | DeepSeek V4.1 Flash 1017 |
| Open-weight — Moonshot AI, 2026 | 2 | Kimi K3.1 Pro, Kimi K3 |
| Open-weight — Z.ai, 2026 | 2 | GLM 5.3, GLM 5.3 Flash |
| Open-weight — Xiaomi, 2026 | 2 | MiMo-V2.6-Pro, MiMo-V2.6Flash |
| Open-weight — StepFun, 2026 | 1 | Step 5 Preview |

Total: 6 proprietary + 8 open-weight = 14 models, each at maximum supported reasoning effort.

### Agent Harnesses

| Harness | Models run with it |
|---|---|
| Codex CLI (OpenAI, 2026a) | The four GPT models |
| Claude Code (Anthropic, 2026a) | Both Claude models and all eight open-weight models |

Together these form 14 configurations and 658 runs. Table 14 (Appendix D) lists harness versions, provider routes, reasoning settings, and release dates.

### Single-Run Protocol

Each configuration runs once per task under Score@1 to measure single-attempt delivery within a 1–6 hour budget.

> "Multi-run replication across all 14 configurations is prohibitively costly, as one pass totals 658 runs and up to $1,339 in API spend for a single leading model."

This follows prior long-horizon benchmarks (Miserendino et al., 2025; Deng et al., 2025; Mang et al., 2026; Liu et al., 2026). Uncertainty and comparisons are quantified rather than repeated: the authors report 10,000-resample bootstrap 95% CIs (Table 1) and paired bootstrap and permutation tests (Miller, 2024) in Appendix C.5.

**Covers:** Section 3 Experimental Setup, including 3.1 Evaluation Environment (container runtime, network isolation, submission APIs, verifier judges) and 3.2 Evaluated Coding Agents (models, agent harnesses, single-run protocol).
