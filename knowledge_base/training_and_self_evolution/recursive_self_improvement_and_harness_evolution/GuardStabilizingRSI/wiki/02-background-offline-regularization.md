> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Background: Task Shift and Offline-Regularized Self-Improvement
**In one sentence:** Continually self-editing one persistent harness without reference answers mixes newly broken behaviors with still-unsolved gaps, causing over-triggering, forgetting, and prompt bloat — so GUARD instead freezes the model and adapts only the harness as gradient-free text-space policy optimization guided by UED regret and GRPO-style group-relative scoring.
## Key points
- Continually updating a single persistent harness across rounds without reference answers or external graders often degrades performance over time, and can leave an agent worse than its starting point (Figure 1).
- Because every edit changes subsequent rollouts, free-form reflection and scalar task scores mix two distinct signals: behaviors the latest edit newly broke versus capability gaps the agent still has not solved.
- Mixing those signals causes three failure modes: local overfitting (over-triggering), catastrophic forgetting across workflow/topic/domain shifts, and memory pollution from unverified, stale, or conflicting rule additions that bloat the prompt.
- The chunk frames the fix as harness adaptation around a frozen model as gradient-free policy optimization in text space, using curriculum regret from UED [7, 14, 15, 35] and critic-free group-relative scoring from GRPO [37, 3], with no model-weight updates and no value critic.
- GUARD (Grader-free UED with Adaptive Rule Distillation) compiles each task prompt plus tool schema into a fixed checklist of atomic binary checks before execution, then grades finished runs with a two-layer (sandbox execution plus semantic trace) self-reviewer.
- Across rounds Analyze pins still-satisfied criteria and ranks newly broken criteria ahead of unsolved gaps, Propose samples a parallel candidate-edit group scored on the same tasks and contrasts best vs worst to rewrite proposal prompts, and Gate (Soft-HURT) promotes the winner only when gains exceed induced regressions.
- At test time candidate pooling, self-review, and gating are turned off and the agent runs a single pass (pass@1) with its frozen harness.
- In a controlled single-model equal-budget ablation, parallel two-candidate pooling beats sequential single-candidate search and cuts rejected gate rounds by 64%.
---
## Central question
> "How can an autonomous agent continually improve its persistent harness in a reference-free setting without interfering with or catastrophically forgetting previously learned skills?"

**Covers:** §1 (pp. 2–3) framing through §2 opening (Agents, harnesses, task streams)

## Why persistent self-editing degrades
- Prior directions named in the chunk: search for out-of-distribution generalization [45], probe per-task harnesses online while saving reusable lessons [49], or append reflections and skills across episodes [59, 30, 50, 1].
- Claim: "continually updating a single persistent harness across rounds without reference answers or external graders often degrades performance over time [5]."
- Mechanism: "Because every edit changes subsequent rollouts, free-form reflection and scalar task scores mix two distinct failure signals: behaviors the latest edit newly broke and capability gaps the agent still has not solved."
- Three resulting failure modes (verbatim labels):
  1. "local overfitting (over-triggering), where a broad rule written for recent failures breaks tasks that already worked"
  2. "catastrophic forgetting, where shifts in workflow, topic, or domain overwrite earlier skills [5]"
  3. "memory pollution, where unverified additions accumulate stale or conflicting rules that bloat the prompt"
- "Over multiple rounds, self-editing can leave an agent worse than its starting point (Figure 1)."

## GUARD framing (Figure 2, §2–§4 overview in chunk)
- "We address this challenge by casting harness adaptation around a frozen model as gradient-free policy optimization in text space, guided by two ideas from reinforcement learning: curriculum regret from unsupervised environment design (UED) [7, 14, 15, 35] and critic-free group-relative scoring from Group Relative Policy Optimization (GRPO) [37, 3]."
- "We never update the model weights or train a value critic: the harness is the only part of the policy that changes (§2)."
- "We implement this approach in GUARD (Grader-free UED with Adaptive Rule Distillation; Figure 2, §4)."
- Pre-execution checklist (§4.1): "Before executing a task, GUARD compiles the task prompt and tool schema into a fixed checklist of atomic binary checks (§4.1) and grades completed runs with a two-layer (sandbox execution plus semantic trace) self-reviewer, because checking one requirement on a finished trace is simpler than satisfying every constraint during generation."
- Analyze (§4.2): "pins criteria that stay satisfied and ranks newly broken criteria ahead of unsolved gaps."
- Propose (§4.3): "samples a parallel group of candidate edits, scores them against each other on the same tasks, and contrasts the best and worst candidates to rewrite its proposal prompts."
- Gate (§4.4): "promotes the winner only when its gains exceed induced regressions (Soft-HURT), narrowing rules that cause isolated drops with [iff] preconditions and logging rejected edits."
- Test time: "candidate pooling, self-review, and gating are turned off, and the agent runs a single pass (pass@1) with its frozen harness."

