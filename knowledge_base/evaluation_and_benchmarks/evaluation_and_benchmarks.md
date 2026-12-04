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

- [[17-openai-everyday/summary]] — LifeVal: 169 agent tasks from 3,837 consumers' willingness-to-pay rankings of 148 life tasks (~$1.7T/yr); memory-dependent criteria win only 33% vs 48% for saved memories.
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


## Tutorials

- [[tutorials/evals/index|evals]] — How to measure whether an LLM app actually works: product evals (error analysis, code-graded checks, LLM-as-judge + human alignment, statistics with error bars, RAG metrics, hallucination detectors, agent evals) and model benchmarks (GSM8K, IFEval, prompt sensitivity), all run locally on one helpdesk app and public human-labeled sets, with every result in one table.
- [[tutorials/jev/index|jev]] — TypeSafe **Jev**, a "System One" model that answers typed questions (Choice / Score / Noul) with probabilities instead of text: notebook with the docs' basic examples, confidence-routing / composite-scoring / fan-out patterns, and an advanced section that scores `~/git/fleet`'s architecture, ranks an improvement backlog and scans all source files against fleet's own ADR rules.

## Articles
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
