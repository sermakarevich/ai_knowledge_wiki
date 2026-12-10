# Skills & Context Engineering

Research on **agent skills** (reusable procedural modules), prompt/context evolution, and continual learning via externalized artifacts rather than weight updates.

## Subtopics
- [[agent_tooling_and_harness_docs/agent_tooling_and_harness_docs]] — The tooling layer: tool use, MCP servers, subagents, infra docs, and why products need evals. (8 papers)
- [[context_compression_and_memory/context_compression_and_memory]] — Fitting the world in context: windows, rot, compression, retrieval, and curation under load. (12 papers)
- [[skill_creation_and_evolution/skill_creation_and_evolution]] — Skills that make skills: agentic evolution, meta-learning, self-improvement loops, and prompt optimizers. (10 papers)
- [[skill_effectiveness_benchmarks/skill_effectiveness_benchmarks]] — Do skills actually help: downstream utility benchmarks, ablations, and when to use which skill. (13 papers)
- [[skill_routing_discovery_loading/skill_routing_discovery_loading]] — Getting the right skill at the right time: routing, discovery, exposure control, and loading at scale. (12 papers)
- [[skill_security_supply_chain/skill_security_supply_chain]] — Trusting shared skills: in-the-wild vulnerabilities, prompt-injection supply chains, and lifecycle security. (6 papers)
- [[surveys_overviews_and_applied/surveys_overviews_and_applied]] — Maps and applications: surveys of the skill landscape, prompt handbooks, and applied case studies. (6 papers)


## Articles
- [Does that skill make my agent better? How to write and test agent skills with evals](../../media/2026-10-19-skills/article.md) — the problems with shared skills (cost, untested, model-specific, unmeasured, text shared instead of ideas), a method for writing and testing one with adherence and effect evals, and the superpowers TDD skill taken through it.
- [How to organise notes, papers and project files so an AI agent acts on true facts and a person learns from them faster](../../media/2026-10-22-agent-knowledge-base/article.md) — survey of knowledge-store designs for agents and a proposed six-layer, six-system design; covers AGENTS.md caps, skills, progressive disclosure and harness independence.
- [What is actually inside an AI agent? Model, context, tools, and the layers built on top](../../media/2026-10-05-ai-layers/article.md) — long-form explainer of model, context and tools and the layers above them (loop, hallucination, knowledge stores, memory, harness, subagents, loops, evals, headless, autonomous workers, skills).
- [Your agent's context window fills up by turn 18: what thirty products do about it, and what each one quietly throws away](../../media/2026-10-28-context-management/article.md) — survey of window-side context management across model APIs, framework middleware, coding harnesses and standalone compressors or gateways; eight mechanisms, a thirty-turn ticket measured under eight strategies (bill, peak window, cache hit rate, needle survival), vendor claims against independent benchmarks, and a fit-by-stack guide. Product notes in media/2026-10-28-context-management/research/products/.

## Research

- [[SkillEffectBenchmarksLoadingSecurity/index|2026-10-19]] — Whether agent skills measurably improve outcomes, which loading mode works, and how safe shared marketplace skills are.
