# Evaluation & Benchmarks

Benchmarks, evaluation methodologies, verifiers, and empirical head-to-head comparisons of LLMs and agent systems.

## Article

- [[../../media/2026-10-03-evals/article|Evals article]] — plain-language, hierarchical article distilled from this topic (lives in `knowledge/media/2026-10-03-evals/`).
- [[../../media/2026-10-22-testing-outcomes/article|Verification is the new bottleneck]] — article (2026-10-22): AI made producing cheap, checking still costs domain expertise; train/test split, unit tests and evals as one object; why self-verification, weak checks and user confidence do not replace an expert-keyed check (lives in `knowledge/media/2026-10-22-testing-outcomes/`).
- [[../../media/2026-10-10-agent-evals/article|Agent evals article]] — follow-up on evaluating multi-step, tool-using agents, built on the chapter-10 shop agent of the evals tutorial plus the chapter-15 experiments (lives in `knowledge/media/2026-10-10-agent-evals/`).
- [[../../media/2026-10-31-decision-models/article|Decision models article]] — article (2026-10-31): models that return a typed answer plus a probability instead of text (TypeSafe Jev, RubriX, Laya, Nimble, reward models, guard models, verifiers), what each returns, the evidence per use, a seven-step test plan before trusting a threshold, and six failure modes; running example is the Jev tutorial measurements plus an order-swap probe and the JEV-as-a-Judge cascade paper (lives in `knowledge/media/2026-10-31-decision-models/`).
- [[../../media/2026-10-31-model-calibration/article|Model calibration article]] — article (2026-10-31): does the model know when it does not know; reliability diagram, ECE, Brier, AUROC, abstention and hallucination rate on a measured four-model example; where post-training loses calibration; six uncertainty signals and their cost; routing on the signal with a measured threshold; what no signal fixes (lives in `knowledge/media/2026-10-31-model-calibration/`).
- [[../../media/2026-11-01-llm-leaderboards/article|LLM leaderboards article]] — article (2026-11-01): the main public boards (LMArena, Artificial Analysis, Vals, SEAL, HELM, GPQA, HLE, ARC-AGI-2, SWE-bench, Terminal-Bench, tau-bench, OSWorld, GDPval, METR, MRCR, MMMU, IFEval, speed and cost boards), what each measures against, who runs it and how, the known failure, and what the score means for an end user; running example Gemini 4 Argon vs Claude Opus 5.5 on seven boards; how to read a model card (lives in `knowledge/media/2026-11-01-llm-leaderboards/`).

## Subtopics
- [[coding_and_computer_use_evals/coding_and_computer_use_evals]] — Can it do the job: coding, computer-use and web-agent benchmarks, plus taste. (9 papers)
- [[eval_methodology_and_guides/eval_methodology_and_guides]] — How to measure: eval methodology, framework guides, company case studies, and multi-agent evals. (13 papers)
- [[judges_verifiers_and_metrology/judges_verifiers_and_metrology]] — Trusting the grader: LLM judges, panels, verifiers, and the metrology of evaluation itself. (9 papers)
- [[memory_long_context_evals/memory_long_context_evals]] — Does it remember: long-context, conversational and continual-learning benchmarks. (9 papers)
- [[production_reliability_cost/production_reliability_cost]] — Does it hold up in production: reliability science, TCO, cost measurement, and high-stakes exams. (7 papers)
- [[science_and_knowledge_work_evals/science_and_knowledge_work_evals]] — Agents as knowledge workers: science reproduction, peer review, forecasting, and everyday-life value. (7 papers)

- [[../skills_and_context_engineering/skill_effectiveness_benchmarks/SkillsBenchBenchmarkingHowWellAgentSkillsWorkAcrossDiverseTasks/summary]] — First agent skills benchmark across 86 tasks; curated skills +16pp, self-generated give no benefit.

## Tutorials

- [[tutorials/evals/index|evals]] — How to measure whether an LLM app actually works: product evals (error analysis, code-graded checks, LLM-as-judge + human alignment, statistics with error bars, RAG metrics, hallucination detectors, agent evals) and model benchmarks (GSM8K, IFEval, prompt sensitivity), all run locally on one helpdesk app and public human-labeled sets, with every result in one table.
- [[tutorials/jev/index|jev]] — TypeSafe **Jev**, a "System One" model that answers typed questions (Choice / Score / Noul) with probabilities instead of text: notebook with the docs' basic examples, confidence-routing / composite-scoring / fan-out patterns, and an advanced section that scores `~/git/fleet`'s architecture, ranks an improvement backlog and scans all source files against fleet's own ADR rules.

## Articles
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
- [[../../media/2026-12-10-dec-priority-papers/index|December 2026 priority papers (2026-12-10)]] — 24 papers on harness cost, recursive self-improvement, multi-agent honesty, science evals, agentic RAG and training, each with its distilled wiki summary.
- [[../../media/2026-12-17-dec-priority-papers/index|December 2026 priority papers (2026-12-17)]] — 22 papers on fixed-quality search, agents building systems, memory control, multi-agent worlds, latent-context harnesses, evaluation under scrutiny and new models, each with its distilled wiki summary and a diagram where applicable.
