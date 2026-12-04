> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Steering Rollouts with a Fixed Solver and Evolving Harness
**In one sentence:** GUARD steers rollouts τ ∼ πθ(· | q, Wt,g) by evolving only the harness playbook W while solver weights θ stay fixed, using a reference-free continual-evolution loop with pre-execution checklists and two-layer self-review.
## Key points
- Rollouts are drawn as τ ∼ πθ(· | q, Wt,g) while θ stays fixed during both adaptation and testing; only W is optimized.
- An action is a harness edit, its reward is the gated self-review fitness Rm (§4.3), and Wt,g is instantiated as structured Markdown playbooks with workflow instructions, entity-grouped domain rules, reusable skills (SKILL.md), persistent memories (MEMORY.md), optional pre-submit checks, and [iff <condition>] preconditions.
- Reference-free continual evolution updates the incumbent via Wt,g = E(Wt−1,g, Ht,g) for t = 1,…,T ≤ Tmax (Eq. 1), then freezes evolution at test time and executes each unseen q ∈ Qg under the single promoted harness WT,g to maximize μg(WT,g) = 𝔼q∈Qg, τ∼πθ(·|q,WT,g)[V★(q, τ)].
- The unobserved task evaluator V★(q, τ) ∈ [0,100] is unavailable throughout adaptation; only task prompts, tool interfaces, execution trajectories, and runtime states in Ht,g are observed, so the loop must improve μg without local overfitting or catastrophic forgetting as t and task distributions shift.
- Reference-free is an operational constraint on E — solver, self-reviewer, and distiller never access held-out reference answers, test cases, hidden verifiers V★, oracle skills, or official rubrics — but adaptation still uses four observable sources: (i) training task prompt distributions, (ii) public tool declarations and environment schemas, (iii) interaction trajectories and sandbox states, (iv) criterion-level judgments from the language-model self-reviewer (§4.1).
- GUARD's four-stage loop is pre-execution checklist derivation and two-layer self-review (§4.1), paired regret ranking (Analyze, §4.2), contrastive candidate pooling (Propose, §4.3), and Soft-HURT promotion (Gate, §4.4), with test-time adaptation disabled to a single rollout under frozen WT,g.
- Pre-execution checklist C(q) is derived once at Turn 0 from only the task prompt, visible tool declarations, and schema, as atomic binary predicates across (i) execution-verifiable predicates and (ii) semantic predicates; Layer 1 checks execution predicates deterministically on an ephemeral sandbox copy while Layer 2 grades semantic predicates individually returning r(τ, c) ∈ {0, 1} plus a failure rationale, over graded predicates Cgr(τ) ⊆ C(q) with |Cgr(τ)| ≥ 1.
---
## How rollouts are steered
The chunk states "ing on it steers rollouts 𝜏 ∼ 𝜋𝜃 (· | 𝑞, 𝑊𝑡,𝑔 ), while 𝜃 stays fixed during both adaptation and testing." It adds: "In reinforcement-learning terms, an action is a harness edit, its reward is the gated self-review fitness 𝑅𝑚 (§4.3), and only 𝑊 is optimized."

**Covers:** rollout-steering formulation (fixed-θ, W-only optimization)

## Harness playbook form
"While this formulation accommodates general text or code harnesses [26], we instantiate 𝑊𝑡,𝑔 as structured Markdown files, termed a harness playbook, organizing workflow instructions, entity-grouped domain rules, reusable skills (SKILL.md), persistent memories (MEMORY.md), and optional pre-submit checks, with specialized exceptions scoped by explicit [iff <condition>] preconditions."

**Covers:** playbook structure (Markdown, SKILL.md, MEMORY.md, [iff] conditions)

## Reference-free continual evolution
"Let 𝑉 ★ ( 𝑞, 𝜏) ∈ [0, 100] denote the unobserved task evaluator, unavailable throughout adaptation. Observing only task prompts, tool interfaces, execution trajectories, and runtime states in interaction history H𝑡,𝑔, a reference-free harness evolver E recursively updates the incumbent across adaptation rounds:"

> 𝑊𝑡,𝑔 = E(𝑊𝑡−1,𝑔, H𝑡,𝑔), 𝑡 = 1, …, 𝑇 ≤ 𝑇max. (1)

"At test time, evolution freezes and each unseen query 𝑞 ∈ Q𝑔 executes under the single promoted harness 𝑊𝑇,𝑔 to maximize 𝜇 𝑔 (𝑊𝑇,𝑔 ) = 𝔼𝑞 ∈ Q𝑔 , 𝜏∼𝜋𝜃 (· | 𝑞,𝑊𝑇,𝑔 ) [𝑉 ★ ( 𝑞, 𝜏)]. Because E updates 𝑊𝑡,𝑔 adaptively from finite online rollouts without 𝑉 ★, continual generalization under Eq. (1) requires improving 𝜇 𝑔 without local overfitting on solved tasks or catastrophic forgetting of mastered behaviors as 𝑡 and task distributions shift [45, 5]: scalar round scores mix edit-induced regressions with unresolved capability gaps and compound negative transfer across rounds."

