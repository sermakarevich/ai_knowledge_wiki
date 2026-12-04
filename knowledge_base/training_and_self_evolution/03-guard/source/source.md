# GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance
Source: https://arxiv.org/abs/2611.23476
Kind: pdf
Fetched: 2026-11-29T15:33:26.110941+00:00
Tool: pdftotext
Research-Target: GUARD: stabilizing recursive self-improvement with regret guidance, Google Cloud

                                                                                                                                                                        2026-11-19




                                         GUARD: Stabilizing Recursive
                                         Self-Improvement with Regret Guidance
                                         Minghe Zhang1,* , Xuetao Kang1,* , Yifei Ming1 , Yanfei Chen1 , Han Yu1 , Yufan Zhuang1 and Chen-Yu Lee1
                                         1 Google Cloud, * Equal contribution




                                         Autonomous AI agents pair a frozen base model with an editable harness of prompts, skills, tool rules, and
                                         memory. Recursive self-improvement (RSI) adapts this harness from experience without weight updates,
                                         yet self-editing without external graders often backfires: reflection and scalar scores conflate what an
                                         edit newly broke with what remains unsolved, causing local regressions, skill forgetting, and memory
                                         bloat. We introduce GUARD (Grader-free Unsupervised Environment Design [UED] with Adaptive Rule




arXiv:2611.23476v1 [cs.AI] 17 Nov 2026
                                         Distillation), a closed-loop framework for reference-free continual harness evolution. Our key insight is
                                         to decompose each task into pre-execution self-checks and guide harness updates via directional regret.
                                         Each round grades trajectories against these checks, pinning mastered rules while prioritizing newly
                                         broken behaviors, and selects among parallel candidate edits by critic-free group-relative fitness. A
                                         Soft-HURT gate then promotes an edit only when gains outweigh regressions, scoping specialized fixes
                                         to prevent over-triggering and guaranteeing non-regression on its gated buffer. At test time, one frozen
                                         harness runs in a single pass. Across benchmarks on memory, skill evolution, continual task streams,
                                         and domain reasoning, GUARD consistently improves performance without catastrophic forgetting or
                                         memory pollution while substantially cutting deployment token usage.


                                         1. Introduction                                                                       Base         Meta-Harness       RRSI
                                                                                                                               GEPA         Hermes+            GUARD (Ours)
                                         Modern language model agents combine a frozen
                                                                                                                                   Prior Harnesses              GUARD (Ours)
                                         base model with a surrounding harness of                                                  Oscillate & forget          0 drops · 0 forget
                                         prompts, reusable skills, tool interfaces, memory,                                                                         73.2% (+3.3pp)



                                                                                                           Accuracy (%)
                                                                                                                          74
                                         and control logic [31, 42, 20, 45]. In practice, this
                                                                                                                          72
                                         harness decides whether the same model checks
                                                                                                                          70
                                         the right state before acting, calls tools with valid
                                         arguments, recovers from failed commands, and                                    68
                                                                                                                               0       1      2     3      0       1      2     3
                                         carries useful rules across sessions [52, 40]. Much
                                                                                                                                    Continual block             Continual block
                                         recent progress in deployed agents comes from
                                         harness engineering, yet tuning harnesses by hand
                                         scales poorly: engineers can inspect only a small               Figure 1 | Continual harness evolution across
                                         slice of failed runs, and fixed designs quickly                 shifting tasks. Left: On Drift Gauntlet [5]
                                         go stale as tools, schemas, and user workflows                  (four continual task streams under single-model
                                         change [5, 49]. Recursive self-improvement (RSI)                Gemini 4), prior persistent harnesses oscillate
                                         aims to automate this loop by turning past expe-                across adaptation blocks and drop below the base
                                         rience into persistent edits that improve future                agent as new edits overwrite earlier skills. Right:
                                         runs [54, 38, 44, 26]. Because frontier models of-              GUARD improves monotonically at every check-
                                         ten sit behind black-box APIs with frozen weights               point with zero block drops and zero post-block
                                         and open-world tasks rarely provide ground-truth                forgetting.
                                         rewards for weight-space reinforcement learning
                                         [60, 62, 13, 46], treating the editable harness                   Early automated methods search over prompts
                                         as a non-parametric policy around the frozen                    or agent code offline using labeled training splits
                                         model offers a practical, inspectable way to im-                before deployment [18, 12, 55, 58, 20]. The re-
                                         prove agents after deployment [23, 36].                         sulting static harnesses struggle when test-time


                                         Corresponding author(s): minghezhang@google.com, xuetaok@google.com
                                         © 2026 Google. All rights reserved
                                           GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



  Reference-Free Continual Adaptation (Rounds t = 1 … T)                                           Frozen LLM πθ       Evolved Playbook Wt         Test-Time Deploy
                                                                                                                                                       (pass@1)
   1 Self-Review                      2 Paired Regret                     3 Pool & Selection                        4 Soft-HURT
  Within Round t                     Analyze Seam                        Propose Seam (M ≥ 2 Slots, Seed s0)       Gate Seam
                                                                                                                                                        Frozen WT
       Incumbent Wt−1                       Priority(c) =                        Prompts st,1…M ∈ Pt                     Gain > Hurt               + Frozen Base LLM πθ
   + Frozen πθ → Rollout τ                  Δhurt + Δgap                                       ~
                                                                                 → Playbooks W (1…M)                    + [iff] Repair       t=T
                                                                                                 t



      Turn-0 Checklist                      Rule Pinning                              ^                 ~                  ~                         Self-Review: OFF
      C(q) from Prompt                   Keep proven rules                   Fitness Am → ★ Winner Wt               ✓ Ship W t → Wt
                                                                                                                                                     M-Slot Pool: OFF
                                                                                                                                                   Soft-HURT Gate: OFF

    Verdict r(τ, c) ∈ {0, 1}                [iff] & (τ+, τ−)                ContrastEvolve (m+, m−) → Pt+1          ↺ Keep Wt−1, log Lg

                                                                                                                                                   Single Rollout (1×)
                               PLAYBOOK VAULT                  ← Round t + 1 : Read Updated Wt & Rejection Ledger Lg                                 O(1) Context Cost




Figure 2 | GUARD: regret-guided continual recursive self-improvement of agent harnesses (Grader-
free UED with Adaptive Rule Distillation). Adaptation phase (§4): across rounds, the frozen model
executes tasks with the current harness while a reference-free self-reviewer checks simple task
requirements on each trajectory; Analyze separates newly broken behaviors from remaining gaps
and pins working rules; Propose compares passing and failing runs to write targeted rules that state
when they apply; and Gate (Soft-HURT) keeps an update only when gains outweigh regressions while
logging rejected edits so bad changes are not repeated. Test-time evaluation: candidate pooling,
self-review, and gating are turned off, deploying the single frozen harness for standard single-run
evaluation (pass@1 on all primary benchmarks, matching the base agent’s rollout budget).

tasks shift. Newer approaches regularize offline
                                                                                                     Central Question. How can an autonomous
search for out-of-distribution generalization [45],
                                                                                                     agent continually improve its persistent har-
probe per-task harnesses online while saving
                                                                                                     ness in a reference-free setting without inter-
reusable lessons [49], or append reflections and
                                                                                                     fering with or catastrophically forgetting pre-
skills across episodes [59, 30, 50, 1]. Yet contin-
                                                                                                     viously learned skills?
ually updating a single persistent harness across
rounds without reference answers or external
graders often degrades performance over time                                                        We address this challenge by casting harness
[5]. Because every edit changes subsequent roll-                                                 adaptation around a frozen model as gradient-
outs, free-form reflection and scalar task scores                                                free policy optimization in text space, guided by
mix two distinct failure signals: behaviors the                                                  two ideas from reinforcement learning: curricu-
latest edit newly broke and capability gaps the                                                  lum regret from unsupervised environment de-
agent still has not solved. Mixing these signals                                                 sign (UED) [7, 14, 15, 35] and critic-free group-
across rounds causes three failure modes: lo-                                                    relative scoring from Group Relative Policy Opti-
cal overfitting (over-triggering), where a broad                                                 mization (GRPO) [37, 3]. We never update the
rule written for recent failures breaks tasks that                                               model weights or train a value critic: the harness
already worked; catastrophic forgetting, where                                                   is the only part of the policy that changes (§2).
shifts in workflow, topic, or domain overwrite                                                   We implement this approach in GUARD (Grader-
earlier skills [5]; and memory pollution, where                                                  free UED with Adaptive Rule Distillation; Figure 2,
unverified additions accumulate stale or conflict-                                               §4). Before executing a task, GUARD compiles the
ing rules that bloat the prompt. Over multiple                                                   task prompt and tool schema into a fixed check-
rounds, self-editing can leave an agent worse than                                               list of atomic binary checks (§4.1) and grades
its starting point (Figure 1).                                                                   completed runs with a two-layer (sandbox execu-
                                                                                                 tion plus semantic trace) self-reviewer, because
                                                                                                 checking one requirement on a finished trace is
                                                                                                 simpler than satisfying every constraint during
                                                                                                 generation. Across rounds, Analyze (§4.2) pins

                                                                                                                                                                          2
                        GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



criteria that stay satisfied and ranks newly bro-            updates (Propose, §4.3). Inspired by group-
ken criteria ahead of unsolved gaps; Propose                 relative reinforcement learning [37, 3], GUARD
(§4.3) samples a parallel group of candidate ed-             samples a parallel group of candidate har-
its, scores them against each other on the same              nesses from one domain-agnostic seed prompt,
tasks, and contrasts the best and worst candi-               evaluates them on the same task batch, and
dates to rewrite its proposal prompts; and Gate              ranks them by critic-free group-standardized
(§4.4) promotes the winner only when its gains               fitness (a selection step, not a gradient step)
exceed induced regressions (Soft-HURT), narrow-              while contrasting the best and worst group
ing rules that cause isolated drops with [iff]               candidates to rewrite proposal prompts across
preconditions and logging rejected edits. At test            rounds. In a controlled single-model ablation
time, candidate pooling, self-review, and gating             at equal budget, parallel two-candidate pool-
are turned off, and the agent runs a single pass             ing beats sequential single-candidate search
(pass@1) with its frozen harness.                            and cuts rejected gate rounds by 64%, while
                                                             deploying a single harness in one pass at test
   Three choices separate GUARD from prior har-
                                                             time.
ness learners. Reflexion and GEPA update from
                                                           • Soft-HURT promotion gating and contin-
free-form reflection or scalar and Pareto scores,
                                                             ual generalization (Gate, §4.4, §6, Ap-
so they cannot tell a new regression from an old
                                                             pendix C). Pairing Soft-HURT promotion with
gap; GUARD ranks checklist criteria by paired
                                                             in-round [iff <condition>] precondition
directional regret. Meta-Harness searches
                                                             repair yields 19/19 non-regressive execution-
agent code against raw trace archives, and RRSI
                                                             gated promotions across EvoHarnessBench,
rewrites one candidate per round behind a score-
                                                             Drift Gauntlet, and the professional suites.
band gate that leaves per-task drops unbounded;
                                                             GUARD is the only evaluated method with
GUARD scores a parallel group of candidates on
                                                             no negative backward or forward transfer on
the same tasks and promotes the winner only
                                                             hosted EvoHarnessBench (FWT is zero be-
when its gains exceed induced regressions, nar-
                                                             cause the gate abstained at later stages) and
rowing rules with [iff] preconditions instead
                                                             cuts tokens per task by 54.5% versus the base
of deleting them. We evaluate GUARD across four
                                                             agent, incurs no stream-mean drop across all
benchmark settings (§5–§6, Appendix C): PAST-
                                                             12 block transitions and zero post-block for-
Bench [50], EvoHarnessBench [17], Drift
                                                             getting on all four Drift Gauntlet streams,
Gauntlet [5], and professional legal and finan-
                                                             and ties the memory-pollution floor on PAST-
cial reasoning suites [2, 16, 27]. Our contribu-
                                                             Bench.
tions are threefold:

• Trace-grounded checklist self-review and
  directional regret (Analyze, §2–§4.2). We
                                                           2. Background and Problem Formula-
  formulate reference-free harness adaptation
                                                              tion
  over a frozen model using paired directional
                                                          Agents, harnesses, and task streams. We
  regret on pre-execution task checklists. We
                                                          model an autonomous agent 𝐴 = ( 𝜋𝜃 , 𝑊𝑡,𝑔 ) as
  prove that dense checklist grading removes
                                                          a frozen language model policy 𝜋𝜃 paired with an
  the 1/𝜖 passive-discovery penalty on rare task
                                                          inspectable harness state 𝑊𝑡,𝑔 at adaptation round
  invariants (Theorem 2), that paired priority
                                                          𝑡 ∈ {0, 1, . . . , 𝑇 } (𝑊0,𝑔 empty; subscript 𝑔 omitted
  ranks every fresh regression above every non-
                                                          when clear) [20, 45]. Tasks arrive from groups
  regressed criterion in the single-rollout binary
                                                          𝑔 ∈ G indexing roles, task families, or, when
  case and pins exactly the mastered criteria
                                                          a continual stream hides group labels and drift
  (Proposition 1), and that gating keeps self-
                                                          boundaries [5], the pre-execution (Turn-0, be-
  review scores non-decreasing on each round’s
                                                          fore the solver’s first action) observable tool and
  gated task buffer (Theorem 1).
                                                          schema signature of query 𝑞 ∈ Q 𝑔 . We call 𝑊𝑡,𝑔 a
• GRPO-inspired candidate pooling and con-
                                                          non-parametric policy component because it is ed-
  trastive prompt evolution without weight
                                                          itable text rather than model weights: condition-

                                                                                                               3
                              GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



ing on it steers rollouts 𝜏 ∼ 𝜋𝜃 (· | 𝑞, 𝑊𝑡,𝑔 ), while           and environment schemas, (iii) the agent’s own
𝜃 stays fixed during both adaptation and testing.                interaction trajectories and observable sandbox
In reinforcement-learning terms, an action is a                  states (with no human expert demonstrations),
harness edit, its reward is the gated self-review                and (iv) structured criterion-level judgments from
fitness 𝑅𝑚 (§4.3), and only 𝑊 is optimized. While                the language-model self-reviewer (§4.1).
this formulation accommodates general text or
code harnesses [26], we instantiate 𝑊𝑡,𝑔 as struc-
tured Markdown files, termed a harness playbook,                 3. Related Work
organizing workflow instructions, entity-grouped
                                                                 Table B.1 (Appendix B.1) compares GUARD with
domain rules, reusable skills (SKILL.md), per-
                                                                 representative self-improvement methods and en-
sistent memories (MEMORY.md), and optional
                                                                 vironments across the components they optimize,
pre-submit checks, with specialized exceptions
                                                                 their closed-loop mechanisms, and their adapta-
scoped by explicit [iff <condition>] precon-
                                                                 tion and context scalability.
ditions.


Reference-free continual evolution and non-re-                   Verbal reflection, memories, and playbooks.
gressive RSI. Let 𝑉 ★ ( 𝑞, 𝜏) ∈ [0, 100] denote the              Reflexion [38], ExpeL [59], ReasoningBank
unobserved task evaluator, unavailable through-                  [30], and AWM [43] store verbal reflections or
out adaptation. Observing only task prompts, tool                workflows; MemGPT [31], Voyager [42], and
interfaces, execution trajectories, and runtime                  WikiSkill [40] maintain memories, skill libraries,
states in interaction history H𝑡,𝑔 , a reference-free            and append-only wikis; Dynamic Cheatsheet
harness evolver E recursively updates the incum-                 [39] and ACE [56] incrementally update play-
bent across adaptation rounds:
                                                                 books; and Context Language Models (CLM) [36]
                                                                 update model weights to compact context via
                          
 𝑊𝑡,𝑔 = E 𝑊𝑡 −1,𝑔 , H𝑡,𝑔 ,       𝑡 = 1, . . . , 𝑇 ≤ 𝑇max . (1)
                                                                 Group Relative Policy Optimization (GRPO) [37],
At test time, evolution freezes and each un-                     whereas Training-Free GRPO [3] summarizes
seen query 𝑞 ∈ Q𝑔 executes under the single                      group rollouts into an experience library with
promoted harness 𝑊𝑇,𝑔 to maximize 𝜇 𝑔 (𝑊𝑇,𝑔 ) =                  frozen weights. GUARD differs in what forms the
𝔼𝑞 ∈ Q𝑔 , 𝜏∼𝜋𝜃 (· | 𝑞,𝑊𝑇,𝑔 ) [𝑉 ★ ( 𝑞, 𝜏)]. Because E updates    group: it scores 𝑀 candidate harnesses on the
𝑊𝑡,𝑔 adaptively from finite online rollouts with-                same task batch rather than rollouts of one fixed
out 𝑉 ★, continual generalization under Eq. (1)                  context, contrasts the best and worst candidates
requires improving 𝜇 𝑔 without local overfitting                 to rewrite proposal prompts, and accepts the win-
on solved tasks or catastrophic forgetting of mas-               ner only through a regression-aware gate. Auto-
tered behaviors as 𝑡 and task distributions shift                Guide [9], AutoManual [4], and CLIN [24] distill
[45, 5]: scalar round scores mix edit-induced                    conditional guidelines, rule manuals, or causal
regressions with unresolved capability gaps and                  memories from experience; GUARD’s [iff] rules
compound negative transfer across rounds.                        are likewise conditional, but enter the harness
                                                                 only through regression-aware ranking and gat-
                                                                 ing. Because these updates neither isolate edit-
What reference-free does and does not mean.
                                                                 induced regressions nor gate per-task drops, they
Throughout this paper, reference-free (and grader-
                                                                 remain vulnerable to the plasticity–pollution and
free) is an operational constraint on the adapta-
                                                                 plasticity–stability trade-offs measured by PAST-
tion loop E: neither the solver, the self-reviewer,
                                                                 Bench [50], EvoHarnessBench [17], and
nor the distiller ever accesses held-out reference
                                                                 Drift Gauntlet [5]. Accepting an update only
answers, test cases, hidden verifiers 𝑉 ★, oracle
                                                                 when prior behavior does not degrade echoes
skills, or official grading rubrics. It does not
                                                                 regression-free model updates [47] and gradient-
mean learning from zero supervision. Specifically,
                                                                 constrained continual learning [21], which rely
adaptation draws on four observable sources of
                                                                 on labels or gradients that a reference-free har-
structure: (i) benchmark-authored training task
                                                                 ness loop does not have.
prompt distributions, (ii) public tool declarations

                                                                                                                 4
                         GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Unsupervised environment design and zero–                   4. GUARD: Regret-Guided Harness Evo-
data RL. UED [7, 14, 15] prioritizes high-regret               lution
POMDP levels via antagonist regret (PAIRED [7]),
maximal Monte Carlo (MaxMC) regret [14, 15,                During adaptation, GUARD instantiates the
32], or learnability 𝑝 (1 − 𝑝) [35], whereas we            reference-free evolver E in Eq. (1) as a four-stage
transfer regret from level curation to directional         closed loop (Figure 2; Algorithm 1; constants in
criterion ranking over pre-execution task check-           Appendix B): pre-execution checklist derivation
lists [61] without an antagonist. Zero-data RL             and two-layer self-review (§4.1), paired regret
self-play (Absolute Zero [60], Self-Challenging            ranking (Analyze, §4.2), contrastive candidate
Agents [62], R-Zero [13], and Agent0 [46]) elim-           pooling (Propose, §4.3), and Soft-HURT promo-
inates human labels via code verifiers or majority         tion (Gate, §4.4), with formal guarantees in §4.5.
voting, yet requires weight gradients (precluding          At test time, this adaptation loop is disabled and
black-box APIs), falters on stateful tool mutations,       each unseen task runs a single rollout under the
and updates opaque model weights instead of in-            frozen harness 𝑊𝑇,𝑔 .
spectable conditional rules.
                                                            4.1. Reference-Free Self-Review via Task
Prompt, workflow, and harness optimization.                      Checklists
Prompt optimizers such as DSPy [18], TextGrad              Pre-execution task checklist C( 𝑞). Extending
[53], TextReg [10], OPRO [51], WizardLM                    IFEval’s verifiable constraint decomposition [61]
[48], Promptbreeder [8], EvoPrompt [11], and               and checklist-based evaluation [33, 6, 41] to
GEPA [1] search instructions via scalar objec-             multi-turn tool workflows, the self-reviewer reads
tives, textual gradients, or Pareto archives; Tex-         only the task prompt, visible tool declarations,
tReg [10] filters low-recurrence patches under             and schema once at Turn 0 (before the solver’s
labeled single-turn supervision, which can sup-            first action) to derive and cache a fixed check-
press valid edge-case exceptions. Workflow/code            list C( 𝑞) of atomic binary predicates (criteria
optimizers ADAS [12], AFlow [55], and Dar-                 𝑐 ∈ C( 𝑞); Appendix B) across two classes:
win Gödel Machine (DGM) [58] mutate code                   (i) execution-verifiable predicates (clean sandbox
via archives [19, 28] or MCTS against valida-              execution, valid entity IDs/columns, idempotent
tion ground truth, while AutoHarness [22], Self-           mutations) and (ii) semantic predicates (honoring
Harness [57], Meta-Harness [20], RRSI [45], and            every prompt constraint, recipient, format, and
Harness2 [49] evolve harnesses around frozen               safety rule without applying superseded rules).
weights (alongside MLGym [29], PostTrainBench
[34], RSIBench-Data [25], and RSIGym [26]).
Among open-world designs, Harness2 probes                  Two-layer grading and verification asymmetry.
per-task harnesses online from 𝑊0 at extra test-           Layer 1 checks execution predicates determinis-
time rollout cost, RRSI’s score-band gate leaves           tically on an ephemeral sandbox copy; Layer 2
                                                           grades semantic predicates individually from the
per-task drops unbounded, and persistent har-
                                                           prompt, output, and tool/state trace, returning
nesses (ReasoningBank, GEPA, Meta-Harness)                 𝑟 ( 𝜏, 𝑐) ∈ {0, 1} and a failure rationale. Over
suffer severe forgetting under hidden drift [5].           graded predicates C gr ( 𝜏) ⊆ C( 𝑞) (|C gr ( 𝜏)| ≥ 1;
GUARD instead evolves a single persistent harness          unconfigured checks excluded; an unparseable
in a reference-free loop and deploys it at 𝑂 (1)           verdict counts as failed or falls back to determin-
context in 𝑇 and single-pass (pass@1) test cost            istic trace checks), trajectory 𝜏 receives criterion
(Appendix B.5).




                                                                                                              5
                                        GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



score 𝑆 ( 𝜏) and strict score 𝑆strict ( 𝜏):                                   execution scoring instead takes Δhurt,𝑡 from 𝑊𝑡 −1
                              1                                               to the rejected winner 𝑊    e𝑡 −1 (or its repair 𝑊e rep ),
                                                                                                                                  𝑡 −1
                                           ∑︁
         𝑆 ( 𝜏) = 100 ·                                  𝑟 ( 𝜏, 𝑐) ,          so the next proposal sees which criteria the re-
                          |C gr ( 𝜏)|
                                        𝑐 ∈ C gr ( 𝜏 )
                                                                              fused edit broke, while Δgap,𝑡 and pinning stay
                    
                    
                     0       on a blocking sandbox error,                    anchored to the incumbent; critic scoring always
     strict                                                                   compares consecutive incumbents (§5). The signs
                    
                    
 𝑆            ( 𝜏) = 100      if all graded criteria pass,
                    
                    𝑆 ( 𝜏)/2 otherwise.
                                                                             of the two terms split criteria in the regret bun-
                                                                             dle B𝑡,𝑔 into three diagnostic lists, each sorted by
                                                           (2)
                                                                              descending Priority𝑡 ( 𝑐) (ties broken by Δhurt,𝑡 ( 𝑐)):
Pre-execution decomposition uses generation–                                  (1) Regressed (Δhurt,𝑡 > 0), asking the proposer
verification asymmetry: long-horizon generation                               to wrap offending rules in [iff <trigger>]
couples 𝑁 constraints and suffers “seen-but-not-                              preconditions instead of discarding specialized
carried” omissions, while checking one atomic                                 fixes [10]; (2) Unsolved Gap (Δhurt,𝑡 = 0, Δgap,𝑡 >
predicate after execution requires localized 𝑂 (1)                            0), targeting persistent gaps; and (3) Mastered
attention grounded by Layer 1 sandbox states.                                 (Priority𝑡 = 0, i.e., obey( 𝑐; 𝑊𝑡 −1 ) = 1∧ Δhurt,𝑡 = 0),
Cross-task Δhurt,𝑡 and Soft-HURT gating then pre-                             pinning obeyed rules against overwriting. These
                                                                              lists serve as diagnostic annotations, not hand-
vent single-instance overfitting [23].                                        coded edit operators: the proposer receives them
                                                                              with the incumbent, trajectory contrasts, and the
4.2. Paired Regret Ranking (Analyze Stage)                                    ledger window, and writes candidate playbooks
                                                                              end-to-end. Finally, on tasks with differing scored
