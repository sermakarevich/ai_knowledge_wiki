---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Harness Learning Enables Generalizable Test-Time Adaptation

### Q1. What is a harness, and how does harness learning frame test-time adaptation as meta-learning?

> [!tip]- Answer
> A harness is the executable program organizing a language-model agent's calls, tool use, and information flow. Harness learning trains a proposer to revise a frozen solver's harness from execution feedback, with harness revisions playing the role of weight updates. At test time both proposer and solver stay frozen while the proposer refines the harness over successive executions. See [[wiki/01-harness-learning-overview|Harness Learning Overview]].

### Q2. What are the policy objective (Eq. 1) and the GRPO clipped surrogate (Eq. 2) used to train the proposer?

> [!tip]- Answer
> Training maximizes expected verifiable reward J(θ) = E_x∼D E_y∼πθ(·|x) r(x, y), where a programmatic grader scores responses or execution outcomes. GRPO samples G responses per context and gives each token of y_i the group-normalized advantage Â_i = (r_i − mean)/(std + δ). The token-level objective averages min(ωÂ, clip(ω, 1−ϵ, 1+ϵ)Â) with importance ratio ω over candidates and token positions. See [[wiki/02-rl-with-verifiable-rewards|Reinforcement Learning with Verifiable Rewards]].

### Q3. What are the two experimental settings, models, and revision protocols in Table 1, and what do Seed, Base, and oracle best-of-N mean?

> [!tip]- Answer
> Reasoning Gym uses a Qwen3.5-4B proposer and solver with 21 SFT plus 5 RL families and 21 unseen families; QA uses a Qwen3-4B proposer with Qwen3-8B solver, training on HotpotQA with MuSiQue and 2WikiMultihopQA unseen. Reasoning Gym tests 8 independent proposals and 5 rounds of one proposal kept only on development-score improvement; QA tests 80 proposals and 4 runs of 10 rounds. Seed is the unrevised harness, Base is the untrained proposer's revision, and oracle best-of-N selects by held-out score. See [[wiki/03-experimental-setup|Experimental Setup]].

### Q4. What headline results and learned QA revisions does the paper report, and what blocks composition gains?

> [!tip]- Answer
> SFT plus RL lifts mean single-step scores from 0.32 (base) to 0.62 on 21 unseen Reasoning Gym families, with the trained 4B proposer beating its 35B teacher on average; the HotpotQA-trained proposer transfers to unseen QA benchmarks and keeps improving over rounds. A common QA revision keeps summaries for retrieval while passing passages directly to the answering call, or adds a third hop. Composition gains stall because correct helpers fail at surrounding parsing and tool interfaces. See [[wiki/04-harness-interfaces|Harness Interfaces, Repeated Revision, and Conclusion]].

### Q5. What does the first half of the bibliography (Andrychowicz to Yue) cover, and which strands matter most?

> [!tip]- Answer
> It lists Section 9 references from Andrychowicz et al. (2016) through Yue et al. (2026) with only citation metadata, no methods or claims. Key strands are meta-learning foundations (learning-to-learn, RL2, MAML, surveys), 2026 harness preprints (SIA, Evo-Bench, Whale, Meta-Harness, RubricEM), self-evolving harnesses (EvoX, AutoHarness, TTHE, EvoHarness-RL), and benchmarks (HotpotQA, MuSiQue, Terminal-Bench 2.0). Self-Refine, Reflexion, DSPy, Reasoning Gym, Voyager, and SWE-agent anchor the feedback and agent context. See [[wiki/05-references-part-1|References Part 1: Andrychowicz to Yue]].

### Q6. How does harness learning differ from Harness-R1, JIT-Agent, and Ornith in training and adaptation?

> [!tip]- Answer
> Harness-R1 uses teacher demos plus GRPO on the same benchmarks' instances with rerun-of-feedback-batch rewards and no successive refinement; this work excludes whole families, scores disjoint questions, studies repeated revision, and starts QA RL from the base proposer. JIT-Agent builds task-conditioned harnesses with an expanding archive, while this work revises one current harness per family. Ornith jointly trains scaffolding and solving, while harness learning fixes the solver and both models at test time. See [[wiki/06-references-part-2|References Part 2 and Extended Related Work]].

### Q7. How does harness learning relate to continual-learning agents, and what is the Appendix B Reasoning Gym protocol?

> [!tip]- Answer
> Parametric approaches use generative replay, self-distillation, and weight regularization with merged LoRA, while program-level ones accumulate skills (Voyager) or world models (WorldCoder, Schema); harness learning complements them by revising the program organizing model calls with parameters fixed. Evaluation uses disjoint 25-development / 75-held-out instances per family with canonical and format-varied questions. Single-step samples 8 seed revisions; multistep runs 5 rounds keeping the best only on development improvement per Eq. 7. See [[wiki/07-continual-learning-agents|Continual Learning Agents]].

### Q8. What is the Eq. (6) task-score term plus validity reward, and what are the single-step and multistep RL training settings?

> [!tip]- Answer
> The task-score term is mean grader credit with partial credit, plus validity vi = 0.05·parses + 0.10·(h′ ≠ ⊥) + 0.15·fraction-completing; a fully completing but wrong harness earns 0.30. Single-step RL samples G=8 over 40 contexts per update for 16 updates at lr 1e-6, reporting update 10. Multistep RL trains in two offline phases (9 updates on 62 parents, then 15 on 246 refreshed states) with immediate-reward updates. See [[wiki/08-task-score-term-eq-6|The Task-Score Term in Eq. (6)]].