**Covers:** Eq. (1), V★ ∈ [0,100], μg definition, overfitting/forgetting risk

## What reference-free does and does not mean
"Throughout this paper, reference-free (and grader-free) is an operational constraint on the adaptation loop E: neither the solver, the self-reviewer, nor the distiller ever accesses held-out reference answers, test cases, hidden verifiers 𝑉 ★, oracle skills, or official grading rubrics. It does not mean learning from zero supervision. Specifically, adaptation draws on four observable sources of structure: (i) benchmark-authored training task prompt distributions, (ii) public tool declarations and environment schemas, (iii) the agent's own interaction trajectories and observable sandbox states (with no human expert demonstrations), and (iv) structured criterion-level judgments from the language-model self-reviewer (§4.1)."

**Covers:** reference-free definition and four allowed supervision sources

## Related work context in chunk
"Table B.1 (Appendix B.1) compares GUARD with representative self-improvement methods and environments across the components they optimize, their closed-loop mechanisms, and their adaptation and context scalability." The chunk contrasts verbal-reflection/memory/playbook methods (Reflexion [38], ExpeL [59], ReasoningBank [30], AWM [43], MemGPT [31], Voyager [42], WikiSkill [40], Dynamic Cheatsheet [39], ACE [56], CLM [36]), GRPO [37] vs Training-Free GRPO [3] ("it scores 𝑀 candidate harnesses on the same task batch rather than rollouts of one fixed context, contrasts the best and worst candidates to rewrite proposal prompts, and accepts the winner only through a regression-aware gate"), guideline-distillation methods (AutoGuide [9], AutoManual [4], CLIN [24]), and benchmarks/trade-offs measured by PAST-Bench [50], EvoHarnessBench [17], and Drift Gauntlet [5]. It also contrasts UED regret/level-curation (PAIRED [7], MaxMC [14, 15, 32], learnability 𝑝(1−𝑝) [35]) and zero-data RL self-play (Absolute Zero [60], Self-Challenging Agents [62], R-Zero [13], Agent0 [46]), plus prompt/workflow/harness optimizers (DSPy [18], TextGrad [53], TextReg [10], OPRO [51], WizardLM [48], Promptbreeder [8], EvoPrompt [11], GEPA [1]; ADAS [12], AFlow [55], Darwin Gödel Machine [58]; AutoHarness [22], Self-Harness [57], Meta-Harness [20], RRSI [45], Harness2 [49]), noting "GUARD instead evolves a single persistent harness in a reference-free loop and deploys it at 𝑂(1) context in 𝑇 and single-pass (pass@1) test cost (Appendix B.5)."

**Covers:** §3 related-work comparisons present in chunk

## GUARD four-stage loop and checklist self-review (§4–§4.1)
"During adaptation, GUARD instantiates the reference-free evolver E in Eq. (1) as a four-stage closed loop (Figure 2; Algorithm 1; constants in Appendix B): pre-execution checklist derivation and two-layer self-review (§4.1), paired regret ranking (Analyze, §4.2), contrastive candidate pooling (Propose, §4.3), and Soft-HURT promotion (Gate, §4.4), with formal guarantees in §4.5. At test time, this adaptation loop is disabled and each unseen task runs a single rollout under the frozen harness 𝑊𝑇,𝑔."

"Pre-execution task checklist C(𝑞). Extending IFEval's verifiable constraint decomposition [61] and checklist-based evaluation [33, 6, 41] to multi-turn tool workflows, the self-reviewer reads only the task prompt, visible tool declarations, and schema once at Turn 0 (before the solver's first action) to derive and cache a fixed checklist C(𝑞) of atomic binary predicates (criteria 𝑐 ∈ C(𝑞); Appendix B) across two classes: (i) execution-verifiable predicates (clean sandbox execution, valid entity IDs/columns, idempotent mutations) and (ii) semantic predicates (honoring every prompt constraint, recipient, format, and safety rule without applying superseded rules)."

"Two-layer grading and verification asymmetry. Layer 1 checks execution predicates deterministically on an ephemeral sandbox copy; Layer 2 grades semantic predicates individually from the prompt, output, and tool/state trace, returning 𝑟(𝜏, 𝑐) ∈ {0, 1} and a failure rationale. Over graded predicates Cgr(𝜏) ⊆ C(𝑞) (|Cgr(𝜏)| ≥ 1; unconfigured checks excluded; an unparseable verdict counts as failed or falls back to deterministic trace checks), trajectory 𝜏 receives criterion […]"

**Covers:** §4 loop overview through §4.1 checklist and two-layer grading (r(τ,c) ∈ {0,1}, |Cgr| ≥ 1)
