# Agent Harness & Engineering

Research on the **harness** — the deterministic scaffolding around an LLM that handles tool routing, context management, permissions, and execution. Central thesis of this category: agent quality is mostly a harness problem, not a model problem.

## Papers

- [[LongCapHarness/summary]] — Harnessing beats post-training for long context: a harnessing agent builds executable capability primitives that lift Llama3-8B ~64 points at a fraction of training cost.
- [[NvidiaHkustAutoResearchHarness/summary]] — Pointer only: HKUST + NVIDIA on harness design for auto-research agents — the harness, not the model, decides whether research agents work. Placeholder until the full paper is distilled.
- [[NvidiaContextMgmtCodesign/summary]] — Pointer only: NVIDIA on context-management co-design — compaction as part of model training rather than bolted on. Placeholder until the full paper is distilled.
- [[TimeTravelContainerSandbox/summary]] — TimeTravelContainer live-forks a running container (processes, memory, filesystem) in 1–3s rootless on gVisor; clones chip-design sessions 84x faster with 70% less memory.
- [[AI_Harness_Engineering/summary]] — Seven-layer harness model (Instruction, Tools, Memory, Execution, Policy, Observability, Evaluation) for production-grade agents.
- [[AGENTIC_ENGINEERING_PATTERS/summary]] — Practitioner guide: harness quality, review discipline, and reusable knowledge as the engineer's new core responsibilities.
- [[AgentHarnessEngineering/summary-alt]] / [[AgentHarnessEngineering/summary]] — Two practitioners converge on: Agent = Model + Harness. Harness quality is the new competitive moat.
- [[AgenticHarnessForCompilers/summary]] — First agentic harness (llvm-autofix) for LLVM compiler bug repair; best model only 20% correctness, exposing reasoning gaps.
- [[AutoHarness/summary]] — LLM auto-synthesizes a code harness via Thompson-sampling tree search; Gemini-Flash+Harness beats Gemini-Pro.
- [[AutoHarnessImprovingLLMAgents/summary]] — Duplicate of AutoHarness; same paper on automatic harness synthesis.
- [[BuildingEffectiveAICodingAgents/summary]] — OPENDEV: open-source terminal coding agent with 5-layer safety, adaptive context compaction, multi-model routing.
- [[ClaudeManagedAgents/summary]] — Anthropic's production platform abstracts agent infrastructure; 10x faster deployment with self-evaluation loops.
- [[ContextLanguageModels/summary]] — Give the model its working memory as an editable text file and it decides what to keep and drop itself, beating fixed compaction rules on web, coding and optimization tasks.
- [[distill-predev-harness/summary]] — Frontier labs need compute burned but good harnesses cut tokens per job; why incentives work against efficient agent scaffolding.
- [[ExternalizationInLLMAgents/summary-alt]] / [[ExternalizationInLLMAgents/summary]] — Survey: agent progress comes from externalizing memory, skills, and protocols into persistent runtime.
- [[FreehandTheBitterLessonComesToAgentHarnesses/summary]] — Minimal harness (work tool, own history, time/cost counter) beats heavy scaffolding for frontier models; scaffolding helps weak models and holds strong ones back.
- [[HarnessLearningEnablesGeneralizableTestTimeAdaptation/summary]] — A learned second program rewrites the harness's built-in instructions after seeing practice mistakes; the rewriting skill generalizes to new question types.
- [[HermesAgent/summary]] — Nous Research's self-hosted, provider-agnostic personal agent: ~54 tools, SQLite+FTS5 session store, plugin/skill extensibility, 200+ models via OpenRouter, MIT-licensed.
- [[HowMuchLlmDoesASelfRevisingAgentActuallyNeed/summary]] — Decomposing agent competence shows explicit world-model planning matters most; LLM's marginal contribution is small.
- [[LettingModelsManageTheirOwnContextWhereWeStand/summary]] — Lets the model itself decide when and what to compact instead of fixed harness rules; survey of where context self-management stands.
- [[MetaHarness/summary]] — Outer-loop harness optimization: a coding-agent proposer gets full filesystem access to prior harnesses' source, scores, and raw execution traces (up to 10M tokens) and rewrites harness code; +7.7pp over ACE on text classification, +4.7pp on IMO-level math, #1 Haiku 4.5 harness on TerminalBench-2.
- [[MtaAgentOpenRecipeForMultimodalDeepSearchAgents/summary]] — Open 32B agent trained on 21K multimodal multi-hop trajectories; beats GPT-5 and Gemini-2.5-Pro.
- [[NativeEvolution/summary]] — Agents spontaneously explore and distill "World Knowledge" docs with no reward; ~20% accuracy gains with cross-model transfer.
- [[NaturalLanguageAgentHarnesses/summary]] — Formalizes harnesses as portable natural-language specs interpreted by a shared runtime.
- [[NemoClawLocalAgent/summary]] — NVIDIA's local agent: 120B model + sandbox + messaging on local GPU with interactive policy approval.
- [[SemaClaw/summary]] — Multi-agent harness framework with DAG orchestration, PermissionBridge runtime safety checkpoints, and three-tier context + wiki-based long-term memory; harness improvements alone yielded +13.7pp task completion with model fixed.
- [[SmallLanguageModelsAreTheFutureOfAgenticAi/summary]] — SLMs (<10B) match 30–70B LLMs on agent sub-tasks at 10–30x lower cost; 6-step migration algorithm.
- [[SynthesizingMultiAgentHarnesses/summary]] — AgentFlow auto-synthesizes multi-agent harnesses via a typed graph DSL (roles, topology, tools, prompts, protocols) guided by runtime diagnostics; discovers 10 Chrome zero-days including 2 Critical CVEs.
- [[TheEvolutionOfToolUseInLLMAgents/summary]] — Survey unifying single→multi-tool orchestration across six dimensions; topology-aware planning is the frontier.
- [[TheLastHarnessYoullEverBuild/summary]] — Two-level meta-learning system: inner loop (Worker/Evaluator/Evolution agents) iteratively improves a harness per task; outer loop optimizes the evolution protocol itself across tasks — zero human harness engineering.
- [[ToolAttentionIsAllYouNeed/summary]] — MCP middleware scoring tools by Intent–Schema Overlap, state-gating, and lazy-loading full schemas only for top-k; cuts per-turn tool tokens 95% (47.3k→2.4k) on a 120-tool simulated benchmark.
- [[TowardsEndToEndAutomationOfAIResearch/summary]] — End-to-end AI research pipeline from ideation to manuscript; produced a paper that passed ICLR workshop review.
- [[UltraLongHorizonAgenticScience/summary]] — ML-Master 2.0: Hierarchical Cognitive Caching memory runs 24h Kaggle ML tasks at 56.4% medal rate.
- [[APracticalGuideToBuildingAgents/summary]] — OpenAI's practical guide covering agent definition, tool taxonomy (data/action/orchestration), single-vs-multi-agent orchestration patterns, and layered guardrails; start simple, add complexity only when needed.
- [[BuildYourOwnAgentHarness/summary]] — iii framework decomposes the harness into ~13 independent WebSocket workers on a shared bus, each exposing capabilities via one `iii.trigger()` primitive; any layer is independently swappable.
- [[AgenticHarnessEngineering/summary]] — AHE auto-evolves coding-agent harnesses using component, trajectory, and decision observability; +7.3pp on Terminal-Bench 2 in ten iterations with cross-model and cross-benchmark transfer.
- [[HarnessEngineering/summary]] — Frames all LLM infrastructure as a deterministic 'harness' via R.E.S.T. + PPAF; treats the harness — not the model — as the differentiating production-grade engineering surface.
- [[BuildingLongRunningAgenticAISystems/summary]] — GAN-inspired Generator-Evaluator-Planner harness for 5+ hour agent runs; live Playwright evaluation and pre-build contract negotiation eliminate self-evaluation blindness; harness complexity shrinks as models improve.
- [[ScalingLawsAgentHarnesses/summary]] — EFC (Effective Feedback Compute) credits harness feedback only when informative, valid, non-redundant, and retained; EFC/D_task hits R² = 0.99 vs 0.33–0.42 for raw tokens/tool calls as a scaling coordinate.
- [[ProactiveAgentTGLTrigger/summary]] — Replaces LLM-as-trigger with a lightweight temporal graph model; joint trigger + entity-routing head in one forward pass gives +16.7 mean F1 across 14 backbones at 11 ms/event, 4–83x faster than LLM triggers.
- [[HarnessUpdatingNotHarnessBenefit/summary]] — Harness-updating is flat across capability tiers (9B matches frontier); harness-benefit is non-monotonic — mid-tier models gain most; weak models fail to load or follow their harness.
- [[AgenticAIOnMacWithMLX/summary]] — Four-layer local agent stack for Mac (MLX → MLX-LM → MLX-LM Server → any OpenAI-compatible framework); Neural Accelerators, continuous batching, and Thunderbolt RDMA enable fully on-device agentic runs.- [[Kernel/summary]] — Managed cloud-browser infrastructure for AI agents; sandboxed Chromium with stealth, auth, and observability built in, billed per second; unikernel architecture claims ~5.8x faster, ~50% cheaper than Browserbase.
- [[ReinforcedAgent/summary]] — Reviewer agent evaluates provisional tool calls before execution, catching errors pre-execution; +5.5% BFCL irrelevance, +7.1% τ²-Bench; reasoning-model reviewers hit 3.1:1 benefit-to-harm ratio.
- [[NOOAObjectOrientedAgents/summary]] — Represents an LLM agent as a plain Python object -- methods are actions, fields are state, docstrings are prompts -- combining six model-facing capabilities no other of 14 surveyed frameworks unify; 82.2% SWE-bench Verified.
- [[BitterLessonOfToolCalling/summary]] — Programmatic tool calling (one Python script vs. per-call JSON) matches or beats native tool calling in 11/14 models on BFCL v4; advantage widens with chain length, fan-out, and context flooding, and tracks model generation, not vendor.
- [[AmuxHarnessGuide/summary]] — Fix every agent mistake once in the harness, never in the output; model is commodity, harness is the moat.
- [[ClaudeTagOrgAgentHarness/summary]] — Shared org-level assistant in team chat with shared context; grows from hand-held to proactive long-task runner.
- [[CodeAsAgentHarness/summary]] — Survey of code as the agent's living control room for grounding, organization, and verification.
- [[Harness/summary]] — Rust control plane with Postgres-backed scheduling, policy enforcement, and challenger review over external agent CLIs.
- [[Harness1SearchAgents/summary]] — State-externalizing harness tracks search bookkeeping so the model focuses on what to investigate next.
- [[HarnessEngineeringCourse/summary]] — 15-chapter teaching codebase adding one harness primitive per chapter; model asks, harness decides.
- [[HarnessHandbook/summary]] — Auto-generated handbook organized by function, not files, makes evolving harnesses navigable and editable.
- [[HarnessUpdatingIsNotHarnessBenefit/summary]] — Any model writes good harness manuals, but only mid-tier models reliably benefit from reading them.
- [[HarnessX/summary]] — Composable harness foundry auto-tuning instructions, tools, and memory from past failures; lifts small models.
- [[HarnessingAgenticEvolution/summary]] — Meta-loop fixes how the team improves instead of the output; head chef over trial-and-error cooks.
- [[LLMHarness/summary]] — Survey companion site with ETCLOVG seven-layer harness taxonomy and open-source harness catalog.
- [[LangChainCustomHarness/summary]] — Minimal create_agent harness plus composable middleware; production stacks pick capability groups by lifespan.
- [[LocalHarnessPersonalAgents/summary]] — Local scoreboard learns implicit preferences; cloud model handles only explicit instructions.
- [[ModelOrHarnessFailureTaxonomy/summary]] — 41-way map pinning each agent failure on model, harness, tool, instruction, or environment.
- [[NaturalLanguageHarnesses/summary]] — Harness as portable natural-language doc run by a shared runtime; matches coded harnesses on benchmarks.
- [[OmniAgenticAnalyticsHarness/summary]] — Coordinator agent over semantic-layer tools for governed multi-step analytics; 99% Claude Code-written.
- [[OsmaniHarness/summary]] — Agent quality is the kitchen, not the chef; fix every failure permanently in the harness.
- [[PrimeAgentSelfImprovingHarness/summary]] — Continual harness notebook plus persistent REPL and sub-agent copies cut harness-caused failures.
- [[ScalingTheHarnessInAgenticAI/summary]] — System scaling over model scaling: memory, context, tools, and verification are the bottleneck.
- [[SelfHarness/summary]] — Agent rewrites its own operating instructions from trial and observation, with no human help.
- [[SelfHarnessHarnessesThatImproveThemselves/summary]] — Operating instructions self-fix from failure recordings; keeps only verified improvements.
- [[Superharness/summary]] — SQLite-backed coordination layer letting multiple coding-agent CLIs share one project without collisions.
- [[TheHarnessEffect/summary]] — Orchestration layer matters more than model choice for cost: 41% cheaper on same models and tasks.
- [[TheAnatomyOfAnAgentHarness/summary]] — Agent = model + harness; filesystem, bash, sandboxes, memory, and anti-context-rot defenses derived from model limits; Terminal-Bench gains from harness alone.
- [[ModularRSI/summary]] — Benchmark-disjoint, contrastive, modular framework for generalizable recursive harness self-improvement; 2,000 Harbor tasks, five modules evolved independently, gains transfer cross-domain and cross-model.
- [[LearnHarnessEngineering/summary]] — Course teaching reliable coding agents via environment design, state, verification, and control; harness as closed-loop system, not smarter model.
- [[TheHarnessProblem/summary]] — Harness-only edit-tool change lifts 15 LLMs ~15 points; Hashline content-hash line tags avoid verbatim reproduction and reject stale edits.
- [[HowToBuildACustomAgentHarness/summary]] — Agent = model + harness; LangChain create_agent minimal loop plus composable middleware delivers right context each step for task-harness fit.
- [[Flowcat/summary]] — Native-Rust self-hosted voice-agent runtime carrying calls through a composable STT-LLM-TTS pipeline as a single binary.
- [[Openlive/summary]] — Open on-device voice/vision loop around any AI brain, with no per-minute audio fees.
- [[Patter/summary]] — Provider-swappable Python/TS SDK giving voice agents a phone number across Twilio/Telnyx/Plivo with Realtime, Pipeline, and Hybrid modes.
- [[PipecatAi/summary]] — Third-party API profile cataloging Pipecat realtime voice-agent framework and Cloud REST surface in machine-readable OpenAPI artifacts.
- [[PipecatLivekitTurn/summary]] — Drop-in Pipecat analyzer wrapping LiveKit's cloud end-of-turn detector for multilingual voice agents, outperforming SmartTurn outside English.
- [[Pipeline/summary]] — AI phone-office for solo US plumbers — call answering, booking intake, owner follow-up. Phase 1 scaffold with voice benchmark harness; live-credential decisions open.

## Research

- [[../../media/2026-10-31-agent-harnesses/article|Agent harnesses: what forty products do between the prompt and the model]] — 44 coding-agent harnesses in six families compared on the loop and first request, edit tool, context and memory, subagents, structured output and headless use, permissions and hooks, cost and observability; one failing test measured under Claude Code, OpenCode, Hermes and pi (first request 1,641 to 23,539 tokens, delegation 1.9x and 5.5x), Terminal-Bench with the model held fixed (18.4 points between harnesses), 44 product bullets and a decision guide.

## Tutorials

- [[tutorials/beads/index|beads]] — Beads from zero: a lightweight, dependency-aware issue tracker (embedded Dolt SQL database) for AI coding agents, CLI-first with `--json` for scripting, plus fleet integration.
- [[tutorials/mcp/index|mcp]] — Model Context Protocol (MCP): a weather server and a client.

## Articles
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
