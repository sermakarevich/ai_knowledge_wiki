> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SKILL.md Size Analysis: EvoSkill Words vs EfficientSkill
**In one sentence:** EfficientSkill compresses SKILL.md word counts well below EvoSkill levels on every model-benchmark pair while cutting input tokens and serving cost, by first learning a working skill and only then pruning it under a validation-accuracy guard.
## Key points
- On MATH-500, SKILL.md shrinks from EvoSkill to EfficientSkill as 1,157 → 649 (Claude Opus 5.5), 1,073 → 863 (Gemini 3.8 Flash), 1,111 → 781 (Grok 4.1 Fast), and 1,134 → 757 (Gemma 4 26B).
- On ALFWorld, SKILL.md shrinks 1,175 → 500 (Opus), 1,135 → 656 (Gemini), 1,265 → 753 (Grok), and 1,341 → 880 (Gemma), with input-token changes of −65.3%, −54.6%, −29.9%, −36.9%.
- On SPREADSHEETBENCH, SKILL.md shrinks 1,521 → 785 (Opus), 1,271 → 521 (Gemini), 908 → 703 (Grok), and 1,198 → 698 (Gemma), with serving-cost changes of −32.8%, −25.3%, −54.3%, −64.2%.
- The paper attributes the gains to task-specific mechanisms: direct math derivation plus fewer code retries (MATH-500), compact search rules plus fewer navigation steps (ALFWorld), reusable helper functions plus fewer editing turns (SPREADSHEETBENCH).
- Rule 1 is "get the skill working before compressing": first run unconstrained repair to reach validation accuracy A*, then prune under ≥ 0.90 A*.
- Rule 2 is to move repeated code into helper scripts, avoiding prompt-body bloat and curbing inline scripting errors on programmatic tasks.
- Rule 3 is to cap output tokens to curb multi-turn drift (timeout spirals, uncached output generation, residual cached-read history costs); rule 4 is to re-optimize (re-run guarded pruning) for each target model because skills adapt to each model's verbosity and error profile.
- The limitation stated in the chunk is that guarded pruning gates on episodic output tokens E_out so packages stay pricing-agnostic, rather than optimizing provider-specific dollar cost; fixed-horizon workflows that expand prompt instructions |I| could in principle raise uncached input replay cost.
---
## SKILL.md words (EvoSkill → Ours) with input-token and serving-cost change
**Covers:** chunk 04-model-skill-md-words-e-vo-s, SKILL.md word-count table

| Benchmark (mechanism) | Model | SKILL.md Words (EvoSkill → Ours) | Input Tok. Change | Serving Cost Change |
|---|---|---|---|---|
| MATH-500 (Direct math derivation + fewer code retries) | Claude Opus 5.5 | 1,157 → 649 | −36.1% | −51.9% |
| MATH-500 (Direct math derivation + fewer code retries) | Gemini 3.8 Flash | 1,073 → 863 | −56.2% | −63.9% |
| MATH-500 (Direct math derivation + fewer code retries) | Grok 4.1 Fast | 1,111 → 781 | −8.4% | −12.1% |
| MATH-500 (Direct math derivation + fewer code retries) | Gemma 4 26B | 1,134 → 757 | −58.2% | −55.1% |
| ALFWorld (Compact search rules + fewer navigation steps) | Claude Opus 5.5 | 1,175 → 500 | −65.3% | −64.6% |
| ALFWorld (Compact search rules + fewer navigation steps) | Gemini 3.8 Flash | 1,135 → 656 | −54.6% | −67.3% |
| ALFWorld (Compact search rules + fewer navigation steps) | Grok 4.1 Fast | 1,265 → 753 | −29.9% | −15.2% |
| ALFWorld (Compact search rules + fewer navigation steps) | Gemma 4 26B | 1,341 → 880 | −36.9% | −36.7% |
| SPREADSHEETBENCH (Reusable helper functions + fewer editing turns) | Claude Opus 5.5 | 1,521 → 785 | −25.5% | −32.8% |
| SPREADSHEETBENCH (Reusable helper functions + fewer editing turns) | Gemini 3.8 Flash | 1,271 → 521 | −17.0% | −25.3% |
| SPREADSHEETBENCH (Reusable helper functions + fewer editing turns) | Grok 4.1 Fast | 908 → 703 | −45.6% | −54.3% |
| SPREADSHEETBENCH (Reusable helper functions + fewer editing turns) | Gemma 4 26B | 1,198 → 698 | −65.6% | −64.2% |

