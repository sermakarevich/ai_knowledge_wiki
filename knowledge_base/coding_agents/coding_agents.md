# Coding Agents & Code Generation

Research on **LLM-powered coding agents, code generation, program analysis, software engineering workflows**, and spec-driven development.

## Papers

- [[AcceleratingJavaSpringBootAiCodingAgents/summary]] — Organize Spring Boot repos so AI agents follow shared rules, pass automatic checks, test against safe database copies, and never touch real secrets.
- [[AgenticCodeReasoning/summary]] — Structured prompting technique (premises + execution traces + formal conclusions) enables execution-free patch verification, fault localization, and code Q&A; +5–12 pp over unstructured chain-of-thought.
- [[AProfessionalWorkflowForBuildingSoftwareWithAiAgents/summary]] — AI helpers with clear written goals, strict change limits and checked step-by-step plans; tracking decisions prevents repeats and saves rework.
- [[ArchUnitAsAGuardrailForAiGeneratedCode/summary]] — ArchUnit tests enforce architectural boundaries on AI-written code, failing builds on violations; a hidden CI suite prevents evasion and catches drift early.
- [[AskHnHowToDealWithShippingAiWrittenCodeYouDontUnderstand/summary]] — Engineer uneasy shipping AI code he only partly understands; HN advises owning design, keeping tasks small, verifying carefully, full review for critical paths.
- [[AskHnShippingUnreviewedCode/summary]] — HN consensus rejects shipping code no human reviewed; trust comes from small hands-on trials, tests and monitoring, plus manual hardening before merge.
- [[BridgingCodePropertyGraphsAndLanguageModelsForProgramAnalysis/summary]] — codebadger MCP server bridges Joern's CPG engine with LLMs; discovered a new buffer overflow in libtiff.
- [[BuildingSharedCodingGuidelinesForAiAndPeopleToo/summary]] — Explicit shared coding rules with right-and-wrong examples, because fast AI helpers lack team context; living guidelines keep human and AI code consistent.
- [[ClaudeCodeForJavaDevelopers/summary]] — Claude Code suits Java because the compiler catches AI mistakes instantly; clear examples and iterative review yield better services and tests.
- [[ClaudeMdJavaProjectMasteryTeachingClaudeCodeYourCodebase/summary]] — A short CLAUDE.md at the project root tells AI helpers tools, build commands, layout and rules so Java code fits the project from the start.
- [[CodingAgentsAreEffectiveLongContextProcessors/summary]] — Off-the-shelf coding agents beat dedicated long-context systems by 17.3% by treating corpora as filesystems.
- [[Composer2TechnicalReport/summary]] — Cursor's Composer 2 (Kimi K2.5 + RL in realistic harness) matches frontier on coding benchmarks at lower cost.
- [[EvaluatingAgentsMdAreRepositoryLevelContextFilesHelpfulForCodingAgents/summary]] — LLM-generated AGENTS.md/CLAUDE.md reduce coding agent success and raise cost 20%+; human-written help only ~4%.
- [[EveryAgenticEngineeringHack/summary]] — 22-hack practitioner guide to parallel Claude Code + Codex sessions: plan-first loop, YOLO permissions, voice input, cmux parallelism, and personal knowledge base as agent memory.
- [[ForgeCode/summary]] — Rust 24-crate terminal coding agent: 30+ LLM providers via 6 wire formats, SQLite-persisted conversations, MCP client, ZSH-prompt integration via `:` widget.
- [[FrontierCodingAgentsAlphaZeroConnect4/summary]] — Benchmarks frontier coding agents on autonomously implementing AlphaZero for Connect Four; Claude Opus 4.7 wins 7/8 trials vs. a perfect solver; GPT-5.4 shows anomalous underperformance suggesting sandbagging.
- [[FromCodeFoundationModelsToAgentsAndApplications/summary]] — 200+ page survey of code LLMs: data, training, SFT, RLVR, agentic systems, safety.
- [[GuardrailsInPractice/summary]] — AI-written Java varies by tool and is hard to review; write shared rules once in AGENTS.md and enforce them automatically from laptop to CI to runtime.
- [[HowAIAgentsSpendYourMoney/summary]] — First systematic study of agentic coding token costs: 3500x vs single-round reasoning, 30x same-task variance, accuracy-cost decoupled, models systematically underestimate own usage.
- [[IShippedAnAndroidAppUsingClaudeCodeHeresWhatNobodyTellsYou/summary]] — Solo dev shipped a document-scanner app with AI help; features came fast in plain English, while login, backup and store publishing stayed hard.
- [[LlmBasedAutomatedDiagnosisOfIntegrationTestFailures/summary]] — Google's Auto-Diagnose with Gemini diagnoses integration test failures; 90% accuracy on 52K tests.
- [[MyClaudeCodeSetupHeresWhatILearned/summary]] — Unconfigured coding helper made serious mistakes; written rules, expert helpers and safety checks made it reliable from planning through final checks.
- [[ParallelAgenticDevelopment/summary]] — Five-or-more parallel Claude Code agents via git worktrees, per-agent DB isolation, CLAUDE.md scoping, and three coordination patterns; practical cap is 5-8 agents.
- [[PiCodingAgent/summary]] — Minimal terminal coding agent (TypeScript) with 4 built-in tools and a full-replacement extension API; deliberately omits MCP, plan mode, and sub-agents — those belong in user extensions.
- [[ProfessionalDevsAgentControl/summary]] — Experienced developers deliberately retain control over coding agents: scope tasks carefully, validate outputs rigorously, and reject passive 'vibe coding' (n=13 observations, n=99 surveys).
- [[ScalingCodingAgentsViaAtomicSkills/summary]] — RL training on five atomic skills (localize, edit, test, reproduce, review) improves composite task performance 15-30%.
- [[ShippingAtInferenceSpeed/summary]] — 2025 practitioner account: AI coding models make implementation near-trivial, shifting bottlenecks to architecture; concurrent projects, documentation-first conventions, and agent-optimized codebases maximize throughput.
- [[SpecDrivenDevelopment/summary]] — Framework making specs the source of truth; structured specs reduce LLM-generated code errors up to 50%.
- [[SlopCodeBench/summary]] — Benchmark showing coding agents degrade monotonically over iterations; agent code 2.2x more verbose than human.- [[ThinkAnywhereInCodeGeneration/summary-alt]] / [[ThinkAnywhereInCodeGeneration/summary]] — Teaches LLMs to insert reasoning blocks mid-code; +9.3% pass@1 with fewer total tokens.
- [[spec-driven-development-summary/summary]] — JetBrains/DeepLearning.AI course summary on SDD: markdown specs drive agentic coding.
- [[SphinxQuizHook/summary]] — Free hook quizzes developers on AI-written code before shipping to catch understanding loss; HN agrees the problem is real, split on forced vs optional.
- [[SWEChat/summary]] — First large-scale empirical study of real-world coding agent sessions; vibe coding introduces ~9.5× more security vulnerabilities and only 44% of agent code survives into commits.
- [[SWEFundamentalsForAICoding/summary]] — Practitioner workshop: smart-zone/dumb-zone context management, grill-me alignment sessions, vertical-slice Kanban issues, TDD loops, and deep modules maximize AI coding agent output.
- [[BenchmarkingPromptEngineeringTechniquesForSecureCodeGeneration/summary]] — Security-aware prompt prefix halves vulnerable Python output on newer GPT models; self-critique-and-fix removes another quarter to two-thirds of flaws.
- [[ContextEngineeringForMultiAgentLLMCodeAssistantsUsingElicitNotebookLMChatGPTAndClaudeCode/summary]] — Multi-agent pipeline (intent clarification, Elicit + NotebookLM retrieval, role-specialized Claude Code team) doubles single-shot success on multi-file tasks at 3–5× token cost.
- [[FromRestructuringToStabilization/summary]] — GPT-5.1 iteratively refactors Java toward a stable readable form: big first cleanup, then shrinking touch-ups, with degraded code converging to the same end state.
- [[HumanAiExperienceInIntegratedDevelopmentEnvironments/summary]] — Systematic review of 90 studies: in-IDE AI assistants speed up routine coding but add verification overhead, over-reliance risks, and code quality concerns.
- [[GithubCopilotProductivitySecurity/summary]] — Survey finds GitHub Copilot speeds up routine coding substantially but often generates insecure code, so human review and testing remain essential.
- [[DemystifyingPracticesChallengesGithubCopilot/summary]] — Mined 1,230 Stack Overflow and GitHub Discussions: Copilot speeds JavaScript/Python boilerplate in VS Code but suffers integration failures, broken suggestions, and pricing/privacy worries.
- [[AiDrivenAdvancementsAutomatedProgramRepairCodeGeneration/summary]] — Survey maps LLM repair and code generation: pre-trained code models fix common bugs fast, heavier models handle complex cases, but all need tests and human review.
- [[TddGovernanceForMultiAgentCodeGenerationViaPromptEngineering/summary]] — Enforces test-driven development as strict multi-agent governance: LLMs propose patches only, a deterministic engine validates phases and caps repairs at three tries for repeatable generation.
- [[InfluenceTacticsPromptFraming/summary]] — Pressure-laden prompts make LLM code more often wrong and less secure, while polite or formal framings only change explanation style.

