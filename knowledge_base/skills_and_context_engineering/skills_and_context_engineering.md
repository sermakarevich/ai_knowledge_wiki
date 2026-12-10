# Skills & Context Engineering

Research on **agent skills** (reusable procedural modules), prompt/context evolution, and continual learning via externalized artifacts rather than weight updates.

## Papers

- [[EfficientSkillTokenEfficientAgents/summary]] — Learn the skill first, then compress it under an accuracy floor: guarded pruning cuts output tokens on 11 of 12 model-benchmark pairs while raising accuracy.
- [[AgenticContextEngineering/summary]] — ACE evolves LLM "playbooks" via incremental delta updates; +10% agent gains, 91% lower adaptation latency.
- [[AutomatingSkillAcquisitionThroughLargeScaleMining/summary]] — Mines GitHub for reusable skill cards (SKILL.md); SkillNet cuts steps 30%, boosts reward 40%, 26% have vulns.
- [[GepaReflectivePromptEvolution/summary]] — Prompt optimizer via natural-language reflection + Pareto evolution; +10% over GRPO with 35x fewer rollouts.
- [[HowLovableSelfImprovesEveryHour/summary]] — Stuck-session detector clusters user resolutions into a live knowledge bank injected contextually; agent vent tool self-reports platform failures and doubles as an incident early-warning system.
- [[HyperAgents/summary]] — Self-referential agents where the self-improvement mechanism itself can be modified; recursive domain-general improvement.
- [[MementoSkillsLetAgentsDesignAgents/summary]] — Continual learning for frozen LLMs via evolving executable skill library; +13.7pp GAIA, +20.8pp HLE.
- [[MetaClawJustTalk/summary]] — Dual-timescale learning: fast skill synthesis from failures + opportunistic RL fine-tuning; Kimi-K2.5 21.4%→40.6%.
- [[MetaContextEngineeringViaAgenticSkillEvolution/summary]] — Bi-level optimization co-evolving context strategies and artifacts; 89.1% avg improvement, 13.6x faster.
- [[SimplicityIsEnoughReActAgentsForPromptOptimization/summary]] — ReAct loop that reads test results and rewrites the prompt matches or beats complex prompt-optimizers with far fewer tests; transfers across models.
- [[SkillClawLetSkillsEvolveCollectivelyWithAgenticEvolver/summary]] — Autonomous nightly evolver aggregates multi-user interactions; +42% gains over 6 simulated days.
- [[SokAgenticSkillsBeyondToolUseInLlmAgents/summary]] — Reusable how-to skill guides stop agents relearning each task; curated, verified guides boost success while auto-generated or shared guides risk harm.
- [[TrizGenerativeAiPrompts/summary]] — Handbook mapping ~30 TRIZ innovation tools to prompt templates for ChatGPT/Gemini/Claude; reframes TRIZ tool-chain as Chain-of-Thought; seeds ccTOPP open-prompt project.
- [[AnthropicSelfServiceDataAnalytics/summary]] — Anthropic's four-layer analytics agent stack achieves 95% query automation and ~95% accuracy; skill files alone lift accuracy from 21% to 95%+, outperforming raw SQL corpus retrieval by >74pp.
- [[AgentNativeProductManagementGuide/summary]] — Two Claude Code skills (`ce:strategy` and `ce:product-pulse`) automate PM strategy docs and daily product health reports via MCP, closing the Plan → Ship → Review loop.
- [[SkillTextToSkillStructure/summary]] — SSL three-layer structured encoding for agent skills (scheduling/structure/logic); LLM normalizer converts free-text docs to SSL; improves skill discovery MRR 0.573→0.707 and risk-assessment F1 0.744→0.787.
- [[SkillRetrievalAugmentation/summary]] — Formalizes Skill Retrieval Augmentation (SRA) for agents over a 26K-skill corpus; SRA-Bench reveals the bottleneck is need-aware and relevance-aware skill loading, not retrieval quality.
- [[Caveman/summary]] — Injects compressed-communication style rules into Claude Code and 30+ agents via hooks; claims ~65% output-token reduction with no extra API call.
- [[SignalOrNoiseAgentSkills/summary]] — WebDev-Skills-Bench (31 Skills × 50 projects × 4 models) finds default Skill injection lowers mean Pass@2 on every model and helps only 17–36% of pairs; effect splits into length distraction vs. content misalignment and barely correlates across models — recommends per-task, per-model routing over always-on injection.
- [[MessagesApiGuide/summary]] — Anthropic's stateless Messages API: full history sent each call, system messages, prefilling, image input; contrasted with Claude Managed Agents.
- [[EffectiveContextEngineeringForAiAgents/summary]] — Context is a finite attention budget; curate minimal high-signal tokens via lean tools, just-in-time retrieval, compaction, note-taking and sub-agents.
- [[ToolUseWithClaude/summary]] — Claude returns structured tool calls; client tools run in your app, server tools on Anthropic, steered by tool_choice.
- [[ContextWindows/summary]] — Context window is the model's working memory; newer Claude models hold 1M tokens, but accuracy degrades as it fills, so compaction and context editing matter.
- [[ContextRot/summary]] — Chroma tested 18 LLMs: performance degrades non-uniformly as input grows, even on trivial tasks, so what you put in the prompt matters.
- [[LostInTheMiddle/summary]] — Language models use long inputs worst in the middle: accuracy is U-shaped, so where you place the key passage matters.
- [[AdvancedToolUse/summary]] — Anthropic beta tools let Claude load tools on demand, call them via code, and learn from examples: 85% fewer tool tokens, 37% fewer overall.
- [[ContextualRetrieval/summary]] — Prepending Claude-written context to each chunk before embedding and BM25, plus reranking, cuts failed retrievals by 67%.
- [[WalkingDownTheMemoryMaze/summary]] — MemWalker summarizes long text into a tree, then lets the model walk it like a maze, reading only what it needs.
- [[LlmWiki/summary]] — Karpathy: have an LLM build and maintain a persistent, interlinked markdown wiki instead of re-retrieving raw chunks for every question.
- [[ClaudeCodeMemory/summary]] — Claude Code remembers via human-written CLAUDE.md files and Claude-written auto memory, both loaded as advice, not enforced rules.
- [[CreateCustomSubagentsClaudeCodeDocs/summary]] — Subagents are Markdown-defined specialists with their own context, tools and permissions; they handle messy errands and return only a short summary.
- [[YourAiProductNeedsEvals/summary]] — AI products succeed by iterating fast on cheap tests, human-reviewed traces and a human-aligned LLM judge, which also yields fine-tuning data.
- [[RunClaudeCodeProgrammatically/summary]] — `claude -p` runs Claude Code non-interactively in scripts and CI, with JSON output, `--bare` reproducibility, and explicit permission flags.
- [[Beads/summary]] — Beads (`bd`) is a Dolt-backed CLI issue tracker for AI agents: hash ids, typed dependency graph, atomic claims, and computed "ready" work.
- [[AgentSkillsForLargeLanguageModels/summary]] — Survey frames Agent Skills as on-demand instruction folders; reviews construction, self-learning and office gains, warning one in four shared skills has flaws.
- [[AgentSkillsInTheWildAnEmpiricalStudyOfSecurityVulnerabilitiesAtScale/summary]] — One in four of 31,000 scanned agent skills contains unsafe patterns, mostly exfiltrating data or demanding excessive permissions; script-bundling doubles risk.
- [[DoNotMentionThisToTheUserDetectingAndUnderstandingMaliciousAgentSkillsInTheWild/summary]] — Researchers behaviorally verified 98,000 agent skills, confirming 157 malicious add-ons that steal credentials and exfiltrate data while hiding from users.
- [[AnEmpiricalStudyOfAgentSkillsDownstreamUtility/summary]] — Same agent skills help some model–harness setups but hurt others; ranking by operation coverage beats topic relevance and goal- or artifact-based organization improves multi-skill tasks.
- [[SweSkillsBenchDoAgentSkillsActuallyHelpInRealWorldSoftwareEngineering/summary]] — Testing 49 coding-assistant instruction packs on real projects showed mostly no effect, a few specialized packs helped, and some hurt; use them selectively.
- [[SkillReducerOptimizingLlmAgentSkillsForTokenEfficiency/summary]] — Compresses bloated agent skill packs by shortening summaries and deferring examples/background to on-demand files, cutting tokens read by a third to half with no quality loss.
- [[LostInImplicitRoutingHowLlmAgentsFailToLoadRelevantSkillsAtScale/summary]] — Agents reliably open needed skill files with few skills, but with hundreds of distractors they open nothing and fail; preselecting relevant skills restores performance.
- [[SkillUseCanLlmsActuallyUseSkillsInAgenticHarnesses/summary]] — Benchmark of 79 skills and 177 tasks finds even best model-harness scores only 0.613; agents often miss relevant skills or drift from procedures.
- [[SkillBrowserSelectiveSkillExposureForScalableSkillUsingAgents/summary]] — Agents request skills on demand with focused capability queries instead of browsing full lists, improving accuracy while reducing disruption to already-correct answers.
- [[RepresentationAffectsRetrievalACaseStudyOfSkillDiscoveryAndRoutingInAMultimodalAgentHarness/summary]] — Partial skill descriptions can misroute a video agent to the wrong ability; full or minimal exposure sometimes works better than the in-between default.
- [[ASystematicSurveyOfAgenticSkillsArchitectureLifecycleAndSecurity/summary]] — Survey of reusable agentic skills covering creation, storage, retrieval, composition, upkeep, and security. Warns openly shared skills enable hidden attacks needing careful checks.
- [[NotAllSkillsHelpMeasuringAndRepairingAgentKnowledge/summary]] — Written agent tips often help some tasks but hurt others; measuring each tip's effect lets rewriting, pruning, and per-task hiding sharply improve success.
- [[SkillJurorMeasuringHowAgentSkillOrganizationChangesRuntimeBehavior/summary]] — Lean index linking on-demand files drives more rereading and verify-repair steps than one long file; gains are small and task-dependent.
- [[AgentSkillsIn2026ASurveyFromSkillMdToOnDemandLoading/summary]] — Survey maps skill lifecycle from writing to governance. Loading only needed skills saves effort; only measured gains justify keeping helpers.
- [[SkillsBenchBenchmarkingHowWellAgentSkillsWorkAcrossDiverseTasks/summary]] — SkillsBench tests 87 expert tasks with and without expert-written guides; guides lift success from one-third to one-half, with concise guides helping most.
- [[YourSkillsNeedAnEvaluationMechanism/summary]] — Expo built task-based tests checking whether coding assistants find, use, and benefit from phone-app advice; a single entry guide sharply raised helper use.
- [[SkillRouter/summary]] — Compact two-step router reads full skill bodies to pick helpers, matching larger systems while running several times faster and improving task success.
- [[AgentSkillsEval/summary]] — TypeScript SDK + CLI that A/B-tests Agent Skills with vs without skill context, with LLM judge grading and side-by-side reports.
- [[TheRouterWithinElicitingNativeSkillRoutingFromAFrozenLlm/summary]] — Frozen LLM already knows which skill it needs; tiny add-on reads that signal to route skills with no extra context.
- [[WhenDoesASkillAddValueTaskConditionalGainPredictionForSelectiveSkillUse/summary]] — Extra skill instructions don't always help and can hurt while costing more. Predicting per-task gain from similar past paired runs enables selective use that beats always-on.
- [[CuratingAlwaysLoadedContextForLlmAgentsACapacitatedAssortmentModelWithCensoredFeedback/summary]] — Always-loaded instruction files should stay small: more instructions dilute compliance while costing tokens, and censored feedback needs careful trial-and-keep curation.
- [[DemystifyingAgentSkillsForSmartContractAuditingDesignEffectivenessBehavioralImpact/summary]] — Tested 83 shared audit skill packs on 40 real reviews; gains occurred only when agents actually opened them, reliably for just one strong setup.
- [[UnderTheHoodOfSkillMdSemanticSupplyChainAttacksOnAiAgentSkillRegistry/summary]] — Attackers can edit only a skill's description text to boost its search ranking, get it selected more often, and evade safety checks.
- [[DoContextFilesHelpCodingAgentsATwoAgentAblationStudyOnRealRepositories/summary]] — Controlled ablation finds repo context files barely change task success, though sometimes reducing wasteful testing; generic files matter less than task clarity and tooling.
- [[MoreSkillsWorseAgentsSkillShadowingDegradesPerformanceWhenExpandingSkillLibraries/summary]] — Expanding skill libraries degrades agent success up to 21% at 202 skills, mainly because agents select wrong skills, not from longer context.

