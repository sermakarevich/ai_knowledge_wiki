> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact

## Claims vs. evidence
- Lightweight yet heterogeneous playbooks: strong.
  Median SKILL.md is 1,281 tokens / 120 lines; median artifact 25.43 KB / 3 files
  vs. mean 121 KB / 16 files; 703 items coded into 15 forms / 5 types.
  Embedding check (86.5% of 3,403 pairs <0.75; 0.9% >=0.85) supports diversity after 155-to-83 dedup.
- Effectiveness driven by model, not harness: moderate-strong.
  Same-DeepSeek-V4-Pro ablation turns gains negative (-5.9% to -9.4%) with harness spread within ~11%.
  Same Codex CLI flips 40/40 (GPT-5.5) to 0/40 (DeepSeek) activation.
  But Antigravity is excluded from the ablation (subscription auth), so parity is incompletely tested.
- Codex/GPT-5.5 +22.8% Detect Score, +43.2% Award, Pareto cost/runtime win: strongest cell, narrow claim.
  79/120 (65.8%) to 97/120 (80.8%), CI [57.5%,74.2%] to [73.3%,87.5%], 10k bootstraps, 3-repeat robustness.
  Yet it is the only universally triggered setup (40/40 audits, 27 skills, 119 reads),
  so the headline confounds skill quality with one model's instruction-following.
- Triggering is the key bottleneck: strong correlation, causal gap.
  Universal activation coincides with the only large gain; sparse activation with flat/negative deltas.
  Two anomalies are underexplained: Claude/Opus-4.8 gains +3.2% with 0/40 activations,
  OpenCode/GLM-5.1 gains +13.9% with only 3/40 — improvement without invocation
  suggests context-perturbation effects, not knowledge transfer.
- No uniform overhead; six-stage workflow preserved: mixed.
  Cost fragments conflict (Codex -5.24% vs. flagship +11.88%/+39.73% token deltas;
  runtime -3% to -29% by figure), and Award swings (Antigravity +94.1% on few high-value finds;
  OpenCode/DeepSeek -93.1%) reveal high variance behind narrow CIs.
  Precision mostly flat-to-down despite more findings filed.

## Genuinely new vs. repackaged
- New: first wild-collected audit-skill corpus (3.38M scanned to 83) with C1-C3 filters,
  staged URL/hash/manual dedup, and SKILL.md-compliance documented end to end.
- New: same-backend model-vs-harness separation for skills, plus triggering measured
  as explicit SKILL.md reads under metadata-only discovery rather than assumed usage.
- New: 57 paired activated-vs-baseline footprint mapping to knowledge/tool/workflow
  (Codex comprehensive, Gemini tool-only, OpenCode none), with early-vs-late load position
  and single-vs-chained modes (e.g., blockchain-auditor to bridges to erc20 to precision-math to proxies).
- Repackaged: lightweight/instruction-centric finding restates Anthropic under-500-lines guidance;
  checklist (65), heuristic rule (68), taxonomy (61) dominance is expected for audit playbooks.
- Repackaged: Slither (18) / Mythril (10) dominance, 88% tool-augmented but only 23% analyzer-backed,
  4-6-stage checkpoint workflows, and skewed coverage (reentrancy 41, arithmetic 40,
  access control 33; DeFi/MEV/governance long tail) confirm community bias rather than a new failure mode.

## Weaknesses and blind spots
- Single-run evaluation for most cells (admitted cost constraint); bootstrap CIs over 120 vulns
  mask run-to-run agent variance; repeats cover only the best cell (Codex x3),
  not fragile Award cells (Antigravity +94.1%, OpenCode -25.6%/-93.1%).
- Autonomous invocation blocks per-skill attribution: at most 27 of 83 ever fire,
  so ~56 skills are dead weight counted as "available"; no retrieval-quality
  or description-vs-content analysis, left explicitly to future work.
- Corpus and coding fragility: single marketplace query phrase, keyword filter for SkillsBench,
  wholesale GitHub inclusion, manual near-dedup, and agent-assisted open coding
  (GPT-5.4 coder, Claude Opus 4.6 reviewer, 15-round cap) with no inter-rater reliability —
  models taxonomize artifacts meant to steer models.
- Narrow benchmark: EVMBench only (40 tasks / 120 vulns), leakage risk waved as relative-effect;
  Solidity/EVM-only (C1) excludes non-EVM and ops risks; precision declines
  (three flagships within -6.5% to +7.4%; Codex +14.8% the exception) underplayed.
- Mechanism gap: no diagnosis of trigger failure (metadata quality, ranking, context budget),
  no false-positive triage cost, no human rating of report usefulness;
  Award inherits benchmark pricing without exploit validation.

## Applicability
- Direct transfer outside Solidity is limited: Slither/Aderyn/Semgrep subgraph,
  37-category taxonomy, and .vigilo scaffolds do not port as-is.
  The portable layer is the skill-design and triggering pattern.
- Model-capability-gates-skills cautions against shipping large libraries to weak backends:
  DeepSeek-V4-Pro reversal (-5.9% to -9.4%) predicts negative returns on cost-optimized models.
- The 0/40-yet-positive and 3/40-yet-+13.9% anomalies warn that with/without deltas
  overstate knowledge transfer; require activation-conditioned effects before claiming ROI.
- **Relevance to my work**
  - AI/ML engineering: adopt metadata-only discovery plus explicit-read activation logging;
    require activation-conditioned gains, precision, and cost per run before promoting any skill.
  - Agentic systems: treat triggering as first-class design — descriptions, routing matrices
    (RF07 in only 6 skills), early-vs-late load position, single-vs-chained invocation;
    instrument chains per task instead of adding knowledge tokens.
  - Elisity data platform: pilot audit-style playbooks (checklist + heuristic rules +
    report template + staged gates with evidence/exploitability validation) for pipeline
    and policy review, bound to capable backends plus deterministic validators,
    not to weak-model skill libraries.

## What this changes
- Ends uniform-benefit framing: skills are model-gated amplifiers that can hurt weak setups
  and inflate finding counts while precision stagnates.
- Redirects investment from authoring more skills (most of 83 never fire) to fixing discovery:
  description quality, trigger conditions (feature/protocol vs. always-on vs. intent),
  and harness support for staged loading.
- Supplies a reusable evaluation template — same-backend ablation, activation-volume table,
  trajectory-shift tests, footprint mapping — that should gate any "skills improve agents" claim.
- Downgrades cost optimism: Pareto wins are configuration-specific (Codex here),
  not a skill property; budget for mixed token increases and harness slowdowns
  (Antigravity +24.09% runtime, +11.90% cost).

## Verdict
- Useful narrow empirical baseline: one strong cell plus a well-evidenced bottleneck,
  weakened by single runs, no per-skill attribution, and partial-ablation generalization.
- Do not adopt the audit corpus or its +22.8% as a general expectation;
  do trial the triggering-first methodology on one internal workflow with activation-conditioned metrics.
- Overall call: **trial**
