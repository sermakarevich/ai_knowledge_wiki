> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: MaxSail: Navigating the Sea of Web Information with Agentic Search

## Claims vs. evidence
- Headline claim: MaxSail-35B-A3B with VeriMax reaches 86.9% BrowseComp, 66.8% xBench-DS-2510,
  90.7 F1 DeepSearchQA, 52.5 HLE, 77.7 WideSearch under AVG@8. Supported by the Table 2
  tail row (68.8/86.9, 56.5/66.8, 79.4/90.7), but column headers are lost in that fragment,
- LoHoSearch generalization: 33.3% without context management, +15.0 points to 48.3%
  with VeriMax, ahead of GPT-5.5 at 34.7% and roughly 2x DeepSeek-V4-Pro and peers
  on 544 held-out English questions. References come from different setups,
  so this is landscape placement, not a controlled ranking.
- VeriMax contribution: +18.1 / +10.3 / +11.3 points over baseline on BrowseComp, XBench-DS,
  and DeepSearchQA, with multi-agent adding +2.3 / +9.2 / +1.0 to 89.2% / 76.0% / 91.7 F1.
  The checkpoint is fixed and only the harness changes, so depth-from-verification is credible.
- Efficiency claim: post-RL preserves accuracy within ~1 point while cutting rounds by 39.6%
  on BrowseComp and 36.9% on xBench-DS-2510 and calls by 19.1% / 21.1%, with the fewest
  rounds and highest CR among listed agents. Valid as interaction efficiency, but measured
  cost-per-answer, redundant-call rate, or VeriMax-inclusive cost.
- Data-quality claim: from a fixed mid-trained 9B checkpoint with fixed SFT budget, MaxSail beats
  original and refined OpenSeeker and REDSearcher on Avg@8 and Pass@8
  (e.g. 63.0%/84.0% vs 58.0-59.8%/80.0% on BrowseComp-50). The Refinement control keeps
  so the residual lead points to question/graph value, not just fresher rollouts.
  Scope remains narrow: two benchmarks, a 50-question BrowseComp slice, ReAct only.
- Long-demonstration paradox: MaxSail training traces are longest
  (64.3 rounds / 267.0 calls, CR 4.15) yet produce the fewest downstream rounds
  (63.4 on BrowseComp-50, 52.1 on xBench-DS). This supports "learning selectivity,
  not verbosity," but downstream total-call counts are mixed, so the lesson
  is fewer sequential rounds, not uniformly cheaper search.
- Reliability-term status weakens one pillar: the chunk states the severity
  weighting and correctness cap "remain to be implemented and empirically
  validated." Any claim that Eq. 4/6 jointly improve protocol compliance
  is therefore proposal, not result.

## Genuinely new vs. repackaged
- Genuinely new: correct-only adaptive SOL penalty. Restricting the length penalty to judged-correct
  C_x with per-question T_min/T_max bounds addresses fail-fast pathology where an agent expecting
  failure prefers a quick unsupported answer. Turn-not-token counting, parallel-calls-count-once,
  group-relative advantages are small but principled RL-for-agents adaptations.
- Genuinely new in packaging: VeriMax as episode-level context management. Confidence scorer
  c in [0,100] with fixed tau gates acceptance; below threshold a trajectory auditor emits
  preserved-findings plus open-issues plus next-objective or a fresh start, with stall guard
  and best-scored return at exhaustion. Primitives exist elsewhere, but
  audit-grounded carry-forward across episodes is the contribution.
- Substantial refinement: locally verified supervision assigning loss to verified spans of imperfect
  traces, single-turn distillation staged 32K then 128K, and multi-decision interaction with shuffled
  actions plus a step verifier. Lineage from AgentFounder, REDSearcher, MiroThinker is acknowledged;
  the 32K-to-128K staging with span retention is a defensible answer
  to "success-only filtering discards useful local decisions."
- Repackaged with care: answer-first evidence graphs with |S_K(G)| = 1 full-assignment uniqueness
  and G <- G' pruning, plus auditing, obfuscation, and rollout filtering feeding SFT-then-RL.
  Formalization is cleaner than most — intermediates included, snapshot-conditional guarantees explicit —
  in snapshot K, not the open web, and alternative-answer review diagnoses
  ambiguity rather than proving its absence.
- Infrastructure, not science, but valuable: one harness fixing Search/Visit/Sandbox
  semantics, forced finalization, rollback of unparsable or byte-identical calls,
  overlap-aware result deepening, and Visit with goal-conditioned extraction
  plus degradable fallback. Combined with model-independent cache keys,
  snapshot-seeded per-node caches, relay-fleet egress, and post-run merge-back,
  this is what makes "hold runtime fixed, vary mechanism" ablations believable.
- Multi-agent breadth systematizes Apodex-style teams: a lead delegates angles
  alpha_k with work orders over clues C = {1..m} to K researchers, compiles reports
  into candidate set A and matrix M in {v,x,o}, then per-candidate checkers close
  open cells before fixed disqualification/selection rules. Gains are real but smallest
  where VeriMax already saturates (DeepSearchQA +1.0), implying diminishing
  returns to breadth once depth is verified.

