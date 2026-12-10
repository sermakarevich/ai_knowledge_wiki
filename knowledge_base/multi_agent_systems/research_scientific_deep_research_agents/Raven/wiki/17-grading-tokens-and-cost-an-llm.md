> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Grading, Tokens, and Cost (Appendix C.3 end – C.7, Author List)

**In one sentence:** The appendix spells out how Raven-Research, Raven-Code, Raven-Design, Raven-Oncall and skill retrieval were graded and budgeted (LLM-judge grading, token and cost accounting, per-benchmark protocols, and comparability caveats such as non-common cost bases and possible benchmark contamination), and reports SkillCorpus skill-gain tables (Tables 12–13).

## Key points
- Raven-Research answers are graded by an LLM judge (GPT-5.6 Luna Pro, temperature 0) for semantic equivalence; unanswered questions and timeouts count as wrong, and regrading the same answers moved accuracy by about 1.3 percentage points.
- Costs are not all on one basis: in the DeepSeek-V4-Flash group one DeepSeek list-price schedule is applied to all three systems' recorded usage, but Perplexity cost is measured, Gemini cost converts the billed rate, and MiroThinker cost uses its list price.
- Raven-Research limits: two web tools, at most 150 tool iterations, 16,384 output tokens per call, high reasoning effort, and 90 minutes per question on DeepSeek-V4-Flash (120 and 200 minutes on the two self-hosted models); each system answered each question once, Aug 10–18, 2026.
- The comparison is observational only (different turn limits, time limits, context policies), the questions were also used during research-flow development, and no system blocked public copies of the benchmarks, so absolute BrowseComp and Humanity's Last Exam scores may be overestimated.
- Raven-Code is evaluated with the internal AgentEval (disposable Docker containers, usage proxy, fresh-container grading); SWE-bench Pro uses 731 tasks offline with 3,600 s per task, SWE-bench Verified 500 tasks, WorkBuddy-Code 80 tasks × 3 attempts, SWE-Refactor 20 stack migrations scored 0–100.
- DataAgentBench: 270 planned trials all graded, 5 trials per query, 5,400 s per trial, 24 concurrent; run on Aug 24, 2026 with Claude Opus 5 via OpenRouter, counted as a tuned-prompt system and not yet submitted to the leaderboard maintainers.
- Raven-Oncall AI4AI caps the model at 50,332,176 parameters with 300 s per training run and 5 GPU-hours per campaign; AI4S has 17 tasks (7 engineering simulation) judged manually against hidden rubrics.
- SkillCorpus skills raise pooled scores: +7.5 ± 2.3 on SkillsBench (z = 3.2), +1.51 ± 0.49 on GDPval (z = 3.1), +2.79 ± 0.70 on QwenClawBench (z = 4.0); the ablation shows curated catalog + fine-tuned retrieval gives +13.4 versus +4.6 (off-the-shelf Qwen3) and +5.7 (raw crawl).

---

## C.3 (end): Grading, Tokens, and Cost
- Judge: GPT-5.6 Luna Pro at temperature 0 grades the short final answer for semantic equivalence with the reference. Accuracy = fraction correct; no answer / timeout = incorrect. Regrading changed accuracy by about 1.3 pp.
- Token counts: per-question means of provider-reported usage, cache reads included in input.
- Cost: for the DeepSeek-V4-Flash group one DeepSeek list-price schedule is applied to recorded usage of all three systems (common basis, but differs from amounts billed). Commercial services are not on a common basis: "the Perplexity cost is measured, the Gemini cost converts the billed rate, and the MiroThinker cost applies its list price."

### Systems and Budgets
- Qwen3.6-35B-A3B and a 4-bit GPTQ build of Qwen3.5-397B-A17B are self-hosted with thinking enabled; DeepSeek-V4-Flash is accessed through the official DeepSeek API.
- MiroFlow: main agent with a 150-turn limit; final answer extracted with Qwen3.6-35B-A3B in all three groups. DeepSeek-Harness runs its default loop.
- The three local harnesses use Serper for search and Jina Reader for page retrieval, each keeping its own loop, context policy and sampling settings.
- Raven-Research: two web tools, ≤150 tool iterations, 16,384 output tokens per call, high reasoning effort, per-question limit 90 min (DeepSeek-V4-Flash) / 120 and 200 min (two self-hosted models).
- Three commercial services ran end to end with their own models and search. One answer per question per system, Aug 10–18, 2026.

### Comparability
- Different turn limits, time limits and context policies: an observational comparison that does not isolate individual harness components.
- The same questions were used while the research flow was developed; none of the systems blocked public copies of the benchmarks, so absolute BrowseComp and HLE scores "may therefore overestimate performance in an uncontaminated evaluation."

## C.4 Raven-Code