- [[ImpactOfLLMAssistantsOnSoftwareDeveloperProductivity/summary]] — Review of 39 studies finds LLM assistants speed routine coding and search but risk errors, over-reliance, and flow disruption; treat output as drafts needing review.
- [[PracRepair/summary]] — PracRepair repairs code like a human mechanic: watches programs run, asks focused diagnostic questions, and re-tests after each fix — topping baselines on real Java bugs at lower cost.
- [[ImpactOfAiToolOnEngineeringAtAnzBank/summary]] — ANZ Bank's six-week Copilot trial found engineers finished ~42% faster with fewer bugs and code smells, but security impact remained inconclusive.
- [[RethinkingCodeReviewWorkflowsWithLLM/summary]] — Field study finds developers prefer proactive AI code-review summaries for unfamiliar changes and on-demand Q&A otherwise, with AI as junior partner not replacement.
- [[SecurityWeaknessesOfCopilotGeneratedCodeInGitHubProjects/summary]] — About one in four committed Copilot-generated snippets has security weaknesses (~3 each); pasting analyzer warnings into repair prompts fixes over half.
- [[LlmCodeRefactoringCapability/summary]] — StarCoder2 removes more surface code smells than developers but breaks tests often; one-shot prompting with best-of-five sampling makes it a useful refactoring partner.
- [[PracticesAndChallengesOfUsingGitHubCopilot/summary]] — Copilot speeds JavaScript/Python boilerplate and tests in mainstream IDEs, but suggestions often fail, degrade in large files, and raise privacy concerns.
- [[ExperienceWithGithubCopilotForDeveloper/summary]] — Zoominfo's 400-developer rollout: ~33% of Copilot suggestions accepted, ~20% time saved on boilerplate and tests, but domain logic needs oversight.
- [[DebugRepair/summary]] — DebugRepair teaches AI fixers to debug like humans: trim failing tests, insert print statements to trace variables, then repair from evidence — more fixes at lower cost.
- [[TowardsPracticalAndUsefulAutomatedProgramRepairForDebugging/summary]] — Interactive IDE repair from debugger state without tests: localize from live values, generate LLM patches, validate via simulated traces.
- [[OnTheRobustnessOfCodeGenerationTechniques/summary]] — Paraphrasing equivalent Java descriptions changes Copilot output 46% of the time, sometimes gaining or losing correct code. Clear phrasing matters as much as code itself.
- [[BestPracticesForClaudeCode/summary]] — Treat Claude Code like a forgetful junior engineer: keep context tidy, give verifiable checks, plan before coding, and store house rules in CLAUDE.md.
- [[SpecDrivenDevelopmentWithAI/summary]] — Spec Kit makes specs the living source of truth; Specify→Plan→Tasks→Implement flow yields small reviewable changes with human verification.
- [[CursorRules/summary]] — Cursor Rules are persistent briefings compensating for stateless LLMs: project, user, team, and AGENTS.md types scoped via frontmatter globs.
- [[SpecDrivenDevelopmentWithCodingAgents/summary]] — DeepLearning.AI course teaches blueprint-style spec-driven AI coding: markdown constitution plus plan-implement-verify loop beats vibe coding.
- [[AiderUsage/summary]] — Terminal pair programmer: point aider at files, describe changes in plain English. It rewrites code, shows diffs, auto-commits via git.
- [[GiveYourAgentALaboratory/summary]] — Give coding agents their own laboratory with benchmarks, screenshots, and verification tools so they self-correct instead of asking humans to check work.
- [[AiCodebaseTradeoffPerModule/summary]] — Sort each module into a speed bucket where agents own low-stakes code outright, or a high-stakes bucket requiring line-by-line review; saved time funds rigor where it counts.
- [[ThreeStepAICodingWorkflowSoloFounders/summary]] — Treat AI like a literal-minded junior hire: agree on a PRD, break it into small tasks, then implement one subtask at a time with human approval.
- [[DhhFutureOfProgrammingLexFridman501/summary]] — DHH now directs ~16 parallel AI agents instead of hand-writing code, proving it with an agent-built Linux desktop; humans still review architecture.
- [[RalphWiggumAsASoftwareEngineer/summary]] — Single-process loop does one priority task per iteration, fanning work to subagents and enforcing correctness via fast test and build loops.
- [[SixMonthsWritingCodeExclusivelyWithAgents/summary]] — Engineer wrote no code by hand for six months, scaling to ~20 parallel agents in cloud VMs; shipping got cheap, deciding what to ship became the bottleneck.
- [[LlmCodingWorkflow2026/summary]] — Spec-first, small-step AI coding workflow: plan with the model, implement one tested chunk at a time, review line-by-line, commit often.
- [[AgenticEngineeringPatterns/summary]] — Placeholder scope marker for Willison's agentic-engineering guide: only framing and table of contents available, no concrete patterns quotable yet.
- [[FourWeeksOfVibecoding/summary]] — Non-coder shipped four live sites in four weeks via spoken specs to Claude Code; clarity beats technical skill.
- [[TrulyAnalytics/summary]] — Solo dev built analytics product in six weeks with Codex writing 42% of code, but only 46% of AI lines survived versus 72% human.
- [[JevAsAJudge/summary]] — Cheap JEV judge matches expensive GPT-6 on easy preference pairs; confidence-gated escalation keeps ~99% accuracy while routing only half the cases upstairs.
- [[ValidatePhase/summary]] — Static checks catch AI code issues before tests, auto-fixing style, structure and bug patterns up to three times; only clean code reaches testing.