### Q9. What do the 33-family single-step table, Table 10 validity counts, and Table 13 five-round results show?

> [!tip]- Answer
> The per-family table labels exposure (SFT, RL, SFT+RL, OOD) with paired mean/best-of-eight scores; over 21 OOD families Single-step RL (later) reaches 0.62/0.83 versus Base 0.69 single values reported per table convention and teacher 0.56/0.85. Table 10 shows combined failed-plus-zero rates falling, e.g. canonical Base 38% to Single-step RL 15% and format-varied to 6%. After five revisions over 24 families all trained proposers beat Base, with Single-step RL best on format-varied at 0.725 (+0.226 ± 0.051). See [[wiki/09-single-step-family-exposure|Single-step Family Exposure Tool Loop]].

### Q10. How is Figure 10 scored, and what does Table 14 show about rounds 1 versus 5 (including caesar_cipher)?

> [!tip]- Answer
> Each Figure 10 point scores on held-out data the harness that development-set selection retains after that round, split by format and exposure with seed diamonds and one-standard-error bands. Table 14 reports development scores after rounds 1 and 5 from a shared Seed column, with canonical mean rising from Seed 0.40 to Multistep RL r5 0.73. On caesar_cipher the SFT vs Single-step RL ordering reverses: canonical favors SFT r5 0.88 over RL r5 0.07, while format-varied gives RL r5 1.00. See [[wiki/10-revision-rounds-held-out|Revision Rounds: Held-out Performance (Figure 10)]].

### Q11. Do composition-prompt RL, harder-task RL, or fixed later-round-state training improve repeated revision over Single-step RL?

> [!tip]- Answer
> No; all three fail to reliably beat Single-step RL after repeated revision despite isolated single-step gains. Composition-prompt RL loses structural composition (12 to 7 of 40 probes) as task reward favors interpreter loops, and harder-task RL's 0.15 composition bonus never fires since no rollout passes the screen. The fixed later-round-state run reaches round-five dev 0.615 versus 0.660 for Single-step RL (paired −0.045 ± 0.048). See [[wiki/11-baseline-comparison|Baseline Comparison: Base vs SFT vs Single-step RL vs Multistep]].

### Q12. What does the composition audit find about structural versus functional composition and the failure modes around correct helpers?

> [!tip]- Answer
> Without a directive, SFT and Single-step RL produce zero structural/functional harnesses with interpreter loops dominant (30–31 of ~40); with the directive they reach ~11–12 structural but only 3–5 functional. A guarded helper-with-fallback directive collapses to direct algorithms in 158 of 160 draws. Tool-use and combined composition rewards still finish below Single-step RL at round five (0.624 vs 0.660), with failures in question parsing, tool communication, and answer extraction around correct BFS, backtracking, and sieve helpers. See [[wiki/12-revision-analysis|Revision Analysis: Structural vs Functional Changes by Method]].

### Q13. What are the multi-hop QA proposer/solver configs, the QA revision selection rule, and the Table 23 single-step results?

> [!tip]- Answer
> The proposer is base Qwen3-4B thinking-enabled (G=8, 4 contexts/update, lr 1e-6, 80 updates, KL 1e-3) revising for a frozen Qwen3-8B non-thinking solver with BM25 over 5.23M abstracts and 12-call/12-retrieval budgets. QA commits the best-of-8 scoring-exact-match candidate even below its parent, unlike Reasoning Gym's improve-only retention. Table 23's 80-proposal pools show RL means above seeds (e.g. HotpotQA 0.3900→0.4105/0.4131, 2Wiki 0.2500→0.3090/0.2748) with 0–5% failed edits; Oracle@8/Best-of-80 select on held-out and are not deployable. See [[wiki/13-harness-configs|Harness Configs: Settings, Contexts, and Single-Step Evaluation]].

### Q14. What does a Reasoning Gym execution report contain, and how do independent proposals versus successive revision use it?

> [!tip]- Answer
> The report gives development-set scores, per-instance outcomes, failed-example trace excerpts, changes since earlier revisions, and the retained harness's revision history. Independent proposals share the same parent and report, with a branch instruction steering each toward a distinct failure mechanism. Successive revision instead generates fresh feedback from the retained harness each round, which matters when comparing proposal budgets. See [[wiki/14-execution-feedback-reasoning-gym|E.2 Execution Feedback for Reasoning Gym]].

### Q15. Evaluation: You must choose a test-time adaptation strategy for novel reasoning tasks with a frozen solver. Would you adopt the trained harness-revision proposer, and what caveat most affects your decision?

> [!tip]- Answer
> Adopt it as a low-risk first step but expect interpreter-loop-style refinements rather than composed helper tools. The evidence for transfer is strong: a 4B proposer beats the 35B teacher on unseen families (0.62 vs 0.32 base mean), cuts failed/zero-scoring proposals, and keeps improving over rounds on both domains. The key caveat is that structural composition rarely becomes functional — helpers fail at parsing, tool communication, and extraction — so budget for interface hardening and development-held-out selection before deployment. See [[wiki/04-harness-interfaces|Harness Interfaces, Repeated Revision, and Conclusion]] and [[wiki/12-revision-analysis|Revision Analysis: Structural vs Functional Changes by Method]].
