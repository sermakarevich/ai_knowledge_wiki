> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Arms, Candidates, Rollouts, Selection and Seed Prompt
**In one sentence:** GUARD uses M=2 candidates per round with 2× execution / 1× critic rollouts, an argmax Â_m plus Soft-HURT gate, and a shared seed prompt s0 whose Round-1 contrastive evolution (R1=109.31 vs R2=55.06) sets the next round's strategy prompts.
## Key points
- GUARD uses M=2 candidates per round with 2× execution and 1× critic adaptive rollouts, versus K=2 for GEPA and Meta-Harness and 1 for Hermes+ and RRSI.
- GUARD selects by arg max Â_m plus a Soft-HURT gate, versus unconditional append/edit (Hermes+), unconditional rewrite (RRSI), per-instance Pareto-frontier argmax (GEPA), and best self-scored candidate ungated (Meta-Harness).
- GUARD's adaptation feedback is a 2-layer checklist self-review with Δhurt + Δgap, pinning, and an m+/m− pool, at 2,315 hosted characters versus 4,538–10,013 for the other evolving arms.
- On the procedural SOP sub-table (PC01, PC03, PC04), GUARD is the best persistent arm per column with 0.830 Proc. Task, 0.900 Proc. Mech., 0.901 Proc. Upd., and 0.000 Proc. Poll.
- Paired per-family differences (12 families) give GUARD positive mean gains on Mech., Upd., and W.Prec. against every baseline with zero W.Prec. or Poll. family losses, with unadjusted p=0.016 on Mech. and p=0.031 on W.Prec. vs. RRSI and none surviving Holm correction across all 18 comparisons.
- All hosted/controlled runs use one Gemini 4 configuration per role, while teacher–student distillation harnesses pair a gemini-3.8-flash student solver with claude-opus-5-5 on Vertex AI as reviewer, distiller, and ContrastEvolve model.
- In the worked Round-1 example every candidate gets the same byte-identical seed prompt s0, candidate m1 (S̄1=93.75, R1=109.31, one helped and no hurt) is promoted over m2 (S̄2=68.75, R2=55.06, one helped and three hurt), and the evolver contrasts m+ = m1 with m− = m2 into the two Round-2 strategy prompts.
---
## Arms, candidates per round, rollouts, selection and feedback
**Covers:** Arm comparison table (Cands./Rd., Adapt. Rollouts, Selection & Gate Rule, Adaptation Feedback Signal, Hosted Chars)

| Arm | Cands./Rd. | Adapt. Rollouts | Selection & Gate Rule | Adaptation Feedback Signal | Hosted Chars |
|---|---|---|---|---|---|
| No-Evolve (W0) | 0 | 0 | Static base harness | None (zero-shot ReAct / base harness) | 0 |
| Hermes+ / MemToolAgent | 1 | 1× online | Unconditional append/edit | Agent-initiated memory & skill writes | 6,989 |
| RRSI [45] | 1 | 1× online / stage | Unconditional rewrite (no val. split) | Self-critic Failure Mode Diagnosis + pruner | 10,013 |
| GEPA [1] | K=2 | 2× (exec.) / 1× (critic) | Per-instance Pareto frontier argmax | Reflective trace critique on non-dominated tasks | 5,123 |
| Meta-Harness [20] | K=2 | 2× (exec.) / 1× (critic) | Best self-scored candidate (ungated) | Proposer–judge search over raw trace archive | 4,538 |
| GUARD (Ours) | M=2 | 2× (exec.) / 1× (critic) | arg max Â_m + Soft-HURT gate | 2-layer checklist self-review (exec. or critic), Δhurt + Δgap, pinning, m+/m− pool | 2,315 |

## Procedural SOP sub-table (Table B.3)
**Covers:** Table B.3, PAST-Bench procedural SOP sub-table across PC01, PC03, PC04 (Figure 3(a)); bold marks the best persistent arm per column

| Arm | Proc. Task | Proc. Mech. | Proc. Upd. | Proc. Poll.↓ |
|---|---|---|---|---|
| No-Evolve (W0) | 0.427 | 0.443 | 0.214 | 0.000 |
| Hermes+ | 0.808 | 0.780 | 0.529 | 0.000 |
| RRSI [45] | 0.714 | 0.508 | 0.841 | 1.000 |
| GEPA [1] | 0.815 | 0.761 | 0.464 | 0.000 |
| Meta-Harness [20] | 0.677 | 0.516 | 0.824 | 1.000 |
| GUARD (Ours) | 0.830 | 0.900 | 0.901 | 0.000 |

