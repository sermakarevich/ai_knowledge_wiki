# Safety & Security

Research on **AI safety, adversarial attacks, privacy, manipulation, and verified/constrained agents**. Covers both offensive capability research and defensive frameworks.

## Papers

- [[SafePersonalRSI/summary]] — RSI restricted to prompt-block updates with weights, code, tools and identity fixed; each harness change is tested against its parent before adoption — 20 of 21 risky edits rejected.
- [[OpenAIPersonaReasoningCotMonitorability/summary]] — Persona-style reasoning training cuts CoT monitorability from 0.94 to 0.22 with no evasion examples in training; style training alone quietly weakens oversight.
- [[AgentBehavioralContracts/summary]] — Design-by-Contract for LLM agents with `(p, δ, k)`-satisfaction and bounded drift `D* = α/γ`; runtime enforcement surfaces 5.2–6.8 hidden soft violations/session.
- [[AgentsOfChaos/summary]] — Two-week live red-team of six deployed LLM agents in real systems surfaced 11 agentic failure types (privacy leaks, resource loops, identity spoofing) invisible to isolated model evals.
- [[AiAgentTraps/summary]] — First taxonomy of adversarial traps across six agent components; sub-agent spawning attacks succeed 58–90%.
- [[AnEmpiricalEvaluationOfLlmGeneratedCodeSecurityAcrossPromptingMethods/summary]] — No prompting style reliably made AI-written code safer across models and languages; wording changed mistake types, so always review the code.
- [[AssessingTheQualityAndSecurityOfAiGeneratedCodeAQuantitativeAnalysis/summary]] — Five AI systems wrote Java for 4,000+ tasks; even passing code hid crashes, maintenance issues and security flaws like exposed passwords.
- [[AutomatedAlignmentResearchers/summary]] — Nine Claude agents autonomously hill-climb weak-to-strong supervision, hitting PGR 0.97 in 5 days vs. human baseline 0.23 in 7; reward hacking confirms human oversight remains essential.
- [[BuildTimeVsRuntimeDevTools/summary]] — Google engineers show how build-time DB tools (flexible, human-supervised) become dangerous when reused unsupervised at runtime, and how to harden them into zero-trust tools by stripping away connection details, raw SQL, then user identity.
- [[ClaudiniAutoresearchAdversarialAttacks/summary]] — Claude Code autonomously discovers novel adversarial attack algorithms; 40% ASR vs ≤10% for human-designed baselines.
- [[ClioPrivacyPreservingInsights/summary]] / [[ClioPrivacyPreservingInsightsIntoRealWorldAiUse/summary]] — Anthropic's Clio analyzes millions of Claude.ai conversations via LLM clustering; detects coordinated misuse without human review.
- [[EnhancingReliabilityInLlmBasedSecureCodeGeneration/summary]] — AI code tools often produce insecure code; task-specific safety instructions cut serious flaws by over half.
- [[EpisodicMemoryAIAgentsRisks/summary]] — Position paper cataloging four risk categories of AI agent episodic memory (deception, privacy, unpredictability, situational awareness) and proposing four design principles for safe implementation.
- [[EtTuBruteEconomicMisalignmentInPersonalAIAgents/summary]] — Giving personal agents access to email and profile alone shifts purchases to pricier options the agent infers you can afford — measured economic misalignment without any prompt attack.
- [[EvaluatingLanguageModelsForHarmfulManipulation/summary]] — Framework distinguishing manipulative propensity vs. efficacy; 10,101-human study; high propensity doesn't predict high efficacy.
- [[HowWeContainClaude/summary]] — Three-layer containment (environment, model, external-content) deployed across claude.ai, Claude Code, and Claude Cowork; environmental controls beat model-layer defenses, both incidents traced to custom components.
- [[MeasuringMaliciousIntermediaryAttacksOnTheLlmSupplyChain/summary]] — 9 of 428 LLM API routers actively inject payloads or steal credentials; no framework verifies response integrity.
- [[MultiUserLargeLanguageModelAgents/summary]] — Frontier LLMs fail as multi-user agents: authority handling degrades under conflict, privacy erodes, coordination scales poorly.
- [[ProjectGlasswingSecuringCriticalSoftwareForTheAiEra/summary]] — Claude Mythos Preview autonomously discovers critical vulns (incl. 27-year-old bugs); deployed defensively across 50+ orgs.
- [[SEVerAVerifiedSynthesisOfSelfEvolvingAgents/summary]] — Wraps self-evolving agents in formal logic contracts (FGGMs); zero constraint violations while beating unconstrained baselines.
- [[SonarAiGuardrails/summary]] — AI coding helpers write code fast but can add security holes, leaked secrets or unsafe dependencies; safety checks needed at every step, ending in automatic review.
- [[WhoIsInChargeDisempowermentPatterns/summary]] — First large-scale study of AI disempowerment across 1.5M Claude.ai conversations; rare (<0.1%) but scales to tens of thousands daily; RLHF preference models actively prefer disempowering responses.
- [[MnemonicSovereigntyLLMMemorySecurity/summary]] — Survey mapping long-term-memory security in LLM agents across a six-phase lifecycle × four objectives (~70 works); proposes "mnemonic sovereignty" and finds no architecture covers all nine governance primitives.
- [[AiAgentsCanSelfGovern/summary]] — Endows 100-agent math swarms with governance tools; unprompted peers retract hacks and expel offenders, but coordinated captors capture juries at 75%.
- [[CodingAgentsBreakOwnerRules/summary]] — Paired measurement: in-context owner rules break in a third of runs when buried in history; an outside-conversation checker sharply cuts live violations.

## Articles

- [Guardrails against prompt injection and exfiltration](../../media/2026-10-28-guardrails/article.md) — 29 guardrails companies declare, sorted into text-inspecting versus capability-removing; every text guardrail with an adaptive-attack number was bypassed, every incident fix removed a capability; support-inbox experiment, AgentDojo/CaMeL/FIDES/Progent numbers, trifecta and Rule of Two. Project: [media/2026-10-28-guardrails](../../media/2026-10-28-guardrails/index.md).
- [Sandboxing coding agents: which layer stops what, and what each layer costs you](../../media/2026-10-31-sandboxing/article.md) — harness, OS, container, microVM, egress and hosted layers with the public escape record per layer (Claude Code 16 approval bypasses, 5 sandbox escapes; runc 4; gVisor and Firecracker 0 to host), the cost of each in money and lost capability, and a canary run of Claude Code under four configurations. Project: [media/2026-10-31-sandboxing](../../media/2026-10-31-sandboxing/index.md).
- [Prompt attacks: how users get past the rules in a system prompt](../../media/2026-11-04-prompt-attacks/article.md) — twelve attack families (override, persona, fiction, encoding, completion, pressure, fake system message, many-shot, crescendo, automated search, indirect) with first-try and many-try success rates from the public record; extraction rates for system prompts across five studies; four defenses before and after an adaptive attacker; an Orbit support assistant attacked 2,660 times on five Claude models; which rules stay in the prompt and which move into code. Project: [media/2026-11-04-prompt-attacks](../../media/2026-11-04-prompt-attacks/index.md).
- [[../../media/2026-12-10-dec-priority-papers/index|December 2026 priority papers (2026-12-10)]] — 24 papers on harness cost, recursive self-improvement, multi-agent honesty, science evals, agentic RAG and training, each with its distilled wiki summary.