### Harness and Baselines
AgentEval runs each attempt in a disposable Docker container, records every model request through a usage proxy, and grades in a fresh container with each benchmark's own grading code; Raven-Code is invoked as a single-turn command-line agent. Baselines: Claude Code (claude-agent-sdk), OpenCode, Hermes Agent, DeepSeek-Harness (SDK). Each task attempted once, infrastructure failures count as unsolved, no task excluded.

| Benchmark | Size | Key protocol |
|---|---|---|
| SWE-bench Pro | 731 tasks, 11 repos | Offline generation (no network interface, Unix-socket model traffic, reference-fix git objects removed); online grading; Qwen3.8-27B via vLLM; 3,600 s/task |
| SWE-bench Verified | 500 tasks | Upstream grading; 3,600 s/task; network access during generation; Claude Code Opus 4.8 entry is the VALS.ai value |
| WorkBuddy-Code | 80 tasks | 3 attempts × up to 3,600 s; reward = mean hidden-test pass rate; Opus 4.8 baselines are official leaderboard values; Raven-Code runs with DeepSeek-V4-Flash and Opus 4.8 also blocked 35 code-hosting and search domains |
| SWE-Refactor | 20 stack migrations | Score 0–100: model-based migration audit (gate), all-or-nothing behavioral tests, six adversarial verification rounds; network limited to model gateway; baselines are official leaderboard values at max reasoning effort; Raven-Code uses max effort with GPT-5.6 Luna |
| DataAgentBench | 270 planned trials | 5 trials/query, hints enabled, official validator; Pass@1 = per-query pass rate averaged within then across datasets; Pass@5 = 1 if any of 5 trials succeeds; 5,400 s/trial, 24 concurrent, Aug 24, 2026 |

- SWE-Refactor: the audit was repeated for Raven-Code on one task whose audit gate maintainers acknowledged as unreliable; reported score combines task results from several runs.
- DataAgentBench: Claude Opus 5 via OpenRouter as main model with a data-agent tool set and DAB-specific checks; a semantic-mapping step also used Claude Haiku 4.5 and Claude Sonnet 5, so it counts as a tuned-prompt system; not submitted to the leaderboard maintainers.

## C.5 Raven-Design

### Harness and Baselines
AgentEval, one attempt per task, containers with 2 CPUs and 8 GB memory, August 2026. The deck pipeline fixes slide coordinates and typography; the agent fills layout slots. Visual-artifact results use rendering and preview tools, Task State, and always-loaded design skills. Claude Code via claude-agent-sdk (built-in web search disabled) and Hermes Agent.

### PresentBench
- Instruction plus read-only background materials; agent must produce an editable PPTX.
- Official evaluator converts deck to PDF; judge Gemini 3 Flash answers about 54 binary checklist items per task. In these runs the judge receives the rendered deck through a different file transport than the official evaluator.
- Public leaderboard entries were evaluated on all 238 tasks; not every Raven-Design and Claude Code configuration was, and failed generations are excluded from the mean. Raven-Design with GPT-5.6 Luna: 229 tasks produced a valid deck, 228 scored, with no image generation or image search.

### ArtifactsBench and GDPval
- ArtifactsBench: SVG generation and data-visualization dashboard tasks, after removing tasks with known source defects. GDPval: public gold subset without audio/video and without live web search needs.
- An internal grader renders each deliverable and asks GPT-5.6 Luna to assess it (differs from both official protocols; for GPT-5.6 Luna configurations generator and judge are the same model).
- ArtifactsBench: timed screenshots, replay of frozen interaction intents with no-action controls, official ten-item checklist scored 0–100. GDPval: each rubric item met / not met, weighted score 0–100.

## C.6 Raven-Oncall

### AI4AI
- Agent may modify only the training script of autoresearch; data pipeline, tokenizer, held-out validation shard and evaluation function fixed; no package installation; parameters ≤ 50,332,176.
- Each training run 300 s of single-GPU time; each campaign 5 GPU-hours on a machine with two A800 80GB GPUs.
- BPB measured over 20,971,520 tokens of the held-out shard; each reported BPB is the mean over seeds of the final configuration: 5 (Claude Code), 6 (Raven-Oncall with Claude Opus 5), 10 (DeepSeek-V4.1-Flash).
- Two Raven-Oncall campaigns share one task statement; Claude Code got a separately written statement with the same budget and constraints.
- Runtime = wall-clock of the whole campaign; cost = campaign total. Opus 5 cost for Raven-Oncall is billed through OpenRouter; DeepSeek-V4.1-Flash cost uses DeepSeek's peak-hour prices; Claude Code cost applies Claude Opus 5 API prices to recorded usage.

