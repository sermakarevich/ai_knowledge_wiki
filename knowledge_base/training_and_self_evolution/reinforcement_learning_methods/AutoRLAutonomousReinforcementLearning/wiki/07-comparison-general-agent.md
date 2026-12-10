[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Comparison vs General Agent: LLM Backbones, Online Updates, and Research Scope
**In one sentence:** On the same Qwen3-4B task within 273 cumulative steps, GPT-backed AutoRL (41.58% peak / 39.37% late mean, 273 distinct steps, 17/20 HOT updates) beats both GLM-backed AutoRL (32.89% / 30.68%, 193 steps, 8/9 HOT) and the restart-based general agent (32.11% / 29.16%, 151 steps, 8/8 restarts), because the supervising LLM determines research ideas while online updates preserve progress — yet Table 3 shows adopted gains come only from tuning, grading/data repair, and one reward tweak, with zero learning-rule redesigns adopted.
## Key points
- GPT AutoRL peaks at 41.58% vs 32.89% for GLM AutoRL (gap 8.69%), and both exceed the GPT general agent's 32.11%; late-run means are 39.37% (GPT), 30.68% (GLM), 29.16% (general agent).
- Research focus differs by backbone: GPT investigates parsing, reward verification, and reference correctness, while GLM concentrates on optimization and reward shaping.
- 17 of GPT AutoRL's 20 interventions and 8 of GLM AutoRL's 9 are HOT updates; the general agent implements all 8 changes via training restarts.
- Shared entropy-regularization example: GPT applies 8 entropy changes online and GLM 6 online, while the general agent implements its 3 via restarts, retaining model and optimizer state only in AutoRL.
- Within 273 cumulative steps, distinct step indices reached are 273 (GPT AutoRL), 193 (GLM AutoRL), 151 (general agent); GLM thus spends 42 fewer steps revisiting earlier indices.
- Of 131 first-round candidates in the GPT Qwen3-4B run, 110 (84.0%) are grading/data refinement; adopted plans are 10 grading/data + 9 parameter tuning + 1 reward extension, 0 learning-rule redesigns.
- Learning-rule proposals fail for concrete reasons: covariance-based selection is sensitive to sequence packing and inactive with constant advantages; positive-advantage / high-entropy reweighting loses to less-disruptive entropy adjustments over restarting for a new loss.
---
## LLM backbone comparison (Figure 7)
**Covers:** Figure 7(a)(b)(c); Qwen3-4B GPT-6.1 vs GLM-5.2 vs GPT general agent, 273-step budget

> "To investigate the impact of using different LLMs as agent backends on the performance of AutoRL, we compare gpt-6.1-sol (GPT-6.1) and glm-5.2 (GLM-5.2) as AutoRL's supervising LLM on the same Qwen3-4B task, retaining the GPT general agent as a reference. The runs share the initial model, training settings, and evaluation protocol."

| Run | Peak accuracy (diamond) | Mean of last 5 evals (circle) |
|---|---|---|
| AutoRL (GPT-6.1) | 41.58% | 39.37% |
| AutoRL (GLM-5.2) | 32.89% | 30.68% |
| General agent (GPT) | 32.11% | 29.16% |

- Peak gap GPT − GLM: 8.69%.
- Advantage appears in both peak and late-run performance.
- Research records explain the gap: "GPT investigates parsing, reward verification, and reference correctness, whereas GLM concentrates on optimization and reward shaping."
- Conclusion stated in chunk: "The choice of LLM shapes what the system investigates and how much it improves."

## Turning research choices into online adjustments
**Covers:** Figure 7(a) — online intervention shares; entropy-regularization example

| Run | Interventions | HOT (online) | Restart |
|---|---|---|---|
| GPT AutoRL | 20 | 17 | — |
| GLM AutoRL | 9 | 8 | — |
| General agent | 8 | 0 | 8 (all; 6 fall within the 273-step comparison in Section 4.1) |

- Entropy regularization as shared comparison: GPT AutoRL applies 8 entropy changes online, GLM AutoRL 6 online, general agent 3 via restarts.
- "The framework thus gives both supervising LLMs a direct and online way to adjust the active recipe while retaining model and optimizer state."

## Using more of the budget to advance training
**Covers:** Figure 7(b) — distinct training steps within 273 cumulative steps

| Run | Distinct step indices / 273 cumulative steps |
|---|---|
| GPT AutoRL | 273 |
| GLM AutoRL | 193 |
| General agent | 151 |

- "GLM AutoRL therefore spends 42 fewer steps revisiting earlier indices."
- "Despite its narrower research coverage, it preserves more progress and achieves higher peak and late-run accuracy than the general agent."
- "The LLM determines the research ideas available to the system, while coordinated monitoring and execution help turn those ideas into useful training adjustments."

## Scope and limitations (Table 3)
**Covers:** §4.3 Scope and Limitations of AutoRL — GPT-driven Qwen3-4B run, 131 candidates / 20 deployed plans

> "Table 3 groups its 131 first-round candidates and 20 deployed plans by the scope of the change. Parameter tuning adjusts existing coefficients or numerical safeguards; grading and data refinement repair the learning signal; reward extensions add a shaping rule."

| Research category | Proposed | Adopted | Representative cases |
|---|---|---|---|
| Parameter tuning | 12 | 9 | Entropy coefficients; clipping thresholds and numerical guards. |
| Grading and data refinement | 110 | 10 | Answer-choice binding; reference correction and training-pool revision. |
| Reward-mechanism extension | 5 | 1 | A 0.02 reward adjustment for incorrect looping responses. |
| Diagnostic instrumentation | 1 | 0 | Token-level logging of policy ratios and advantages. |
| Learning-rule redesign | 3 | 0 | Covariance-based gradient selection; positive-advantage and entropy-guided gradient weighting. |
| Total | 131 | 20 | — |

- "Grading and data refinement account for 110 candidates (84.0%), making the correctness of the learning signal the dominant research focus."
- Adopted: ten grading/data modifications, nine parameter adjustments, one reward extension — including "correcting answer-choice mismatches and erroneous references, increasing entropy regularization, and penalizing incorrect repetitive responses."
- "AutoRL therefore carries out useful research beyond hyperparameter search while retaining the underlying GRPO learning rule."
- "Learning-rule ideas rarely reach execution. Three candidates (2.3%) introduce a different gradient-selection or weighting rule, and none is adopted."
- Obstacles: "The covariance-based proposal exhibits sensitivity to sequence packing and becomes inactive with constant advantages during local checks. The other two proposals reweight positive-advantage or high-entropy tokens, but the discussion favors less disruptive entropy adjustments over restarting training to introduce a new loss component."
- Division of labor stated: "AutoRL handles unattended supervision and incremental research, while human researchers devote more effort to conceptual breakthroughs and transformative innovations." Limitation: "we did not observe agents within our framework generating conceptual leaps or proposing fundamental innovations that break with existing architectures."

## Related work: autonomous post-training
**Covers:** §5 Related Work; §5.1 Autonomous Post-Training

- Automated post-training systems study "training strategies, data recipes, and training tools", extending to "sustained multi-agent research with shared checkpoints and repeated experiments from fixed starting points".
- Systems with in-training feedback named: LLMZero (RL stages via checkpoint tree search, stops candidates on intermediate feedback); AgentJet (mutable agent logic separated from persistent training servers, A3R leader–worker for multi-day RL); EvoTrainer (joint policy + tool evolution via diagnosis, branch backtesting, reusable skills, human confirmation for launches/promotion).
- Contrast drawn: "Whereas Athanor coordinates general research agents through shared histories and checkpoints, AutoRL assigns monitoring, proposal development, and execution control to distinct roles."
- "Evidence and intervention records connect their decisions to the active training state, while online updates and checkpoint-based resumption let them act on that state."

**Covers:** Figure 7 + §4.3 Scope and Limitations + §5–5.1 Related Work (Autonomous Post-Training), per chunk 07-distinct-training-steps-general-agent-0-8.md