## Paired per-family differences (Table B.4)
**Covers:** Table B.4, paired per-family differences on PAST-Bench, GUARD minus each persistent baseline (12 families)

> "GUARD achieves positive mean gains on Mech., Upd., and W.Prec. against every baseline with zero W.Prec. or Poll. family losses; exact two-sided sign tests reach unadjusted p < 0.05 on Mech. (p = 0.016) and W.Prec. (p = 0.031) vs. RRSI, with none surviving Holm correction across all 18 comparisons."

| Comparison | Task | Mech. | Upd. | W.Prec. | Poll.↓ |
|---|---|---|---|---|---|
| vs. Hermes+ | +0.002 (4/5/3) | +0.037 (5/5/2) | +0.133 (6/5/1) | +0.052 (1/11/0) | +0.000 (0/12/0) |
| vs. RRSI | +0.045 (6/5/1) | +0.153 (7/5/0) | +0.023 (6/5/1) | +0.339 (6/6/0) | −0.333 (4/8/0) |
| vs. GEPA | −0.004 (1/6/5) | +0.041 (4/6/2) | +0.148 (4/6/2) | +0.057 (3/9/0) | +0.000 (0/12/0) |
| vs. Meta-Harness | +0.042 (5/5/2) | +0.139 (6/5/1) | +0.021 (5/5/2) | +0.297 (5/7/0) | −0.333 (4/8/0) |

Note: "mean differences computed from unrounded per-family scores before rounding to three decimals" and counts are "better/tied/worse counts".

## Reproducibility, hyperparameters, and budgets (B.3)
**Covers:** §B.3, model identifiers, decoding parameters, and budgets

- Hosted EvoHarnessBench uses an 8-step rollout cap with B_W = 2,600 characters; Drift Gauntlet uses B_W = 3,800 characters per observable interface signature; the controlled dual-axis ITSM Propose-stage ablation uses a 25-turn cap, B_W = 4,201 characters, 32,768 solver and 65,536 distiller/reviewer output tokens (Table C.8).
- Primary single-model Gemini 4 configuration for every role; for teacher–student distillation harnesses (§5), PAST-Bench, the five-domain local EvoHarnessBench gym (15-turn cap), and the two professional suites pair a gemini-3.8-flash student solver with claude-opus-5-5 on Vertex AI as reviewer, distiller, and ContrastEvolve model (2,048–4,096 output tokens for pre-execution checklist derivation, review, and ContrastEvolve; 4,096–8,192 for distillation and repair).
- "No temperature reaches the paired teacher–student endpoints or the hosted EvoHarnessBench relay, whereas the Drift Gauntlet runner forwards explicit temperatures to Gemini 4 (solver rollouts 0.2; pre-execution checklist derivation and Layer-2 grading 0.0; GUARD distiller candidates 0.65, with 0.8–0.9 on empty or duplicate retries; in-round [iff] repair 0.25; ContrastEvolve 0.2; baseline proposers 0.2–0.5)."
- B_W is 2,500 characters in the local gym, 2,400 per skill body (1,900 per memory entry) on PAST-Bench, and 4,200 characters of playbook body excluding the Output Contract (5,600 after an [iff] repair) in the professional suites.
- "Boxes B.1–B.2 summarize the remaining prompt templates (complementing s0 and ContrastEvolve output in Boxes B.3–B.4); we plan to release reference harness code, pre-execution checklist self-reviewers, and prompt templates, subject to approval."

## Prompt templates (Boxes B.1–B.2)
**Covers:** Box B.1 (checklist derivation, Layer-2 grader, PAST-Bench critic) and Box B.2 (distill wrapper, ContrastEvolve meta-prompt)

Box B.1:
- (a) Pre-execution atomic checklist derivation, "cached once before execution from public inputs only": "Given ONLY the user prompt, visible tool declarations, and public schema (no trajectories or verifiers), decompose the request into concrete atomic binary sub-requirements (req_1, req_2, . . . ) covering clean execution, valid schema identifiers, idempotent mutations, and explicit prompt constraints. Return JSON [{"id": "req_k", "desc": "..."}]."
- (b) Layer-2 per-criterion semantic self-reviewer ("an unparseable verdict counts as failed or falls back to deterministic trace checks"): "Using ONLY user_prompt, schema_summary, tool_trace / sandbox row deltas, and final_response, grade each pre-registered criterion in frozen_sub_requirements. Reply strictly with JSON {"passed": true|false, "why": "<evidence from trace and output>"}."
- (c) PAST-Bench four-criterion critic ("one joint pass over the incumbent and M = 2 candidates"): "Score the incumbent and each candidate memory/skill state on [0, 100] across four criteria: (1) grounding in session history without hallucinated preferences, (2) exact format/SOP step fidelity, (3) explicit scope/recipient [iff] boundaries avoiding episodic pollution, and (4) complete replacement of superseded rules. Return per-family strict and continuous scores plus helped/hurt indicators."