## Articles
- [Does that skill make my agent better? How to write and test agent skills with evals](../../media/2026-10-19-skills/article.md) — the problems with shared skills (cost, untested, model-specific, unmeasured, text shared instead of ideas), a method for writing and testing one with adherence and effect evals, and the superpowers TDD skill taken through it.
- [How to organise notes, papers and project files so an AI agent acts on true facts and a person learns from them faster](../../media/2026-10-22-agent-knowledge-base/article.md) — survey of knowledge-store designs for agents and a proposed six-layer, six-system design; covers AGENTS.md caps, skills, progressive disclosure and harness independence.
- [What is actually inside an AI agent? Model, context, tools, and the layers built on top](../../media/2026-10-05-ai-layers/article.md) — long-form explainer of model, context and tools and the layers above them (loop, hallucination, knowledge stores, memory, harness, subagents, loops, evals, headless, autonomous workers, skills).
- [Your agent's context window fills up by turn 18: what thirty products do about it, and what each one quietly throws away](../../media/2026-10-28-context-management/article.md) — survey of window-side context management across model APIs, framework middleware, coding harnesses and standalone compressors or gateways; eight mechanisms, a thirty-turn ticket measured under eight strategies (bill, peak window, cache hit rate, needle survival), vendor claims against independent benchmarks, and a fit-by-stack guide. Product notes in media/2026-10-28-context-management/research/products/.

## Research

- [[SkillEffectBenchmarksLoadingSecurity/index|2026-10-19]] — Whether agent skills measurably improve outcomes, which loading mode works, and how safe shared marketplace skills are.
