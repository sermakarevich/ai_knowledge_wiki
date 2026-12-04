[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Token Reduction Results (Mean Body −39.0%)
**In one sentence:** SkillReducer achieves 48.0% mean description-token reduction and 39.0% mean body-token reduction with 26.8% mean end-to-end input savings, scaling to 77.5% core reduction on wild skills at a one-time cost of ~$14–18 for 600 skills.
## Key points
- Stage 1 description compression achieves 48.0% mean token reduction (median 59.0%, 95% CI: [45.2%, 50.8%]) over N=600 skills.
- Directly compressed descriptions (N=171) achieve 56.5% mean reduction, while generated-then-compressed descriptions (N=429 with missing or short ≤40-token descriptions) achieve 44.6% reduction measured relative to the generated description.
- Stage 2 body compression achieves 39.0% mean token reduction (median 43.0%, 95% CI: [36.2%, 41.8%]), saving an average of ~1,000 tokens per skill.
- On SkillsBench (84 of 87 tasks successfully compressed), body tokens drop from 359K to 84K, a 75.0% mean per-task reduction, because curated skills have longer, more compressible bodies.
- On a stratified sample of 200 wild skills from 55,315 (198 successful), mean core reduction is 77.5% (median 81.5%), rising with length: 58.8% tiny (<500 tokens), 79.1% medium (1–3K), 89.1% large (>3K), and 95.8% extra-large (>10K tokens).
- Expected body cost using empirical core ratio ρ=0.383 and reference loading rate p=0.3 is (ρ + p(1−ρ)) · |s.b| = 0.568 · |s.b|, a 43.2% reduction before core compression, with confirmed mean end-to-end input savings of 26.8% and no output inflation (+1.7% mean, −0.3% median).
- Compression costs ~20–40 LLM calls per skill, or ~$14–18 for 600 skills at ~$0.3/M input tokens, a one-time expense amortized within a few hundred invocations per skill.
---
## Description compression (Fig. 4)
171 skills with existing descriptions were compressed directly, achieving 56.5% mean reduction:

| Group | N | Mean reduction |
|---|---|---|
| Overall | 600 | −48.0% |
| Compress Only | 171 | −56.5% |
| Generate + Compress | 429 | −44.6% |

> "The remaining 429 had missing or short descriptions (≤40 tokens): we first generate a description from the body, then compress it; the 44.6% reduction is measured relative to the generated (not original) description, reflecting additional compressibility in LLM-generated text."

> "Overall, Stage 1 achieves 48.0% mean description token reduction (median 59.0%, 95% CI: [45.2%, 50.8%])."

## Body compression
> "Body compression achieves a mean token reduction of 39.0% (median 43.0%, 95% CI: [36.2%, 41.8%]), saving an average of ∼1,000 tokens per skill."

> "On SkillsBench (84 of 87 tasks successfully compressed), body tokens drop from 359K to 84K (75.0% mean per-task reduction), as these curated skills tend to have longer, more compressible bodies."

## Scalability to wild skills
Stage 2 Gate 1 (compression + faithfulness check, no task evaluation) applied to a stratified sample of 200 skills from the 55,315 Wild dataset (198 successful), stratified by body length and file structure:

| Skill size | Mean core reduction |
|---|---|
| Tiny (<500 tokens) | 58.8% |
| Medium (1–3K tokens) | 79.1% |
| Large (>3K tokens) | 89.1% |
| Extra-large (>10K tokens) | 95.8% |
| All sampled (198) | 77.5% mean, 81.5% median |

> "Faithfulness verification passes for 74.7% (148/198) of sampled skills."

> "The higher compression rates compared to the evaluation set (77.5% vs. 39%) are partly due to the absence of Gate 2 feedback (which promotes items back to core, reducing compression) and partly due to the composition of wild skills: longer bodies offer more redundancy to remove."

## End-to-end token savings and cost
> "Using our empirical core ratio ρ=0.383 and a reference loading rate p=0.3 (from Gate 2 tool-call logs; see Proposition 2 in Appendix E for the formal derivation), the expected body cost is (ρ + p(1−ρ)) · |s.b| = 0.568 · |s.b|, a 43.2% reduction before core compression."

> "An end-to-end analysis confirms mean input savings of 26.8% in the best case, without inflating agent output (+1.7% mean, −0.3% median)."

> "SKILLREDUCER requires ∼20–40 LLM calls per skill; at the average rate of commonly-used low-cost open-source models (∼$0.3/M input tokens), compressing 600 skills costs ∼$14–18, a one-time expense amortized within a few hundred invocations per skill."

## RQ1 finding
> "Finding: RQ1: SKILLREDUCER achieves 48% description compression and 39% body compression, with end-to-end savings of 26.8%. Compression scales to wild skills (77.5% on 198 samples) and is economically viable ($14–18 for 600 skills)."

**Covers:** Fig. 4 token-reduction results through RQ1 finding (description 48.0%, body −39.0%, SkillsBench 359K→84K, wild-scale 77.5%, end-to-end 26.8%)
