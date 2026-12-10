[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The Three Skill Fields: ∑t∈Ti,f
**In one sentence:** Field-level attention shares are compared against token-share length baselines to show the name-field spike is not a length effect, description-length stratification and an Oracle-ND control both still leave a large all-field routing gap, and the appendix then starts training-data construction details.
## Key points
- Field attention share is defined as mean attention over tokens in field f normalized across fields, with the length baseline as the field's token share.
- For SR-Rank-0.6B on 75 queries, overall attention is 7.3% name vs 3.0% token share, 1.0% desc vs 0.5% share, and 91.7% body vs 96.5% share.
- The name field spikes to 26.3% at Layer 19 versus its 3.0% token share, while the final Layer 27 returns to 1.5% name, 0.4% desc, 98.1% body.
- Final-layer body attention exceeds its token share on 69 of 75 queries and is uncorrelated with absolute body length (r = 0.04).
- Stratified by GT-description length for Qwen3-Emb-8B on the ~80K pool, the nd→all-field Hit@1 gap stays large in every quartile, including +31.8pp in Q4 (>35 words) and +50.0pp in Q2.
- Oracle-ND replaces only the GT skill's description with a GPT-5.4-mini 40–60 word body-grounded description, and on SkillBench-Supp all-field routing still keeps a 5.1–12.1pp pipeline and 7.0–11.3pp encoder advantage.
- For the separately nd-fine-tuned encoder, replacing raw nd with Oracle-ND changes Hit@1 from 51.3% to 32.0%, with no corresponding all-field value and no direct comparability to pipeline rows.
---
## Field attention definition and length baseline
**Covers:** the three skill fields: ∑t∈Ti,f

The chunk defines the per-layer, per-field attention share as mean attention over tokens in field f normalized across fields, alongside the field's token-share baseline:

> "If attention were explained mainly by field length, we would expect ai,ℓ, f to remain close to bi, f across layers."

Figure 3 (left) compares layer-wise mean attention shares against mean token-share baselines, while Figure 3 (right) compares final-layer body attention against the per-query baseline.

## Raw and length-controlled attention (Tables 13–14, Figure 3)
**Covers:** Tables 13–14 and Figure 3, SR-Rank-0.6B (28 layers × 16 heads, 75 queries)

| Layer (Group) | Name | Desc | Body |
|---|---|---|---|
| Early (0–6) | 2.3% | 0.3% | 97.3% |
| Middle (7–20) | 9.6% | 1.4% | 89.0% |
| Late (21–27) | 7.5% | 0.8% | 91.7% |
| Layer 0 | 0.3% | 0.1% | 99.6% |
| Layer 11 | 14.6% | 1.4% | 84.0% |
| Layer 19 | 26.3% | 1.8% | 72.0% |
| Layer 27 | 1.5% | 0.4% | 98.1% |
| Overall | 7.3% | 1.0% | 91.7% |

Table 13: Raw attention distribution across skill fields by layer group and key individual layers.

| Field | Token Share | Overall Attn. | Layer 19 | Layer 27 |
|---|---|---|---|---|
| Name | 3.0% | 7.3% | 26.3% | 1.5% |
| Desc | 0.5% | 1.0% | 1.8% | 0.4% |
| Body | 96.5% | 91.7% | 72.0% | 98.1% |

Table 14: Length-controlled attention diagnostics for the same 75 query-skill pairs; attention share is measured from the last input position used to predict the next token (and thus the yes/no decision), averaged over heads and normalized within name/description/body fields.

Figure 3 caption points (verbatim in substance): left shows per-layer mean attention trajectories against each field's token-share baseline with shaded bands of ±1 standard deviation across the 75 pairs; the short name field spikes far above its 3.0% baseline in middle layers while the final layer returns to body; right shows query-level final-layer body attention versus each query's body-token baseline, with most points above the diagonal.

Why this is not just "more text": Figure 3 extends the Figure 1 summary with the full trajectory and query-level comparison; final-layer body attention exceeds body token share on 69 of 75 queries and is effectively uncorrelated with absolute body length (r = 0.04); these diagnostics argue against a trivial length effect but "are not intended as a causal test of which tokens determine the final prediction."

## Description-quality stratification
**Covers:** Appendix D, Table 15

Concern addressed: the nd→all-field gap could be driven by poor GT descriptions, so instances are stratified by GT-description word count into Q1 ≤19, Q2 20–27, Q3 28–35, Q4 >35 words, reporting nd versus all-field Hit@1 for Qwen3-Emb-8B on the ~80K pool.

| Quartile | N | All-field Hit@1 | ND Hit@1 | Gap (pp) |
|---|---|---|---|---|
| Q1 (≤19w) | 26 | 53.8% | 26.9% | +26.9 |
| Q2 (20–27w) | 40 | 80.0% | 30.0% | +50.0 |
| Q3 (28–35w) | 38 | 65.8% | 26.3% | +39.5 |
| Q4 (>35w) | 44 | 52.3% | 20.5% | +31.8 |
| Overall | 148 | 63.5% | 25.7% | +37.8 |

Table 15: nd versus all-field Hit@1 stratified by GT-description word count; the gap remains large in every quartile including Q4, and does not decrease monotonically (Q2 largest at +50.0pp), arguing against explaining the gap solely through description length within the natural metadata distribution.

## Oracle-ND construction and supplementary results
**Covers:** Appendix E, Table 16

Oracle-ND is defined as a query-blind, body-informed control over metadata quality: for each benchmark ground-truth skill, GPT-5.4-mini receives name, current author description, and full body with body as source of truth and generates a concise 40–60 word functional description; only the GT skill's description is replaced; three conditions are raw nd, Oracle-ND (name + generated description, no body exposed to router), and all-field; because replacement is GT-only it is "an intentionally optimistic diagnostic rather than a deployable catalog-wide metadata baseline."

Generation prompt rules (verbatim in substance): describe what the skill does, when an agent should use it, and what makes it distinct; use the body as source of truth surfacing concrete discriminative capabilities including key operations, inputs/outputs, and domain; do not invent capabilities not supported by the body; write ~40–60 words capturing core function and typical situations to reach for the skill.

| System | Stage | Raw nd | Oracle-ND | All-field | All-field − Oracle |
|---|---|---|---|---|---|
| SkillRouter-1.2B | Encoder | 37.5 | 41.8 | 48.8 | +7.0 |
| SkillRouter-1.2B | Pipeline | 47.3 | 55.9 | 64.1 | +8.2 |
| Qwen3-1.2B pipeline | Encoder | 25.4 | 35.2 | 46.1 | +10.9 |
| Qwen3-1.2B pipeline | Pipeline | 32.4 | 46.5 | 51.6 | +5.1 |
| Qwen3-16B pipeline | Encoder | 33.2 | 39.1 | 50.4 | +11.3 |
| Qwen3-16B pipeline | Pipeline | 43.0 | 51.6 | 63.7 | +12.1 |

Table 16: SkillBench-Supp Oracle-ND results (Hit@1, %, 256 queries); Oracle-ND recovers part of the raw-metadata deficit while all-field retains a 5.1–12.1pp pipeline advantage and 7.0–11.3pp encoder advantage.

Separately: for the nd-fine-tuned encoder in Table 2, replacing raw nd with Oracle-ND changes Hit@1 from 51.3% to 32.0%, with no corresponding all-field value for that encoder and not directly comparable to pipeline rows.

## Training data construction (start)
**Covers:** Appendix F / F.1 header

The chunk opens Appendix F as full training-data construction details for both stages of the pipeline (complementing Section 4) and gives the F.1 heading "Query generation" with no further body in this chunk.