## Three choices separating GUARD from prior harness learners
| Prior approach | Stated limitation | GUARD contrast (per chunk) |
|---|---|---|
| Reflexion and GEPA | "update from free-form reflection or scalar and Pareto scores, so they cannot tell a new regression from an old gap" | "ranks checklist criteria by paired directional regret" |
| Meta-Harness | "searches agent code against raw trace archives" | scores a parallel group of candidates on the same tasks (group-relative selection, not raw-trace search) |
| RRSI | "rewrites one candidate per round behind a score-band gate that leaves per-task drops unbounded" | "promotes the winner only when its gains exceed induced regressions, narrowing rules with [iff] preconditions instead of deleting them" |

- Group mechanism restated: "samples a parallel group of candidate harnesses from one domain-agnostic seed prompt, evaluates them on the same task batch, and ranks them by critic-free group-standardized fitness (a selection step, not a gradient step) while contrasting the best and worst group candidates to rewrite proposal prompts across rounds."
- Ablation number: "In a controlled single-model ablation at equal budget, parallel two-candidate pooling beats sequential single-candidate search and cuts rejected gate rounds by 64%, while deploying a single harness in one pass at test time."

## Benchmarks and claimed contributions present in chunk
- Evaluation scope: "four benchmark settings (§5–§6, Appendix C): PAST-Bench [50], EvoHarnessBench [17], Drift Gauntlet [5], and professional legal and financial reasoning suites [2, 16, 27]."
- Stated contributions ("threefold", two fully visible in chunk):
  - "Trace-grounded checklist self-review and directional regret (Analyze, §2–§4.2). We formulate reference-free harness adaptation over a frozen model using paired directional regret on pre-execution task checklists."
  - Theory claims: "dense checklist grading removes the 1/ε passive-discovery penalty on rare task invariants (Theorem 2), that paired priority ranks every fresh regression above every non-regressed criterion in the single-rollout binary case and pins exactly the mastered criteria (Proposition 1), and that gating keeps self-review scores non-decreasing on each round's gated task buffer (Theorem 1)."
  - Second bullet is truncated in the chunk body: "GRPO-inspired candidate pooling and contrastive prompt evolution without weight …" (remainder not present in this chunk).
- Continual-generalization numbers stated in chunk overview: "Pairing Soft-HURT promotion with in-round [iff <condition>] precondition repair yields 19/19 non-regressive execution-gated promotions across EvoHarnessBench, Drift Gauntlet, and the professional suites"; "no negative backward or forward transfer on hosted EvoHarnessBench (FWT is zero because the gate abstained at later stages)"; "cuts tokens per task by 54.5% versus the base agent"; "no stream-mean drop across all 12 block transitions and zero post-block forgetting on all four Drift Gauntlet streams"; "ties the memory-pollution floor on PAST-Bench."

## §2 Background: agents, harnesses, task streams (chunk opening only)
- "We model an autonomous agent A = (πθ, Wt,g) as a frozen language model policy πθ paired with an inspectable harness state Wt,g at adaptation round t ∈ {0, 1, …, T} (W0,g empty; subscript g omitted when clear) [20, 45]."
- "Tasks arrive from groups g ∈ G indexing roles, task families, or, when a continual stream hides group labels and drift boundaries [5], the pre-execution (Turn-0, before the solver's first action) observable tool and schema signature of query q ∈ Qg."
- "We call Wt,g a non-parametric policy component because it is editable text rather than model weights" (sentence truncated in chunk at "condition-").
**Covers:** chunk 02, pp. 2–3, from "tasks shift. Newer approaches regularize offline" through §2 "Agents, harnesses, and task streams" opening (truncated mid-sentence in source extraction).
