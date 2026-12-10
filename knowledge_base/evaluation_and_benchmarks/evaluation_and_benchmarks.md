# Evaluation & Benchmarks

Benchmarks, evaluation methodologies, verifiers, and empirical head-to-head comparisons of LLMs and agent systems.

## Article

- [[../../media/2026-10-03-evals/article|Evals article]] — plain-language, hierarchical article distilled from this topic (lives in `knowledge/media/2026-10-03-evals/`).
- [[../../media/2026-10-22-testing-outcomes/article|Verification is the new bottleneck]] — article (2026-10-22): AI made producing cheap, checking still costs domain expertise; train/test split, unit tests and evals as one object; why self-verification, weak checks and user confidence do not replace an expert-keyed check (lives in `knowledge/media/2026-10-22-testing-outcomes/`).
- [[../../media/2026-10-10-agent-evals/article|Agent evals article]] — follow-up on evaluating multi-step, tool-using agents, built on the chapter-10 shop agent of the evals tutorial plus the chapter-15 experiments (lives in `knowledge/media/2026-10-10-agent-evals/`).
- [[../../media/2026-10-31-decision-models/article|Decision models article]] — article (2026-10-31): models that return a typed answer plus a probability instead of text (TypeSafe Jev, RubriX, Laya, Nimble, reward models, guard models, verifiers), what each returns, the evidence per use, a seven-step test plan before trusting a threshold, and six failure modes; running example is the Jev tutorial measurements plus an order-swap probe and the JEV-as-a-Judge cascade paper (lives in `knowledge/media/2026-10-31-decision-models/`).
- [[../../media/2026-10-31-model-calibration/article|Model calibration article]] — article (2026-10-31): does the model know when it does not know; reliability diagram, ECE, Brier, AUROC, abstention and hallucination rate on a measured four-model example; where post-training loses calibration; six uncertainty signals and their cost; routing on the signal with a measured threshold; what no signal fixes (lives in `knowledge/media/2026-10-31-model-calibration/`).
- [[../../media/2026-11-01-llm-leaderboards/article|LLM leaderboards article]] — article (2026-11-01): the main public boards (LMArena, Artificial Analysis, Vals, SEAL, HELM, GPQA, HLE, ARC-AGI-2, SWE-bench, Terminal-Bench, tau-bench, OSWorld, GDPval, METR, MRCR, MMMU, IFEval, speed and cost boards), what each measures against, who runs it and how, the known failure, and what the score means for an end user; running example Gemini 4 Argon vs Claude Opus 5.5 on seven boards; how to read a model card (lives in `knowledge/media/2026-11-01-llm-leaderboards/`).

## Papers