Box B.2:
- (a) Distill(s_{t,m}, B_{t,g}, W_{t−1,g}) request wrapper ("≤ B_W chars, active ledger window L_max"): "### DISTILLER STRATEGY PROMPT: <s_{t,m}> | ### INCUMBENT PLAYBOOK: <W_{t−1,g}> | ### REGRET & CONTRAST BUNDLE: (1) wrap_in_iff_guard (Δhurt,t > 0), (2) add_method_and_check (Δhurt,t = 0, Δgap,t > 0), (3) pin_mastered (Priority_t = 0, pinned in-variants), (4) grounded (τ+, τ−) trace contrasts, and (5) active deduplicated rejection_ledger entries (do not re-emit verbatim)."
- (b) ContrastEvolve meta-prompt ("all task/episode IDs scrubbed to <TASK_ID>"): "Given the strategy prompt, playbook excerpt, and scrubbed metrics (R_m, |Q_m+|, |Q−|) of the BEST candidate (m+) and WORST candidate (m−) in round t, extract causal learnings explaining why m+ outperformed m−", rewriting both prompts into '{"learnings": [...], "updated_best_prompt": "...", "updated_worst_prompt": "..."}' "so candidate 1 amplifies m+'s scoped structure while preserving pinned rules and candidate 2 repairs m−'s over-broad triggers into strict [iff <precondition>] guards."

## Shared seed prompt and one evolution step (B.4, Boxes B.3–B.4)
**Covers:** §B.4, Box B.3 shared seed prompt s0 (Eq. (6)), and the first-round worked example with Box B.4

- "In Round 1, every candidate in the pool receives the same strategy prompt s0 (SHARED_SEED_PROMPT, Eq. (6))"; "s0 is written once, before any task is seen, and names no benchmark, domain, tool, or task; in its wording, the champion is the incumbent playbook W_{t−1}."
- Box B.3, shared seed prompt s0, verbatim:

> "Diagnose the champion's dominant behavioral failure mode from its execution traces and failure report before designing anything. Then propose exactly ONE harness mechanism (prefer a skill: a SKILL.md workflow plus at most one small script) that directly removes that failure mode. Keep the mechanism narrow and guarded with explicit [iff <precondition>] scope so it cannot fire on tasks the champion already solves. Validate it on a small fix slice plus a guard slice before emitting it."

- Worked example: "each candidate is generated by a separate distiller call in which s0 fills the strategy-prompt field, while the incumbent playbook, the regret bundle, and the rest of the request are shared; the two Round-1 requests were therefore byte-identical (the runner asserts this), and the two candidates differed only through sampling."
- Under execution scoring on the round's four source tasks, "the incumbent averaged S̄ = 75.00 points. Candidate m1 averaged S̄1 = 93.75 (S̄1strict = 84.375) with one helped and no hurt tasks (pool reward R1 = (84.375 + 14 · 93.75) − 3.5(0) + 1.5(1) = 109.31, Eq. (8)), and candidate m2 averaged S̄2 = 68.75 (S̄2strict = 46.875) with one helped and three hurt tasks (R2 = (46.875 + 14 · 68.75) − 3.5(3) + 1.5(1) = 55.06)."
- "The gate promoted m1 under Soft-HURT with zero hurt tasks (net gain 18.75 points), and the evolver contrasted m+ = m1 with m− = m2."
- "Its two rewritten prompts became the candidate strategy prompts of Round 2. Both keep the structure of s0 (diagnose, propose one mechanism, validate on a fix slice and a guard slice): s2+ keeps the opening instruction of s0 verbatim and adds the scoping and content rules that separated m1 from m2, while s2− narrows the edit to the single most frequently failing tool call and lists what to stop doing."
- Box B.4 (Contrastive evolver output after Round 1) begins in the chunk but its body is not included in the chunk text.
**Covers:** chunk 18-arm-cands-rd-adapt-rollouts-selection (arm/candidate/rollout/selection tables, Tables B.3–B.4, §B.3–B.4 with Boxes B.1–B.3 and Box B.4 header)
