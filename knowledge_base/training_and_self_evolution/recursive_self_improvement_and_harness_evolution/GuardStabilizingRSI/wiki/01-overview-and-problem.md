[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview and Problem: Stabilizing Recursive Self-Improvement with Regret Guidance
**In one sentence:** GUARD is a closed-loop, grader-free framework that evolves a frozen-model agent's editable harness via pre-execution self-checks and directional regret, pinning mastered rules and gating edits so performance improves without forgetting or memory bloat.
## Key points
- Autonomous agents pair a frozen base model with an editable harness of prompts, skills, tool rules, and memory, and recursive self-improvement (RSI) adapts this harness from experience without weight updates.
- Self-editing without external graders often backfires because reflection and scalar scores conflate newly broken behavior with remaining unsolved gaps, causing local regressions, skill forgetting, and memory bloat.
- GUARD stands for Grader-free Unsupervised Environment Design [UED] with Adaptive Rule Distillation and is described as "a closed-loop framework for reference-free continual harness evolution."
- The key insight is "to decompose each task into pre-execution self-checks and guide harness updates via directional regret," grading trajectories against these checks each round.
- Each round pins mastered rules while prioritizing newly broken behaviors, selects among parallel candidate edits by critic-free group-relative fitness, and promotes an edit through a Soft-HURT gate only when gains outweigh regressions.
- At test time one frozen harness runs in a single pass, with candidate pooling, self-review, and gating turned off for standard single-run evaluation (pass@1).
- On Drift Gauntlet continual streams under single-model Gemini 4, GUARD is reported as improving monotonically at every checkpoint with "0 drops · 0 forget" and 73.2% (+3.3pp), while prior persistent harnesses oscillate and drop below the base agent.
---
## Paper identity
**Covers:** Title block and authorship

- Title: "GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance"
- Authors: Minghe Zhang, Xuetao Kang, Yifei Ming, Yanfei Chen, Han Yu, Yufan Zhuang and Chen-Yu Lee; affiliation "1 Google Cloud, * Equal contribution" for the first two authors.
- Identifier line in chunk: "arXiv:2611.23476v1 [cs.AI] 17 Nov 2026".
- Corresponding authors: minghezhang@google.com, xuetaok@google.com; "© 2026 Google. All rights reserved".

## Problem framing: frozen model plus editable harness
**Covers:** Introduction framing, RSI motivation

- Verbatim framing: "Autonomous AI agents pair a frozen base model with an editable harness of prompts, skills, tool rules, and memory."
- RSI is defined as adapting "this harness from experience without weight updates."
- Failure claim, verbatim: "yet self-editing without external graders often backfires: reflection and scalar scores conflate what an edit newly broke with what remains unsolved, causing local regressions, skill forgetting, and memory bloat."
- Practical motivation in chunk: the harness decides whether the model "checks the right state before acting, calls tools with valid arguments, recovers from failed commands, and carries useful rules across sessions."
- Hand-tuning scales poorly because "engineers can inspect only a small slice of failed runs, and fixed designs quickly go stale as tools, schemas, and user workflows change."
- RSI goal, verbatim: "aims to automate this loop by turning past experience into persistent edits that improve future runs."
- Constraint stated: "Because frontier models often sit behind black-box APIs with frozen weights and open-world tasks rarely provide ground-truth rewards for weight-space reinforcement learning," treating "the editable harness as a non-parametric policy around the frozen model offers a practical, inspectable way to improve agents after deployment."
- Prior offline approach noted: "Early automated methods search over prompts or agent code offline using labeled training splits before deployment," and "resulting static harnesses struggle when test-time" conditions shift.

## GUARD claim in abstract
**Covers:** Abstract definition of GUARD

- Full definition sentence: "We introduce GUARD (Grader-free Unsupervised Environment Design [UED] with Adaptive Rule Distillation), a closed-loop framework for reference-free continual harness evolution."
- Mechanism summary, verbatim: "Each round grades trajectories against these checks, pinning mastered rules while prioritizing newly broken behaviors, and selects among parallel candidate edits by critic-free group-relative fitness."
- Gating summary, verbatim: "A Soft-HURT gate then promotes an edit only when gains outweigh regressions, scoping specialized fixes to prevent over-triggering and guaranteeing non-regression on its gated buffer."
- Deployment summary, verbatim: "At test time, one frozen harness runs in a single pass."
- Outcome claim, verbatim: "Across benchmarks on memory, skill evolution, continual task streams, and domain reasoning, GUARD consistently improves performance without catastrophic forgetting or memory pollution while substantially cutting deployment token usage."

## Figure 1: continual harness evolution
**Covers:** Figure 1 caption and in-chunk chart labels

- Caption text in chunk: "Figure 1 | Continual harness evolution across shifting tasks. Left: On Drift Gauntlet [5] (four continual task streams under single-model Gemini 4), prior persistent harnesses oscillate across adaptation blocks and drop below the base agent as new edits overwrite earlier skills. Right: GUARD improves monotonically at every checkpoint with zero block drops and zero post-block forgetting."
- Chart labels preserved from chunk:

| Series | Label in chunk |
|---|---|
| Prior harnesses | "Oscillate & forget" |
| GUARD | "0 drops · 0 forget" |
| GUARD accuracy | "73.2% (+3.3pp)" |
| X-axis | "Continual block" with checkpoints 0, 1, 2, 3 |
| Y-axis | "Accuracy (%)" with ticks 68, 70, 72, 74 |
| Compared columns | "Base", "Meta-Harness", "RRSI", "GEPA", "Hermes+", "GUARD (Ours)" |

## Figure 2: GUARD loop
**Covers:** Figure 2 diagram labels and caption

- Caption text in chunk: "Figure 2 | GUARD: regret-guided continual recursive self-improvement of agent harnesses (Grader-free UED with Adaptive Rule Distillation). Adaptation phase (§4): across rounds, the frozen model executes tasks with the current harness while a reference-free self-reviewer checks simple task requirements on each trajectory; Analyze separates newly broken behaviors from remaining gaps and pins working rules; Propose compares passing and failing runs to write targeted rules that state when they apply; and Gate (Soft-HURT) keeps an update only when gains outweigh regressions while logging rejected edits so bad changes are not repeated. Test-time evaluation: candidate pooling, self-review, and gating are turned off, deploying the single frozen harness for standard single-run evaluation (pass@1 on all primary benchmarks, matching the base agent's rollout budget)."
- Loop title in chunk: "Reference-Free Continual Adaptation (Rounds t = 1 … T)".
- Four seams listed: "1 Self-Review / Within Round t", "2 Paired Regret / Analyze Seam", "3 Pool & Selection / Propose Seam (M ≥ 2 Slots, Seed s0)", "4 Soft-HURT / Gate Seam".
- Key formulas/labels preserved:
  - Rollout: "Incumbent Wt−1 + Frozen πθ → Rollout τ"
  - Checklist: "Turn-0 Checklist C(q) from Prompt"
  - Verdict: "Verdict r(τ, c) ∈ {0, 1}"
  - Priority: "Priority(c) = Δhurt + Δgap"
  - Pinning: "Rule Pinning / Keep proven rules"
  - Contrast pair: "[iff] & (τ+, τ−)"
  - Pool: "Prompts st,1…M ∈ Pt → Playbooks W(1…M) t"
  - Selection: "Fitness Am → ★ Winner Wt" and "ContrastEvolve (m+, m−) → Pt+1"
  - Gate: "Gain > Hurt + [iff] Repair", then "✓ Ship Wt → Wt" versus "↺ Keep Wt−1, log Lg"
  - Vault: "PLAYBOOK VAULT ← Round t + 1 : Read Updated Wt & Rejection Ledger Lg"
- Test-time column labels: "Frozen LLM πθ", "Evolved Playbook WT", "Test-Time Deploy (pass@1)", "Frozen WT + Frozen Base LLM πθ", "Self-Review: OFF", "M-Slot Pool: OFF", "Soft-HURT Gate: OFF", "Single Rollout (1×)", "O(1) Context Cost".