## Research

- [[../../media/2026-10-31-agent-harnesses/article|Agent harnesses: what forty products do between the prompt and the model]] — 44 coding-agent harnesses (vendor CLIs, open terminal agents, editor agents, cloud agents, SDKs, research harnesses) compared on loop, first request, edit tool, subagents, structured output, permissions, hooks and cost; four measured on one ticket, Terminal-Bench read with the model fixed, 44 product bullets and a decision guide.
- [[../../media/2026-10-29-ai-code-review/article|AI code review, part 1: theory]] — What a code review was for (four jobs; defects 14 percent of comments), what the diff does not carry, review practice by team, the same model as coder and reviewer, review calls at every step, tracing a finding to its cause, and why no published metric says whether a reviewer is right. Part 2 is the product survey below.
- [[../../media/2026-10-30-ai-code-reviewers/article|AI code review, part 2: the products]] — 63 reviewer products in seven families compared on what they read (context ladder, fourteen read AGENTS.md, rules from base versus head branch), how they decide (six pipeline shapes, effort levels), what they may do (seven authority steps, thirteen can approve, only Copilot's counts), whether they learn, and how they bill (eight meters, seat-to-usage shift in 2026, the example team at 300 and 600 PRs); one measured PR under four configurations; thirteen head-to-heads; fifteen in-house systems and their cost per review.
- [[../../media/2026-10-31-tdd-agentic-development/article|TDD with coding agents: should the agent write the failing test first]] — Four forms of tests-first (human-written tests given to the agent, the agent writing its own failing test, reproducer-first bug fixes, a loop that stops on green) against the papers, the SWE-bench audits, vendor guidance and one ten-task experiment on Haiku (instruction obeyed 10 of 10, outcome and mutation score unchanged, cost up 17 to 58 percent); 80.2 percent of agent test patches in the wild check almost nothing; mutation testing as the check; the Stop hook against the skill; ten approaches and a decision guide.
- [[research/ai_coding_best_practices/index|ai_coding_best_practices]] — Evidence-backed best practices for using AI coding assistants for writing, debugging, and refactoring code.
- [[ClaudeCodeOverview/summary]] — Terminal-native AI teammate that reads codebases, makes multi-file edits, verifies work, and automates chores via CLAUDE.md, MCP, and scheduled agents.

## Tutorials

- [[tutorials/herdr/index|herdr]] — Herdr, a mouse-first terminal multiplexer for coding agents: install, the workspace→tab→pane→agent model, pane split/move/resize/zoom/swap/close (mouse + `Ctrl+B` + CLI), the full keymap cheat-sheet, and power features (sessions, agents, remote/phone, notifications, plugins).