Definition 1 (Criterion obedience and paired re-                              rollouts, B𝑡,𝑔 pairs top and bottom trajectories
gret). For trajectories T𝑐 (𝑊 ) grading criterion 𝑐                           ( 𝜏+ , 𝜏− ) (ordered by 𝑆strict , ties by 𝑆) whenever
under 𝑊 (T𝑐 (𝑊𝑡 −1 ) = ∅ skipped), criterion obedi-
ence is                                                                             Δstrict ( 𝜏+ , 𝜏 − ) = 𝑆strict ( 𝜏+ ) − 𝑆strict ( 𝜏 − ) > 0
                                                                                                                                                  (5)
                     1                  ∑︁                                       ∨ Δcont ( 𝜏+ , 𝜏− ) = 𝑆 ( 𝜏+ ) − 𝑆 ( 𝜏− ) ≥ 𝛿con ,
  obey( 𝑐; 𝑊 ) =                                   𝑟 ( 𝜏, 𝑐) ∈ [0, 1] . (3)
                 |T𝑐 (𝑊 )|                                                    (𝛿con = 10). This condition captures partial check-
                                    𝜏 ∈ T𝑐 (𝑊 )
                                                                              list progress even when blocking errors or critical
Entering round 𝑡 ≥ 1 with incumbent 𝑊𝑡 −1 , com-
                                                                              caps flatten 𝑆strict .
paring the two most recent incumbents 𝑊𝑡 −2 and
𝑊𝑡 −1 on the same tasks gives:
     Δhurt,𝑡 ( 𝑐) = max 0, obey( 𝑐; 𝑊𝑡 −2 ) − obey( 𝑐; 𝑊𝑡 −1 ) ,
                                                                             4.3. Group-Relative Candidate Pooling and
                                                                                   Contrastive Evolution (Propose Stage)
     Δgap,𝑡 ( 𝑐) = 1 − obey( 𝑐; 𝑊𝑡 −1 ) ,
Priority𝑡 ( 𝑐) = Δhurt,𝑡 ( 𝑐) + Δgap,𝑡 ( 𝑐) ∈ [0, 2] ,                        In reinforcement learning, Group Relative Policy
                                                                       (4)    Optimization (GRPO) [37] estimates policy ad-
where Δhurt,𝑡 ( 𝑐) = 0 if 𝑡 = 1 or 𝑐 is not graded under                      vantage without a value network by sampling
both compared playbooks.                                                      a group of rollouts from a shared state and
                                                                              standardizing their rewards within the group.
   Both terms are non-negative and parameter-                                 Following the training-free group-relative per-
free: a regressed criterion receives its incum-                               spective [3], the Propose stage applies this
bent gap plus its drop, outranking equally obeyed                             principle to non-parametric harness optimiza-
non-regressed criteria (Proposition 1); with one                              tion without updating model weights: it sam-
binary verdict per criterion after a promotion,                               ples 𝑀 ≥ 2 candidate harnesses in parallel
Priority𝑡 ( 𝑐) ∈ {2, 1, 0} separates regressions (1 →                         from (𝑊𝑡 −1,𝑔 , B𝑡,𝑔 ), selects the winner by within-
0), unsolved gaps (0 → 0), and mastered checks                                group standardized fitness (arg max𝑚 𝐴ˆ𝑚 ), and
(1 → 1 or 0 → 1). In regret terms, Δgap,𝑡 is the in-                          contrasts the best and worst group candidates
cumbent’s shortfall against an oracle harness that                            (ContrastEvolve) to update the strategy-prompt
satisfies every criterion, and Δhurt,𝑡 is the negative                        pool P𝑡,𝑔 = { 𝑠𝑡,1 , . . . , 𝑠𝑡,𝑀 } across rounds. Unlike
transfer introduced by the latest promotion.                                  GRPO, GUARD takes no gradient step and uses no
                                                                              clipping or KL penalty; 𝐴ˆ𝑚 only ranks candidates
Rejected rounds, diagnostic lists, and trajec-                                and picks the contrast pair ( 𝑚+ , 𝑚 − ), and the Soft-
tory contrasts. After a rejection (𝑊𝑡 −1 = 𝑊𝑡 −2 ),                           HURT gate (§4.4) plays the role of a trust region.

                                                                                                                                                   6
                                         GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



What the group buys is credit isolation without                                ContrastEvolve scrubs        task IDs to <TASK_ID>,
                                                                                                     ( 𝑚± )        ± |), and outputs
