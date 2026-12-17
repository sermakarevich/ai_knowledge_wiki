# **3 Experimental Setup**

### **3 Experimental Setup**

We evaluate frontier coding agents across all 47 Search-Engine Bench tasks in a standardized containerized

environment. We describe the evaluation environment in Section 3.1 and the agent configurations in Section 3.2.


**3.1** **Evaluation Environment**


**Container Runtime.** Tasks run in isolated Docker containers orchestrated by Harbor (Merrill et al., 2026),
extending shared CPU and GPU base images (Python, PyTorch, FAISS, and standard retrieval, reranking,
and document libraries) with task-specific dependencies, corpora, and checkpoints (Appendix C.1), under
isolated compute, memory, and storage quotas (Appendix C). While Search-Engine Bench accepts any single
GPU with leaderboard disclosure, the 14 configurations evaluated here ran all 23 GPU tasks on a single
NVIDIA A100-SXM4 40GB GPU across Stages 1 and 2 (Appendix D).


**Network Isolation.** A per-container egress gateway enforces hostname rules separately for Stage 1 and Stage 2
and blocks general internet access during both development and verification (Appendix C.1). Submissions
on offline tasks have no outbound network access, whereas API-enabled tasks permit only openrouter.ai,
api.jina.ai, or a task-defined subset, and several require offline final execution during verification (Appendix C).


**Submission APIs.** On API-enabled tasks, submissions access designated OpenRouter and Jina endpoints
via isolated keys separate from agent and verifier credentials. OpenRouter serves fixed pools of lightweight
generation, embedding, and reranking models, and Jina serves retrieval-only embedding and reranking
endpoints (Appendix C.2). To avoid constraining system design, we impose no call, token, or spend quotas
on permitted APIs and bound usage only by each task’s development budget, runtime limits, and per-query
constraints.


**Verifier Judges.** Where required in Stage 2, fixed verifier LLM judges audit files and trajectories for compliance
and grade open-ended answers or evidence against task rubrics under isolated credentials inaccessible to
submitted programs (Appendix C.3).


**3.2** **Evaluated Coding Agents**


**Models.** We evaluate 14 models at maximum supported reasoning effort. Six are proprietary: GPT-6
Astra, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Luna (OpenAI, 2026b), Claude Fable 5.2, and Claude Opus
5.5 (Anthropic, 2026b). Eight are open-weight: DeepSeek V4.1 Flash 1017 (DeepSeek-AI, 2026), Kimi K3.1
Pro, Kimi K3 (Moonshot AI, 2026), GLM 5.3, GLM 5.3 Flash (Z.ai, 2026), MiMo-V2.6-Pro, MiMo-V2.6Flash (Xiaomi, 2026), and Step 5 Preview (StepFun, 2026).


**Agent Harnesses.** We use Codex CLI (OpenAI, 2026a) for the four GPT models and Claude Code (Anthropic,
2026a) for both Claude models and all eight open-weight models across 14 configurations and 658 runs.
Table 14 (Appendix D) lists harness versions, provider routes, reasoning settings, and release dates.


**Single-Run Protocol.** Each configuration runs once per task under Score@1 to measure single-attempt delivery
within a 1–6 hour budget. Multi-run replication across all 14 configurations is prohibitively costly, as one pass
totals 658 runs and up to $1,339 in API spend for a single leading model. This follows prior long-horizon
benchmarks (Miserendino et al., 2025; Deng et al., 2025; Mang et al., 2026; Liu et al., 2026). We report
10,000-resample bootstrap 95% CIs (Table 1) and paired bootstrap and permutation tests (Miller, 2024) in
Appendix C.5.
