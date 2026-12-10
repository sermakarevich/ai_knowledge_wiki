# Production, Reliability and Cost

Part of [[../evaluation_and_benchmarks|evaluation_and_benchmarks]] — Does it hold up in production: reliability science, TCO, cost measurement, and high-stakes exams.

## Papers

- [[MeasuringAgentsInProduction/summary]] — First large-scale empirical study of production LLM agents: 20 case studies + 306-practitioner survey; successful teams favor simplicity, bounded autonomy, and human oversight over algorithmic complexity.
- [[AlphaEvalEvaluatingAgentsInProduction/summary]] — Production-grounded benchmark of 94 tasks across 6 occupational domains; best agent (Claude Code + Opus 4.6) scores 64.41/100; scaffold impact rivals model choice.
- [[AgentsLastExam/summary]] — 1,490 real-world professional tasks across 55 digital industries; frontier agents average 2.6% on the hardest tier; model capability matters 3× more than harness choice.
- [[BenchmarkingAgenticSkillsInTheWild/summary]] — Skill benefits degrade under real retrieval; weaker models perform worse with irrelevant skills than none.

- [[AgentEvalsTCO/summary]] — Pitches small evaluator models as a flat-cost full-trace alternative to LLM judges, claiming up to 98% cost reduction versus sampling.
- [[HowAiAgentsSpendYourMoney/summary]] — Measures token use across frontier models on SWE-bench Verified, finding ~1000x overhead from input re-ingestion, large variance, and accuracy peaking below max cost.
- [[TowardsAScienceOfAIAgentReliability/summary]] — Proposes a 12-metric reliability framework across consistency, robustness, predictability, and safety, finding years of capability gains yielded only modest reliability improvements.
