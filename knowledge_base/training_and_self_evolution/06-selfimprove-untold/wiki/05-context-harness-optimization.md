> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context and Harness Optimization
**In one sentence:** Prior work on context, harness, and self-modifying agents lets models change prompts, playbooks, or code but still relies on externally given tasks and objectives, while this paper studies improvement from self-generated experience alone with transfer to different environments — and finds the meta-capability improves across model generations but plateaus and has clear limits.
## Key points
- GEPA optimizes model prompts via natural-language reflection over execution trajectories with evolutionary search, while ACE keeps an evolving playbook that gathers strategies from past interactions.
- MCE partly relaxes the fixed optimization procedure by co-evolving the context with a context-engineering skill; Meta-Harness goes further by optimizing executable harness code, including what information is stored and retrieved.
- All of these context/harness approaches still use an externally specified task distribution and an externally specified objective to evaluate candidate prompts or harnesses.
- The Darwin Gödel Machine iteratively rewrites its own agent code and tests the results on external benchmarks, and Hyperagents make the meta-level procedure for generating future improvements itself editable — but both still work inside an externally specified task and evaluation setting.
- Xue and Yang's Open-Ended Optimization fixes the objective, interactions, resource budget, data boundary, and evaluation, while the model organizes the improvement process itself and is tested on held-out examples from the same benchmark.
- The closest setup, ASPIRE (Wu et al.), benchmarks self-evolution from vague capability goals where agents improve weights or harnesses with external data and sometimes aggregate hidden-evaluation scores, tested on hidden items from the same goal — in contrast, this paper uses only self-generated experience and tests transfer to different environments.
- The authors' trend claim is that broader model capability means fewer human-imposed biases are needed: newer agents self-improve with less scaffolding, yet still use an explicit sub-agent observation tool, and one Claude Opus-5 Read-Write-Bash teacher even tested notes via command-line game simulations with no Gameplay tool; continual revision over 20 updates shows diminishing returns (Figure 9, Appendix D.3), and causality, game-domain priors, and PuzzleScript bias remain open limits.
---
## Context and harness optimization
**Covers:** related-work slice on context/harness optimization through Discussion and Limitations (Sections 7–8)

A separate line of work improves the model's context or agent harness (cited as Suzgun et al., 2026; Wang et al., 2025; Hu et al., 2025; Zhang et al., 2025a).

| Method | What is optimized | How | Still externally fixed |
|---|---|---|---|
| GEPA (Agrawal et al., 2026) | Model prompts | Natural-language reflection over execution trajectories via evolutionary search | Task distribution + context optimization procedure |
| ACE (Zhang et al., 2026c) | Playbook | Accumulates strategies from previous interactions | Task distribution + optimization procedure |
| MCE (Ye et al., 2026) | Context + skill | Co-evolves the context with a context-engineering skill, partly relaxing the fixed procedure | Externally specified tasks |
| Meta-Harness (Lee et al., 2026) | Executable harness code | Model changes how context is managed, including what is stored and retrieved | Externally provided tasks + externally specified objective for candidates |

Self-modifying agents expand what the model controls:

- Darwin Gödel Machine (Zhang et al., 2026a): iteratively modifies its own agent code and evaluates the resulting agents on external benchmarks.
- Hyperagents (Zhang et al., 2026b): make the meta-level procedure used to generate future improvements itself editable.
- Both allow more of the self-improvement mechanism to change, "while still operating within an externally specified task and evaluation setting."

## Self-constructed learning procedures
- Xue and Yang (2026), Open-Ended Optimization: the objective, available interactions, resource budget, data boundary, and evaluation are fixed, "but the model organizes the improvement process itself"; tested on held-out examples from the same benchmark setting used for optimization.
- Wu et al. (2026), ASPIRE: a benchmark for self-evolution from vague capability goals; agents (sometimes a stronger teacher optimizing a smaller student) improve weights or harnesses with access to external data and, in some settings, aggregate scores from hidden evaluations; tested on hidden items from the same goal.
- Paper's contrast: "we study a model improving itself from self-generated experience alone, and evaluate transfer to different environments."

## Discussion and Limitations
- Basic trend claim: "as models become more broadly capable, they require fewer human-imposed inductive biases"; here at the meta-optimization layer, "LLM agents compose their own self-improvement loops with minimal guidance on how to do so, and demonstrate recognizable learning strategies."
- Meta-capability improves across generations: effective self-improving agents "require far less scaffolding than older generations of agents, yet still benefit from having an explicitly provided tool for observing a sub-agent play games."
- Example (Section E): "in our Claude Opus-5 Read-Write-Bash experiments, one teacher session tests its notes by running command-line game simulations, without any provided Gameplay tool or reference to simulating games in its prompt"; a capable enough model "could simply execute games in its chain of thought, without a written program or separate agent instance."
- Safety note: "self-organized improvement is not a discovery waiting to happen"; it is seen here "in a controlled setting, over short horizons with relatively simple puzzle-based tasks," so it needs scientific study as capability grows.
- Plateau: "continual revision can have diminishing returns (Figure 9)"; Appendix D.3 shows extra teacher-update and gameplay budgets can raise performance "however still observe a plateauing effect," possibly from self-improvement or context-based learning limits; the study uses "20 updates" and asks "what will it take for models to continue improving over 100 updates, or 1000?"
- Limits: the link between human-interpretable self-regulatory strategies and self-improvement is not shown to be causal, and less interpretable behaviors may also matter; games carry priors (curriculum-design literature likely ingested, PuzzleScript may hint/bias, though Python-game ablations show PuzzleScript "is not a critical factor"); games still give useful controllable axes: "game mechanics, game horizon and observation representations."

## Acknowledgments and references in this chunk
- Thanks Nathan Cloos, Antonio Norelli, Ulyana Piterbarg, Souradip Chakraborty, and Sarvesh Sundaram; support from NSF GRFP fellowship to SS, Packard Fellowship to P.I., ONR MURI grants N00014-22-1-2740 and N00014-26-1-2024, and gifts from Hudson River Trading and Adobe.
- The chunk ends with a references excerpt (Agrawal et al. 2026 GEPA through Lee et al. 2026 Meta-Harness, plus Bailey, Chae, Dennis, Dong, Earle, Foundation, Hu, Huang, Jana, Jiang entries); page markers 12–13 appear in the chunk body.

**Covers:** related-work text on context/harness optimization + self-constructed procedures + Sections 7 (Discussion and Limitations) through 8 (Acknowledgments) + references excerpt, chunk 05.