### AI4S (17 tasks)
- Engineering simulation (7): three CalculiX (elastic-plastic cantilever limit load; contact problem requiring evidence the penalty stiffness was retained; 25-minute limit-load task testing whether the agent requests extra budget) and four OpenFOAM (two dam-break runs with divergent fixed step and loose Courant limit; transient dam-break with seeded viscosity error; steady turbulent bump with ~880,000 cells).
- Compute tuning (2): Qwen3-8B batch inference — minimize batch wall time; prohibit truncation.
- Model training (3): Qwen3-Embedding-0.6B on NFCorpus — fine-tuning, resuming an interrupted job, continuing a partially completed campaign from a previous shift.
- Remaining: 2-D heat equation with analytic solution, BM25 tuning on NFCorpus, a GitLab merge-request review bot and pipeline, and two molecular simulations (density and self-diffusion of liquid ethanol; hydration free energy of phenol by thermodynamic integration).
- Each task has a budget in wall-clock, core or GPU minutes; success judged manually against the task statement and a task-specific rubric with withheld reference values. Same budgets and machines for all; for simulation and batch inference Claude Code's statements also included machine addresses and job commands, which Raven-Oncall selects itself.

## C.7 Skill Retrieval and Reuse
Tables 12 and 13 are reproduced as reported by SkillCorpus [64].

### Grading and Accounting
- SkillsBench: binary pass rate over all 87 tasks; the 4 tasks that do not build count as failures in both conditions. GDPval is graded by a GPT-4o judge (different family from the backbones). QwenClawBench uses its official automated checks plus an LLM judge.
- Qwen3.5-397B-A17B runs as a 4-bit GPTQ build; default inference settings (greedy decoding for Qwen, default thinking effort for Claude Opus 4.7); both conditions of a cell share settings, so absolute baselines are not comparable with leaderboard values, but within-cell comparisons are.
- Pooled gain averages each task's paired difference over the four cells; its standard error divides the standard deviation of these averages by √(number of tasks) — task-clustered and more conservative than treating cell–task pairs as independent.

### Frontier Check, Ablation, Retrieval
- Claude Opus 4.7 check: OpenClaw on SkillsBench once per condition. Ablation: replaces exactly one pipeline component in a single run.
- Standalone retrieval follows the SkillRouter protocol [81] on the 75 core SkillsBench tasks (excluding 12 generic-only cases); Hit@1 = fraction of tasks whose top-ranked skill belongs to the designated ground-truth set.

### Table 12: Effect of SkillCorpus skills per harness–backbone cell
SkillsBench = Pass@1 (%); GDPval and QwenClawBench = mean reward × 100; three-run means.

| Cell | SB None | SB Skills | SB Gain | GDPval None | GDPval Skills | GDPval Gain | QCB None | QCB Skills | QCB Gain |
|---|---|---|---|---|---|---|---|---|---|
| Raven × Qwen3.5-27B | 10.0 | 16.5 | +6.5 | 82.6 | 83.8 | +1.2 | 66.9 | 70.8 | +3.9 |
| Raven × Qwen3.5-397B-A17B | 9.2 | 22.6 | +13.4 | 84.0 | 85.2 | +1.2 | 68.8 | 73.2 | +4.4 |
| OpenClaw × Qwen3.5-27B | 8.8 | 13.0 | +4.2 | 81.2 | 83.1 | +1.9 | 65.2 | 66.7 | +1.5 |
| OpenClaw × Qwen3.5-397B-A17B | 11.1 | 16.9 | +5.8 | 82.2 | 84.0 | +1.8 | 65.7 | 67.0 | +1.3 |
| Pooled gain | | | +7.5 ± 2.3 | | | +1.51 ± 0.49 | | | +2.79 ± 0.70 |
| z-score | | | 3.2 | | | 3.1 | | | 4.0 |

### Table 13: Single-run ablation, Raven × Qwen3.5-397B-A17B, SkillsBench Pass@1 (%), 87 tasks
| Catalog | Retrieval stack | Pass@1 | Gain |
|---|---|---|---|
| No skills | – | 9.2 | – |
| Curated | Fine-tuned | 22.6 | +13.4 |
| Curated | Off-the-shelf Qwen3 | 13.8 | +4.6 |
| Raw crawl | Fine-tuned | 14.9 | +5.7 |

## D Author List
Project Leader: Chuanrui Hu. Core Contributors: Dizhan Xue, Chuanrui Hu. Contributors: Zuyi Zhou, Hongda Chen, Xingze Gao, Zhao Wang, Pengfei Yao, Zhengwei Wu, Tong Li, Ethan Wang, Xiaotian Luo, Juwei Yue, Jie Huang, Hui Zhang, Weixiang Chen, Chang Zhang, Yuqi Yang, Yifan Chen, Yunyun Han. Corresponding Author: Yafeng Deng.

**Covers:** Appendix C.3 (Grading, Tokens, and Cost; Systems and Budgets; Comparability) through C.4–C.7, Tables 12–13, and Appendix D, pp. 78–82.
