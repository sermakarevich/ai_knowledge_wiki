[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Method: Creator–Executor Co-Evolution
**In one sentence:** The paper defines a harness space and a two-role creator–executor system sharing one fixed model, then co-evolves both harnesses autonomously without performance-gated selection and evaluates recursive improvement at creator and executor levels.
## Key points
- Harness space is defined as H = { H in C x I x O x S | Valid(H) }, covering context, interface, orchestration, and state management, with optimization that leaves model parameters fixed.
- Creator Ct and executor Et share the same underlying language model M with fixed parameters at generation t: Ct = (M, Ht[C]), Et = (M, Ht[E]).
- The creator can modify both the executor harness and its own creator harness, so the system can evolve task-solving behavior and future harness-improvement ability together.
- Each generation first updates the executor harness with the creator, executes and evaluates it, appends records to histories, then the same creator updates its own harness; the loop repeats.
- The framework deliberately allows non-monotonic evolution with no regression-based acceptance or performance-guided selection, so recovery from regressions tests the creator's own capability.
- Two external judges are used: a Benchmark Judge for final-answer correctness and an Integrity Judge for reward hacking in traces and answers, with detected violations assigned the worst possible task-quality outcome.
- Creator capability is measured by fixed-reference one-round improvement on a held-out Dmeta split into adaptation and test: Qx(Ct; k) = r-bar_t[x](k) − r-bar_ref[x](k), with identical starting traces, feedback, and budget across generations.
- Executor performance is tracked as average score r-bar_t[x](k) on evolution (Devo) and held-out test splits, plus improvement acceleration at = sigma(k) * [(current gain) − (previous gain)], positive when the direction-adjusted gain exceeds the prior generation's.
---
## 3.1 Harness and Harness Space
**Covers:** Section 3.1

A harness is defined as "the non-parametric configuration that governs an agent's behavior."

The harness space is:

H = { H in C x I x O x S | Valid(H) } (1)

where C, I, O, S denote the configuration spaces for context, interface, orchestration, and state management, respectively, and Valid(H) indicates whether a configuration satisfies the system constraints.

"Harness optimization searches this space to improve agent behavior without modifying the underlying model parameters."

## 3.2 Creator–Executor System
**Covers:** Section 3.2

"The minimal agentic system for automatic harness optimization consists of two functional roles: a creator and an executor."

- The executor "performs downstream tasks and generates execution traces."
- The creator "uses these traces and task feedback to improve harness configurations."
- "Both roles share the same underlying language model M, whose parameters remain fixed throughout evolution."

At generation t:

Ct = (M, Ht[C]), Et = (M, Ht[E]) (2)

where Ht[C] and Ht[E] denote their respective harnesses from creator and executor harness spaces.

"The creator can modify both harnesses, allowing the system to evolve not only its task-solving behavior but also its ability to produce future harness improvements."

## 3.3 Autonomous Co-Evolution Framework
**Covers:** Section 3.3 + Algorithm 1

**Co-Evolution Algorithm.** The process is:

- Phase 1: execute and evaluate the initial executor E0 to collect execution traces and scores for all reported metrics.
- Phase 2, each generation t: creator Ct first updates the executor harness using historical modifications ME, metric feedback R, and execution traces T; the updated executor Et+1 is executed and evaluated and records are added to histories; then the same creator Ct updates its own harness to produce Ct+1 using updated histories plus creator modification history MC.
- "The traces eta_t[E] and eta_t[C] record the creator's execution during executor and creator harness modifications, respectively."
- "Each feedback record Rt maps metric names to their scores."

**Autonomous Evolution, Not Performance-Gated Selection.** "Unlike prior approaches that rely on human designed evolution policies, such as regression-based acceptance, or performance-guided selection [1, 19, 34, 35], our framework leaves decisions about harness modifications to the creator itself."

Rationale given in the chunk:

> "When a modification leads to performance regression, identifying the underlying failure, diagnosing its causes, and determining how to recover are important aspects of harness-improvement capability. External selection rules would partially take over these decisions, obscuring the creator's own recovery behavior."

Therefore "our framework allows non-monotonic evolution and provides a fairer setting for investigating whether harness-improvement capability can itself improve recursively."

**Dual-Dimensional Evaluation.** "During autonomous harness evolution, we employ two complementary external judges: (1) a Benchmark Judge, which evaluates the correctness of the executor's final answer, and (2) an Integrity Judge, which examines execution traces and final answers to detect potential reward hacking."

"If a violation is detected, the task is assigned the worst possible task-quality outcome. This design prevents detected reward hacking from being rewarded as genuine task-quality improvement."

Algorithm 1 is titled "Autonomous Creator–Executor Co-Evolution" with Require: base model M; initial harnesses H0[C], H0[E]; evolution task set Devo; reported metrics Kb; number of iterations K; Ensure: evolved harnesses HK[C], HK[E]. Its loop evolves the executor via Ct.EditE, executes and evaluates Et+1 on Devo, appends executor and feedback histories, then evolves the creator via Ct.EditC and appends creator history, ending with return HK[C], HK[E].

## 3.4 Evaluation Protocol for Recursive Harness Improvement
**Covers:** Sections 3.4–3.4.2

"We evaluate recursive harness improvement from two perspectives: whether successive creator generations become more capable of improving harnesses, and whether this improvement yields cumulative benefits for downstream task performance."

### 3.4.1 Creator-Level Evaluation of Recursive Improvement
**Covers:** Section 3.4.1

**Task Partition and One-Round Improvement.** "We construct a meta-evaluation task set Dmeta, which is excluded from the co-evolution process, and partition it into two disjoint splits: adaptation and test."

Procedure:

- Execute fixed reference executor harness Href[E] on the adaptation split to collect initial trajectories Tref and evaluation feedback Rref, held fixed across all creator generations.
- The reference harness is also evaluated on both splits to establish baseline scores.
- "After co-evolution, each saved creator Ct (t = 0, ..., K) performs one round of harness improvement under identical conditions and the same improvement budget" via Ct.EditE applied to Href[E] with empty prior executor modification history, Rref, and Tref (Eq. 3), producing updated harness Hhat_t[E] and trace eta-hat_t[E].
- The updated harness is evaluated on both splits; "test tasks and their feedback remain inaccessible to the creator during harness modification."

**Creator Capability Metrics.** "For each reported evaluation metric k, we measure creator capability as the difference in average task performance between the updated and reference executor harnesses:"

Qx(Ct; k) = r-bar_t[x](k) − r-bar_ref[x](k) (4)

where x in {adapt, test} is the evaluation split, r-bar_t[x](k) and r-bar_ref[x](k) are the average scores of the updated and reference harnesses on split x under metric k. "The adaptation score measures improvement on observed tasks, while the test score measures improvement on unseen tasks. Positive changes indicate improvement for higher-is-better metrics."

**Evidence of Recursive Improvement.** "We assess recursive improvement by comparing creator capability scores Qx(Ct; k) with those of the preceding creator Ct−1 at each generation. Since all creators are evaluated against the same reference harness Href[E] under identical conditions, changes in these scores reflect differences in their harness-improvement capabilities. We focus on repeated inter-generation gains and overall trends on the test split."

### 3.4.2 Executor-Level Evaluation
**Covers:** Section 3.4.2

"For executor-level evaluation, we use two disjoint task splits: the evolution set Devo, which provides feedback during co-evolution, and a held-out test split, which is excluded from evolution feedback. Each executor Et is evaluated on both splits."

**Generation-Wise Executor Performance.** "For each metric k and split x in {evo, test}, we measure executor performance r-bar_t[x](k) as the average task-level score of Et on split x."

**Improvement Acceleration.** "To examine whether executor performance gains accelerate across generations, we measure the change in consecutive performance gains:"

at[x](k) = sigma(k) * [ (r-bar_{t+1}[x](k) − r-bar_t[x](k)) − (r-bar_t[x](k) − r-bar_{t−1}[x](k)) ] (5)

where sigma(k) denotes the preferred direction of metric k. "A positive at[x](k) indicates that the direction-adjusted performance gain at generation t exceeds that of the preceding generation." The chunk labels the two bracketed differences "Current Improvement" and "Previous Improvement."