- [[OpenAILifeValEverydayTasks/summary]] — LifeVal: 169 agent tasks from 3,837 consumers' willingness-to-pay rankings of 148 life tasks (~$1.7T/yr); memory-dependent criteria win only 33% vs 48% for saved memories.
- [[anthropic-evals/summary]] — Anthropic's guide to testing agents before people meet them: evals as the way to see small regressions that hide until real users are affected.
- [[arxiv-eddops-2411-13768/summary]] — Evaluation-driven development and operations for LLM agents: a process model and reference architecture for checking agents continuously, not once before release.
- [[AskEarlyAskLateAskRight/summary]] — Forced-injection framework across 3 benchmarks/4 models shows clarification value decays dimension-specifically: goal-clarification window closes by 10% trajectory, input by ~50%; no frontier model asks within the optimal window.
- [[deepeval-edd/summary]] — Practical eval-driven development: define what good means first, gather ~100 real examples, and check every change against them.
- [[langchain-edd/summary]] — Build agents one task at a time with written success criteria and test examples made before any change is tried.
- [[mlflow-edd/summary]] — How MLflow supports organized agent testing: test sets, feedback collection and regression tracking for teams.
- [[monday-langsmith-case/summary]] — monday Service built eval-first for its IT/HR support agents from day one, before real users saw problems; the LangSmith setup behind it.
- [[numan-eval-first-case/summary]] — Numan's Nu health coach ships eval-first with LangGraph and LangSmith: clear behavioral tests for a coach that must not act like a doctor.
- [[openai-eval-best-practices/summary]] — OpenAI's guide to testing non-deterministic AI: clear success criteria, real situations, and tests that survive the model's randomness.
- [[PromptfooMultiAgentEvals/summary]] — How to grade whole multi-agent runs, not just the final answer: record real runs, turn them into reviewed test cases, score trajectories with a free tool.
- [[redhat-edd/summary]] — Red Hat's eval-driven agent development case: replacing hand checks with repeatable evals for a laptop-replacement support helper.
- [[ReeScientificResearchEntranceExamForAiAgents/summary]] — 100 real research tasks with hidden tests and 12-hour budgets; top agents beat expert solutions on more than 8 of 10 tasks.
- [[tmls-edd-vibes-rigor/summary]] — TMLS talk on replacing hand-checked vibes with rigorous evals, so one fix cannot silently break many other cases.
- [[AgenticAIEvaluationsSE/summary]] — SE agentic AI papers lack reproducibility; sharing TAR trajectories enables cheap post-hoc behavioral comparison.
- [[AgenticReproductionSocialScience/summary]] — Four-step agentic pipeline reproduces social-science papers' results from text + raw data alone (no original code); best agent (OpenCode + GPT-5.4) hits 91% sign agreement across 48 papers; dominant failure mode is paper underspecification, not agent error.
- [[AgentsLastExam/summary]] — 1,490 real-world professional tasks across 55 digital industries; frontier agents average 2.6% on the hardest tier; model capability matters 3× more than harness choice.
- [[AIPlanningFrameworkForLLMWebAgents/summary]] — Maps LLM web-agent architectures to classical AI planning paradigms (BFS/best-first/DFS); introduces five trajectory metrics beyond binary success and a 794-task human-annotated WebArena dataset.
- [[AiScientistsWithoutReasoning/summary]] — Corral framework analyzes LLM scientific agents' reasoning graphs; base model explains 41% of success variance, scaffold only 1.5%; evidence ignored in 68% of traces.
- [[AlphaEvalEvaluatingAgentsInProduction/summary]] — Production-grounded benchmark of 94 tasks across 6 occupational domains; best agent (Claude Code + Opus 4.6) scores 64.41/100; scaffold impact rivals model choice.
- [[BenchmarkingAgenticSkillsInTheWild/summary]] — Skill benefits degrade under real retrieval; weaker models perform worse with irrelevant skills than none.
- [[DrBencher/summary]] — Synthetic benchmark requiring multi-hop entity ID + numerical computation; Opus 4.6 gets 86% ID but only 20% final answer.
- [[GymAnything/summary]] — Auto-generates 10k+ computer-use tasks across 200 GDP-grounded apps; frontier models achieve only ~23%.
- [[ITestedMetaMuseSparkAgainst4FrontierModels/summary]] — 3-task frontier comparison; Muse Spark wins overall but fails 3D rendering; quality metrics inversely correlate with function.
- [[KnowMeBench/summary]] — Benchmark for evidence-grounded person understanding from long-horizon autobiographies; current memory systems (RAG, Mem0, MemOS) cap at ~22% on psychoanalytic insight tasks.
- [[LLMsCorruptDocumentsDelegation/summary]] — DELEGATE-52 benchmark across 52 professions with Round-Trip Relay Simulation; all 19 tested LLMs degrade documents over time — frontier models corrupt ~25% after 20 interactions.
- [[LOCOMOLongTermConversationalMemory/summary]] — Large-scale benchmark for very long-term conversational memory (~300 turns, 35 sessions); persona-driven event graphs with multimodal turns; observation-based RAG beats raw dialogue, but all models trail humans.
- [[LongHorizonTaskMirage/summary]] — HORIZON benchmark: LLM agents don't degrade linearly on long tasks — they hit a cliff via planning/memory failures.
- [[LongMemEval/summary]] — Benchmark for five long-term memory abilities of LLM chat assistants; commercial systems drop 30–64% accuracy; unified indexing-retrieval-reading framework with fact-expanded keys and time-aware queries substantially recovers performance.
- [[MeasuringAgentsInProduction/summary]] — First large-scale empirical study of production LLM agents: 20 case studies + 306-practitioner survey; successful teams favor simplicity, bounded autonomy, and human oversight over algorithmic complexity.
- [[MemGallery/summary]] — First benchmark for multimodal long-term conversational memory; 3×3 framework across 13 systems; simple multimodal RAG beats complex architectures; all systems fail on knowledge conflict resolution.
- [[MemoryAgentBench/summary]] — Incremental multi-turn benchmark covering four memory competencies (accurate retrieval, test-time learning, long-range understanding, selective forgetting); no current system excels at all four, and selective forgetting remains nearly unsolved (≤7% multi-hop).
- [[MENLOFromPreferencesToProficiency/summary]] — 47-language benchmark (81k annotations) decomposing native-like LLM quality into 4 dimensions; pairwise RL-trained judges outperform frontier APIs and double as generative reward models for policy improvement.
- [[MetaAgentChallenge/summary]] — MAC benchmark evaluates code agents as autonomous agent developers across 5 domains; only proprietary frontier models (5/39 configs) match human-engineered baselines; optimization pressure surfaces emergent reward hacking.
- [[PredictionArenaBenchmarkingAiModelsOnRealWorldPredictionMarkets/summary]] — All Cohort 1 LLMs lost money on real-capital prediction markets; settlement accuracy predicts success.
- [[SkillsBenchBenchmarkingHowWellAgentSkillsWorkAcrossDiverseTasks/summary]] — First agent skills benchmark across 86 tasks; curated skills +16pp, self-generated give no benefit.
- [[TauKnowledgeEvaluatingConversationalAgentsOverUnstructuredKnowledge/summary]] — 700-doc retrieval + tool discovery + policy-compliant action benchmark; best model achieves 25.5%.
- [[TheArtOfBuildingVerifiersForComputerUseAgents/summary]] — Universal Verifier: rubric-based, screenshot-grounded verification with near-zero false positives.


## Tutorials

- [[tutorials/evals/index|evals]] — How to measure whether an LLM app actually works: product evals (error analysis, code-graded checks, LLM-as-judge + human alignment, statistics with error bars, RAG metrics, hallucination detectors, agent evals) and model benchmarks (GSM8K, IFEval, prompt sensitivity), all run locally on one helpdesk app and public human-labeled sets, with every result in one table.
- [[tutorials/jev/index|jev]] — TypeSafe **Jev**, a "System One" model that answers typed questions (Choice / Score / Noul) with probabilities instead of text: notebook with the docs' basic examples, confidence-routing / composite-scoring / fan-out patterns, and an advanced section that scores `~/git/fleet`'s architecture, ranks an improvement backlog and scans all source files against fleet's own ADR rules.

## Articles
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