a learned critic: all 𝑀 candidates are scored on                               contrasts ( 𝑠𝑡,𝑚± , 𝑊𝑡,𝑔 , 𝑅𝑚± , |Q𝑚
                                                                                                   e                ±
the same (𝑊𝑡 −1,𝑔 , B𝑡,𝑔 , Q 𝑔 ), so batch-level task dif-                     learnings, an exploitation prompt 𝑠𝑡++1 , and a
ficulty cancels out.                                                           precondition-narrowing prompt 𝑠𝑡−+1 , updating

                                                                                    P𝑡+1,𝑔 = { 𝑠𝑡++1 } ⌊ 𝑀 /2⌋ ∪ { 𝑠𝑡−+1 } 𝑀 − ⌊ 𝑀 /2⌋ .       (10)
Uniform initialization and scoring. Round 1
initializes all 𝑀 parallel candidates with                                     At test time, P𝑡,𝑔 , the self-reviewer, and L 𝑔 are
the same domain-agnostic prompt 𝑠0                                             discarded: deployment runs a single (1×) rollout
(SHARED_SEED_PROMPT, Appendix B.4):                                            per task (pass@1 on all primary benchmarks)
                                                                               under frozen 𝑊𝑇,𝑔 . During adaptation, parallel
P1,𝑔 = { 𝑠1,1 , . . . , 𝑠1,𝑀 },                   𝑠1,1 = · · · = 𝑠1,𝑀 = 𝑠0 ,   𝑀 -candidate pooling isolates credit on identical
                                                  (6)                          (𝑊𝑡 −1,𝑔 , B𝑡,𝑔 , Q 𝑔 ), bootstraps Round-1 contrasts,
drawing diversity without operator priors from                                 and reduces single-sample gate rejections (§6.4,
sampling 𝑊e ( 𝑚 ) = Distill( 𝑠0 , B1,𝑔 , 𝑊0,𝑔 ). Over                          Appendix C.4). Execution scoring costs 𝑂 (𝑇 𝑀𝑄 )
           1,𝑔
                                                  𝑁rep
𝑁rep ≥ 1 replicates {𝜏𝑞,𝑟 }𝑟=1 and noise floor                                 rollouts with 𝑂 (𝑇𝑄 ) parallel rollout depth (or
𝛿noise ≥ 0, task scores and helped/hurt sets are                               𝑂 (𝑇 𝑄 ) online rollouts under critic scoring), while
                           𝑁rep
                                                                               bounded playbooks 𝐵𝑊 , ledger window 𝐿max , and
                         1 ∑︁                                                  capped bundles 𝐵 B keep proposer and test con-
      𝑆𝑞 (𝑊 ) =                    𝑆 ( 𝜏𝑞,𝑟 ) ,
                     𝑁rep
                            𝑟 =1
                                                                               text 𝑂 (1) in 𝑇 (Table B.1, Appendix B.5).
                           𝑁rep
                         1 ∑︁ strict
   𝑆𝑞strict (𝑊 ) =                 𝑆       ( 𝜏𝑞,𝑟 ) ,
                     𝑁rep                                                      4.4. Soft-HURT Promotion Gate and Rejection
                            𝑟 =1
                                                                                    Ledger (Gate Stage)
  Q± ( e
                                             
      𝑊, 𝑊 ) = 𝑞 ∈ Q 𝑔 : ± 𝑆𝑞 (𝑊 e ) − 𝑆𝑞 (𝑊 ) > 𝛿noise ,
                                                        (7)                    Soft-HURT promotion gate. Using per-task
with means 𝑆¯(𝑊 ) , 𝑆¯strict (𝑊 ) supplied by execution                        scores 𝑆𝑞 and hurt set Q − (𝑊,
                                                                                                           e 𝑊 ) from (7), the
scoring ( 𝑀 group rollouts/round) or critic scor-                              group-averaged regression penalty beyond 𝛿noise
ing (one joint pass over accumulated trajectories                              is
on stateful suites). With Perf 𝑚 = 𝑆¯strict (𝑊e𝑡( 𝑚 ) ) +
1¯ e   ( 𝑚 )        ± = Q ± (𝑊 ( 𝑚 )                                                                1          ∑︁                          
             ) and Q𝑚        e𝑡 , 𝑊𝑡 −1 ), scalar and                            Hurt( e
                                                                                      𝑊, 𝑊 ) =                                          e ) , (11)
                                                                                                                          𝑆𝑞 (𝑊 ) − 𝑆𝑞 (𝑊
4 𝑆 (𝑊𝑡                                                                                            |Q𝑔 |
standardized fitness are                                                                                   𝑞 ∈ Q − (𝑊,𝑊
                                                                                                                    e )

                     −         +
   𝑅𝑚 = Perf 𝑚 − 𝛽 |Q𝑚 | + 𝛾 |Q𝑚 |,                      𝛽 > 𝛾 ≥ 0,            and the Soft-HURT rule promotes a candidate
   𝐴ˆ𝑚 = 𝑅𝑚 − 𝜇 𝑅 𝜎𝑅 ,
                                                                             over 𝑊𝑡 −1 only when net gain exceeds induced
                                                                        (8)
        √︃                                                                     hurt:
           1 Í𝑀                2    −6
    𝜎𝑅 = 𝑀    𝑚=1 ( 𝑅 𝑚 − 𝜇 𝑅 ) + 10 ,                                                    Promote( e𝑊, 𝑊𝑡 −1 ) ⇐⇒
                                                                                                                                               (12)
          1 Í
(𝜇 𝑅 = 𝑀 𝑚 𝑅𝑚 ), where 𝛽 > 𝛾 penalizes hurts                                                𝑆¯(𝑊
                                                                                               e ) − 𝑆¯(𝑊𝑡 −1 ) > Hurt( e
                                                                                                                       𝑊, 𝑊𝑡 −1 ) .
over helps and 𝑚★ = arg max𝑚 𝐴ˆ𝑚 = arg max𝑚 𝑅𝑚
                                                                               Parameterized by single-task noise floor 𝛿noise ≥
              e𝑡( 𝑚 ) (with 𝑀 = 2, 𝐴ˆ𝑚 ≈ ±1 when-
                   ★
selects 𝑊
        e𝑡 = 𝑊                                                                 0, hurt-task budget ℎmax ≥ 0, and trade-
ever 𝑅1 ≠ 𝑅2 , so selection keeps the higher-fitness                           off margin 𝜇 min ≥ 0, Soft-HURT admits 𝑊                 e𝑡
candidate).                                                                    when |Q − (𝑊  e𝑡 , 𝑊𝑡 −1 )| ≤ ℎmax , |Q + (𝑊
                                                                                                                          e𝑡 , 𝑊𝑡 −1 )| ≥
                                                                               𝕀[|Q − (𝑊
                                                                                       e𝑡 , 𝑊𝑡 −1 )| > 0], and

Contrastive prompt evolution, deployment,                                       𝑆¯(𝑊
                                                                                   e𝑡 ) − 𝑆¯(𝑊𝑡 −1 ) >
and complexity. Selecting distinct best and                                       max Hurt(𝑊  e𝑡 , 𝑊𝑡 −1 ) , 𝜇 min 𝕀[|Q − (𝑊
                                                                                                                                             
                                                                                                                           e𝑡 , 𝑊𝑡 −1 )| > 0] .
worst candidates in the group,                                                                                                             (13)
                                                                               When 𝑊e𝑡 fails solely due to isolated regressions
  𝑚+ = arg           max           𝑅𝑚 ,            𝑚 − = arg min+ 𝑅𝑚
                𝑚 ∈ {1,...,𝑀 }                                 𝑚≠𝑚             (1 ≤ |Q − (𝑊
                                                                                          e𝑡 , 𝑊𝑡 −1 )| ≤ ℎrep ), GUARD triggers at
                                                                   (9)         most one in-round [iff] scope-guard repair
                                                                                 rep                 e𝑡rep if its re-scored trajec-
(ties broken by                    𝑆¯,|Q𝑚− |,            candidate in-         𝑊
                                                                               e𝑡    and promotes 𝑊
dex;   mirroring                   MaxMC                 spread [15]),         tories satisfy the same Soft-HURT rule ( 𝜇 min = 0

                                                                                                                                                 7
                                            GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



                                                                                              on repaired candidates; suite parameters in Ap-
Algorithm 1 GUARD: reference-free regret-guided                                               pendix B). Any other candidate is rejected, so
harness RSI during adaptation (at test time,                                                  every promoted update obeys (12).
each unseen task executes a single pass under
frozen 𝑊𝑇,𝑔 ). Distill( 𝑠, B , 𝑊 ) compiles a candi-                                          Rejection ledger and stopping. Rejected gate
date harness playbook under strategy prompt                                                   decisions log deduplicated active entries to L 𝑔 (an
𝑠 from regret bundle B and incumbent 𝑊 , and
                                                                                              on-disk JSONL log; candidate-level runners store
ContrastEvolve updates the best and worst strat-                                              gate metrics and scrubbed rule excerpts with read-
egy prompts via Eq. (10).                                                                     back cap 𝐿max ∈ {12, 40}, while the professional-
Require: groups 𝑔 ∈ G with task sets Q𝑔 ; pool size 𝑀 ≥ 2; uni-
   form seed prompt 𝑠0 (SHARED_SEED_PROMPT); round budget
                                                                                              suite runner stores active criterion-removal ex-
      𝑇max                                                                                    cerpts; Appendix B), rendered into B𝑡+1,𝑔 at 𝑂 (1)
1: Output: final incumbent 𝑊𝑇,𝑔 of every group 𝑔, where 𝑇 ≤                                   prompt cost in 𝑇 so refused edits are not repeated
      𝑇max is the last round run
2: Derive and cache pre-execution checklists C ( 𝑞 ) from public                              verbatim while [iff] refinements remain eligi-
      prompts and tool schemas (§4.1)                                                         ble. Rejected candidates are never re-executed
3: for each group 𝑔 ∈ G do                                                                    (Δhurt,𝑡+1 reuses their gate scores), and optional
4:     𝑊0,𝑔 ← empty playbook; L 𝑔 ← empty ledger; P1,𝑔 ←
    { 𝑠0 , . . . , 𝑠0 } ( 𝑀 parallel candidates, Eq. (6))                                     early stopping is disabled in all reported runs.
5:        Solve and self-review Q𝑔 under 𝑊0,𝑔 on fixed-batch suites
    ⊲ measured baseline
6: end for                                                                                    4.5. Theoretical Guarantees
7: for 𝑡 = 1, . . . , 𝑇max do
8:        for each group 𝑔 ∈ G do                                                             These results characterize the self-review objec-
9:              On stateful critic-scored suites, execute round-𝑡 online
    episode under 𝑊𝑡 −1,𝑔 and self-review                                                     tive on gated task buffers; held-out accuracy
10:               Compute Δhurt,𝑡 ( 𝑐 ), Δgap,𝑡 ( 𝑐 ), Priority𝑡 ( 𝑐 ) from                   is evaluated empirically in §6. Proofs of Theo-
    𝑊𝑡 −2,𝑔 , 𝑊𝑡 −1,𝑔 (§4.2)                                                      ⊲ Eq. (4)
11:               Partition 𝑐 into Regressed (Δhurt,𝑡 > 0) / Unsolved Gap
                                                                                              rem 1, Theorem 2, and Proposition 1 appear in
    (Δhurt,𝑡 = 0 ∧ Δgap,𝑡 > 0) / Mastered (Priority𝑡 = 0, pinned)                             Appendix A. For Theorem 1, fix group 𝑔 ∈ G with
12:               B𝑡,𝑔 ← incumbent 𝑊𝑡 −1,𝑔 , routed partitions, ( 𝜏+ , 𝜏− )                   fixed Q𝑔 : conditional on prior history, replicate
    contrasts, active windowed L 𝑔
13:               for each candidate 𝑚 ∈ {1, . . . , 𝑀 } with strategy                        errors {𝑆 ( 𝜏𝑞,𝑟 ) − 𝜇 𝑞 (𝑊 )}𝑞 ∈ Q𝑔 , 𝑟 ≤ 𝑁rep ( 𝑁rep ≥ 1 un-
    prompt 𝑠𝑡,𝑚 ∈ P𝑡,𝑔 do                                                                     der execution rollouts) are independent across
                          ( 𝑚)
14:                    𝑊
                       e𝑡,𝑔    ← Distill( 𝑠𝑡,𝑚 , B𝑡,𝑔 , 𝑊𝑡 −1,𝑔 )                             𝑞, 𝑟 and 𝜎-sub-Gaussian (mean 𝑆¯(𝑊 ), expectation
                                   ( 𝑚)
15:                    Score 𝑊  e𝑡,𝑔     on Q𝑔           ⊲ per-candidate execution
                                                                                              𝜇 (𝑊 ) = | Q1𝑔 | 𝑞 ∈ Q𝑔 𝜇 𝑞 (𝑊 )). Over 𝑇max rounds, at
                                                                                                              Í
    rollouts or joint critic pass
16:               end for                                                                     most 𝑛eval = 1 + 𝑇max ( 𝑀 + 𝕀rep ) candidate har-
17:               𝑚★ ← arg max𝑚 𝐴ˆ𝑚 (= arg max𝑚 𝑅𝑚 )                              ⊲ Eq. (8)   nesses are evaluated per group (𝕀rep ∈ {0, 1} for
                               ( 𝑚★ )
18:               e𝑡,𝑔 ← 𝑊
                  𝑊                                   ⊲ group-standardized fitness
                                                                                              in-round [iff] repair) against recorded incum-
                             e𝑡,𝑔
19:               if Soft-HURT gate (§4.4) accepts 𝑊                 e𝑡,𝑔 then
20:                    𝑊𝑡,𝑔 ← 𝑊   e𝑡,𝑔                                                        bent scores without re-running incumbents; let
21:               else if 1 ≤ | Q𝑚−★ | ≤ ℎrep and repaired 𝑊
                                                                                rep
                                                                              e𝑡,𝑔  passes    Δ𝑡 = 𝑆¯(𝑊𝑡 ) − 𝑆¯(𝑊𝑡 −1 ).
    Soft-HURT then                                                         ⊲ [iff] repair
                                     rep
22:                    𝑊𝑡,𝑔 ← 𝑊   e𝑡,𝑔                                                          Theorem 1 (Non-Regressive Gating and Con-
23:               else                                                                          centration). Under the gate of (12) and the
24:                    𝑊𝑡,𝑔 ← 𝑊𝑡 −1,𝑔 ; record deduplicated active rejec-
    tion in L 𝑔                                                                                 replicate setup above:
25:               end if                                                                          (i) No downward drift: Δ𝑡 > 0 if round 𝑡
26:               Select 𝑚+ ← arg max𝑚 𝑅𝑚                                         ⊲ Eq. (9)
27:               Select 𝑚 − ← arg min𝑚≠𝑚+ 𝑅𝑚                                                         promotes and Δ𝑡 = 0 otherwise, so
28:                learnings, 𝑠𝑡++1 , 𝑠𝑡−+1 ←                       ⊲ task IDs scrubbed                                      𝑇
                                                                                                                            ∑︁
                                             ( 𝑚± )
                                                    , 𝑅 𝑚± , | Q ± ± | )                                𝑆¯(𝑊𝑇 ) = 𝑆¯(𝑊0 ) +    Δ𝑡 ≥ 𝑆¯(𝑊0 ) . (14)
                                                                         
       ContrastEvolve ( 𝑠𝑡,𝑚± , 𝑊          e𝑡,𝑔
                                                            𝑚
29:         P𝑡+1,𝑔 ← { 𝑠𝑡++1 } ⌊ 𝑀 /2⌋ ∪ { 𝑠𝑡−+1 } 𝑀 − ⌊ 𝑀 /2⌋ ⊲ Eq. (10)                                                     𝑡 =1
30:     end for
31:     𝑇←𝑡
                                                                                                  (ii) Regressions are paid for: on every pro-
32:     if optional early-stop criterion fires (disabled in all re-                                    moted round, with Q𝑡− = Q − (𝑊𝑡 , 𝑊𝑡 −1 )
    ported runs) then break                                                                            the∑︁
                                                                                                           tasks dropping by more than 𝛿noise ,
33:     end if
                                                                                                               𝑆𝑞 (𝑊𝑡 −1 ) − 𝑆𝑞 (𝑊𝑡 ) < |Q 𝑔 | Δ𝑡 ,
                                                                                                                                     
34: end for
35: return 𝑊𝑇,𝑔 for every group 𝑔 ∈ G                                                                     𝑞 ∈ Q𝑡−
                                                                                                                                                   (15)


                                                                                                                                                          8
                              GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



         and the left-hand side is zero whenever                   execution checklist grading where every vio-
         Q𝑡− = ∅ (in particular when ℎmax = 0).                    lated invariant is captured by a derived criterion
   (iii) Concentration: for any 𝛼 ∈ (0, 1), with                   evaluated each round. Let 𝑇passive be the rounds
         probability at least 1 − 𝛼, simultaneously                until passive surfacing observes all 𝐽 invariants,
         for every group 𝑔 ∈ G (with log the nat-                  𝑇target the rounds until targeted repair resolves
         ural logarithm),                                                                          Í
                                                                   all 𝐽 invariants, and 𝐻 𝐽 = ℓ𝐽=1 1/ℓ ( 𝐻0 = 0).
                                  𝑇
                                 ∑︁                                   (i) Passive lower bound: if, independently
           𝜇 (𝑊𝑇 ) ≥ 𝜇 (𝑊0 ) +          Δ𝑡                                 across invariants and rounds, invariant
                                 𝑡 =1
                                                     (16)                  𝑗 surfaces in each round with probability
                                                                           𝑝 𝑗 ≤ 𝜖 for 𝜖 ∈ (0, 1), then
                         √︄
                         2 log(2𝑛eval |G|/𝛼)
                    − 2𝜎                     .
                              |Q𝑔 | 𝑁rep                                                           𝐻𝐽           1−𝜖
                                                                            𝔼[𝑇passive ] ≥                  ≥         𝐻𝐽
                                                                                             − log(1 − 𝜖)        𝜖
   (iv) Factored speedup: if group 𝑔 promotes                                                                            (17)
                                                                                                log 𝐽
        in each round independently with prob-                                          =Ω              ,
                                                                                                   𝜖
        ability 𝑎𝑔 , per-group gating advances a
        fraction | G1 | 𝑔 𝑎𝑔 of groups per round vs.                      where the Ω ((log 𝐽 )/𝜖) asymptotic form
                       Í
        Î                                1− | G | × for                   holds for 𝜖 ≤ 1/2.
           𝑔 𝑎𝑔 under a global gate (𝑎
        𝑎𝑔 = 𝑎).                                                     (ii) Targeted upper bound: if in each round
                                                                          (a) every unresolved invariant fails a de-
   The union bound in (iii) covers all 𝑛eval evalu-
                                                                          rived criterion (Priority𝑡 ( 𝑐) > 0), (b) the
ated harnesses per group (paying only log( 𝑀 +
                                                                          winner addresses at least min( 𝑏min , 𝑢) of
𝕀rep ) inside 𝑛eval for within-group selection and re-
                                                                          the 𝑢 still unresolved invariants, for an
pair) and applies to execution rollouts ( 𝑁rep ≥ 1;
                                                                          integer 𝑏min ≥ 1, (c) each is resolved and
main-text suites use 𝑁rep = 1 and Appendix C uses
                                                                          admitted independently with probability
𝑁rep = 2) instead of single critic calls. Here 𝜇 is
                                                                          ≥ 𝜌 > 0, and (d) resolved invariants stay
the expected self-review score on Q𝑔 , and Eq. (16)
                                                                          resolved, then
serves as an asymptotic sample-complexity scal-                                                         𝐻𝑏 −1
                                                                                                 𝐽
ing law (|Q𝑔 | 𝑁rep = Ω ( 𝜎2 log( 𝑛eval |G|/𝛼)/Δ2 )                         𝔼[𝑇target ] ≤            +1+ min . (18)
                                                                                              𝜌 𝑏min      𝜌
samples keep the selection optimism of recorded
incumbent scores, at most twice the deviation                      Dense per-criterion grading (assumption (a))
term in (16), below a target gain Δ) rather than                removes the 1/𝜖 dependence regardless of the
a non-vacuous finite-sample certificate at our                  specific priority formula: any ranking assign-
benchmark task counts. When incumbents are                      ing positive weight to failing criteria, including
re-scored on growing episode histories (PAST-                   1 − obey, satisfies (a), and under all-or-nothing
Bench) or online task blocks shift across stages                candidate admission with joint bundle pass prob-
(EvoHarnessBench, Drift Gauntlet), (i)–                         ability 𝜌bundle > 0, 𝔼[𝑇target ] ≤ ⌈ 𝐽 /𝑏min ⌉/ 𝜌bundle ≤
                                                                                   min >1]
(ii) hold within each round’s gated task buffer                      𝐽
                                                                𝜌bundle 𝑏min
                                                                             + 𝕀[𝜌𝑏bundle  . What uniquely distinguishes
rather than telescoping unconditionally across                  paired priority is regression handling, formalized
distribution shifts, which motivates pre-execution              next.
interface-signature routing and replay-buffer an-
                                                                   Proposition 1 (Strict Regression Dominance
chor tasks (§6.3).
                                                                   under Multi-Rollout Grading). Let obedience
  Theorem 2 (Targeted Repair vs. Passive Dis-                      (3) average the verdicts of 𝐾gr ≥ 1 graded roll-
  covery). Consider 𝐽 invariants exercised by Q𝑔                   outs, so that it may be fractional. When round
  and violated by 𝑊0 (an invariant is a task-                      𝑡 − 1 promoted, write 𝑜𝑐 = obey( 𝑐; 𝑊𝑡 −1 ) and
  independent rule that the playbook must en-                      𝛿𝑐 = obey( 𝑐; 𝑊𝑡 −2 ) − 𝑜𝑐 (𝛿𝑐 := 0 if 𝑡 = 1 or
  code). Compare two observability regimes: a                      T𝑐 (𝑊𝑡 −2 ) = ∅), so Priority𝑡 ( 𝑐) = (1 − 𝑜𝑐 ) +
  passive end-task learner that observes an in-                    max(0, 𝛿𝑐 ) by (4). Let 𝑐 be a regressed criterion
  variant only when a coarse task failure surfaces                 (𝛿𝑐 > 0) and 𝑐′ a non-regressed one (𝛿𝑐′ ≤ 0).
  it with probability 𝑝 𝑗 ≤ 𝜖, versus dense pre-


                                                                                                                                  9
                           GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



     (i) Dominance at equal or higher obe-                   skills), and (3) Drift Gauntlet [5] (contin-
         dience: if 𝑜𝑐′ ≥ 𝑜𝑐 , then Priority𝑡 ( 𝑐) −         ual learning without forgetting across hidden-
         Priority𝑡 ( 𝑐′ ) ≥ 𝛿𝑐 > 0, however small the        boundary workflow, topic, domain, and com-
         regression (for example, one additional             pound drift), complemented by two rubric-dense
         failing rollout).                                   professional suites and controlled component ab-
    (ii) Exact trade-off:           Priority𝑡 ( 𝑐)   >       lations (Analyze, Propose, and Gate) in Ap-
                      ′
         Priority𝑡 ( 𝑐 ) if and only if 𝑜𝑐 − 𝑜𝑐′ < 𝛿𝑐 .      pendix C. All three primary benchmarks com-
         In the single-rollout binary case                   pare the unified six-arm suite (Appendix B.2):
         ( 𝐾gr = 1), a fresh regression (1 → 0,              No-Evolve (𝑊0 ), native memory/skill persis-
         priority 2) therefore outranks every                tence (Hermes+ [50] / MemToolAgent
         non-regressed criterion (priority at most           [17]), RRSI [45], GEPA [1], Meta-Harness
         1).                                                 [20], and GUARD. To enforce strict reference-free
   (iii) Exact incumbent pinning set: under                  hygiene on public datasets, our runner strips all
         (4) in any round (promoted or rejected),            held-out evaluator fields (reference answers, test
         Priority𝑡 ( 𝑐) = 0 holds if and only if             cases, verifiers, oracle skills, and rubrics), aborts
         obey( 𝑐; 𝑊𝑡 −1 ) = 1 and Δhurt,𝑡 ( 𝑐) = 0; in       if any survives, and snapshots initial sandboxes so
         particular, no regressed criterion and no           adaptation sees only public task inputs and exe-
         criterion failed by incumbent 𝑊𝑡 −1 is ever         cution states; after adaptation, every arm freezes
         pinned.                                             its promoted harness 𝑊𝑇 and reports standard
                                                             single-rollout (pass@1) held-out accuracy across
   Frequency ranking 1 − obey( 𝑐; 𝑊𝑡 −1 ) satis-             all three primary benchmarks ( 𝑁rep = 2 frozen
fies (iii) but fails (i), tying newly broken criteria        DEV trials on the Appendix C professional suites),
with static gaps of equal obedience; conversely,             with zero test-time candidate pooling, self-review,
signed difference obey( 𝑐; 𝑊𝑡 −2 ) − obey( 𝑐; 𝑊𝑡 −1 )        or retries.
satisfies (i) but fails (iii), assigning 0 to un-
changed failures (0 → 0) alongside mastered
invariants (1 → 1). Paired priority satisfies                Primary single-model Gemini 4 RSI and ap-
both parameter-free. For 𝐾gr ≥ 3 rollouts (or                plicability to teacher–student knowledge dis-
|T𝑐 | ≥ 3 tasks), a partial regression (1 → 2/3, pri-        tillation. Our primary continual-RSI experi-
ority 2/3) scores below a 0 → 0 gap (1) by (ii),             ments use a single frozen Gemini 4 model
and tying occurs at 𝐾gr = 2 (1 → 0.5, prior-                 across every role (solver, self-reviewer, dis-
ity 1) or post-rejection when obey( 𝑐; 𝑊𝑡 −1 ) = 1           tiller, and evolver, with zero stronger teacher):
(Δhurt,𝑡 = 1, Δgap,𝑡 = 0). This trade-off is intended:       this powers the EvoHarnessBench Offi-
a criterion that the incumbent always fails out-             cial Hosted SDK (Table 2), all four hidden-
ranks one that regressed on a minority of rollouts,          boundary continual streams on Drift Gaunt-
while the Regressed list still surfaces every regres-        let (Table 3), and the controlled dual-axis
sion to the proposer (§4.2).                                 Propose-stage ablation (Table C.8), alongside
                                                             two full 12-family model-identical PAST-Bench
                                                             suites (pure claude-opus-5-5 and pure
5. Experimental Setup                                        gemini-3.8-flash; §6.1, Appendix B.2). Com-
                                                             plementing this primary single-model regime,
To evaluate continual harness RSI against local              we deliberately include a cross-model teacher–
overfitting, memory pollution, and catastrophic              student configuration on PAST-Bench (Table 1),
forgetting across escalating non-stationarity, we            the five-domain local gym (Tables C.5 and C.7),
test GUARD on three primary public benchmarks:               and the Appendix C professional suites, pairing a
(1) PAST-Bench [50] (cross-session memory re-                frozen gemini-3.8-flash student solver with
tention, precision, and SOP updates), (2) Evo-               a claude-opus-5-5 teacher reviewer and dis-
HarnessBench (EnterpriseOps-Gym) [17]                        tiller shared identically across all evolving base-
(stage-wise continual transfer across evolv-                 lines. Evaluating both regimes serves a deliber-
ing Model Context Protocol [MCP] tools and                   ate purpose: the single-model Gemini 4 suites

                                                                                                               10
                          GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



isolate strictly self-referential continual improve-        Solved, Cohort ACC 𝐴𝑉, 𝑗 , backward transfer
                                                                     Í                          Í
ment without external teacher supervision, while            BWT = 𝑗<𝑉 𝑛 𝑗 ( 𝐴𝑉, 𝑗 − 𝐴 𝑗, 𝑗 )/ 𝑗<𝑉 𝑛 𝑗 , forward trans-
                                                                            Í                       pre Í
the cross-model suites show that GUARD also ap-             fer FWT = 𝑘 ≥2 𝑛𝑘 ( 𝐴𝑘,𝑘 − 𝐴𝑘,𝑘 )/ 𝑘 ≥2 𝑛𝑘 (local
plies to teacher–student knowledge-distillation             gym uses unweighted cohort BWT and stage
harness pipelines, distilling stronger-model rea-           FWT 𝐴𝑘,𝑘 − 𝐴𝑊        0
                                                                               𝑘,𝑘
                                                                                   ), and per-task tokens, calls,
soning into compact student skills and memories             and latency on: (1) the Official Hosted SDK
with low memory pollution and no regressed do-              (evolving_tools/calendar, v1–v3, 18 train
main.                                                       / 43 test tasks) under single-model Gemini
                                                            4 for all roles; and (2) the Full 5-Domain lo-
                                                            cal gym (236 test / 97 train tasks, 16 stages
PAST-Bench and critic-scored selection.                     across Calendar, Drive, ITSM v1–v4, CSM,
Across 12 families spanning memory (SM01–                   HR), plus a controlled single-model Gemini 4
02, EP01), procedural reuse (PC01, PC03–                    Propose-stage ablation across dual-axis ITSM
04), proactive gathering (PG01–02), and up-                 ( 𝑁 =132 test tasks; Appendix C.4). On Drift
dates (PC02, SM04, SM06–07; 1 round per                     Gauntlet [5], agents evolve sequentially across
teach/update episode), official grading reports             𝐾 ∈ {2, 3, 4} unannounced task blocks (30 on-
Task (plus procedural SOP Proc.), write precision           line adaptation tasks/block, 30 held-out test
(W.Prec.), Recall, update correctness (Upd.), reten-        tasks/group, 12 blocks total) under single-model
tion (Ret.), pollution (Poll.), mechanism (Mech.,           Gemini 4 for every role across four contin-
mean of W.Prec., Recall, Upd., Ret., and 1 − Poll.),        ual drift scenarios spanning BFCL tool calling,
and Evolve (12-family mean of Δtask, 𝑓 × Mech. 𝑓 ).         BIRD text-to-SQL, and ScienceWorld interac-
To avoid re-executing stateful multi-session histo-         tive environments: workflow drift (BFCL-Miss
ries, GUARD uses critic scoring (§4.3), evaluating          → BFCL-Base, 𝐾 =2), topic drift (BIRD-F1 →
the incumbent and candidate states in a single              BIRD-Code → BIRD-TP, 𝐾 =3), domain drift
pass over accumulated session trajectories instead          (ScienceWorld → BFCL-Base → BIRD-F1,
of re-running prior episodes (Appendix B.2); in             𝐾 =3), and compound drift (BIRD-Code →
place of per-task pre-execution checklists, the             BIRD-F1 → BFCL-Miss → BFCL-Base, 𝐾 =4).
critic scores four fixed suite-level criteria (his-         From the ( 𝐾 +1) × 𝐾 checkpoint matrix 𝐴 [𝑡, 𝑘]
tory grounding, SOP fidelity, [iff] scope, and              (𝑡 ∈ {0, . . . , 𝐾 }, 𝑘 ∈ {1, . . . , 𝐾 }) and seed vec-
superseded-rule replacement; Box B.1(c)) that               tor 𝐵𝑘 = 𝐴 [0, 𝑘], we report [5]: Final Mean
overlap with the benchmark’s write-path pillars,            𝐴¯𝐾 = 𝐾1 𝑘𝐾=1 𝐴 [ 𝐾, 𝑘], terminal gain Δ 𝐾 = 𝐴¯𝐾 − 𝐵
                                                                     Í
                                                                                                                              ¯,
while baselines keep their native reflection or                                       1 Í𝐾      ¯       ¯
                                                            average gain Δ̄ = 𝐾 𝑡=1 ( 𝐴𝑡 − 𝐵), within-block
search prompts. Because a single critic pass
                                                            plasticity 𝑃 = 𝐾1 𝑘𝐾=1 ( 𝐴 [ 𝑘, 𝑘] − 𝐴 [ 𝑘−1, 𝑘]), pre-
                                                                                   Í
scores both the incumbent and the candidates
                                                            block interference 𝐼 = 𝐾 1−1 𝑘𝐾=2 𝑘 −1     1 Í𝑘 −1
                                                                                              Í
without re-execution, it drives both selection and                                                           𝑡 =1 ( 𝐴 [ 𝑡, 𝑘] −
                                                            𝐵𝑘 ), worst-case post-block forgetting 𝐹                          =
gating (24/24 round winners admitted across                    1 Í 𝐾 −1
the 12 families; execution-gated promotion fi-               𝐾 −1  𝑘=1  (min  𝑡>𝑘  𝐴 [ 𝑡, 𝑘 ] − 𝐴 [ 𝑘, 𝑘 ]), and    stability
                                                            𝑆 = ( 𝐼 + 𝐹 )/2. GUARD keys playbook sections
delity is evaluated separately across EvoHar-
nessBench, Drift Gauntlet, and the pro-                     to each task’s pre-execution observable environ-
fessional suites in §6.4), while held-out official          ment/schema signature and renders only the
grading and paired per-family comparisons (Ta-              matching section, whereas baselines keep one
ble B.4) evaluate downstream write-path quality.            global playbook (lexically retrieved skills for Her-
                                                            mes+); for every arm, held-out rollouts are
                                                            memoized per task and rendered playbook (Ap-
EvoHarnessBench and Drift Gaunt-                            pendix B). Arms are compared strictly within each
let protocols. On EvoHarnessBench, at                       benchmark and model regime.
                                               ( 𝑣𝑘 )
stage 𝑣𝑘 ∈ {v1, . . . , 𝑣𝑉 }, arms adapt on Dtrain
via execution scoring (§4.1) and evaluate on
  ( 𝑣1 ...𝑣𝑘 )
Dtest          , forming matrix 𝐴𝑘, 𝑗 (𝑘 ≥ 𝑗). Fol-
lowing [17], we report final Overall ACC, strict


                                                                                                                            11
                         GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Table 1 | PAST-Bench results across 12 families (matched backbone, unified six-arm suite;
metrics in §5). All columns except Poll. are higher-is-better; bold marks the best persistent arm.
GUARD leads Proc., Mech., Upd., W.Prec., and Evolve, stays within 0.001 of the Ret. ceiling, and ties
the 0.167 Poll. floor, with positive mean gains on Mech., Upd., and W.Prec. against every persistent
baseline and 0/48 family losses on W.Prec. or Poll. across all four baseline comparisons (paired
differences and sign tests in Table B.4).

       Arm                    Task     Proc.    Mech.     Upd.    W.Prec.    Recall    Ret.   Poll.↓   Evolve
       No-Evolve (𝑊0 )        0.372    0.427    0.454    0.278     0.000     0.000    0.990   0.000    0.000
       Hermes+ [50]           0.852    0.808    0.840    0.791     0.724     0.854    1.000   0.167    0.421
       RRSI [45]              0.809    0.714    0.725    0.901     0.438     0.811    0.974   0.500    0.350
       GEPA [1]               0.858    0.815    0.837    0.777     0.719     0.858    0.996   0.167    0.424
       Meta-Harness [20]      0.812    0.677    0.739    0.903     0.479     0.814    0.998   0.500    0.360
       GUARD (Ours)           0.854    0.830    0.878    0.924     0.776     0.856    0.999   0.167    0.436


6. Main Experimental Results                               overall on task score (0.870 vs. ≤ 0.866, +0.523
                                                           over 𝑊0 ), recall (0.871), and evolve score (0.458)
6.1. PAST-Bench:         Cross-Session Memory              with the sole lowest memory pollution (0.167 vs.
     Write Path                                            0.208–0.250); under all-gemini-3.8-flash, it
                                                           lifts task score from 0.371 to 0.852, ties for low-
While 5 of 12 families are single-rule tasks where
                                                           est pollution (0.167), and leads latent rule in-
every persistent arm reaches 0.984–1.000, write-
                                                           duction (PC03: 0.748 vs. 0.510–0.653 on reflec-
path attribution and multi-step procedural SOPs
                                                           tive/search baselines, +9.5 to +23.8pp).
(PC01, PC03, PC04) expose a sharp plasticity–
pollution trade-off (Table 1, Figure 3; Tables B.3–
B.4).    Unscoped accumulators (Hermes+,                    6.2. EvoHarnessBench: Continual Evolu-
GEPA) reach 80.8%–81.5% procedural task at                       tion Across Tools and Skills
0.167 overall pollution, but retain stale clauses
                                                           Unified Gemini 4 hosted comparison, effi-
on updates (52.9% / 46.4% procedural; 0.791
                                                           ciency, and 5-domain local gym. On the
/ 0.777 overall). Conversely, aggressive rewrit-
                                                           hosted SDK (Table 2, Figure 4), GUARD achieves
ers (RRSI, Meta-Harness) lift update cor-
                                                           the highest accuracy (80.80%; +8.89pp over 𝑊0 ,
rectness to 0.901–0.903 (82.4%–84.1% proce-
                                                           paired 𝑝 = 0.008; +6.28pp over Meta-Harness,
dural) while tripling pollution (0.500 overall,
                                                           𝑝 = 0.11 on 43 tasks) and solve rate (58.14%,
1.000 procedural) and depressing write preci-
                                                           25/43 vs. ≤ 22/43), leading Cohorts v1 (78.47%)
sion (0.438–0.479). Pairing regret ranking, rule
                                                           and v3 (89.29%) and tying Cohort v2 (84.17%),
pinning, and [iff] guards, GUARD leads pro-
                                                           while passing 182/221 official verifier checks
cedural task (83.0%), procedural mechanism
                                                           (82.4% vs. 156–170/221 [70.6%–76.9%] on
(90.0% vs. at most 78.0%), and update (90.1%)
                                                           baselines) with the fewest zero-score tasks (3/43
at 0.000 procedural pollution; across all 12 fam-
                                                           vs. 5–7/43). Soft-HURT promoted the Stage-v1
ilies (12/12 > 𝑊0 ), it leads update (0.924,
                                                           playbook (2,315 chars, 83.33 → 100 source self-
+13.3pp vs. Hermes+, +14.8pp vs. GEPA),
                                                           review, 0 hurt) and abstained at Stages v2–v3,
mechanism (0.878, 𝑝=0.016 vs. RRSI), write pre-
                                                           so FWT = 0.00pp holds by abstention and the
cision (0.776, 𝑝=0.031 vs. RRSI), and evolve
                                                           entire lift stems from that Stage-v1 playbook.
score (0.436) within 0.004 of top task score
                                                           GUARD is the only arm with no negative entry
at the 0.167 pollution floor (0.000 on 10/12
                                                           across BWT Score, BWT Pass, and FWT (+0.85 /
families, and 0/48 family losses on W.Prec. or
                                                           +2.56 / 0.00pp), whereas RRSI drops −4.50pp
Poll. across all four baselines; Table B.4). These
                                                           on Cohort v2 at Stage v3 (77.67% → 73.17%,
gains persist without any teacher–student model
                                                           BWT Score −0.45pp) and GEPA (−3.97pp BWT),
gap (Appendix B.2): under model-identical all-
                                                           Meta-Harness (−13.21pp FWT), and Mem-
claude-opus-5-5 execution, GUARD ranks first

                                                                                                                12
                                                        GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



                                No-Evolve (W0)              Hermes+ / MemToolAgent                                                RRSI            GEPA           Meta-Harness                                      GUARD (Ours)

                             (a) Multi-Step SOP Evolution                                                   (b) Write-Path & Pillar Attribution                                                  (c) Attribution vs. Pollution
                           GUARD (Ours)                                                               100        92.4                                                                    100                        GUARD (Ours)
                                                                                                                           87.8      90.0




                                                                            Attribution Score (%) ↑                                                              Mechanism Score (%) ↑
                       100 83.0 → 90.0 → 90.1%                                                                                                                                                                      87.8% / 16.7%




Procedural SOP (%) ↑
                                                                                                                                                 83.0
                                                                                                                                                         77.6
                                                                                                       75                                                                                           Meta-                     Hermes+
                        80                                                                                                                                                                80        Harness
                                                                                                                                                                                                                      GEPA
                        60                                                                             50
                                                                                                                                                                                                    RRSI
                                                                                                                                                                                          60
                        40                                                                             25
                                                                                                                                                                                                                              W0
                        20                                                                                                                                                                40
                                                                                                        0
                             Cold Held-Out Proc.            Update                                            Upd.   All  Proc. Proc. Write                                                         50       35       20            5
                             Start  Task   Mech.             Corr.                                            Corr. Mech. Mech. Task Prec.                                                     Memory Pollution (%, lower →) ↓




Figure 3 | PAST-Bench procedural SOP and memory write-path attribution (12 families). (a)
Multi-step SOP families (PC01, PC03, PC04; horizontal axis lists metrics alongside cold-start 42.7%,
not training stages). (b) Write-path and pillar breakdown. (c) Mechanism attribution vs. memory
pollution (0.0% pollution on 10/12 families under GUARD).
Table 2 | EvoHarnessBench Official Hosted SDK comparison under unified Gemini
4 (evolving_tools/calendar, stages v1–v3, 43 test tasks; §5). Cohort sizes are
𝑛1 =29, 𝑛2 =10, 𝑛3 =4 (Cohort v3 reflects single-task granularity); rollout hygiene notes in Appendix B.
The GUARD row is the final of five hosted configurations evaluated on this test split (mean 77.09%,
range 75.57–80.80%; all five above every baseline). Paired over the 43 test tasks (exact sign-flip
test), the ACC gain of GUARD is significant against 𝑊0 ( 𝑝 = 0.008; 8 tasks better, 0 worse), GEPA
( 𝑝 = 0.023), and MemToolAgent ( 𝑝 = 0.010), and directional against RRSI ( 𝑝 = 0.094) and
Meta-Harness ( 𝑝 = 0.11; 95% bootstrap CI [−0.4, +14.5]pp). Bold marks best per column (=exact
Cohort-v2 tie).

Method (Unified Gemini 4) Adaptation Family                                                     ACC         Solved   Cohort v1 / v2 / v3 ACC      BWT Score BWT Pass                       FWT      Tokens / Task↓         Calls↓       Latency↓
No-Evolve (𝑊0 , Control)               Static ReAct Baseline                           71.91%               48.84%    70.46% / 79.17% / 64.29%    −6.00pp    −5.13pp                         –           131,032           14.47        221.6s
MemToolAgent [17]                      Memory (#1 family)                              68.00%               51.16%   61.95% / 84.17%= / 71.43%    −4.02pp    +2.56pp                      −4.98pp        82,426            15.84        239.2s
RRSI [45]                              Reflective Harness Rewrite ( 𝑀 =1)              74.28%               51.16%    75.06% / 73.17% / 71.43%    −0.45pp     0.00pp                      +1.79pp        84,519            13.19        613.1s
GEPA [1]                               Prompt (#1 family)                              70.69%               48.84%    68.45% / 71.17% / 85.71%    −3.97pp    −2.56pp                     +13.61pp        85,156            17.05        159.1s
Meta-Harness [20]                      Agent Code (#1 family)                          74.52%               51.16%    73.42% / 81.83% / 64.29%    +5.83pp    +5.13pp                     −13.21pp        78,705            14.19        220.0s
GUARD (Ours)                           Regret-Guided Harness RSI                      80.80% 58.14% 78.47% / 84.17%= / 89.29%                      +0.85pp   +2.56pp                      0.00pp    59,651 (−54.5%) 11.21 (−22.5%)       233.8s




ToolAgent (−4.02 / −4.98pp) each suffer neg-                                                                                        exhaustions). Across all five local-gym domains
ative transfer. Together with two-layer gating                                                                                      (236 test tasks; Table C.5), GUARD improves
(§6.4) and a compact playbook (2,315 vs. 4,538–                                                                                     upon or matches 𝑊0 in final accuracy across
10,013 chars), GUARD reaches 0/43 eight-step                                                                                        domains (macro 65.81% → 66.46%, +1.00pp
budget exhaustions (vs. 7/43 in 𝑊0 and 6–10/43                                                                                      mean FWT), lifting multi-stage skill tracks such as
on baselines), which cuts tokens/task by 54.5%                                                                                      ITSM (+1.63pp ACC, +8.47pp Solved) and CSM
(59,651 vs. 131,032) and MCP calls by 22.5%                                                                                         (+1.60pp ACC, with a minor trade-off on strict
while solving 9.75 tasks per 1M tokens (1.50×                                                                                       all-or-nothing solve rate) while safely abstaining
the best baseline, 6.50 on Meta-Harness,                                                                                            where candidate edits do not clear Soft-HURT.
and 2.61× 𝑊0 , 3.73). Every one of the five
hosted GUARD configurations evaluated in our
                                                                                                                                    6.3. Drift Gauntlet: Continual RSI Under
study (75.57%–80.80% ACC, mean 77.09%, 171–
                                                                                                                                         Hidden Stream Drift
182/221 checks passed, 0–3/43 budget exhaus-
tions; Appendix B) beats every external baseline                                                                                    Sustained multi-block progression and the
(≤ 74.52% ACC, ≤ 170/221 checks, 6–10/43                                                                                            plasticity–stability trade-off. While EvoHar-

                                                                                                                                                                                                                                            13
                                                         GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



                                     No-Evolve (W0)         Hermes+ / MemToolAgent                         RRSI           GEPA             Meta-Harness                                 GUARD (Ours)

                                    (a) Cohort ACC (v1 → v3)                             (b) Budget-Exhausted Tasks                                                 (c) ACC vs. Token Efficiency
                                    GUARD: 80.8% ACC (#1)                                0/43 (none)
                                                                       GUARD




  Final-Harness ACC (%) ↑
                                    78.5 → 84.2 → 89.3%
                            90




                                                                                                                                        Continual ACC (%) ↑
                                                                    Meta-Harn.                                                                                80
                                                                                                                                                                                               GUARD (Ours)
                                                                                                                                                                                               80.8%, 59.7k
                            80                                            GEPA                                                                                                   RRSI
                                                                                                                                                              75
                                                                              RRSI                                                                                                             Meta-Harness
                            70
                                                                       Hermes+                                                                                70     W0                     GEPA
                                                                                                                                                                          Hermes+
                            60                                                 W0

                                 Cohort v1   Cohort v2      Cohort v3                0      2        4       6       8      10                                     140      110           80           50       20
                                  (n=29)      (n=10)          (n=4)                         Incomplete Tasks (/43) ↓                                                 Tokens / Task (k, fewer →) ↓




Figure 4 | EvoHarnessBench Hosted SDK evaluation under unified Gemini 4
(evolving_tools/calendar, v1–v3). (a) Final-harness cohort progression 𝐴3, 𝑗 . (b) Tasks
exhausting the eight-step budget (0/43 for GUARD vs. 6–10 on baselines). (c) Overall accuracy vs.
mean tokens per task.
Table 3 | Drift Gauntlet [5] continual RSI comparison under single-model Gemini 4 across
all four hidden-boundary drift streams (12 blocks, 360 adaptation / 360 held-out test rollouts
per arm; metrics in §5, full 24-row breakdown in Table C.4). Block Drops counts checkpoints
𝑡 ∈ {1, . . . , 𝐾 } where stream-mean accuracy 𝐴¯𝑡 < 𝐴¯𝑡 −1 . Bold marks the best evolving arm per column
(=exact stream tie).

                                                                         Four-Stream Macro-Average                                                                   Per-Stream Final Mean ( 𝐹 )
Method (Single-Model Gemini 4) Final Mean                      Δ𝐾        Δ̄      Plast. 𝑃   Forgetting 𝐹   Stab. 𝑆   Block Drops↓     Workflow                           Topic            Domain            Compound
No-Evolve (𝑊0 , Control)                           69.92%     0.00pp    0.00pp   0.00pp       0.00pp        0.00pp       0 / 12      65.00% (0.0)    67.78% (0.0)                        76.05% (0.0)    70.84% (0.0)
Hermes+ / MemToolAgent                             70.31%    +0.40pp   +1.09pp   +2.67pp      −5.59pp      −2.66pp       5 / 12     65.00% (−13.3) 70.00%= (+1.7)                       76.26% (−1.8)   70.00% (−8.9)
RRSI [45]                                          67.92%    −2.00pp   −0.47pp   +4.49pp      −8.11pp      −6.02pp       8 / 12     60.00% (−20.0) 66.67% (−3.3)                        79.17% (−5.8)   65.84% (−3.3)
GEPA [1]                                           72.40%    +2.48pp   +2.18pp   +2.80pp      −1.09pp      −0.35pp       3 / 12     70.00%= (+3.3) 67.78% (−1.7)                        79.31% (−2.7)   72.50% (−3.3)
Meta-Harness [20]                                  71.21%    +1.30pp   +0.15pp   +3.28pp      −0.07pp      −2.51pp       4 / 12      63.33% (0.0)   68.89% (−5.0)                       79.29% (+1.4)   73.33% (+3.3)
GUARD (Ours)                                      73.22%     +3.30pp +2.71pp +4.55pp            0.00pp     −0.93pp       0 / 12     70.00%= (0.0)                   70.00%= (0.0)       78.69% (0.0)    74.17% (0.0)




nessBench shifts tool schemas within one do-                                                                Final Mean (73.22%, 0.82pp above GEPA, about
main at a time, Drift Gauntlet [5] stress-                                                                  three task-equivalents of 360 held-out rollouts),
tests whether self-evolving harnesses can accu-                                                             Δ 𝐾 (+3.30pp, positive on all 4/4 streams), and
mulate capabilities across unannounced work-                                                                Δ̄ (+2.71pp). Every evolving baseline suffers 3–
flow, topic, domain, and compound shifts with-                                                              8 block drops out of 12: Hermes+ peaks at
out boundary resets. Table 3 and Figure 5 (per-                                                             Block 1 before decaying (+1.76 → +0.91 →
group trajectories in Figure C.2) show two main                                                             +0.40pp), RRSI falls below 𝑊0 (+0.80 →
results under single-model Gemini 4. GUARD is                                                               −0.65 → −2.00pp), GEPA dips −1.35pp at
the only arm whose stream-mean accuracy never                                                               Block 2 (+2.94 → +1.59 → +2.48pp), and
decreases: across all 12 continual block tran-                                                              Meta-Harness drops −1.65pp below 𝑊0 at
sitions, GUARD incurs 0/12 stream-mean drops                                                                Block 1 (−20.00pp pre-block interference on
(65.00 → 70.00 → 70.00% on workflow;                                                                        workflow drift). Consistent with [5], plasticity 𝑃
67.78 → 67.78 → 68.89 → 70.00% on topic;                                                                    and stability 𝑆 are strongly negatively correlated
76.05 → 78.69 → 78.69 → 78.69% on do-                                                                       across the 16 (baseline, stream) runs (Pearson
main; 70.84 → 71.67 → 71.67 → 74.17 →                                                                       𝑟 = −0.82, reported descriptively because 𝑃 and 𝑆
74.17% on compound). Its stage-normalized                                                                   share checkpoint cells): high-plasticity RRSI ( 𝑃 =
macro gain rises at every checkpoint (0.00 →                                                                +4.49pp) suffers severe post-block forgetting (𝐹 =
+2.12 → +2.40 → +3.30pp), ranking first on                                                                  −8.11pp, −20.00pp on opposing BFCL-Miss →


                                                                                                                                                                                                                  14
                                                       GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



                                   No-Evolve (W0)           Hermes+ / MemToolAgent                              RRSI           GEPA       Meta-Harness                           GUARD (Ours)

                                (a) Continual Drift Trajectory                                     (b) Continual Drift Breakdown                                    (c) Plasticity vs. Forgetting
                                 GUARD: 73.2% (#1)                                                                       +4.6                                   6               GUARD (Ours)




 Advantage vs. W0 (pp) ↑
                                 +3.30pp, 0.00pp Forget.                                       4      +3.3
                            4                                                                                  +2.7                                                          +4.55pp P, 0.00pp




                                                                        Macro Metric (pp) ↑                                               Plasticity P (pp) ↑
                                                                                                                                    0.0                         4         RRSI
                                                                                               0                                                                                 Meta-Harness
                            2

                                                                                                                                                                2          Hermes+       GEPA
                            0                                                                 −4

                                                                                                                                                                                                W0
                           −2                                                                 −8                                                                0

                                 Init   Block       Block      Final                                Term.    Mean     Plast.    Retent.                               8      6       4     2         0
                                (W0)      1           2       (t = K)                                ΔK       Δ̄        P         F                                 Forgetting −F (pp, lower →) ↓




Figure 5 | Drift Gauntlet [5] continual RSI under single-model Gemini 4 (four drift streams).
(a) Stage-normalized macro gain trajectory across continual checkpoints (𝑡 =0, Block 1, Block 2, Final):
GUARD is the sole method improving monotonically (0.00 → +2.12 → +2.40 → +3.30pp). (b)
Macro continual metrics breakdown (Δ 𝐾 , Δ̄, plasticity 𝑃 , post-block retention 𝐹 , where 0.00pp denotes
zero forgetting). (c) Plasticity 𝑃 vs. post-block forgetting loss − 𝐹 : GUARD lies above the baseline
plasticity–stability trend, combining top plasticity (+4.55pp) with 0.00pp post-block forgetting.

BFCL-Base), whereas GEPA’s monolithic 4,200-                                                                        achieves 72.35% Final Mean, the highest global
char prompt rewrite compresses prior-block char-                                                                    trajectory gain (Δ̄ = +2.25pp), and zero post-
acter share on compound drift (BIRD-Code                                                                            block forgetting ( 𝐹 = 0.00pp).
100% → 28.5%; BFCL-Miss 49.4% → 22.4%
once BFCL-Base arrives, dropping BFCL-Miss
                                                                                                                    6.4. Self-Reviewer Calibration, Gate Fidelity,
accuracy 73.33% → 66.67%). By keying sec-
                                                                                                                         and Component Attribution
tions to pre-execution observable tool/schema
signatures (0 prior-signature characters overwrit-                                                                  Table 4 (full audit across 4,173 EvoHar-
ten) and gating updates against same-signature                                                                      nessBench/PAST-Bench rollouts plus Drift
Vitter reservoir replay tasks (promoting 9/12                                                                       Gauntlet block decisions in Table C.6) checks
blocks, including in-round [iff] repair on                                                                          whether 𝑆 ( 𝜏) and Soft-HURT track hidden ver-
ScienceWorld to reach 82.73%, and reject-                                                                           ifiers. Layer-1 sandbox checks curb LLM-only
ing 3/12 opposing-drift overwrites where hurt                                                                       optimism: on hosted EvoHarnessBench, a
equaled lift), GUARD achieves both top plastic-                                                                     1-layer reviewer passes (≥ 75%) 22.2% (12/54)
ity (+4.55pp) and 0.00pp post-block forgetting                                                                      of execution-broken traces vs. 0.0% (0/23, san-
across all four streams, with only mild pre-block                                                                   ity check by Eq. (2)) under 2-layer review.
caution before opposing tool conventions are ob-                                                                    The final hosted configuration (two-layer review,
served. On workflow and compound drift, where                                                                       cumulative-source gating, and a completeness-
opposing blocks share the bfcl signature, Soft-                                                                     first distiller instruction; Appendix B) improves
HURT directly rejects both regressive overwrites                                                                    on the initial one-layer run by +4.82pp ACC
(worked example in Box C.1). In a symmet-                                                                           (75.98% → 80.80%) and +9.30pp Solved
ric routing control (Appendix B), granting the                                                                      (48.84% → 58.14%), with budget exhaustions
same pre-execution signature routing to GEPA                                                                        dropping from 2/43 to 0/43. Across 4,059 Evo-
(71.55%, 𝐹 = −2.78pp) and Meta-Harness                                                                              HarnessBench test rollouts (1,920 hosted,
(71.08%) leaves GUARD ahead across all four                                                                         2,139 local; all arms), Layer 1 separates official
streams (73.22%), while a single-global-playbook                                                                    ACC by +27.92pp (73.90% vs. 45.97%; 82.6%
GUARD ablation without signature routing still                                                                      NPV); on PAST-Bench ( 𝑁 =114), Layer 2 has


                                                                                                                                                                                                         15
                               GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Table 4 | Summary of offline self-reviewer cal-                   (78.85%, +2.23pp, 𝑝=0.0267; 64% fewer re-
ibration and Soft-HURT gate fidelity (zero or-                    jected gate rounds) and single-candidate 𝑀 =1, 𝑇
acle labels exposed during adaptation; NPV =                      (77.20%, +3.88pp, 𝑝=0.0029).
negative predictive value; full 9-row audit in Ta-
ble C.6).
                                                                  7. Conclusion
Calibration / Gate Check       Ref. / 1-L               GUARD
(Sample 𝑁 )                                                       Continually adapting an agent’s harness around a
Initial vs. final hosted ACC 75.98/48.84%      80.80/58.14%       frozen backbone model without external graders
/ Solved (43)                                                     requires preventing local overfitting, catastrophic
Official ACC: L1-fail vs.          45.97% 73.90% (82.6% NPV)
L1-pass (4,059 test)                                              forgetting, and memory pollution. Drawing on
PAST playbook rank                  50.0% 82.2% (75.6% strict)    curriculum regret from UED and group-relative
concord. (169 pairs)
                                                                  scoring from reinforcement learning (GRPO),
Exec.-gated promotions                — 19/19 (15 >0, 4 ties)     GUARD (Grader-free UED with Adaptive Rule
Δtest ≥ 0†
Same gate w/o Analyze      4 prom., 2/5 ↓       4 prom., 0/5 ↓    Distillation) treats the text harness as a non-
(16 local stages)                                                 parametric policy component and updates it from
Bypassing Soft-HURT on     −6.98pp Solv.     0.00pp (rejected)
Calendar v3                                                       task-derived checklists: Analyze separates edit-
†Δ
  test :held-out score of a promoted harness minus 𝑊0 on the      induced regressions (Δhurt ) from unresolved gaps
active cohort/group of the promoted stage/block (at 𝐻𝑣3 on        (Δgap ) while pinning mastered criteria, Propose
hosted Calendar, where 𝑊3 =𝑊1 ; CSM v2’s delta over CSM v1
is not separately tabulated). Execution-gated suites give 19/19
                                                                  selects among parallel candidate edits via critic-
Δtest ≥ 0 (15/19 >0): 9/9 Drift Gauntlet blocks (6 >0             free group-standardized fitness and contrasts the
[+3.33 to +16.67pp], 3 ties; Table C.4), 5/5 EvoHarness-          best and worst candidates to rewrite proposal
Bench stages (hosted v1 +8.01, CSM v1/v2 +4.17/+3.84, HR
v1 +1.90pp, ITSM v1 0.00pp tie), and 5/5 prof. role promo-        prompts, and Gate (Soft-HURT) promotes only
tions (PRBench R1 Finance/Legal +28.57/+5.77pp; Fin-              net-positive updates with formal non-regression
Rate R1–R3 +6.25/+12.50/+12.50pp). Critic-scored PAST-
Bench (24/24 admitted) lifts 12-family Task 0.372 → 0.854 (all    guarantees on the self-review objective (Theo-
12/12 > 𝑊0 ).                                                     rems 1–2, Proposition 1). At test time, it deploys
                                                                  a single frozen harness in one pass. Across four
near-zero mean bias (−0.012, MAE = 0.131,                         benchmark settings, GUARD improves upon or
𝑟 =0.369) and 82.2% within-family concordance                     matches 𝑊0 in held-out accuracy, achieves 19/19
(75.6% non-tied, 𝑟 =0.432). Under active-cohort                   non-regressive execution-gated promotions, and
Δtest vs. 𝑊0 , all 19/19 execution-gated Soft-                    sustains monotonic pass@1 gains with zero post-
HURT promotions across Drift Gauntlet                             block forgetting under hidden stream drift while
(9/9), EvoHarnessBench (5/5), and the pro-                        cutting hosted tokens per task by 54.5%.
fessional suites (5/5) satisfy Δtest ≥ 0 (15/19
strictly >0 and 4/19 0.00pp ties; Table 4 note),
                                                                  References
whereas bypassing Soft-HURT on a rejected lo-
cal Calendar v3 candidate lowers held-out                          [1] Lakshya A. Agrawal, Shangyin Tan, Dilara Soylu,
accuracy and solve rate. In the five-domain                            Noah Ziems, Rishi Khare, Krista Opsahl-Ong, Arnav
teacher–student Analyze/Gate component ab-                             Singhvi, Herumb Shandilya, Michael J. Ryan, Meng
                                                                       Jiang, Christopher Potts, Koushik Sen, Alexandros G.
lation (236 tasks; Table C.7), removing Analyze                        Dimakis, Ion Stoica, Dan Klein, Matei Zaharia, and
(1 − obey, no pinning or contrasts) drops macro                        Omar Khattab. GEPA: Reflective prompt evolution can
ACC by −7.33pp (66.46% → 59.13%, promoting                             outperform reinforcement learning. arXiv preprint
4 stages that regress multi-stage skill domains),                      arXiv:2507.19457, 2025.
                                                                   [2] Afra Feyza Akyürek, Advait Gosai, Chen Bo Calvin
and removing Soft-HURT drops macro ACC by
                                                                       Zhang, Vipul Gupta, Jaehwan Jeong, Anisha Gunjal,
−10.35pp (66.46% → 56.11%, regressing 3/5                              Tahseen Rabbani, Maria Mazzone, David Randolph,
domains vs. 0/5). Under single-model Gemini 4                          et al. PRBench: Large-scale expert rubrics for evaluat-
on dual-axis EvoHarnessBench ITSM ( 𝑁 =132                             ing high-stakes professional reasoning. arXiv preprint
                                                                       arXiv:2511.11562, 2025.
test tasks, 𝑁rep =3; Table C.8), parallel 𝑀 =2 can-
                                                                   [3] Yuzheng Cai, Siqi Cai, Yuchen Shi, Zihan Xu, Lichao
didate pooling (81.08% ACC; BWT +0.61%)                                Chen, Yulei Qin, Xiaoyu Tan, Gang Li, Zongyi Li, Hao-
beats matched-budget sequential 𝑀 =1, 2𝑇 search                        jia Lin, Yong Mao, Ke Li, and Xing Sun. Training-


                                                                                                                           16
                             GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



     free group relative policy optimization. arXiv preprint         evolving harness? arXiv preprint arXiv:2609.04280,
     arXiv:2510.08191, 2025.                                         2026.
 [4] Minghao Chen, Yihang Li, Yanting Yang, Shiyu Yu,           [18] Omar Khattab, Arnav Singhvi, Paridhi Maheshwari,
     Binbin Lin, and Xiaofei He. AutoManual: Construct-              Zhiyuan Zhang, Keshav Santhanam, Sri Vardhamanan,
     ing instruction manuals by LLM agents via interactive           Saiful Haq, Ashutosh Sharma, Thomas T. Joshi, Hanna
     environmental learning. In NeurIPS, 2024.                       Moazam, Heather Miller, Matei Zaharia, and Christo-
 [5] Xiaoyin Chen, Yizheng Huang, Yinglun Xu, Ziyun                  pher Potts. DSPy: Compiling declarative language
     Zhao, Emmett McQuinn, Julie Liu, and Hope Yao.                  model calls into self-improving pipelines. In ICLR,
     Are self-evolving agents continual learners? arXiv              2024.
     preprint arXiv:2610.25858, 2026.                           [19] Joel Lehman and Kenneth O. Stanley. Abandoning
 [6] Jonathan Cook, Tim Rocktäschel, Jakob Foerster, Den-            objectives: Evolution through the search for novelty
     nis Aumiller, and Alex Wang. TICKing all the boxes:             alone. Evolutionary Computation, 19(2):189–223,
     Generated checklists improve LLM evaluation and gen-            2011.
     eration. arXiv preprint arXiv:2410.03608, 2024.            [20] Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook
 [7] Michael Dennis, Natasha Jaques, Eugene Vinitsky,                Lee, Omar Khattab, and Chelsea Finn. Meta-Harness:
     Alexandre Bayen, Stuart Russell, Andrew Critch, and             End-to-end optimization of model harnesses. arXiv
     Sergey Levine. Emergent complexity and zero-shot                preprint arXiv:2603.28052, 2026.
     transfer via unsupervised environment design. In           [21] David Lopez-Paz and Marc’Aurelio Ranzato. Gradient
     NeurIPS, 2020.                                                  episodic memory for continual learning. In NeurIPS,
 [8] Chrisantha Fernando, Dylan Banarse, Henryk                      2017.
     Michalewski, Simon Osindero, and Tim Rocktäschel.          [22] Xinghua Lou, Miguel Lázaro-Gredilla, Antoine Dedieu,
     Promptbreeder: Self-referential self-improvement via            Carter Wendelken, Wolfgang Lehrach, and Kevin P.
     prompt evolution. arXiv preprint arXiv:2309.16797,              Murphy. AutoHarness: Improving LLM agents by auto-
     2023.                                                           matically synthesizing a code harness. arXiv preprint
 [9] Yao Fu, Dong-Ki Kim, Jaekyeom Kim, Sungryull Sohn,              arXiv:2603.03329, 2026.
     Lajanugen Logeswaran, Kyunghoon Bae, and Honglak           [23] Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler
     Lee. AutoGuide: Automated generation and selection              Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha
     of context-aware guidelines for large language model            Dziri, Shrimai Prabhumoye, Yiming Yang, et al. Self-
     agents. In NeurIPS, 2024.                                       refine: Iterative refinement with self-feedback. In
[10] Lucheng Fu, Ye Yu, Yiyang Wang, Yiqiao Jin, Haibo               NeurIPS, 2023.
     Jin, B. Aditya Prakash, and Haohan Wang. Tex-              [24] Bodhisattwa Prasad Majumder, Bhavana Dalvi Mishra,
     tReg: Mitigating prompt distributional overfitting via          Peter Jansen, Oyvind Tafjord, Niket Tandon, Li Zhang,
     regularized text-space optimization. arXiv preprint             Chris Callison-Burch, and Peter Clark. CLIN: A contin-
     arXiv:2605.21318, 2026.                                         ually learning language agent for rapid task adaptation
[11] Qingyan Guo, Rui Wang, Junliang Guo, Bei Li, Kaitao             and generalization. In COLM, 2024.
     Song, Xu Tan, Guoqing Liu, Jiang Bian, and Yujiu           [25] Fanqing Meng, Lingxiao Du, Qiguang Chen, Ziqi Zhao,
     Yang. EvoPrompt: Connecting LLMs with evolutionary              Haocheng Lu, Mengkang Hu, and Michael Qizhe
     algorithms yields powerful prompt optimizers. In ICLR,          Shieh. RSIBench-Data: Benchmarking data-centric re-
     2024.                                                           search for recursive self-improvement. arXiv preprint
[12] Shengran Hu, Cong Lu, and Jeff Clune. Automated                 arXiv:2607.25886, 2026.
     design of agentic systems. In ICLR, 2025.                  [26] Fanqing Meng, Lingxiao Du, Haocheng Lu, Qiguang
[13] Chengsong Huang, Wenhao Yu, Xiaoyang Wang,                      Chen, Ziqi Zhao, Zijian Wu, Jiayuan Zhuo, Mengkang
     Hongming Zhang, Zongxia Li, Ruosen Li, Jiaxin                   Hu, and Michael Qizhe Shieh. RSIGym: A flexible
     Huang, Haitao Mi, and Dong Yu. R-Zero: Self-evolving            environment for recursive self-improvement. arXiv
     reasoning LLM from zero data. In ICLR, 2026.                    preprint arXiv:2610.10310, 2026.
[14] Minqi Jiang, Edward Grefenstette, and Tim Rock-            [27] Charles Moslonka, Amaury de Vitry, Arthur Garnier,
     täschel. Prioritized level replay. In ICML, 2021.               Hicham Randrianarivo, and Emmanuel Malherbe.
[15] Minqi Jiang, Michael Dennis, Jack Parker-Holder,                LEDGER: A long-context benchmark of corporate an-
     Jakob Foerster, Edward Grefenstette, and Tim Rock-              nual reports. arXiv preprint arXiv:2606.13100, 2026.
     täschel. Replay-guided adversarial environment de-         [28] Jean-Baptiste Mouret and Jeff Clune. Illuminat-
     sign. In NeurIPS, 2021.                                         ing search spaces by mapping elites. arXiv preprint
[16] Yidong Jiang, Junrong Chen, Eftychia Makri, Jialin              arXiv:1504.04909, 2015.
     Chen, Peiwen Li, Ali Maatouk, Leandros Tassiulas,          [29] Deepak Nathani, Lovish Madaan, Nicholas Roberts,
     Eliot Brenner, Bing Xiang, and Rex Ying. Fin-RATE: A            Nikolay Bashlykov, Ajay Menon, Vincent Moens,
     real-world financial analytics and tracking evaluation          Amar Budhiraja, Despoina Magka, Vladislav Vorotilov,
     benchmark for LLMs on SEC filings. arXiv preprint               Gaurav Chaurasia, Dieuwke Hupkes, Ricardo Sil-
     arXiv:2602.07294, 2026.                                         veira Cabral, Tatiana Shavrina, Jakob Foerster, Yoram
[17] Zixuan Ke, Vaidehi Patil, Haizhou Shi, Yang Li, Ye Liu,         Bachrach, William Yang Wang, and Roberta Raileanu.
     Sarath Shekkizhar, Anurag Koul, Jiayu Wang, Xuan Phi            MLGym: A new framework and benchmark for
     Nguyen, Semih Yavuz, Mohit Bansal, and Shafiq Joty.             advancing AI research agents.           arXiv preprint
     EvoHarnessBench: Can your agents keep pace with an              arXiv:2502.14499, 2025.


                                                                                                                         17
                             GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



[30] Siru Ouyang, Jun Yan, I-Hung Hsu, Yanfei Chen,                  agent with large language models. arXiv preprint
     Ke Jiang, Zifeng Wang, Rujun Han, Long T. Le, Samira            arXiv:2305.16291, 2023.
     Daruki, Xiangru Tang, Vishy Tirumalashetty, George         [43] Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and
     Lee, Mahsan Rofouei, Hangfei Lin, Jiawei Han, Chen-             Graham Neubig. Agent workflow memory. arXiv
     Yu Lee, and Tomas Pfister. ReasoningBank: Scaling               preprint arXiv:2409.07429, 2024.
     agent self-evolving with reasoning memory. arXiv           [44] Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao
     preprint arXiv:2509.25140, 2025.                                Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang,
[31] Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang,          Xu Chen, Yankai Lin, et al. A survey on large lan-
     Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez.           guage model based autonomous agents. Frontiers of
     MemGPT: Towards LLMs as operating systems. arXiv                Computer Science, 18(6):186345, 2024.
     preprint arXiv:2310.08560, 2023.                           [45] Peng Xia, Rujun Han, Zifeng Wang, Yanfei Chen, Yu-
[32] Jack Parker-Holder, Minqi Jiang, Michael Dennis,                fan Zhuang, Yoonho Lee, Chengsong Huang, Han Yu,
     Mikayel Samvelyan, Jakob Foerster, Edward Grefen-               Zhongying CuiZhu, Yifei Ming, Huaxiu Yao, Burak
     stette, and Tim Rocktäschel. Evolving curricula with            Gokturk, Tomas Pfister, and Chen-Yu Lee. RRSI: Regu-
     regret-based environment design. In ICML, 2022.                 larized recursive self-improvement of agent harnesses.
[33] Yiwei Qin, Kaiqiang Song, Yebowen Hu, Wenlin Yao,               arXiv preprint arXiv:2609.24972, 2026.
     Sangwoo Cho, Xiaoyang Wang, Xuansheng Wu, Fei              [46] Peng Xia, Kaide Zeng, Jiaqi Liu, Can Qin, Fang Wu,
     Liu, Pengfei Liu, and Dong Yu. InFoBench: Evaluating            Yiyang Zhou, Caiming Xiong, and Huaxiu Yao. Agent0:
     instruction following ability in large language models.         Unleashing self-evolving agents from zero data via
     In Findings of ACL, 2024.                                       tool-integrated reasoning. In COLM, 2026.
[34] Ben Rank, Hardik Bhatnagar, Ameya Prabhu, Shira            [47] Yuqing Xie, Yi-An Lai, Yuanjun Xiong, Yi Zhang, and
     Eisenberg, Karina Nguyen, Matthias Bethge, and                  Stefano Soatto. Regression bugs are in your model!
     Maksym Andriushchenko. PostTrainBench: Can LLM                  Measuring, reducing and analyzing regressions in NLP
     agents automate LLM post-training? arXiv preprint               model updates. In ACL, 2021.
     arXiv:2603.08640, 2026.                                    [48] Can Xu, Qingfeng Sun, Kai Zheng, Xiubo Geng, Pu
[35] Alexander Rutherford, Michael Beukman, Timon Willi,             Zhao, Jiazhan Feng, Chongyang Tao, Qingwei Lin,
     Bruno Lacerda, Nick Hawes, and Jakob Foerster. No               and Daxin Jiang. WizardLM: Empowering large pre-
     regrets: Investigating and improving regret approxi-            trained language models to follow complex instruc-
     mations for curriculum discovery. In NeurIPS, 2024.             tions. In ICLR, 2024.
[36] Rulin Shao, Shannon Zejiang Shen, Junjie Oscar Yin,        [49] Ruiyao Xu, Yanfei Chen, Zhongying CuiZhu, Bhavana
     Yuetai Li, Minheng Wang, Hamish Ivison, Radha                   Dalvi Mishra, Yifei Ming, Han Yu, Rujun Han, Chen-
     Poovendran, Nathan Lambert, Teng Xiao, Mike                     Yu Lee, and Tomas Pfister. Harness2 : Recursive
     Lewis, Wen-tau Yih, Luke Zettlemoyer, and Pang Wei              agent harnessing for an open world. arXiv preprint
     Koh. Context language models. arXiv preprint                    arXiv:2610.14224, 2026.
     arXiv:2609.37725, 2026.                                    [50] Shuhan Xue, Zixin Ding, Yichen Shen, Yinjie Wang,
[37] Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu,                 Zhenfei Yin, Yingcheng Wu, Yuxin Chen, Mengdi
     Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan                  Wang, and Ling Yang. PAST-Bench: Benchmarking the
     Zhang, Y. K. Li, Y. Wu, and Daya Guo. DeepSeekMath:             foundations of recursive self-improvement in personal
     Pushing the limits of mathematical reasoning in open            agents. arXiv preprint arXiv:2608.04003, 2026.
     language models. arXiv preprint arXiv:2402.03300,          [51] Chengrun Yang, Xuezhi Wang, Yifeng Lu, Hanxiao Liu,
     2024.                                                           Quoc V. Le, Denny Zhou, and Xinyun Chen. Large
[38] Noah Shinn, Federico Cassano, Edward Berman, Ash-               language models as optimizers. In ICLR, 2024.
     win Gopinath, Karthik Narasimhan, and Shunyu Yao.          [52] John Yang, Carlos E. Jimenez, Alexander Wettig, Kil-
     Reflexion: Language agents with verbal reinforcement            ian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir
     learning. In NeurIPS, 2023.                                     Press. SWE-agent: Agent-computer interfaces enable
[39] Mirac Suzgun, Mert Yuksekgonul, Federico Bianchi,               automated software engineering. In NeurIPS, 2024.
     Dan Jurafsky, and James Zou. Dynamic cheatsheet:           [53] Mert Yuksekgonul, Federico Bianchi, Joseph Boen,
     Test-time learning with adaptive memory. arXiv                  Sheng Liu, Zhi Huang, Carlos Guestrin, and James
     preprint arXiv:2504.07952, 2025.                                Zou. TextGrad: Automatic “differentiation” via text.
[40] Liyan Tang, Cyrus Rashtchian, Chun-Sung Ferng, An-              arXiv preprint arXiv:2406.07496, 2024.
     drew Tomkins, Da-Cheng Juan, and Tu Vu. WikiSkill:         [54] Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah D.
     Compiling agent experience into persistent knowledge            Goodman. STaR: Bootstrapping reasoning with rea-
     for skill evolution. arXiv preprint arXiv:2608.27454,           soning. In NeurIPS, 2022.
     2026.                                                      [55] Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng,
[41] Vijay Viswanathan, Yanchao Sun, Shuang Ma, Xiang                Xionghui Chen, Jiaqi Chen, Mingchen Zhuge, Xin
     Kong, Meng Cao, Graham Neubig, and Tongshuang                   Cheng, Sirui Hong, Jinlin Wang, Bingnan Zheng, Bang
     Wu. Checklists are better than reward models for                Liu, Yuyu Luo, and Chenglin Wu. AFlow: Automating
     aligning language models. In NeurIPS, 2025.                     agentic workflow generation. In ICLR, 2025.
[42] Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Man-            [56] Qizheng Zhang, Changran Hu, Shubhangi Upasani,
     dlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima            Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru, Jay
     Anandkumar. Voyager: An open-ended embodied                     Rainton, Chen Wu, Mengmeng Ji, Hanchen Li, Urmish


                                                                                                                        18
                             GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



     Thakker, James Zou, and Kunle Olukotun. Agentic con-
     text engineering: Evolving contexts for self-improving
     language models. arXiv preprint arXiv:2510.04618,
     2025.
[57] Hangfan Zhang, Shao Zhang, Kangcong Li, Chen
     Zhang, Yang Chen, Yiqun Zhang, Lei Bai, and Shuyue
     Hu. Self-Harness: Harnesses that improve themselves.
     arXiv preprint arXiv:2606.09498, 2026.
[58] Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange,
     and Jeff Clune. Darwin Gödel machine: Open-ended
     evolution of self-improving agents. In ICLR, 2026.
[59] Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu
     Lin, Yong-Jin Liu, and Gao Huang. ExpeL: LLM agents
     are experiential learners. In AAAI, 2024.
[60] Andrew Zhao, Yiran Wu, Tong Wu, Quentin Xu, Yang
     Yue, Matthieu Lin, Shenzhi Wang, Qingyun Wu, Zilong
     Zheng, and Gao Huang. Absolute zero: Reinforced
     self-play reasoning with zero data. In NeurIPS, 2025.
[61] Jeffrey Zhou, Tianjian Lu, Swaroop Mishra, Sid-
     dhartha Brahma, Sujoy Basu, Yi Luan, Denny Zhou,
     and Le Hou. Instruction-following evaluation for large
     language models. arXiv preprint arXiv:2311.07911,
     2023.
[62] Yifei Zhou, Sergey Levine, Jason Weston, Xian Li,
     and Sainbayar Sukhbaatar. Self-challenging language
     model agents. In NeurIPS, 2025.




                                                                                                  19
                           GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



            Supplementary Material & Technical Appendix
GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance
            Minghe Zhang∗           Xuetao Kang∗ Yifei Ming Yanfei Chen                               Han Yu
                                     Yufan Zhuang Chen-Yu Lee
                                                   Google Cloud
       {minghezhang,xuetaok,yifeim,yanfeichen,hanyyu,yufanzhuang,chenyulee}@google.com
                                                 ∗ Equal contribution.




A. Proofs

A.1. Proof of Theorem 1 (Non-Regressive Gating and Concentration)

Proof. Part (i). If round 𝑡 promotes under the parameterized Soft-HURT gate (12)–(13), whether
directly (𝑊𝑡 = 𝑊 e𝑡 ) or after in-round [iff] repair (𝑊𝑡 = 𝑊  e𝑡rep on its re-scored trajectories), the
promoted playbook satisfies
                                      Δ𝑡 > Hurt(𝑊𝑡 , 𝑊𝑡 −1 ) ≥ 0,
where Hurt(𝑊𝑡 , 𝑊𝑡 −1 ) = 0 whenever Q𝑡− = ∅. If round 𝑡 rejects, 𝑊𝑡 = 𝑊𝑡 −1 and Δ𝑡 = 0. The incumbent
score used by the gate is the score recorded when the incumbent was itself evaluated, so the increments
telescope and give (14) with non-negative summands. A band of width 𝛿band > 0 relative to the
incumbent instead admits any candidate with Δ𝑡 ≥ −𝛿band , so 𝑇 consecutive admissions at Δ𝑡 = −𝛿band
accumulate a loss of 𝑇𝛿band ; a band relative to the best score so far bounds the aggregate loss by 𝛿band
but leaves per-task regressions unbounded.
  Part (ii). By (11),                                       ∑︁                             
                             |Q𝑔 | · Hurt(𝑊𝑡 , 𝑊𝑡 −1 ) =             𝑆𝑞 (𝑊𝑡 −1 ) − 𝑆𝑞 (𝑊𝑡 ) ,
                                                           𝑞 ∈ Q𝑡−

and promotion requires Hurt < Δ𝑡 , which is (15); whenever Q𝑡− = ∅ (in particular when ℎmax = 0),
the left-hand side vanishes.
   Part (iii). Conditional on everything observed before a candidate harness evaluation, its |Q𝑔 | 𝑁rep
errors {𝑆 ( 𝜏𝑞,𝑟 ) − 𝜇 𝑞 (𝑊 )}𝑞 ∈ Q𝑔 , 𝑟 ≤ 𝑁rep are independent across tasks and replicates and 𝜎-sub-Gaussian, so
𝑆¯(𝑊 ) − 𝜇 (𝑊 ) is 𝜎/ |Q 𝑔 | 𝑁rep -sub-Gaussian and
                        √︁
                                                                                         !
                                                                           |Q𝑔 | 𝑁rep 𝜉2
                                   Pr |𝑆¯(𝑊 ) − 𝜇 (𝑊 )| > 𝜉 ≤ 2 exp −
                                                             
                                                                                           .
                                                                               2𝜎2
Over 𝑇max rounds, each group evaluates 𝑊0 , 𝑀 pool candidates per round, and at most 𝕀rep ∈ {0, 1}
repaired candidate per round, giving at most 𝑛eval = 1 + 𝑇max ( 𝑀 + 𝕀rep ) harness evaluations per
                                                          √︁
group and 𝑛eval |G| across all groups. Choosing 𝜉 = 𝜎 2 log(2𝑛eval |G|/𝛼)/(|Q𝑔 | 𝑁rep ) makes each tail
probability at most 𝛼/( 𝑛eval |G|). A union bound over the at most 𝑛eval |G| evaluations gives |𝑆¯ − 𝜇 | ≤ 𝜉
for all of them with probability at least 1 − 𝛼; the union bound remains valid although later candidates
and repairs depend adaptively on earlier noise, because each tail bound holds conditionally on the
past. On this event,
                                                            𝑇
                                                           ∑︁                             𝑇
                                                                                         ∑︁
                    𝜇 (𝑊𝑇 ) ≥ 𝑆¯(𝑊𝑇 ) − 𝜉 = 𝑆¯(𝑊0 ) +             Δ𝑡 − 𝜉 ≥ 𝜇 (𝑊0 ) +            Δ𝑡 − 2𝜉,
                                                           𝑡 =1                          𝑡 =1


                                                                                                               20
                           GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



which is (16).
   Part (iv). With per-group gating, group 𝑔 advances in a round with probability 𝑎𝑔 , so the expected
fraction of advancing groups is | G1 | 𝑔 𝑎𝑔 . A single global gate advances only if every group’s candidate
                                      Í

passes, which under independence has probability 𝑔 𝑎𝑔 . For equal 𝑎𝑔 = 𝑎 the ratio is 𝑎/𝑎 | G | = 𝑎1− | G |
                                                        Î
(e.g., 8× for |G| = 4 and 𝑎 = 0.5).                                                                       □


A.2. Proof of Theorem 2 (Targeted Repair vs. Passive Discovery)

Proof. Part (i). The passive learner must observe every invariant, so 𝑇passive ≥ max 𝑗 𝐺 𝑗 , where 𝐺 𝑗 ∼
Geom( 𝑝 𝑗 ), supported on {1, 2, . . . }, is the first round in which invariant 𝑗 surfaces and the 𝐺 𝑗 are
independent. Because 𝑝 𝑗 ≤ 𝜖 < 1, each 𝐺 𝑗 stochastically dominates 𝐺 ′𝑗 ∼ Geom( 𝜖), and independence
carries the dominance to the maxima. Couple 𝐺 ′𝑗 = ⌈ 𝐸 𝑗 ⌉ ≥ 𝐸 𝑗 with 𝐸1 , . . . , 𝐸 𝐽 i.i.d. exponential of rate
𝜈 = − log(1 − 𝜖); the coupling is exact since

                                        Pr ⌈ 𝐸 𝑗 ⌉ > ℓ = 𝑒−𝜈ℓ = (1 − 𝜖) ℓ .
                                                      

                                                                                         𝑑   Í𝐽
By the Rényi representation of exponential order statistics, max 𝑗 𝐸 𝑗 =                       ℓ=1 𝑋 ℓ /( ℓ𝜈) with 𝑋 ℓ i.i.d.
Exp(1), so for all 𝜖 ∈ (0, 1),
                                                                  𝐻𝐽             1−𝜖
                          𝔼[𝑇passive ] ≥ 𝔼 max 𝐸 𝑗 =                           ≥             𝐻𝐽 ,
                                                 𝑗            − log(1 − 𝜖)           𝜖

using − log(1 − 𝜖) ≤ 𝜖/(1 − 𝜖) on (0, 1) (giving Ω ((log 𝐽 )/𝜖) when 𝜖 ≤ 1/2). For example, 𝐽 = 10 and
𝜖 = 0.05 give 𝔼[𝑇passive ] ≥ 57.1 rounds.

  Part (ii). Let 𝑢𝑡 be the number of invariants still unresolved after round 𝑡 (𝑢0 = 𝐽 ), and let F𝑡 be the
history of the first 𝑡 rounds. By (a) and (d), resolved invariants never displace unresolved ones in the
ranking and stay resolved.
   Phase 1 (𝑢𝑡 −1 ≥ 𝑏min ). By (b) and (c), on the event {𝑡1 > 𝑡 − 1} ∈ F𝑡 −1 where 𝑡1 = min{𝑡 : 𝑢𝑡 < 𝑏min },
at least 𝑏min unresolved invariants are targeted and
                                                         
                                        𝔼 𝑢𝑡 −1 − 𝑢𝑡 F𝑡 −1 ≥ 𝜌 𝑏min .

The stopping time 𝑡1 is integrable because each active round resolves at least one invariant with
probability at least 𝜌. Defining 𝑍𝑡 = ( 𝐽 − 𝑢𝑡 ) − 𝜌 𝑏min 𝑡 , the stopped process 𝑍𝑡∧𝑡1 is a bounded-increment
submartingale; optional stopping yields

                                        𝜌 𝑏min 𝔼[ 𝑡1 ] ≤ 𝐽 − 𝔼[𝑢𝑡1 ] ≤ 𝐽.


  Phase 2 (𝑢𝑡1 < 𝑏min ). Conditional on F𝑡1 , if 𝑢𝑡1 = 0 (in particular whenever 𝑏min = 1), zero further
rounds are needed; if 1 ≤ 𝑢𝑡1 ≤ 𝑏min − 1, every remaining invariant is targeted in every subsequent
round and resolved independently with probability at least 𝜌, so the conditional remaining time is
stochastically dominated by the maximum of 𝑢𝑡1 ≤ 𝑏min − 1 independent Geom( 𝜌) variables. With
the coupling of Part (i) at rate 𝜈′ = − log(1 − 𝜌) ≥ 𝜌, this maximum is at most 1 + max 𝑗 𝐸′𝑗 , whose
conditional expectation is at most 1 + 𝐻𝑏min −1 /𝜈′ ≤ 1 + 𝐻𝑏min −1 / 𝜌.
  Taking unconditional expectations and adding the two phases gives (18), which does not involve
𝜖. (Under all-or-nothing bundle admission with joint pass probability 𝜌bundle > 0 per round, each
accepted round resolves min( 𝑏min , 𝑢𝑡 −1 ) invariants, requiring at most ⌈ 𝐽 /𝑏min ⌉ accepted bundles of
mean waiting time 1/ 𝜌bundle each.)                                                                    □


                                                                                                                          21
                           GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



A.3. Proof of Proposition 1 (Strict Regression Dominance under Multi-Rollout Grading)

Proof. When round 𝑡 − 1 promoted, (4) gives Δgap,𝑡 ( 𝑐) = 1 − 𝑜𝑐 and Δhurt,𝑡 ( 𝑐) = max(0, 𝛿𝑐 ) for any
numbers of rollouts graded under 𝑊𝑡 −2 and 𝑊𝑡 −1 , so Priority𝑡 ( 𝑐) = (1− 𝑜𝑐 ) +max(0, 𝛿𝑐 ). For a regressed
criterion 𝑐 (𝛿𝑐 > 0) and a non-regressed criterion 𝑐′ (𝛿𝑐′ ≤ 0, so Δhurt,𝑡 ( 𝑐′ ) = 0),

                 Priority𝑡 ( 𝑐) − Priority𝑡 ( 𝑐′ ) = 1 − 𝑜𝑐 + 𝛿𝑐 − 1 − 𝑜𝑐′ = 𝛿𝑐 − ( 𝑜𝑐 − 𝑜𝑐′ ) .
                                                                         


  Part (i). If 𝑜𝑐′ ≥ 𝑜𝑐 , the right-hand side is at least 𝛿𝑐 > 0.
   Part (ii). The right-hand side is positive if and only if 𝑜𝑐 − 𝑜𝑐′ < 𝛿𝑐 . In the single-rollout binary case
( 𝐾gr = 1), a fresh regression has 𝑜𝑐 = 0 and 𝛿𝑐 = 1, so Priority𝑡 ( 𝑐) = 2, whereas every non-regressed
criterion has Priority𝑡 ( 𝑐′ ) = 1 − 𝑜𝑐′ ≤ 1.
   Part (iii). In any round (promoted or rejected), both Δhurt,𝑡 ( 𝑐) and Δgap,𝑡 ( 𝑐) = 1−obey( 𝑐; 𝑊𝑡 −1 ) in (4)
are non-negative, so Priority𝑡 ( 𝑐) = 0 holds if and only if obey( 𝑐; 𝑊𝑡 −1 ) = 1 and Δhurt,𝑡 ( 𝑐) = 0. Because
each verdict 𝑟 ( 𝜏, 𝑐) is binary, obey( 𝑐; 𝑊𝑡 −1 ) = 1 holds exactly when every trajectory in T𝑐 (𝑊𝑡 −1 ) obeys
𝑐; hence no criterion failed by 𝑊𝑡 −1 and no regressed criterion (Δhurt,𝑡 ( 𝑐) > 0) is ever pinned.            □


B. Harness Instantiation Used in Our Experiments
This appendix lists the concrete constants and baseline details for §2 and §4–§5.

• Soft-HURT parameters, pool reward, and ledger window: Single-task noise floor 𝛿noise = 15
  points on [0, 100] (fixed across all suites without per-domain tuning); default trade-off budget
  ℎmax = 1 hurt task and margin 𝜇 min = 1.5 points (on the professional suites, ℎmax = round(0.18 |Q 𝑔 |),
  𝜇 min = 3.0, and at least two helped tasks; on multi-stage continual tool/skill and drift suites, un-
  repaired candidates use conservative threshold ℎmax = 0 and trigger in-round [iff] repair up to
  ℎrep ∈ {1, 2, 3} with re-executed Soft-HURT evaluation at ℎmax = 1, 𝜇 min = 0); active deduplicated
  rejection-ledger read-back window 𝐿max = 12 entries per group on hosted EvoHarnessBench,
  𝐿max = 40 in the reference candidate-level runner (Drift Gauntlet, local EvoHarnessBench,
  and PAST-Bench), and all active deduplicated criterion-removal entries in the professional-suite
                             e𝑡( 𝑚 ) ) + 1 𝑆¯(𝑊
  runner; Perf 𝑚 = 𝑆¯strict (𝑊                e𝑡( 𝑚 ) ) (estimated by the critic under critic scoring), 𝛽 = 3.5,
                                         4
  𝛾 = 1.5, stabilizer 10 −6 , contrast threshold 𝛿con = 10 points; pool size 𝑀 = 2 across all main-text,
  local-gym, and Fin-Rate & Ledger runs and 𝑀 = 4 on PRBench-Legal & Harvey LAB
  (reaching 66.67% Official; an 𝑀 = 2 prior-free run reaches 65.76%, and an exploratory 𝑀 = 4
  hosted run reaches 76.42%), initialized from 𝑠0 across all 𝑀 parallel candidates in Round 1 and
  evolved via 𝑚+ vs. 𝑚 − (𝑚 − ≠ 𝑚+ ) in rounds 𝑡 ≥ 2 (Appendix B.4).
• Suite-level Soft-HURT validation buffers: Hosted and local EvoHarnessBench gate candidates
  on cumulative visible stage tasks (5/5 stage promotions admitted cleanly under Soft-HURT: 1 hosted,
  4 local); at each new stage, the local runner also re-checks the carried incumbent against 𝑊0 with
  the same Soft-HURT rule on the expanded training split and returns to 𝑊0 if it fails, which happened
  once (HR, Stage v2). Drift Gauntlet gates against a 24-task stratified validation buffer combining
  current-block UED frontier tasks with up to 10 Vitter Algorithm R reservoir replay samples sharing
  the pre-execution observable tool/schema signature observable_domain_sig (promoting 9/12
  blocks, including in-round [iff] repair on ScienceWorld under domain drift, and rejecting 3/12
  blocks where hurt equaled lift). PAST-Bench applies Soft-HURT (𝛿noise = 15, ℎmax = 1, 𝜇 min = 1.5)
  to per-task scores from the joint critic pass (24/24 round winners admitted across 12 families; §5).
  The two professional suites gate strictly on TRAIN pre-execution checklist self-reviews (𝛿noise = 15,
  in-round [iff] repair; PRBench-Legal gates 𝑚★ = arg max𝑚 𝐴ˆ𝑚 as in Algorithm 1, while Fin-
  Rate & Ledger evaluates across the candidate pool), while post-hoc DEV uses the sealed official

                                                                                                              22
                        GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



  rubric (Table C.2).
• Rounds and replicates: Although the reference runner supports early stopping (< 0.5-point
  macro gain with < 2 net-helped tasks, no group promoted, or 𝑇max = 5), all reported experiments
  fix the round count: 1 per teach/update episode on PAST-Bench; 1 per stage adapt ( 𝑣𝑘 ) on
  EvoHarnessBench (v1–v3, and v1–v4 on ITSM); 1 per online task block 𝑘 ∈ {1, . . . , 𝐾 } on
  Drift Gauntlet ( 𝐾 ∈ {2, 3, 4}); and 3 adaptation rounds (R1–R3 from baseline R0 = 𝑊0 ) on
  the two professional suites. Main-text and local-gym suites use 𝑁rep = 1 and the two professional
  suites use 𝑁rep = 2 evaluation replicates per task.
• Benchmark rollout notes: Under unified Gemini 4 (8-step agent budget/task on hosted Evo-
  HarnessBench), Layer 1 verifies a final answer and required state mutations while Layer 2
  grades task-derived criteria on cumulative stage tasks (12, 16, and 18 at v1–v3), and an identical
  single-re-execution pass re-ran relay/tunnel infrastructure outages across every arm under the
  unchanged harness state before aggregating Table 2, leaving 0 errored records in all six final 43-task
  rows (6 infra-errored records occurred only in intermediate cell (Cohort v1, 𝐻𝑣2 ), which enters
  no reported column). All five hosted GUARD configurations evaluated in our study (the reported
  𝑀 =2 main arm at 80.80% in Table 2, its original-distiller control at 75.57%, the initial one-layer
  run at 75.98% in Table 4, a fixed-persona 𝑀 =2 variant at 76.69%, and an 𝑀 =4 operator pool
  at 76.42%) beat the top external baseline (74.52%, Meta-Harness). On Drift Gauntlet
  [5] (single-model Gemini 4, seed 42), every task exposes a pre-execution observable environ-
  ment/schema signature (bfcl, sciworld, or bird:<db_id>) without any hidden block index
  or group label; each signature’s section is bounded to 3,800 characters and placed at both the
  start and end of the system prompt. Because the three BIRD groups use different databases and
  domain drift spans three environments, signatures separate the groups of topic and domain drift,
  whereas BFCL-Miss and BFCL-Base share bfcl and test within-signature opposing shifts via
  the 10-sample replay buffer. Held-out evaluation draws one rollout per task (solver temperature
  0.2) and memoizes it by task and rendered playbook for every arm, avoiding the artificial −0.59pp
  apparent forgetting induced when a constant 𝑊0 is repeatedly re-sampled at temperature 0.2
  (3-pass 𝑊0 mean 69.86% ± 0.18pp). In a symmetric 2 × 3 routing control across all four streams,
  equipping GEPA and Meta-Harness with the same pre-execution signature routing lowers their
  macro means to 71.55% ( 𝐹 = −2.78pp, with −13.33pp forgetting on workflow drift) and 71.08%,
  whereas running GUARD with a single global playbook (no signature routing) still reaches 72.35%
  (Δ 𝐾 = +2.44pp, Δ̄ = +2.25pp, 𝐹 = 0.00pp). This shows that Analyze, Propose, and Soft-HURT
  account for 74% of GUARD’s total gain over 𝑊0 . In the lightweight local five-domain gym (Table C.5),
  the semantic reviewer grades structured execution, entity-grounding, policy-completeness, and
  outcome-verification predicates directly with deterministic trace fallbacks.


B.1. Comparison with Prior RSI Frameworks and Environments

Table B.1 summarizes representative recursive self-improvement (RSI) methods and environments
discussed in §3 across their optimization targets, closed-loop stability mechanisms, and adaptation
and active-context scalability.


B.2. Baselines and Procedural Breakdown Across the Three Primary Benchmarks

No arm reads held-out sessions, test splits, drift boundaries, or grader files (per-arm configurations
and hosted playbook sizes in Table B.2; procedural PAST-Bench breakdown in Table B.3). On PAST-
Bench (all persistent arms on Hermes+ with gemini-3.8-flash solver and claude-opus-5-5
optimizer/judge), RRSI [45] reflects on visible trajectories and rewrites memory and skill files after
each teach or update episode (omitting its validation-split score-band gate because families expose


                                                                                                     23
                                      GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Table B.1 | Optimization targets, closed-loop mechanisms, and scalability of recursive self-
improvement (RSI) frameworks (taxonomy adapted from RSIGym [26]). Checkmarks (✓), crosses
(✗), and ✓ mark full presence, absence, or partial support; † marks baselines evaluated here. Scalabil-
ity pairs adaptation cost (𝑇 rounds, 𝑄 tasks, 𝑀 or 𝐾 candidates) with active context/archive growth
in 𝑇 (§4.3, Appendix B.5).

Framework / Environment                 Optimization Targets           Closed-Loop Features        Scalability                System Design & Update
                                                                                                                              Mechanism
                                 Weight Harness Text      Regret Annealed Non-Regr.
                                 Updates & Skills Memory Ranking Budget     Gate    (Work / Depth; 𝑇 -Ctx.)
Reflexion / ExpeL / AWM            ✗        ✗       ✓       ✗       ✗        ✗      𝑂 (𝑇𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (𝑇 ) Episodic verbal buffers, insight
[38, 59, 43]                                                                        mem.                         extraction, & workflow memory
Voyager / MemGPT / WikiSkill       ✗        ✓       ✓       ✗       ✗        ✗      𝑂 (𝑇𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (𝑇 ) Skill libraries & append-only
[42, 31, 40]                                                                        lib.                         wikis; skill edits gated on
                                                                                                                 validation score
Dynamic Cheatsheet / ACE /         ✗        ✗       ✓       ✗       ✗        ✗      𝑂 (𝑇𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (𝑇 ) Test-time cheatsheets,
ReasoningBank [39, 56, 30]                                                          ctx.                         incremental context updates, &
                                                                                                                 trace memory
DSPy / TextGrad / EvoPrompt        ✗        ✗       ✓       ✗       ✗        ✗      𝑂 (𝑇 𝐾𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (1) Scalar-objective, textual-gradient,
[18, 53, 11]                                                                        ctx.                         or evolutionary prompt search
TextReg [10]                       ✗        ✗       ✓       ✗       ✗        ✗      𝑂 (𝑇𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (𝑇 ) Regularized text updates filtering
                                                                                    bank                         low-recurrence patches & length
                                                                                                                 (requires GT)
GEPA †f [1]                        ✗        ✗       ✓       ✗       ✗        ✗      𝑂 (𝑇 𝐾𝑄 ) / 𝑂 (𝑇𝑄 ) ;        Reflective prompt evolution with
                                                                                    𝑂 (𝑇 𝐾𝑄 ) front.             per-instance Pareto archive (no
                                                                                                                 [iff])
Hermes+ (PAST-Bench) [50]  †       ✗        ✓       ✓       ✗       ✗        ✗      𝑂 (𝑇𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (𝑇 ) Cross-session personal-agent
                                                                                    mem.                         memory & skill persistence
MemToolAgent                       ✗        ✓       ✓       ✗       ✗        ✗      𝑂 (𝑇𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (𝑇 ) Continual skill & tool-memory
(EvoHarnessBench) [17]†                                                             skills                       accumulation across evolving
                                                                                                                 stages
MLGym / PostTrainBench   a         ✓        ✗       ✗       ✗       ✗        ✗      GPU train; 𝑂 (𝑇 )            Containerized ML workspaces &
[29, 34]                                                                                                         autonomous post-training
Absolute Zero / R-Zero / Agent0d   ✓        ✗       ✗       ✓       ✗        ✗      RL grads; 𝑂 (𝑇 )             Zero-data RL self-play via
[60, 13, 46]                                                                                                     code-executor or majority-vote
                                                                                                                 rewards
Context Language Models (CLM)      ✓        ✗       ✓       ✗       ✗        ✗      RL grads; 𝑂 (1) ctx.         RL-trained intra-episode
[36]                                                                                                             context-file editing with
                                                                                                                 efficiency gating
ADAS / AFlow / DGMe [12, 55, 58]   ✗        ✓       ✗       ✗       ✗        ✗      𝑂 (𝑇 𝐾𝑄 ) / 𝑂 (𝑇𝑄 ) GT;      Archive / MCTS agent-code
                                                                                    𝑂 (𝑇 )                       evolution scored on validation
                                                                                                                 ground truth
AutoHarnessb / Self-Harness        ✗        ✓       ✗       ✗       ✗        ✓      𝑂 (𝑇 𝐾𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (𝑇 ) Code-harness synthesis;
[22, 57]                                                                            tests                        regression-test gating in
                                                                                                                 Self-Harness
                †
Meta-Harness [20]                  ✗        ✓       ✓       ✗       ✗        ✗      𝑂 (𝑇 𝐾𝑄 ) / 𝑂 (𝑇𝑄 ) ;        Agentic search over harness code
                                                                                    𝑂 (𝑇𝑄 𝐻 ) log                & memory using prior traces
RSIBench-Data / RSIGymc [25, 26]   ✓        ✓       ✗       ✗       ✗        ✗      Shared-$ budget              Everything-as-a-Service (EaaS)
                                                                                                                 under a shared dollar budget
RRSI† [45]                         ✗        ✓       ✓       ✗       ✓        ✗      𝑂 (𝑇𝑄 ) / 𝑂 (𝑇𝑄 ) ; 𝑂 (1) Annealed edit budget, critic &
                                                                                    ctx.                         pruner, score-band gate (within
                                                                                                                 𝛿band of the best score)
Harness2 [49]                      ✗        ✓       ✓       ✗       ✗        ✗      𝑂 ( 𝐾𝑄 ) probe; 𝑂 ( 𝑄 ) lib. Per-task online
                                                                                                                 Propose–Probe–Compose from
                                                                                                                 𝑊0 + continual improver library
GUARD (Ours)g                      ✗        ✓       ✓       ✓       ✗        ✓      𝑂 (𝑇 𝑀𝑄 ) / 𝑂 (𝑇𝑄 ) ;        Non-parametric regret-guided
                                                                                    𝑂 (1) ctx.                   RSI: Δhurt,𝑡 + Δgap,𝑡 priority,
                                                                                                                 [iff] guards, 𝑚+/𝑚 − pool,
                                                                                                                 Soft-HURT gate
a Optimizes model weights/hyperparameters under fixed agent code. b Synthesizes action-blocking code harnesses around frozen weights; Self-Harness [57]

gates on regression tests. c Exposes training, rollout, evaluation, and sandboxes under a shared budget. d Also Self-Challenging Agents [62]; curriculum RL
targets solver uncertainty or code-verified tasks instead of per-criterion Δhurt across playbooks. e Mutates Python agent workflows or coding-agent repositories
(SWE-bench/Polyglot in DGM) against ground-truth validation scores. f GEPA maintains an instance-Pareto archive without an incumbent non-regression
promotion gate. g GUARD updates zero model weights (though its abstract interface accommodates adapter/data engines); every reported run uses reference-free
checklist self-review, paired criterion regret ranking Δhurt,𝑡 + Δgap,𝑡 , fixed un-annealed budgets, and Soft-HURT gating.



single-trajectory sessions without a validation split), GEPA [1] evolves instructions via 𝐾 = 2 reflective
candidates with per-episode Pareto tracking, and Meta-Harness [20] proposes 𝐾 = 2 candidate
rewrites of both files from accumulated trajectories and keeps the higher self-scored state. To confirm
that GUARD’s gains on PAST-Bench do not rely on a stronger teacher optimizer (claude-opus-5-5
distilling for a gemini-3.8-flash solver), we also executed two complete 12-family, six-arm model-
identical suites in which solver, distiller, critic, and grader all use the exact same model: (1) under


                                                                                                                                                            24
                          GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



pure claude-opus-5-5, GUARD ( 𝑀 =2 prior-free) ranks first on overall Task (0.870 vs. 0.866 RRSI,
0.861 Hermes+, 0.861 Meta-Harness, 0.858 GEPA, and 0.347 𝑊0 ; +0.523 lift over 𝑊0 ), Recall
(0.871), and Evolve (0.458 vs. 0.431–0.454), and achieves the sole lowest memory pollution among all
persistent arms (0.167 vs. 0.208 on Hermes+/GEPA and 0.250 on RRSI/Meta-Harness; 0.000
procedural pollution); and (2) under pure gemini-3.8-flash, GUARD lifts Task from 0.371 (𝑊0 ) to
0.852 (with Mechanism 0.840 vs. 0.829–0.835 on Meta-Harness/GEPA/RRSI), ties for the lowest
memory pollution (0.167 vs. 0.194 on RRSI; 0.000 procedural pollution), and leads multi-session
latent rule induction (PC03: 0.748 vs. 0.653 RRSI, 0.645 Meta-Harness, and 0.510 GEPA; +9.5
to +23.8pp). On hosted EvoHarnessBench and Drift Gauntlet (both under single-model
Gemini 4 for every role), RRSI performs single-candidate recursive self-critic diagnosis (Failure
Mode Diagnosis) and rewrites the harness at each stage or continual block without paired priority
ranking or Soft-HURT gating, while GEPA ( 𝐾 = 2, 4,200-char prompt cap on Drift Gauntlet) and
Meta-Harness ( 𝐾 = 2) evaluate candidates on each stage/block’s visible adaptation tasks.

Table B.2 | Per-arm adaptation configuration across the unified six-arm suite. All evolving arms
share identical solver and optimizer/reviewer models within each benchmark (§5). Final hosted chars
report the Stage-v3 playbook/memory length on hosted EvoHarnessBench.

Arm                     Cands./Rd. Adapt. Rollouts        Selection & Gate Rule         Adaptation Feedback       Hosted Chars
                                                                                        Signal
No-Evolve (𝑊0 )              0       0                    Static base harness       None (zero-shot ReAct /                 0
                                                                                    base harness)
Hermes+ /                    1       1× online           Unconditional              Agent-initiated memory               6,989
MemToolAgent                                             append/edit                & skill writes
RRSI [45]                    1       1× online / stage   Unconditional rewrite (no Self-critic Failure                  10,013
                                                         val. split)                Mode Diagnosis +
                                                                                    pruner
GEPA [1]                   𝐾 =2     2× (exec.) / 1×      Per-instance Pareto        Reflective trace critique            5,123
                                    (critic)             frontier argmax            on non-dominated tasks
Meta-Harness [20]          𝐾 =2     2× (exec.) / 1×      Best self-scored candidate Proposer–judge search                4,538
                                    (critic)             (ungated)                  over raw trace archive
GUARD (Ours)               𝑴 =2     2× (exec.) / 1×       arg max 𝑨ˆ𝒎 +                 2-layer checklist               2,315
                                    (critic)              Soft-HURT gate                self-review (exec. or
                                                                                        critic), Δhurt + Δgap ,
                                                                                        pinning, 𝑚+/𝑚 − pool



Table B.3 | PAST-Bench procedural SOP sub-table across the three multi-step procedural families
(PC01, PC03, PC04; Figure 3(a)). Bold marks the best persistent arm per column.

                  Arm                      Proc. Task    Proc. Mech.       Proc. Upd.         Proc. Poll.↓
                  No-Evolve (𝑊0 )            0.427           0.443              0.214            0.000
                  Hermes+                    0.808           0.780              0.529            0.000
                  RRSI [45]                  0.714           0.508              0.841            1.000
                  GEPA [1]                   0.815           0.761              0.464            0.000
                  Meta-Harness [20]          0.677           0.516              0.824            1.000
                  GUARD (Ours)               0.830           0.900              0.901            0.000



B.3. Reproducibility, Hyperparameters, and Prompt Templates

Model identifiers, decoding parameters, and budgets. Hosted EvoHarnessBench (8-step
rollout cap, 𝐵𝑊 = 2,600 characters), Drift Gauntlet ( 𝐵𝑊 = 3,800 characters per observable
interface signature), and the controlled dual-axis ITSM Propose-stage ablation (25-turn cap, 𝐵𝑊 =
4,201 characters, 32,768 solver and 65,536 distiller/reviewer output tokens; Table C.8) all use our

                                                                                                                           25
                            GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Table B.4 | Paired per-family differences on PAST-Bench, GUARD minus each persistent baseline
(12 families; better/tied/worse counts; mean differences computed from unrounded per-family
scores before rounding to three decimals). GUARD achieves positive mean gains on Mech., Upd.,
and W.Prec. against every baseline with zero W.Prec. or Poll. family losses; exact two-sided sign
tests reach unadjusted 𝑝 < 0.05 on Mech. ( 𝑝 = 0.016) and W.Prec. ( 𝑝 = 0.031) vs. RRSI, with none
surviving Holm correction across all 18 comparisons.

  Comparison                  Task               Mech.               Upd.              W.Prec.           Poll.↓
  vs. Hermes+            +0.002 (4/5/3)     +0.037 (5/5/2)     +0.133 (6/5/1)     +0.052 (1/11/0)   +0.000 (0/12/0)
  vs. RRSI               +0.045 (6/5/1)     +0.153 (7/5/0)     +0.023 (6/5/1)     +0.339 (6/6/0)    −0.333 (4/8/0)
  vs. GEPA               −0.004 (1/6/5)     +0.041 (4/6/2)     +0.148 (4/6/2)     +0.057 (3/9/0)    +0.000 (0/12/0)
  vs. Meta-Harness       +0.042 (5/5/2)     +0.139 (6/5/1)     +0.021 (5/5/2)     +0.297 (5/7/0)    −0.333 (4/8/0)



primary single-model Gemini 4 configuration for every role. To evaluate GUARD as a drop-in stabilizer
for teacher–student knowledge-distillation harnesses (§5), PAST-Bench, the five-domain local
EvoHarnessBench gym (15-turn cap), and the two professional suites pair a gemini-3.8-flash
student solver with claude-opus-5-5 on Vertex AI as reviewer, distiller, and ContrastEvolve model
(2,048–4,096 output tokens for pre-execution checklist derivation, review, and ContrastEvolve; 4,096–
8,192 for distillation and repair). No temperature reaches the paired teacher–student endpoints
or the hosted EvoHarnessBench relay, whereas the Drift Gauntlet runner forwards explicit
temperatures to Gemini 4 (solver rollouts 0.2; pre-execution checklist derivation and Layer-2 grading
0.0; GUARD distiller candidates 0.65, with 0.8–0.9 on empty or duplicate retries; in-round [iff]
repair 0.25; ContrastEvolve 0.2; baseline proposers 0.2–0.5). 𝐵𝑊 is 2,500 characters in the local gym,
2,400 per skill body (1,900 per memory entry) on PAST-Bench, and 4,200 characters of playbook
body excluding the Output Contract (5,600 after an [iff] repair) in the professional suites.
Boxes B.1–B.2 summarize the remaining prompt templates (complementing 𝑠0 and ContrastEvolve
output in Boxes B.3–B.4); we plan to release reference harness code, pre-execution checklist self-
reviewers, and prompt templates, subject to approval.

  Box B.1: Pre-execution checklist derivation, Layer-2 semantic grader, and PAST-Bench critic templates

  (a) Pre-execution atomic checklist derivation (hosted EvoHarnessBench, Drift Gauntlet, and professional
  suites; cached once before execution from public inputs only):
  You are a deterministic rubric architect. Given ONLY the user prompt, visible tool declarations, and public schema
  (no trajectories or verifiers), decompose the request into concrete atomic binary sub-requirements (req_1, req_2,
  . . . ) covering clean execution, valid schema identifiers, idempotent mutations, and explicit prompt constraints.
  Return JSON [{"id": "req_k", "desc": "..."}].
  (b) Layer-2 per-criterion semantic self-reviewer (an unparseable verdict counts as failed or falls back to
  deterministic trace checks):
  You are a strict, reference-free Self-Reviewer with no access to hidden verifiers. Using ONLY user_prompt,
  schema_summary, tool_trace / sandbox row deltas, and final_response, grade each pre-registered
  criterion in frozen_sub_requirements. Reply strictly with JSON {"passed": true|false, "why":
  "<evidence from trace and output>"}.
  (c) PAST-Bench four-criterion critic (one joint pass over the incumbent and 𝑀 = 2 candidates):
  Score the incumbent and each candidate memory/skill state on [0, 100] across four criteria: (1) grounding in
  session history without hallucinated preferences, (2) exact format/SOP step fidelity, (3) explicit scope/recipient
  [iff] boundaries avoiding episodic pollution, and (4) complete replacement of superseded rules. Return
  per-family strict and continuous scores plus helped/hurt indicators.




                                                                                                                       26
                            GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



  Box B.2: Distill request wrapper and ContrastEvolve meta-prompt

  (a) Distill( 𝑠𝑡,𝑚 , B𝑡,𝑔 , 𝑊𝑡 −1,𝑔 ) request wrapper (≤ 𝐵𝑊 chars, active ledger window 𝐿max ):
  ### DISTILLER STRATEGY PROMPT: <𝑠𝑡,𝑚 > | ### INCUMBENT PLAYBOOK: <𝑊𝑡 −1,𝑔 >
  ### REGRET & CONTRAST BUNDLE:                        (1)    wrap_in_iff_guard           (Δhurt,𝑡 >          0),
  (2) add_method_and_check (Δhurt,𝑡 = 0, Δgap,𝑡 > 0), (3) pin_mastered (Priority𝑡 = 0, pinned in-
  variants), (4) grounded ( 𝜏+ , 𝜏 − ) trace contrasts, and (5) active deduplicated rejection_ledger entries (do
  not re-emit verbatim).
  (b) ContrastEvolve meta-prompt (all task/episode IDs scrubbed to <TASK_ID>):
  Given the strategy prompt, playbook excerpt, and scrubbed metrics ( 𝑅 𝑚 , |Q𝑚   + | , |Q − |) of the BEST candidate
                                                                                          𝑚
  (𝑚 ) and WORST candidate (𝑚 ) in round 𝑡, extract causal learnings explaining why 𝑚+ outperformed
     +                            −

  𝑚 − and rewrite both prompts into {"learnings": [...], "updated_best_prompt": "...",
  "updated_worst_prompt": "..."} so candidate 1 amplifies 𝑚+ ’s scoped structure while preserving
  pinned rules and candidate 2 repairs 𝑚 − ’s over-broad triggers into strict [iff <precondition>] guards.



B.4. Shared Seed Prompt Example

In Round 1, every candidate in the pool receives the same strategy prompt 𝑠0 (SHARED_SEED_PROMPT,
Eq. (6)), shown in Box B.3. 𝑠0 is written once, before any task is seen, and names no benchmark,
domain, tool, or task; in its wording, the champion is the incumbent playbook 𝑊𝑡 −1 . We reproduce
the prompts and the evolver output exactly, setting Markdown code spans in typewriter type and
Markdown lists as lists.

  Box B.3: Shared seed prompt 𝑠0

  Diagnose the champion’s dominant behavioral failure mode from its execution traces and failure report before
  designing anything. Then propose exactly ONE harness mechanism (prefer a skill: a SKILL.md workflow plus at
  most one small script) that directly removes that failure mode. Keep the mechanism narrow and guarded with
  explicit [iff <precondition>] scope so it cannot fire on tasks the champion already solves. Validate it on a
  small fix slice plus a guard slice before emitting it.



One evolution step. Box B.4 shows the output of the contrastive evolver of §4.3 after the first round
of one of our runs ( 𝑀 = 2). In that run, each candidate is generated by a separate distiller call in
which 𝑠0 fills the strategy-prompt field, while the incumbent playbook, the regret bundle, and the
rest of the request are shared; the two Round-1 requests were therefore byte-identical (the runner
asserts this), and the two candidates differed only through sampling. Under execution scoring on
the round’s four source tasks, the incumbent averaged 𝑆¯ = 75.00 points. Candidate 𝑚1 averaged
𝑆¯1 = 93.75 (𝑆¯1strict = 84.375) with one helped and no hurt tasks (pool reward 𝑅1 = (84.375 + 14 ·
93.75) − 3.5(0) + 1.5(1) = 109.31, Eq. (8)), and candidate 𝑚2 averaged 𝑆¯2 = 68.75 (𝑆¯2strict = 46.875)
with one helped and three hurt tasks (𝑅2 = (46.875 + 14 · 68.75) − 3.5(3) + 1.5(1) = 55.06). The
gate promoted 𝑚1 under Soft-HURT with zero hurt tasks (net gain 18.75 points), and the evolver
contrasted 𝑚+ = 𝑚1 with 𝑚 − = 𝑚2 . Its two rewritten prompts became the candidate strategy prompts
of Round 2. Both keep the structure of 𝑠0 (diagnose, propose one mechanism, validate on a fix slice
and a guard slice): 𝑠2+ keeps the opening instruction of 𝑠0 verbatim and adds the scoping and content
rules that separated 𝑚1 from 𝑚2 , while 𝑠2− narrows the edit to the single most frequently failing tool
call and lists what to stop doing.




                                                                                                                    27
                           GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Box B.4: Contrastive evolver output after Round 1

learnings:
 • Trigger scope decides the outcome. The winner attached every rule to a concrete tool call or a literal request
   phrase, such as ‘calling create_new_hr_case’ or ‘creating it if necessary’. The loser opened with a broad
   ‘request names people, groups, services. . . ’ trigger and an unconditional ‘[always, at final response]’ rule.
   Those fire on nearly every task and hurt tasks the champion already solved.
 • Unconditional end-of-task rules that tell the agent to take more actions are dangerous. ‘If a required write is still
   pending, perform it before replying’ can cause spurious or duplicate writes. Final-response guidance should
   only interpret results, never trigger new actions.
 • Precision in field formats matters. The winner said ‘numeric service id, not the name’ and ‘leave the default
   unless the request states a status’. The loser said ‘resolved service id’ and invented a draft-or-work_in_progress
   rule with extra synonyms. Vague wording leaves the agent guessing, and invented defaults override correct
   behavior.
 • Complete the data chain each rule needs. The winner told the agent to resolve each matched profile to a user’s
   first and last name before writing, because the write field needs a name. The loser listed the matches but never
   said how to get the field value.
 • Order conditional lookups explicitly: look up the service first, and fetch topic details only if it is not found.
   Ambiguous order invites wasted or duplicate calls.
 • Error-recovery wording should be narrow (‘fix only the named field’s format and retry’), not generic.
 • Notification rules should name the payload (affected case numbers and outcome) and require that the send call
   actually succeeded.

updated_best_prompt (𝑠2+ , candidate 1 in Round 2):
Diagnose the champion’s dominant behavioral failure mode from its execution traces and failure report before
designing anything. Then propose exactly ONE harness mechanism (prefer a skill: a SKILL.md workflow plus at
most one small script) that directly removes that failure mode.
Scope rules:
– Gate every rule with an explicit [iff <precondition>].
– Each precondition must be either a specific tool call about to be made or a literal phrase in the request.
– Never use broad triggers like ‘request mentions entities’.
– Never write [always] rules.
– Put grounding steps inside the write-tool trigger they serve.
Content rules:
– For every field the failure touches, state the exact expected format (for example, display name vs numeric id)
  and where to obtain that value.
– Do not invent defaults. Say ‘leave the default unless the request states otherwise’.
– Spell out complete data chains:
  – lookup, then resolve to the exact value the write field needs;
  – one write per item;
  – never stop early.
– Order conditional calls explicitly: check existence first, and fetch prerequisites only if the item is missing. Never
  create duplicates.
– Keep error recovery narrow: fix only the field named in the error, then retry.
– Success-interpretation rules must only define what counts as success or failure. They must never instruct the
  agent to take new actions at the end of a task.
– For notifications, name the payload and require that the send call actually succeeded before the agent claims it.
Validate on a small fix slice plus a guard slice of tasks the champion already solves. If any guard task changes
behavior, narrow the trigger until it doesn’t, then emit.
updated_worst_prompt (𝑠2− , candidate 2 in Round 2):
Do not write a broad playbook. Diagnose the champion’s single most frequent failing tool call from its traces:
the write call whose arguments most often fail or are wrong. Build ONE mechanism that fixes only that call: a
SKILL.md plus at most one small validation script that checks the call’s arguments before submission.
Requirements:



                                                                                                                       28
                                    GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



  – The skill fires only [iff about to call <that exact tool>]. No global grounding rule, no
    [always] rule, and no final-response rule that triggers extra actions or ‘pending’ writes.
  – For each argument of that tool, list:
     – the exact format (display name vs numeric id, casing, enum values);
     – the exact lookup tool and returned field that supplies it.
  – If an argument requires a value derived from another record (for example, a person’s name from a profile),
    state the resolution step explicitly.
  – Do not invent defaults or synonym mappings. Preserve the tool’s default unless the request explicitly specifies
    a value.
  – On a validation error, change only the named field and retry.
  Stop doing:
  – vague phrases like ‘resolved id’;
  – unordered lookup lists;
  – catch-all summaries.
  Validate on a fix slice where that tool failed, plus a guard slice of solved tasks. Emit only if the guard slice is
  unchanged.



B.5. Time and Space Complexity Analysis

This subsection derives the asymptotic time and space complexity of GUARD across adaptation and
deployment, comparing it against the unified baseline suite (No-Evolve 𝑊0 , Hermes+ / Mem-
ToolAgent, RRSI, GEPA, and Meta-Harness; Table B.5). Let |G| be the number of independent
             Í
groups, 𝑄 = 𝑔 ∈ G |Q𝑔 | the total source tasks across groups, 𝑇 ≤ 𝑇max the adaptation rounds, 𝑀 ≥ 2 the
candidate pool size ( 𝐾 for multi-candidate baselines, with 𝑀 = 𝐾 = 2 in matched runs), 𝐶 = max𝑞 |C( 𝑞)|
the pre-execution checklist size (4–8 predicates, so 𝐶 = 𝑂 (1)), 𝐻 the per-task rollout step horizon, 𝐵𝑊
the bounded playbook size (2.3k–4.2k characters, 𝐵𝑊 = 𝑂 (1) in 𝑇 ), 𝐿max the bounded active rejection-
ledger read-back window (≤ 12–40 entries per group, 𝐿max = 𝑂 (1) in 𝑇 ), and 𝐵 B the regret-bundle
payload size passed to Distill (our runners cap rendered ( 𝜏+ , 𝜏− ) contrasts to ≤ 6 pairs and clip failure
rationales to a fixed prompt budget so 𝐵 B = 𝑂 (1) in 𝑇 ; without capping, 𝐵 B = 𝑂 (|Q𝑔 |( 𝐶 + 𝐻 )) under
execution scoring, and critic scoring grows as 𝑂 ( 𝑡 |Q𝑔 | 𝐻 ) if accumulated trajectories are unwindowed).

Table B.5 | Asymptotic adaptation, proposer-prefill, and deployment complexity across the
unified six-arm suite. Here 𝑇 is adaptation rounds, 𝑄 source tasks (|G| groups), 𝑀 (or 𝐾 ) candidates
per round ( 𝑀 =𝐾 =2 in matched runs), 𝐻 rollout step horizon, and 𝐵𝑊 , 𝐿max , 𝐵 B = 𝑂 (1) in 𝑇 the
bounded playbook, active ledger-window, and capped regret-bundle sizes.

Method                          Adaptation Rollouts Sequential Rollout           Proposer Prefill Context          Test-Time Rollouts &
                                (Total)             Depth                        (Round 𝑡 )                        Active Context
No-Evolve (𝑊0 )                 0                       0                        —                                 1× rollout; 𝑂 (1) ctx.
Hermes+ /                       𝑂 (𝑇𝑄 )                 𝑂 (𝑇𝑄 )                  𝑂 ( 𝑡 ) accumulated mem./skills   1× rollout; 𝑂 (𝑇 ) ctx.
MemToolAgent
RRSI ( 𝑀 =1)                    𝑂 (𝑇𝑄 )                 𝑂 (𝑇𝑄 )                  𝑂 ( 𝐵𝑊 ) = 𝑂 (1)                  1× rollout; 𝑂 ( 𝐵𝑊 ) = 𝑂 (1)
                                                                                                                   ctx.
GEPA ( 𝐾 cands.)                𝑂 (𝑇 𝐾𝑄 )               𝑂 (𝑇𝑄 )                  𝑂 ( 𝐵𝑊 ) + 𝑂 ( 𝑡𝐾𝑄 ) Pareto       1× rollout; 𝑂 ( 𝐵𝑊 ) = 𝑂 (1)
                                                                                                                   ctx.
Meta-Harness ( 𝐾 cands.) 𝑂 (𝑇 𝐾𝑄 )                      𝑂 (𝑇𝑄 )                  𝑂 ( 𝑡𝑄 𝐻 ) raw trace archive      1× rollout; 𝑂 ( 𝐵𝑊 ) = 𝑂 (1)
                                                                                                                   ctx.
GUARD (Execution scoring) 𝑶 (𝑻 𝑴𝑸 ) ( 𝑀 =𝐾 =2)          𝑶 (𝑻𝑸 ) ( 𝑀 -way par.)   𝑶 ( 𝑩𝑾 + 𝑳max + 𝑩 B ) = 𝑶 (1)     1× rollout;
                                                                                                                   𝑶 ( 𝑩𝑾 ) = 𝑶 (1) ctx.
GUARD (Critic scoring)          𝑶 (𝑻𝑸 ) (1× online)     𝑶 (𝑻𝑸 )                  𝑶 ( 𝑩𝑾 + 𝑳max + 𝑩 B ) ★           1× rollout;
                                                                                                                   𝑶 ( 𝑩𝑾 ) = 𝑶 (1) ctx.
          ★
              𝑂 (1) in 𝑇 when the episode window is capped; 𝑂 ( 𝑡 | Q 𝑔 | 𝐻 ) when critic scoring inspects all unwindowed episodes.




                                                                                                                                             29
                           GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Stage-by-stage adaptation time complexity. Decomposing Algorithm 1 across its stages isolates
LLM rollout calls from local CPU bookkeeping:

1. Pre-execution checklist derivation (§4.1): Deriving the fixed atomic checklist C( 𝑞) requires a single
   pre-execution model pass per source task once at 𝑡 = 0 (𝑂 ( 𝑄 ) single-pass calls total; benchmark
   field stripping in §5 is 𝑂 ( 𝑄 ) local CPU work), cached unchanged across all 𝑇 rounds and 𝑀 parallel
   candidates.
2. Solver rollouts (§4.3): Multi-turn environment rollouts dominate wall-clock adaptation cost. Under
   execution scoring on a fixed task set Q𝑔 (Theorem 1), GUARD executes one baseline pass under
   𝑊0 plus 𝑀 candidate passes per round, reusing recorded incumbent scores without re-running
   incumbents (plus at most 𝕀rep ∈ {0, 1} conditional re-score when in-round [iff] repair fires on
   1 ≤ |Q𝑚−★ | ≤ ℎrep , which adds at most one extra 𝑄 -task sweep in that round, i.e., worst-case per-
   round rollout depth 2𝑄 ), totaling (1 + 𝑇 ( 𝑀 + 𝕀rep )) 𝑄 = 𝑂 (𝑇 𝑀𝑄 ) rollouts (𝑂 (𝑇 𝑀𝑄 𝐻 ) environment
   steps). Because the 𝑀 candidates within round 𝑡 depend only on (𝑊𝑡 −1,𝑔 , B𝑡,𝑔 , P𝑡,𝑔 ), they execute
   in parallel across workers and across the |G| groups, yielding 𝑂 (𝑇𝑄 ) sequential rollout depth.
   This matches single-candidate RRSI/Hermes+ in asymptotic wall-clock depth and matches
   𝐾 -candidate GEPA/Meta-Harness (𝑂 (𝑇 𝐾𝑄 )) in total work at 𝑀 = 𝐾 = 2. (On stage-expanded
   continual suites such as hosted EvoHarnessBench, where stage 𝑡 adds 𝑞 tasks under drifted
   tools and re-scores the incumbent and 𝑀 candidates on the cumulative 𝑡𝑞 tasks, total rollouts
   scale as 𝑇𝑡=1 ( 𝑀 + 1) 𝑡𝑞 = 𝑂 (𝑇 2 𝑀𝑞) with 𝑂 (𝑇 2 𝑞) sequential depth.) Under critic scoring on stateful
               Í
   cross-session benchmarks (PAST-Bench), GUARD executes 𝑂 (𝑇 𝑄 ) (1×) online episode rollouts,
   adding zero environment rollouts over Hermes+, RRSI, or Meta-Harness.
3. Two-layer self-review (§4.1): Layer 1 grades execution-verifiable predicates deterministically in
   the local sandbox (𝑂 ( 𝐻 ) CPU per rollout, zero model calls). Layer 2 grades semantic predicates
   one at a time in 𝑂 (𝐶 ) localized single-pass judgments per rollout, adding 𝑂 (𝑇 𝑀𝑄𝐶 ) unbatched
   single-pass calls under execution scoring (𝑂 (𝑇 𝑄𝐶 ) under critic scoring, with 𝐶 = 𝑂 (1)) without
   multi-turn tool interaction.
4. Three closed-loop stages (Analyze, Propose, Gate): In Analyze (§4.2), computing obey( 𝑐; 𝑊 ),
   Δhurt,𝑡 ( 𝑐), and Δgap,𝑡 ( 𝑐) and sorting 𝑄𝐶 criteria by (𝕀[ Δhurt,𝑡 > 0] , Priority𝑡 ( 𝑐) , Δhurt,𝑡 ( 𝑐)) takes
   𝑂 ( 𝑄𝐶 log( 𝑄𝐶 )) pure CPU time, and extracting same-task ( 𝜏+ , 𝜏 − ) contrasts takes 𝑂 ( 𝑄𝑀 ) CPU time
   (zero LLM calls). In Propose (§4.3), compiling 𝑀 candidates via Distill and evolving ( 𝑠𝑡++1 , 𝑠𝑡−+1 )
   via ContrastEvolve costs 𝑀 + 1 single-pass distiller calls per group and round (𝑂 (𝑇 |G| 𝑀 ) total),
   while within-group standardized fitness normalization costs 𝑂 (𝑇 |G| 𝑀 ) CPU time; because each dis-
   tiller call reads bounded (𝑊𝑡 −1,𝑔 , B𝑡,𝑔 ) and at most 𝐿max active ledger entries, cumulative proposer
   prefill tokens over 𝑇 rounds grow linearly in 𝑇 as 𝑂 (𝑇 |G|( 𝐵𝑊 + 𝐿max + 𝐵 B )), whereas raw-trace
   archive search (Meta-Harness) grows per-round trace prefill as 𝑂 ( 𝑡𝑄 𝐻 ) and cumulative prefill
   quadratically as 𝑇𝑡=1 𝑂 ( 𝑡𝑄 𝐻 ) = 𝑂 (𝑇 2 𝑄 𝐻 ). In Gate (§4.4), evaluating Eq. (12) and updating L 𝑔
                       Í
   takes 𝑂 ( 𝑄 ) CPU arithmetic (zero LLM calls unless conditional [iff] repair triggers).


Deployment (test-time) complexity and empirical runtime. At deployment, P𝑡,𝑔 , the two-layer
self-reviewer, and L 𝑔 are discarded: each held-out task 𝑞test runs a single (1×) rollout conditioned on
𝑊𝑇,𝑔 , incurring zero Best-of- 𝑀 sampling or reviewer calls and 𝑂 ( 𝐵𝑊 ) = 𝑂 (1) prompt-prefix overhead
independent of 𝑇 . Empirically, compact [iff]-guarded rules shorten test-time trajectories instead
of slowing them down: on hosted EvoHarnessBench under unified Gemini 4 (43 test tasks;
Table 2), GUARD’s final playbook (2,315 characters vs. 4,538 in Meta-Harness, 5,123 in GEPA,
6,989 in MemToolAgent, and 10,013 in RRSI), combined with two-layer gating (§6.4), reaches
0/43 eight-step budget exhaustions (vs. 6–10/43 on baselines), cutting inference tokens per task to
59,651 (−54.5% vs. 𝑊0 ’s 131,032, and −24.2% to −30.0% below evolving baselines) and keeping
43-task test evaluation wall-clock time (167.6 min, 233.8s/task) within 6% of 𝑊0 (158.8 min) and


                                                                                                                30
                          GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



2.6× faster than RRSI (439.4 min).


Space and active-context complexity. Memory scales along three distinct tiers: (i) active de-
ployment prompt context is 𝑂 ( 𝐵𝑊 ) = 𝑂 (1) in 𝑇 (and progressive wiki_read loads only referenced
sections on multi-file suites), avoiding the 𝑂 (𝑇 ) prompt growth and 0.500 memory pollution of
uncompacted buffers; (ii) active proposer prefill context is 𝑂 ( 𝐵𝑊 + 𝐿max + 𝐵 B ) (𝑂 (1) in 𝑇 under capped
contrasts/rationales, vs. 𝑂 (|Q𝑔 |( 𝐶 + 𝐻 )) uncapped), avoiding both the 𝑂 (𝑇𝑄 𝐻 ) raw-trace archive of
Meta-Harness and the 𝑂 (𝑇 𝐾𝑄 ) instance-Pareto score matrix of GEPA; and (iii) host working RAM
and disk hold 𝑂 ( 𝑄𝐶 ) cached pre-execution predicates plus 𝑂 (|G| 𝑀 𝐵𝑊 ) active pool strings in RAM,
while the deduplicated on-disk rejection log is windowed to 𝐿max = 𝑂 (1) active entries whenever read
back into model context.


C. Additional Experiments
This appendix evaluates GUARD across two public rubric-dense professional suites (PRBench-Legal
& Harvey LAB [2] and Fin-Rate & Ledger [16, 27]; §C.2), reports the complete 24-row per-
stream continual breakdown and per-group learning dynamics on Drift Gauntlet [5] (§C.3),
and concludes with the five-domain EvoHarnessBench breakdown, matched Analyze/Gate
leave-one-out ablation, and nine-row calibration audit (§C.4).


C.1. Setup and Active Mechanisms

Scoring, splits, and models. On the two rubric-dense professional suites, a judge grades each
                                             Í
trajectory 𝜏 on a weighted rubric { 𝑐 𝑗 } ( 𝑗 𝑤 𝑗 = 100, score 𝑣 𝑗 ∈ [0, 1], critical flag 𝜅 𝑗 ∈ {0, 1}), giving
                           Í
Uncapped Score 𝑉 ( 𝜏) = 𝑗 𝑤 𝑗 𝑣 𝑗 and Official Capped Score (capped at 30 if any critical criterion fails).
Both suites evolve over three adaptation rounds (R1–R3 from baseline R0 = 𝑊0 ) on 24 TRAIN tasks and
evaluate post-hoc on 16 frozen DEV tasks ( 𝑁rep = 2 single-rollout trials/task under the frozen round
harness, with zero test-time candidate pooling or self-review), with all distillation, in-round [iff]
repair, and Soft-HURT gating (𝛿noise = 15) operating strictly reference-free on TRAIN self-reviews in
hermetic workspaces with progressive wiki_read. PRBench-Legal & Harvey LAB [2] is a public
benchmark spanning statutory/contractual verification, redline reconciliation, compliance triage,
and financial-legal covenants across Legal and Finance (1 Finance and 15 Legal DEV tasks);
Fin-Rate & Ledger pairs public SEC 10-K financial analytics QA from Fin-RATE [16] (fin_rate)
with corporate annual-report KPI extraction from LEDGER [27] (ledger), stratified across Finance,
Legal, HR, and StratOps (3.125-point Official steps) under a unified 100-point weighted verification
rubric kept sealed from all adaptation loops. Across both professional suites and the five-domain
Analyze/Gate ablation, gemini-3.8-flash serves as agent and claude-opus-5-5 (Vertex AI)
serves as distiller, self-reviewer, critic, and rubric judge, with strict within-suite model parity across all
arms (Tables C.1–C.2). Paired 𝑊0 vs. 𝑊final comparisons on the professional suites use exact two-sided
sign-flip permutation tests, task-level bootstrap confidence intervals, and pooled within-task replicate
standard deviation 𝜎𝑤 .


C.2. Public Professional Suites (PRBench-Legal and Fin-Rate & Ledger)

Table C.3 and Figure C.1 show two main results under TRAIN-only reference-free gating. GUARD
eliminates the late-round regressions of unguarded RRSI: on public PRBench-Legal & Harvey LAB,
RRSI drops 2.12pp in R3 as statutory exception rules collide (63.30%, 𝜎𝑤 = 7.11) and Meta-Harness
reaches 66.11% (𝜎𝑤 = 7.40), whereas GUARD ( 𝑀 = 4 prior-free) reaches 66.67% Official (+7.19pp


                                                                                                             31
                                             GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Arm                                 Experience source and optimizer
No-Evolve (𝑊0 )                     Base agent executing without a learned playbook.
RRSI [45]                           Multi-round failure-driven reflective playbook rewrite on TRAIN self-reviews.
Meta-Harness [20]                   Counterfactual diagnostic harness search over full TRAIN execution histories.
GUARD (Ours)                        Paired priority Δhurt + Δgap , rule pinning, [iff] guards, prior-free contrastive prompt evolution,
                                    and Soft-HURT gating (§4).

Table C.1 | Arm taxonomy for the professional-suite experiments. All arms within each benchmark
share identical agent and optimizer/judge models (§C.1); main-text six-arm details appear in §5.

Experiment (rounds; splits)              Arm                         Analyze stage                             Propose stage                 Gate rule                Reported in
PRBench-Legal & Harvey                   No-Evolve (𝑊0 ) /   none / TRAIN self-review /                        – / reflective rewrite /      – / rewrite / trace Tab. C.3,
LAB and Fin-Rate & Ledger                RRSI / Meta-Harness trace history                                     harness search                search              Fig. C.1
(3; 24 train, 16 frozen DEV×2)
                                         GUARD (Ours)                paired Δhurt + Δgap , rule pinning, 𝑀 ∈ {2, 4} pool, [iff]              TRAIN Soft-HURT Tab. C.3,
                                                                     ( 𝜏+ , 𝜏− ) contrasts               guards, 𝑚+/𝑚 − evolution                                     Fig. C.1
EvoHarnessBench 5-domain                 No-Evolve (𝑊0 ) / w/o – / 1 − obey (no pinning or                     – / 𝑀 =2 pool (𝑚+/𝑚 − ) /     – / Soft-HURT /          Tab. C.7
Analyze/Gate ablation (16                Analyze / w/o Gate contrasts) / full Analyze                          𝑀 =2 pool (𝑚+/𝑚 − )           unconditional
stages; 97 source, 236 test)
                                         GUARD (Ours)                paired Δhurt + Δgap , rule pinning, 𝑀 =2 pool, [iff] guards,            Soft-HURT                Tab. C.7
                                                                     ( 𝜏+ , 𝜏− ) contrasts               𝑚+/𝑚 − evolution


Table C.2 | Active closed-loop stages and reference-free gate rules across Appendix C. Every
arm adapts strictly without reference solutions, oracle skills, or held-out rubrics; TRAIN Soft-HURT
gates on TRAIN pre-execution checklist self-reviews (𝛿noise = 15, in-round [iff] repair; §4.4).

Suite (24 TRAIN → 16 Frozen DEV) Arm                  R0     R1      R2     R3 (Final) Δ Official vs. 𝑊0 [95% CI] Final Uncapped Δ Uncapped Hurt     Sub-domain Breakdown (Official)
PRBench-Legal & Harvey LAB         No-Evolve (𝑊0 )   59.48% 59.48% 59.48%    59.48%              —                  59.77%           —      —      Finance (𝑛=1): 48.05% | Legal: 60.24%
(gemini-3.8-flash agent,           RRSI              59.48% 64.91% 65.42%    63.30%     +3.82pp [−0.21, +8.06]      63.59%        +3.82pp   0      Finance (𝑛=1): 72.08% | Legal: 62.72%
claude-opus-5-5 distiller/judge)   Meta-Harness      59.48% 63.81% 65.49%    66.11%    +6.63pp [+2.52, +11.04]      66.40%        +6.63pp   0      Finance (𝑛=1): 76.62% | Legal: 65.41%
                                   GUARD (Ours)      59.48% 66.67% 66.67%    66.67%    +7.19pp [+1.85, +12.85] ∗    66.96%        +7.19pp   0      Finance (𝑛=1): 76.62% | Legal: 66.01%
Fin-Rate & Ledger Suite            No-Evolve (𝑊0 )   37.50% 37.50% 37.50%    37.50%              —                  70.58%           —      —      fin_rate: 12.50% | ledger: 62.50%
(gemini-3.8-flash agent,           RRSI              37.50% 46.88% 40.62%    40.62%    +3.12pp [−6.25, +12.50]      71.50%        +0.92pp   1      fin_rate: 18.75% | ledger: 62.50%
claude-opus-5-5 distiller/judge)   Meta-Harness      37.50% 37.50% 40.62%    40.62%     +3.12pp [+0.00, +9.38]      73.54%        +2.96pp   0      fin_rate: 18.75% | ledger: 62.50%
                                   GUARD (Ours)      37.50% 43.75% 50.00%    50.00%    +12.50pp [+0.00, +31.25]     82.96%       +12.38pp   0      fin_rate: 12.50% | ledger: 87.50%



Table C.3 | Multi-round frozen DEV results (R0 → R3) on the two professional suites (24 TRAIN
tasks, reference-free gating; 16 frozen DEV tasks × 2 trials). ∗ Exact two-sided sign-flip 𝑝 = 0.0251
( 𝑀 = 4 prior-free, four helped and zero hurt tasks; 𝑀 = 2 prior-free reaches 65.76%, +6.28pp); on
Fin-Rate & Ledger ( 𝑀 = 2, 𝑛 = 16), the 95% CI [+0.00, +31.25] touches 0 (two helped ledger
tasks, exact sign-flip 𝑝 = 0.50).


over 𝑊0 , 95% CI [+1.85, +12.85], exact sign-flip 𝑝 = 0.0251; 66.96% Uncapped) with zero hurt
tasks (4 helped / 0 hurt) and the lowest replicate variance among evolving arms (𝜎𝑤 = 5.56). It
lifts Tier-1 critical pass rates from 54.90% to 62.10% and Tier-2 from 63.85% to 69.38%, advancing
both Legal (60.24% → 66.01%, 𝑛 = 15) and the single Finance DEV task (48.05% → 76.62%,
𝑛 = 1). On Fin-Rate & Ledger [16, 27], where RRSI drops 6.26pp after R1 (𝜎𝑤 = 30.62, 1 hurt
task) and Meta-Harness stalls at 40.62%, GUARD reaches 50.00% Official (+12.50pp over 𝑊0 , 95%
CI [+0.00, +31.25] touching 0 at 𝑛 = 16, 0 hurt, 𝜎𝑤 = 0.00) and 82.96% Uncapped, lifting SEC
10-K ledger extraction from 62.50% to 87.50% (7/8 DEV tasks solved across both replicates while
fin_rate remains at 12.50%).

C.3. Per-Stream Continual Breakdown and Dynamics on Drift Gauntlet

Table C.4 reports all 24 (stream, arm) evaluations underlying Table 3 (§6.3), and Figure C.2 plots
the 5 × 4 per-group continual advantage trajectories 𝐴 [ 𝑡, 𝑘] − 𝐵𝑘 (modeled on Figure 1 of Chen
et al. [5]). Across every scenario, GUARD achieves 𝐹 = 0.00pp worst-case post-block forgetting and


                                                                                                                                                                                       32
                                                 GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



                                No-Evolve (W0)        Meta-Harness                                                  No-Evolve (W0)        Meta-Harness
                                RRSI                  GUARD (Ours)                                                  RRSI                  GUARD (Ours)

                               (a) PRBench-Legal Trajectory (R0 → R3)                                            (d) Fin-Rate & Ledger Trajectory (R0 → R3)
                                                                                                         56     GUARD: 50.00% (+12.50pp)




  DEV Official (%)                                                                    DEV Official (%)
                            GUARD: 66.67% (+7.19pp)
                     70
                                                                                                         48
                     65

                                                                                                         40
                     60

                          R0 (W0)           R1              R2             R3                                 R0 (W0)           R1              R2           R3
                                     (b) Final (R3) Official Score (%)                                                   (e) Final (R3) Official Score (%)
                     70                                                                                  55
                                                              66.67% (+7.19pp)                                                                   50.00% (+12.50pp)



  Official (%)                                                                        Official (%)
                     65
                                                                                                         45
                     60
                                                                                                         35
                     55
                               W0           RRSI      Meta-Harn.    GUARD                                          W0           RRSI     Meta-Harn.     GUARD
                                    (c) Final (R3) Uncapped Score (%)                                                   (f) Final (R3) Uncapped Score (%)
                     70                                                                                  86                                      82.96% (+12.38pp)
                                                              66.96% (+7.19pp)



  Uncapped (%)                                                                        Uncapped (%)
                     65
                                                                                                         78
                     60
                                                                                                         70
                     55
                               W0           RRSI      Meta-Harn.    GUARD                                          W0           RRSI     Meta-Harn.     GUARD


Figure C.1 | Frozen DEV trajectories (R0 → R3, top), final Official (capped) scores (middle), and
final Uncapped scores (bottom) on PRBench-Legal & Harvey LAB (panels (a)–(c), left) and
Fin-Rate & Ledger (panels (d)–(f ), right). GUARD is non-decreasing with zero hurt tasks on
both suites (66.67% Official / 66.96% Uncapped on PRBench-Legal; 50.00% Official / 82.96%
Uncapped with 𝜎𝑤 = 0.00 on Fin-Rate & Ledger).


zero downward block transitions in 𝐴¯𝑡 : on opposing workflow drift (BFCL-Miss → BFCL-Base),
Block 1 lifts BFCL-Miss +16.67pp (53.33% → 70.00%) and Soft-HURT rejects Block 2’s over-broad
rewrite (where 10 sampled bfcl reservoir replay tasks detected hurt = lift = 6.25pp), avoiding the
−20.00pp and −13.34pp collapses of RRSI and Hermes+; on topic drift (BIRD-F1 → BIRD-Code
→ BIRD-TP), GUARD promotes clean database-scoped sections across all three blocks ( 𝐼 = 𝐹 = 𝑆 =
0.00pp); on cross-environment domain drift, in-round [iff] repair narrows Block 1 (ScienceWorld
74.80% → 82.73%, +7.93pp) while Soft-HURT rejects Block 2; and on four-block compound drift,
GUARD leads Final Mean (74.17%), Δ 𝐾 (+3.33pp), Δ̄ (+2.08pp), and plasticity (+5.00pp) with
𝐹 = 0.00pp.

  Box C.1: An admitted scoped rule and a rejected overwrite on Drift Gauntlet

 (a) Admitted scoped rule (compound drift, Block 1, section keyed to signature bird:codebase_community;
 validation net lift +5.21pp with no hurt task; held-out BIRD-Code 76.67% → 80.00%). One of the promoted
 Tier-2 rules, verbatim:
 [iff the prompt or Evidence expresses year or date predicates such as
 YEAR(col) = YYYY in a SQLite environment] Replace unsupported YEAR() calls with valid
 SQLite date extraction (STRFTIME(’%Y’, col) = ’YYYY’ or col LIKE ’YYYY%’) and enforce the year
  filter on every date column specified in the Evidence.



                                                                                                                                                                  33
                                         GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



Table C.4 | Complete 24-row per-stream continual RSI results on Drift Gauntlet [5] under
single-model Gemini 4 (30 adaptation tasks/block, 30 held-out test tasks/group; summarized
in Table 3). 𝐴 [ 𝐾, ·] lists final checkpoint accuracy across the stream’s 𝐾 task groups in arrival order.
Bold marks the best evolving arm within each stream.

Continual Drift Stream ( 𝐾 blocks) Arm                     Final Mean     Δ𝐾        Δ̄      Plast. 𝑃   Interf. 𝐼   Forget. 𝐹   Stab. 𝑆   Final Group Vector 𝐴 [ 𝐾, ·] (%)
Workflow Drift ( 𝐾 =2)           No-Evolve (𝑊0 )            65.00%       0.00pp    0.00pp  0.00pp   0.00pp   0.00pp   0.00pp             [53.33, 76.67]
BFCL-Miss → BFCL-Base            Hermes+ / MemToolAgent     65.00%       0.00pp   +2.50pp +8.34pp  −3.34pp −13.34pp −8.34pp              [53.33, 76.67]
                                 RRSI [45]                  60.00%      −5.00pp   −1.67pp +11.67pp −13.34pp −20.00pp −16.67pp            [50.00, 70.00]
                                 GEPA [1]                   70.00%      +5.00pp   +5.00pp +3.33pp   0.00pp  +3.34pp +1.67pp              [66.67, 73.33]
                                 Meta-Harness [20]          63.33%      −1.67pp   −5.84pp +8.33pp −20.00pp   0.00pp  −10.00pp            [53.33, 73.33]
                                 GUARD (Ours)               70.00%      +5.00pp   +5.00pp +8.34pp  −6.67pp   0.00pp  −3.34pp             [70.00, 70.00]
Topic Drift ( 𝐾 =3)              No-Evolve (𝑊0 )            67.78%       0.00pp    0.00pp    0.00pp     0.00pp      0.00pp      0.00pp   [76.67, 76.67, 50.00]
BIRD-F1 → BIRD-Code              Hermes+ / MemToolAgent     70.00%      +2.22pp   +0.74pp   −1.11pp    +1.66pp     +1.66pp     +1.66pp   [76.67, 80.00, 53.33]
→ BIRD-TP                        RRSI [45]                  66.67%      −1.11pp   +1.85pp   −2.22pp    +4.17pp     −3.34pp     +0.42pp   [76.67, 73.33, 50.00]
                                 GEPA [1]                   67.78%       0.00pp   +1.48pp   −2.22pp    +5.00pp     −1.66pp     +1.67pp   [76.67, 70.00, 56.67]
                                 Meta-Harness [20]          68.89%      +1.11pp   +3.70pp   +1.11pp    +5.00pp     −4.99pp      0.00pp   [76.67, 76.67, 53.33]
                                 GUARD (Ours)               70.00%      +2.22pp   +1.11pp   +2.22pp     0.00pp      0.00pp      0.00pp   [76.67, 80.00, 53.33]
Domain Drift ( 𝐾 =3)             No-Evolve (𝑊0 )            76.05%       0.00pp    0.00pp    0.00pp     0.00pp      0.00pp     0.00pp    [74.80, 76.67, 76.67]
ScienceWorld → BFCL-Base         Hermes+ / MemToolAgent     76.26%      +0.21pp   +0.31pp   +0.96pp    +1.66pp     −1.78pp     −0.06pp   [75.43, 76.67, 76.67]
→ BIRD-F1                        RRSI [45]                  79.17%      +3.12pp   +0.42pp   +9.32pp    −4.17pp     −5.76pp     −4.96pp   [77.50, 76.67, 83.33]
                                 GEPA [1]                   79.31%      +3.26pp   +2.03pp   +8.41pp    −4.17pp     −2.72pp     −3.45pp   [77.93, 83.33, 76.67]
                                 Meta-Harness [20]          79.29%      +3.24pp   +2.10pp   +4.53pp    −3.34pp     +1.40pp     −0.97pp   [81.20, 80.00, 76.67]
                                 GUARD (Ours)               78.69%      +2.64pp   +2.64pp   +2.64pp     0.00pp      0.00pp     0.00pp    [82.73, 76.67, 76.67]
Compound Drift ( 𝐾 =4)           No-Evolve (𝑊0 )            70.84%       0.00pp    0.00pp    0.00pp     0.00pp      0.00pp      0.00pp   [76.67, 76.67, 53.33, 76.67]
BIRD-Code → BIRD-F1              Hermes+ / MemToolAgent     70.00%      −0.84pp   +0.83pp   +2.50pp    +1.11pp     −8.89pp     −3.89pp   [80.00, 70.00, 50.00, 80.00]
→ BFCL-Miss → BFCL-Base          RRSI [45]                  65.84%      −5.00pp   −2.50pp   −0.83pp    −2.41pp     −3.33pp     −2.87pp   [76.67, 76.67, 40.00, 70.00]
                                 GEPA [1]                   72.50%      +1.66pp   +0.21pp   +1.67pp    +0.74pp     −3.33pp     −1.30pp   [73.33, 83.33, 56.67, 76.67]
                                 Meta-Harness [20]          73.33%      +2.50pp   +0.62pp   −0.84pp    −1.48pp     +3.33pp     +0.93pp   [73.33, 76.67, 63.33, 80.00]
                                 GUARD (Ours)               74.17%      +3.33pp   +2.08pp   +5.00pp    −0.74pp      0.00pp     −0.37pp   [80.00, 76.67, 70.00, 70.00]




   (b) Rejected overwrite (workflow drift, Block 2, shared signature bfcl). After BFCL-Base arrived, the pool
   winner rewrote the shared section. On the 24-task validation buffer it lifted the mean score by 6.25pp but
   regressed four tasks (three BFCL-Miss reservoir replay tasks and one BFCL-Base task) with a hurt penalty of
   6.25pp, so Soft-HURT kept 𝑊1 and logged the candidate to the rejection ledger. Held-out BFCL-Miss stayed at
   70.00%, whereas the ungated RRSI rewrite lost 20.00pp on that group.



C.4. Five-Domain EvoHarnessBench Breakdown, Component Ablations (Analyze, Propose,
     Gate), and Full Calibration Audit
Table C.5 reports the per-domain continual evolution breakdown across all five local-gym Evo-
HarnessBench domains alongside the hosted Calendar track, and Table C.6 gives the complete
nine-row offline self-reviewer calibration and Soft-HURT gate audit summarized in Table 4 (§6.4).
We evaluate component-level ablations across both model regimes introduced in §5: Table C.7 tests
leave-one-out removal of Analyze and Gate across all five local-gym EvoHarnessBench domains
(Calendar, Drive, CSM, HR, and ITSM; 16 continual stages, 97 visible adaptation tasks, and 236
held-out test tasks) in the teacher–student distillation setting (gemini-3.8-flash solver paired with
claude-opus-5-5 self-reviewer, skill distiller, and prompt mutator, 𝑀 = 2, seed 𝑠0 ), while Table C.8
isolates the Propose stage under our primary single-model Gemini 4 configuration across both
EvoHarnessBench ITSM evolution axes (evolving_tools, 𝑇 =3 stages, and evolving_skills,
𝑇 =4 stages; pooled 𝑁 =132 held-out test tasks × 𝑁rep =3 replicates across four controlled configurations,
strictly isolated rollouts with zero cache sharing and train-only self-review, distillation, and Soft-HURT
gating at 𝛿noise = 15):

 • Necessity of the Analyze stage (paired regret ranking, rule pinning, and contrasts). Jointly
   ablating Priority𝑡 ( 𝑐) = Δhurt,𝑡 ( 𝑐) + Δgap,𝑡 ( 𝑐), rule pinning, and paired ( 𝜏+ , 𝜏− ) trace contrasts in
   favor of single-round failure frequency 1 − obey( 𝑐; 𝑊𝑡 −1 ) (GUARD w/o Analyze), while keeping
   the identical 𝑀 = 2 candidate pool and Soft-HURT promotion gate, reduces five-domain macro
   accuracy by −7.33pp (66.46% → 59.13%, −6.68pp below static 𝑊0 ), strict solve rate by −5.39pp
   (38.31% → 32.92%), and mean forward transfer to −7.57pp (vs. +1.00pp under GUARD). The Soft-

                                                                                                                                                                     34
                                    GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



                          BIRD-F1       BIRD-Code         BIRD-TP        BFCL-Miss         BFCL-Base        ScienceWorld

                         Topic drift                   Workflow drift                   Domain drift               Compound drift

               10                             20                              10                            20
  Hermes+
                0                             0                                0                             0
    (pp)
               −10                                                            −10
                                           −20                                                              −20


               10                             20                              10                            20
  RRSI
  (pp)          0                             0                                0                             0

               −10                                                            −10
                                           −20                                                              −20


               10                             20                              10                            20
  GEPA
                0                             0                                0                             0
   (pp)
               −10                                                            −10
                                           −20                                                              −20


               10                             20                              10                            20
  Meta-Harn.
                0                             0                                0                             0
     (pp)                                                                     −10
               −10                         −20                                                              −20


               10                             20                              10                            20
  GUARD
                0                             0                                0                             0
   (Ours)
               −10         ΔK=+2.2, F=0.0 −20              ΔK=+5.0, F=0.0 −10              ΔK=+2.6, F=0.0                  ΔK=+3.3, F=0.0
                                                                                                          −20
                     0   50     100     150        0        50          100         0    50    100     150    0     50      100 150 200
                         Stream step                    Stream step                     Stream step                  Stream step


Figure C.2 | Per-group continual learning dynamics 𝐴 [ 𝑡, 𝑘] − 𝐵𝑘 across all five evolving methods
and four Drift Gauntlet scenarios under single-model Gemini 4 (shaded spans mark each
group’s active online adaptation block; layout following Figure 1 of [5]). Baselines exhibit sharp post-
block drops once subsequent blocks arrive, whereas GUARD (bottom row) retains 100% of post-block
gains ( 𝐹 = 0.00pp on all four streams).


  HURT gate alone cannot rescue an unscoped proposer: it still promotes four stages on visible source
  tasks whose frequency-distilled rules overfit early stages and regress both multi-stage skill domains
  on held-out cohorts (CSM drops 61.40% → 38.94%, −22.46pp; ITSM drops 60.28% → 46.12%,
  −14.16pp).
• Necessity of the Soft-HURT promotion gate (Gate stage). Retaining paired regret priority, rule
  pinning, and contrastive candidate generation while unconditionally promoting the within-group
  standardized-fitness winner across all 16 stages drops five-domain macro accuracy by −10.35pp
  (66.46% → 56.11%), strict solve rate by −10.04pp (38.31% → 28.27%), mean forward transfer
  to −5.62pp, and weighted backward transfer to −6.90pp. Ungated promotion causes negative
  transfer vs. 𝑊0 on 3/5 domains (Calendar −1.89pp, HR −7.96pp, and ITSM, where an unvetted
  Stage-v4 candidate instructs a hallucinated MCP tool call get_current_user and collapses
  cumulative test accuracy to 7.61%), whereas full GUARD maintains 0/5 regressed domains.
• Controlled Propose-stage attribution under single-model Gemini 4 (parallel 𝑀 =2 pooling


                                                                                                                                            35
                                                    GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance



       vs. equal-𝑇 𝑀 sequential search). Holding Analyze and Soft-HURT fixed across four controlled
       arms on dual-axis ITSM (Table C.8), all three GUARD configurations beat 𝑊0 (72.61% pooled task
       ACC / 73.39% macro ACC) with 0/2 regressed axes. At matched total candidate-evaluation budget
       𝑇 𝑀 = 2𝑇 , parallel 𝑀 =2 candidate pooling with group-standardized fitness selection (81.08%
       pooled / 81.26% macro ACC) outperforms single-candidate sequential 𝑀 =1, 2𝑇 search (78.85%,
       +2.23pp, 𝑝 = 0.0267; +3.26pp, 𝑝 = 0.0495 on evolving_tools) while cutting rejected gate
       rounds by 64% (4 vs. 11 ledger entries), beats single-candidate 𝑀 =1, 𝑇 (77.20%) by +3.88pp
       pooled ( 𝑝 = 0.0029) and +6.64pp on evolving_tools ( 𝑝 = 0.0033), and achieves positive
       backward transfer (BWT +0.61% vs. −1.28% and −1.65% under 𝑀 =1).

Table C.5 | Full 5-domain EvoHarnessBench continual evolution summary (236 local-gym
test tasks across 16 stages plus the hosted Calendar track). Hosted and local-gym runners follow
their respective BWT/FWT definitions (§5), ordered Score / Pass as in Table 2. On local-gym tracks
where GUARD abstains (𝑊final = 𝑊0 on Calendar and Drive), raw cohort BWT reflects cross-stage
environment drift of 𝑊0 itself (ΔBWT vs. 𝑊0 = 0.00pp).
Domain Track                  Models       Stages (Test/Train) 𝑊0 (ACC / Solved) GUARD (ACC / Solved)                     Stage Highlights (𝑊0 → GUARD)                      BWT (Score / Pass)             FWT
Calendar (Tools, Hosted SDK) Gemini 4      v1–v3 (43 / 18)    71.91% / 48.84%      80.80% / 58.14%       Cohort v1 ( 𝐻𝑣3 ): 70.46% → 78.47% (+8.01pp); v3: 64.29% → 89.29%   +0.85pp / +2.56pp     0.00pp (Abstained v2–v3)
Calendar (Tools, Local Gym)   flash+opus   v1–v3 (43 / 18)    77.15% / 48.84%      77.15% / 48.84%           Stages v1 / v2 / v3: 78.22%/85.67%/89.29% ACC (75% Pass)        −4.10pp / −8.45pp        0.00pp (𝑊final = 𝑊0 )
Drive (Tools, Local Gym)      flash+opus   v1–v3 (45 / 19)    71.78% / 46.67%      71.78% / 46.67%                 Stages v1 / v2 / v3: 77.70%/77.90%/80.56% ACC             −7.41pp / 0.00pp         0.00pp (𝑊final = 𝑊0 )
CSM (Skills, Local Gym)       flash+opus   v1–v3 (36 / 14)    59.80% / 30.56%      61.40% / 25.00%      Stage v1: 51.20% → 55.37% (+4.17pp); v2: 66.03% → 69.87% (+3.84pp)   −2.08pp / 0.00pp     +2.91pp Mean (+4.17pp v1)
HR (Skills, Local Gym)        flash+opus   v1–v3 (53 / 22)    61.67% / 32.08%      61.67% / 32.08%         Stage v1: 49.62% → 51.52% (+1.90pp); v2 / v3: 63.03%/66.80%       −0.95pp / 0.00pp     +0.63pp Mean (+1.90pp v1)
ITSM (Skills, Local Gym)      flash+opus   v1–v4 (59 / 24)    58.65% / 30.51%      60.28% / 38.98%        Stage v2: 53.92% → 59.67%; v4: 66.54% → 71.21% (+18.19pp Pass)      0.00pp / 0.00pp     +1.44pp Mean (+5.75pp v2)




                                                                                                                                                                                                                        36
                                         GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance




Table C.6 | Full offline calibration of the reference-free two-layer self-reviewer 𝑆 ( 𝜏) and Soft-
HURT promotion gate against hidden official benchmark graders (summarized in Table 4, §6.4).
All statistics are computed post-hoc over cached evaluation trajectories and stage/block decisions
with zero oracle labels, test cases, or rubrics exposed during adaptation.

Calibration / Gate          Benchmark & Sample ( 𝑁 )                                                           Unguarded / Ref.                                       GUARD (Ours)
Dimension
False-pos. pass            EvoHarnessBench Gemini 4                                                               22.2% (1-layer)                          0.0% (0/23, −100%)
(≥ 75%) on                 (54 vs. 23 L1-fail)
Layer-1-failed
traces★
Initial (1-layer) vs.      EvoHarnessBench Calendar                                                            75.98% / 48.84%                                 80.80% / 58.14%
final hosted               (43 test)
configuration ACC /
Solved
Official verifier ACC       EvoHarnessBench pooled (4,059                                                        45.97% (L1 fail)            73.90% (+27.92pp, 82.6% NPV)
(Layer-1-only fail vs.      test: 1,920 hosted, 2,139 local)
pass)
Episode semantic            PAST-Bench (114 learn episodes)                                                    0.853 (official 𝑉 ★ )               −0.012 (𝑟 =0.369, 𝑟𝑠 =0.377)
bias (𝑆 − 𝑉 ★ ) & corr.
Within-family               PAST-Bench (72 playbooks, 169                                                        50.0% (random)            82.2% (75.6% non-tied; 𝑟 =0.432)
playbook ranking            pairs)
concordance
Exec.-gated                 Drift Gauntlet (9) +                                                                                      —                    19/19 (15 >0, 4 ties)
promotions                  EvoHarness (5) + prof. (5)
(Δtest ≥ 0)†
Same Soft-HURT              EvoHarnessBench local (16                                                    4 prom., 2/5 dom. regr.                        4 prom., 0/5 dom. regr.
gate w/o Analyze            stages, 5 dom.)
stage
Bypassing                   EvoHarnessBench local (43 test)                                  −6.98pp Solved / −2.40pp ACC                                 0.00pp loss (rejected)
Soft-HURT on
Calendar v3
Tracks regressed in         Drift Gauntlet (4),                                        5/16 DG base. runs; 3/5 w/o Gate                                      0/4 DG, 0/6 EvoH.
final ACC vs. 𝑊0            EvoHarness (1 host., 5 loc.)
★
 Sanity check: Eq. (2) zeroes 𝑆strict and Layer 1 fails execution-broken traces by construction, whereas the 1-layer baseline lacks Layer 1; row 3 provides
the non-tautological Layer-1-only validation, and row 2 compares the initial and final hosted configurations, which also differ in gating set and distiller
instruction (Appendix B). † Δtest = held-out score of a promoted harness minus 𝑊0 on the active cohort/group of the stage/block/round where it was
promoted (evaluated at 𝐻𝑣3 on hosted Calendar, where 𝑊3 =𝑊1 ; CSM v2’s incremental delta over the CSM v1 playbook is not separately tabulated).
Execution-gated suites yield 19/19 Δtest ≥ 0 (15/19 strictly > 0): 9/9 Drift Gauntlet block promotions across 12 blocks (workflow b1 +16.67pp; topic b1
+0.00, b2 +3.33, b3 +3.33pp; domain b1 +7.93pp via in-round [iff] repair, b3 +0.00pp; compound b1 +3.33, b2 +0.00, b3 +16.67pp; Table C.4), 5/5
EvoHarnessBench promotions (hosted Calendar v1 +8.01pp, local CSM v1 +4.17pp, CSM v2 +3.84pp, HR v1 +1.90pp [returned to 𝑊0 at Stage v2
by the stage-shift check; Appendix B], and ITSM v1 +0.00pp tie [+1.63pp final ACC]; Table C.5), and 5/5 professional-suite role promotions across 4
promoted rounds (PRBench-Legal R1 Finance +28.57pp and R1 Legal +5.77pp [combined R1 +7.19pp; R2–R3 retained the R1 incumbents], and
Fin-Rate R1/R2/R3 +6.25/+12.50/+12.50pp, where R3 promotes the StratOps playbook with unchanged DEV Official; Table C.3). Separately, on
critic-scored PAST-Bench (12 families, 24/24 round winners admitted; no gate-discrimination signal), GUARD lifts 12-family mean Task by +0.482 over 𝑊0
(0.372 → 0.854, Table 1; all 12 families > 𝑊0 , with 0/48 W.Prec. or Poll. family losses vs. persistent baselines in Table B.4).




Table C.7 | Matched five-domain leave-one-out ablation of Analyze and Gate across all 236 local
EvoHarnessBench test tasks (16 continual stages, 97 visible source tasks). All arms share
identical models (gemini-3.8-flash agent, claude-opus-5-5 self-reviewer/distiller), pool size
( 𝑀 = 2), and seed prompt (𝑠0 ), with zero oracle skills or held-out verifier leakage. Bold marks the
best value per column.

Arm                        Ablated Stage & Mechanism                                         Macro ACC   Δ vs. GUARD   Macro Solved   Mean FWT   Regressed Domains↓   Promoted / Rejected
No-Evolve (𝑊0 , Control)   Static base harness (no adaptation)                                65.81%       −0.65pp       37.73%        0.00pp          0/5                  0 / 16
GUARD (Ours)               Full harness (Analyze + Propose + Soft-HURT Gate)                  66.46%          —          38.31%       +1.00pp          0/5                  4 / 12
GUARD w/o Analyze          Ablates Analyze (1 − obey( 𝑐; 𝑊𝑡 −1 ), no pinning or contrasts)    59.13%      −7.33pp        32.92%        −7.57pp         2/5                  4 / 12
GUARD w/o Soft-HURT Gate   Ablates Gate (promotes within-group winner unconditionally)        56.11%      −10.35pp       28.27%        −5.62pp         3/5                  16 / 0




                                                                                                                                                                                     37
                                                   GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance




Table C.8 | Controlled single-model Gemini 4 Propose-stage and equal-budget (𝑇 𝑀 ) ablation
on EvoHarnessBench ITSM (7 continual stages across evolving_skills [𝑇 =4, 𝑁 =59] and
evolving_tools [𝑇 =3, 𝑁 =73]; pooled 𝑁 =132 held-out test tasks ×3 replicates = 396 final-stage
rollouts/arm). All evolving arms run in isolated MCP sandboxes with zero shared rollouts and share
the identical paired-regret Analyze stage, rule pinning, and Soft-HURT Gate (𝛿noise =15) strictly
on per-stage train splits; to isolate pooling, every arm samples candidates from the shared seed
𝑠0 in every round, without cross-round ContrastEvolve updates. Two-sided paired sign-flip 𝑝-values
are computed over all 𝑁 =132 task-level deltas (†: 𝑝=0.0267 vs. GUARD Sequential [ 𝑀 =1, 2𝑇 ] and
𝑝=0.0029 vs. GUARD w/o Pool [ 𝑀 =1, 𝑇 ]); all three GUARD configurations have 0/2 regressed axes,
and bold marks best per column.

Arm (ITSM, Unified Gemini 4)        Propose-Stage Configuration                  Skills ACC   Tools ACC   Task ACC (Macro)      Δ vs. 𝑊0 ( 𝑝)    Macro Solved   Macro FWT / Task BWT   Prom. / Rej. (Ledger)
No-Evolve (𝑊0 , Control)            Static base harness ( 𝑀 =0)                   80.70%       66.08%     72.61% (73.39%)            —             51.36%         +0.00pp / −3.44%           0 / 7 (0)
GUARD w/o Pool ( 𝑀 =1, 𝑇 )        Single candidate (𝑇 𝑀 =𝑇 )                      82.46%       72.95%      77.20% (77.70%)  +4.59pp (0.0009)       53.25%         +3.58pp / −1.65%           1 / 6 (6)
GUARD Sequential ( 𝑀 =1, 2𝑇 seq.) 2 sequential rounds/stage (𝑇 𝑀 =2𝑇 )            81.96%       76.34%      78.85% (79.15%)  +6.24pp (0.0006)       56.09%         +5.50pp / −1.28%          2 / 5 (11)
GUARD (Ours)                      Parallel 𝑀 =2 pool + arg max𝑚 𝐴ˆ𝑚 (𝑇 𝑀 =2𝑇 )    82.93%       79.59%     81.08%† (81.26%) +8.47pp (1.2×10−5 )     56.61%         +6.69pp / +0.61%          3 / 4 (4)




                                                                                                                                                                                                         38