Note from the chunk: "Full-prefix provider KV-caching costs (31–75% savings on 10/12 pairs), tools.py word counts, and Phase 2 optimization payback appear in Appendices B.2–B.4 (Tables 5, 8, and 9)."

## SpreadsheetBench convergence pattern
**Covers:** chunk 04-model-skill-md-words-e-vo-s, SPREADSHEETBENCH loop description

- On SPREADSHEETBENCH, EfficientSkill converges to an "inspect → compute-and-verify → submit loop (93.2% of Opus runs finish in 3 turns)" backed by verification helpers.
- Across non-Opus SPREADSHEETBENCH models, this "cuts both turns (18–37%) and tokens per turn (24–42%), while Opus halves per-turn output (−52%; App. B.3)."

## Two-phase resolution (why not penalizing tokens early)
**Covers:** chunk 04-model-skill-md-words-e-vo-s, two-phase explanation

- "Yet penalizing token use too early backfires, because learning an unfamiliar task initially requires both success and failure trajectories to see what works well."
- "EfficientSkill resolves this in two phases: Phase 1 learns a working skill without token limits, and Phase 2 refines that skill and its helper tools to produce shorter, token-efficient trajectories while keeping validation accuracy near its peak."
- "Across four models and three benchmarks, replacing brittle patches with compact skills and reusable code helps agents generalize, raising mean test accuracy on every benchmark."
- "At the same time, trajectories with fewer turns and less generated output cut serving cost in every setting, even under full-prefix caching, which discounts only re-read history."
- "Optimizing skills for token-efficient execution improves reliability rather than trading it away, once optimization first learns how to solve a task before learning how to solve it concisely."

## Practical takeaways
**Covers:** chunk 04-model-skill-md-words-e-vo-s, Section 7 Practical Takeaways

1. "Get the skill working before compressing: First run unconstrained repair to reach validation accuracy A*, then prune under ≥ 0.90 A*."
2. "Move repeated code into helper scripts: On programmatic tasks, moving deterministic inspection, parsing, and verification code into workspace modules avoids prompt-body bloat and curbs inline scripting errors."
3. "Cap output tokens to curb multi-turn drift: Bounding episodic output enforces compact multi-turn workflows, curbing timeout spirals, uncached output generation, and residual cached-read history costs."
4. "Re-optimize for each target model: Because learned skills adapt to each model's verbosity and error profile at modest Phase 2 cost, re-run guarded pruning when switching models."

## Conclusion and limitations (as present in this chunk)
**Covers:** chunk 04-model-skill-md-words-e-vo-s, Section 8 Conclusion and Limitations fragment

- "When skill optimizers chase accuracy alone, they keep patching edge cases until over-fitted skills pull agents into hesitant deliberation and costly retries."
- Limitation: "Guarded pruning gates candidate acceptance on episodic output tokens E_out so learned packages remain pricing-agnostic across providers, rather than optimizing a provider-specific dollar-cost objective."
- Limitation context: "Although output compression and turn reduction lowered both uncached and full-prefix cached serving costs across all 12 evaluated pairs, fixed-horizon workflows where a candidate substantially expands prompt instructions |I| could in principle raise uncached input replay cost; gating directly on weighted API spend is a straightforward extension."
- Limitation context: "Both phases query Claude Opus 5.5 as the reflective meta-optimizer under a shared 5,000-token output cap."
- Limitation context: "target-model rollout spend (C_prune) is under $3.60 on 8 of 9 non-Opus runs" while "Opus meta-optimizer calls add ≈ $1.80–$9.36 per run."
- Limitation context: "when unconstrained EvoSkill expands SKILL.md past 900 words on SPREADSHEETBENCH, the 5,000-token cap truncates trailing tools_py drafts (though trace audits in Appendix D.2 show missing-tools errors affect ≤ 1.1 accuracy points)."
