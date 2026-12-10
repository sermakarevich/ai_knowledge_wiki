> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Rubric and Experiment Rounds Setup
**In one sentence:** Reported experiments fix round counts per benchmark (1 per episode/stage/block on PAST-Bench, EvoHarnessBench, and Drift Gauntlet; 3 adaptation rounds on professional suites) with 1–2 evaluation replicates, while hosted EvoHarnessBench and Drift Gauntlet rollout controls use error-free aggregation, memoized playbook-scoped rollouts, and signature routing to isolate GUARD's gains.
## Key points
- All reported experiments fix round counts despite early-stopping support (< 0.5-point macro gain with < 2 net-helped tasks, no group promoted, or Tmax = 5): 1 per teach/update episode on PAST-Bench, 1 per stage adapt (vk) on EvoHarnessBench, 1 per online task block on Drift Gauntlet, and 3 adaptation rounds (R1–R3 from R0 = W0) on the two professional suites.
- Main-text and local-gym suites use Nrep = 1 and the two professional suites use Nrep = 2 evaluation replicates per task.
- Hosted EvoHarnessBench uses unified Gemini 4 with an 8-step agent budget per task, Layer 1 verifying final answers and state mutations and Layer 2 grading cumulative stage tasks (12, 16, and 18 at v1–v3), with a single re-execution pass leaving 0 errored records in all six final 43-task rows.
- All five hosted GUARD configurations beat the top external baseline (74.52%, Meta-Harness): the reported M=2 main arm at 80.80%, original-distiller control at 75.57%, initial one-layer run at 75.98%, fixed-persona M=2 variant at 76.69%, and M=4 operator pool at 76.42%.
- On Drift Gauntlet, each task exposes a pre-execution observable environment/schema signature (bfcl, sciworld, or bird:<db_id>) bounded to 3,800 characters at both start and end of the system prompt, with held-out evaluation drawing one rollout per task at solver temperature 0.2 memoized by task and rendered playbook.
- A symmetric 2 × 3 routing control shows signature routing alone does not explain GUARD: GEPA and Meta-Harness with routing drop to 71.55% and 71.08% macro means, while GUARD with a single global playbook still reaches 72.35%, so Analyze, Propose, and Soft-HURT account for 74% of GUARD's total gain over W0.
- No arm reads held-out sessions, test splits, drift boundaries, or grader files, and PAST-Bench persistent arms use Hermes+ with gemini-3.8-flash solver and claude-opus-5-5 optimizer/judge.
---
## Rounds and replicates
**Covers:** evaluation rubric (Table C.2) and experiment rounds setup

Source wording:

> "Although the reference runner supports early stopping (< 0.5-point macro gain with < 2 net-helped tasks, no group promoted, or 𝑇max = 5), all reported experiments fix the round count: 1 per teach/update episode on PAST-Bench; 1 per stage adapt ( 𝑣𝑘 ) on EvoHarnessBench (v1–v3, and v1–v4 on ITSM); 1 per online task block 𝑘 ∈ {1, . . . , 𝐾 } on Drift Gauntlet ( 𝐾 ∈ {2, 3, 4}); and 3 adaptation rounds (R1–R3 from baseline R0 = 𝑊0 ) on the two professional suites."

Replicates:

> "Main-text and local-gym suites use 𝑁rep = 1 and the two professional suites use 𝑁rep = 2 evaluation replicates per task."

## Benchmark rollout notes: EvoHarnessBench
- Unified Gemini 4 with 8-step agent budget per task on hosted EvoHarnessBench.
- Layer 1 verifies a final answer and required state mutations; Layer 2 grades task-derived criteria on cumulative stage tasks (12, 16, and 18 at v1–v3).
- Identical single-re-execution pass re-ran relay/tunnel infrastructure outages across every arm under unchanged harness state before aggregating Table 2.
- Result: 0 errored records in all six final 43-task rows; 6 infra-errored records occurred only in intermediate cell (Cohort v1, 𝐻𝑣2), which enters no reported column.
- Scores: M=2 main arm 80.80% (Table 2), original-distiller control 75.57%, initial one-layer run 75.98% (Table 4), fixed-persona M=2 variant 76.69%, M=4 operator pool 76.42% — all above top external baseline 74.52% (Meta-Harness).

## Benchmark rollout notes: Drift Gauntlet
- Single-model Gemini 4, seed 42.
- Every task exposes a pre-execution observable environment/schema signature (bfcl, sciworld, or bird:<db_id>) without any hidden block index or group label.
- Each signature's section is bounded to 3,800 characters and placed at both the start and end of the system prompt.
- BIRD groups use different databases and domain drift spans three environments, so signatures separate topic/domain drift groups; BFCL-Miss and BFCL-Base share bfcl and test within-signature opposing shifts via the 10-sample replay buffer.
- Held-out evaluation draws one rollout per task (solver temperature 0.2) and memoizes it by task and rendered playbook for every arm, avoiding the artificial −0.59pp apparent forgetting from repeatedly re-sampling constant 𝑊0 at temperature 0.2 (3-pass 𝑊0 mean 69.86% ± 0.18pp).
- Routing control (symmetric 2 × 3): GEPA with same signature routing → 71.55% macro mean (𝐹 = −2.78pp, with −13.33pp forgetting on workflow drift); Meta-Harness → 71.08%; GUARD with single global playbook (no signature routing) → 72.35% (Δ𝐾 = +2.44pp, Δ̄ = +2.25pp, 𝐹 = 0.00pp).
- Conclusion stated in chunk: "Analyze, Propose, and Soft-HURT account for 74% of GUARD's total gain over 𝑊0."
- Local five-domain gym (Table C.5): semantic reviewer grades structured execution, entity-grounding, policy-completeness, and outcome-verification predicates directly with deterministic trace fallbacks.

## Comparison with prior RSI frameworks (B.1) and baselines breakdown (B.2)
- "Table B.1 summarizes representative recursive self-improvement (RSI) methods and environments discussed in §3 across their optimization targets, closed-loop stability mechanisms, and adaptation and active-context scalability."
- Table B.1 legend: "Checkmarks (✓), crosses (✗), and ✓ mark full presence, absence, or partial support; † marks baselines evaluated here."
- Scalability pairs adaptation cost (𝑇 rounds, 𝑄 tasks, 𝑀 or 𝐾 candidates) with active context/archive growth in 𝑇 (§4.3, Appendix B.5).
- "No arm reads held-out sessions, test splits, drift boundaries, or grader files (per-arm configurations and hosted playbook sizes in Table B.2; procedural PAST-Bench breakdown in Table B.3)."
- "On PAST-Bench (all persistent arms on Hermes+ with gemini-3.8-flash solver and claude-opus-5-5 optimizer/judge), RRSI [45] reflects on visible trajectories and rewrites memory and skill files after each teach or update episode (omitting its validation-split score-band gate because families expose..."

**Covers:** evaluation rubric (Table C.2) and experiment rounds setup