## Weaknesses and blind spots
- Comparison hygiene: the paper honestly calls Table 2 "not a controlled leaderboard"
  since backends, snapshots, budgets, and judges differ, yet headlines will be read
  as one. Figure 1 uses nonlinear display heights that expand early gaps
  and compress WideSearch; labels mitigate but visual rhetoric still outruns
  comparability.
- Missing cost accounting: no VeriMax episode counts, scorer/auditor token overhead,
  checker fan-out cost, or latency distributions. A method buying +15-18 points
  with extra episodes plus auxiliary models needs dollars-per-solved-task,
  not rounds alone.
- Threshold and loop fragility are described, not ablated: fixed tau, scorer
  calibration, auditor error modes, stall-guard definition, and return-best-below-
  threshold at exhaustion. A miscalibrated scorer either wastes episodes
  or prematurely accepts a partial-constraint candidate.
- Snapshot-relativity of "verifiable" tasks: uniqueness and pruning hold
  in Wikidata snapshot K and the checked base graph, not the live web.
  Questions can drift, admit new answers, or become unanswerable; caching insulates
  evaluation from drift but also distances it from deployment reality.
- Audit evidence is illustrative, not quantitative: Appendix A gives two passes
  (Shared Place, Unnamed Authors) and one recorded rejection (Director Reference)
  with fields missing / hub_named / direction_errors / answer_leaked / ok,
  explicitly "not re-audited" with no precision/recall or uniqueness proof.
  The false-accept rate of the synthetic pipeline is therefore unknown.
- RL penalty edge cases: all-wrong groups and zero-variation correct subsets receive
  no efficiency signal, and within a uniformly long correct group waste goes
  unpenalized. "Shortest correct gets zero deduction" rewards the luckiest short
  success, not necessarily the most evidence-grounded one.
- Base-model confound: 35B-A3B gets post-training only from Qwen3.6-35B-A3B while
  4B/9B get mid-training plus SFT plus RL from Qwen3.5 bases. Cross-size claims
  conflate base capability with recipe value.
- Leakage and hardness coverage are partial: blocking Hugging Face access helps,
  but train-on-synthetic-distribution overfitting remains untested, and LoHoSearch
  at median 967 chars tests one long-clue regime in English only.

## Applicability
- Directly reusable: unified harness with forced finalization and bounded rollback
  budgets; overlap-aware Search that surfaces pool exhaustion as an observation;
  goal-conditioned Visit extraction with clean-text fallback and a per-run off switch;
  per-question adaptive efficiency rewards restricted to correct rollouts;
  episode-level verify-then-continue instead of mid-episode summarization.
- Do not port blindly: fixed-threshold gating without calibration, multi-agent fan-out
  where per-clue checkers multiply tool cost, snapshot-conditional uniqueness treated
  as a correctness guarantee, or round counts treated as cost.
- **Relevance to my work**
  - AI/ML engineering: adopt the correct-only SOL penalty and turn-local reliability
    penalty as templates for RL on tool use; recompute bounds per prompt from correct
    rollouts, count assistant turns rather than tokens, and keep protocol penalties
    separate from answer-correctness rewards.
  - Agentic systems: trial VeriMax-style episodes — candidate, evidence-grounded score,
    audited compact state or fresh start — before building fancier memory; use
    the summary-vs-discard-all gap test to measure whether carried state helps.
  - Elisity data platform: reuse answer-first constraint graphs plus audit fields
    (missing / hub_named / direction_errors / answer_leaked) for versioned,
    verifiable eval-task generation from entity snapshots, with uniqueness re-checks
    before each release and model-independent request-keyed caching for repeatable,
    drift-insulated agent evals.

## What this changes
- Shifts emphasis from bigger demonstrations to better supervision units: span-level
  retention plus correct-only length shaping shows longer training traces can teach
  shorter, more decisive evaluation behavior rather than verbosity.
- Elevates inference-time verification to a first-class scaling axis alongside
  parameters and training tokens; VeriMax deltas here rival many model upgrades,
  albeit at unreported compute cost that must now be measured as standard.
- Raises the bar for synthetic-task work: snapshot-pinned uniqueness checks,
  query-preserving Refinement controls, and runtime-fixed ablations should become
  expected rather than exceptional.
- Does not change deployment calculus yet: without calibrated cost and latency
  and live-web non-cached evaluation, MaxSail is a recipe and harness reference,
  not a drop-in production architecture.

## Verdict
- Strongest elements — harness discipline, audit schema, correct-only adaptive penalty,
  and depth-vs-breadth decomposition — are sound and portable even if headline
  rankings attenuate under strictly controlled backends and judges.
- Weakest elements — unvalidated reliability weighting, snapshot-relative guarantees,
  missing VeriMax cost, and non-comparable cross-system tables — argue against
  wholesale adoption of the system or its scores at face value.
- Practical path: replicate harness behaviors and reward shaping on one internal
  research-agent workload, run summary vs discard-all vs verify-then-continue
  with cost-per-solved-task tracked, and consider checker fan-out only after depth
  is saturated. Verdict: **trial**
