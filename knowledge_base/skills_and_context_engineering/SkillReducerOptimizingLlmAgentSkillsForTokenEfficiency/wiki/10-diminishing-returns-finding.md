> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Diminishing Returns Beyond the First Iteration
**In one sentence:** Additional optimization iterations show diminishing returns because feedback-triggering skills are systematically harder, retention stays stable across compression levels, and compressed skills transfer across models and to OpenCode while 10.7% of skills are already obsolete.
## Key points
- Feedback-triggering skills are systematically harder, with longer bodies (2,990 vs. 1,673 tokens) and lower core-rule proportion (43.2% vs. 51.1%), suggesting diminishing returns beyond the first iteration.
- Retention stays in the range 0.910–0.956 from light (<20%) to aggressive (>80%) compression, with pass rates consistently above 80%, confirming aggressive compression does not systematically increase risk.
- Taxonomy classification is the key RQ3 component with a 6.8pp gap without it, and the feedback loop recovers 82% of failing skills.
- Cross-model evaluation on 30 skills across five models from four families shows retention from 0.939 (Qwen2.5-7B) to 0.986 (GLM-5), with a mean of 0.965.
- Cross-compressor validation keeps retention stable at 0.897 (Qwen3-max) and 0.874 (Qwen2.5-7B) vs. 0.896 (DeepSeek-V3), indicating structure-aware design rather than compressor capability drives quality.
- Cross-framework validation on 30 skills on OpenCode (v1.2.27) shows mean retention 0.944, consistent with 0.949 in the main baseline comparison, with compressed skills scoring 0.764 vs. originals at 0.751.
- Skill obsolescence affects 10.7% of skills in Stage 1 that did not trigger even with original descriptions, while condition D achieves 98.9% on SkillsBench and smaller models benefit most, motivating adaptive skill lifecycle management via Gate 2.
---
## Feedback-triggering skills are harder
These feedback-triggering skills are systematically harder: longer bodies (2,990 vs. 1,673 tokens) and lower core-rule proportion (43.2% vs. 51.1%), suggesting diminishing returns beyond the first iteration.

## Sensitivity to compression level
Table VII breaks down retention by compression ratio. Retention stays in the range 0.910–0.956 from light (<20%) to aggressive (>80%) compression, with pass rates consistently above 80%, confirming that aggressive compression does not systematically increase risk.

> Finding: RQ3: Taxonomy classification is the key component (6.8pp gap without it). The feedback loop recovers 82% of failing skills. Retention is stable across all compression levels.

## RQ4: Cross-model and cross-framework generalization
To test whether compression benefits transfer across models, the authors evaluate 30 skills on five models spanning four model families: Qwen3-max (strong, proprietary), DeepSeek-V3 (the compression model), Qwen2.5-7B (weak, 7B parameters), GLM-5 (Zhipu family), and GPT-OSS-120B (open-source, 120B parameters). All skills were compressed using DeepSeek-V3; the evaluation uses the full condition C setup with read_file tools for reference loading (flat injection for GPT-OSS-120B, which lacks tool-calling support), and 5 tasks per skill.

Table VIII shows retention ranging from 0.939 (Qwen2.5-7B) to 0.986 (GLM-5), with a mean of 0.965 across four model families. The weak model (Qwen2.5-7B) achieves retention 0.939, confirming that compressions produced by a strong model transfer to substantially smaller models. GPT-OSS-120B achieves retention 0.982 despite using flat injection (no tool-calling support), indicating compression is robust even without progressive disclosure. DeepSeek-V3 (the compression model) achieves 0.978.

## Cross-compressor validation
Table VIII fixes the DeepSeek-V3 compressor and varies the evaluator; here the evaluator is fixed and the compressor varied. The same 30 skills are re-compressed using Qwen3-max and Qwen2.5-7B instead of DeepSeek-V3. Retention remains stable: 0.897 (Qwen3-max) and 0.874 (Qwen2.5-7B) vs. 0.896 (DeepSeek-V3), indicating that the pipeline's structure-aware design, not the compression model's capability, drives the quality preservation.

## Cross-framework validation on OpenCode
To verify that compressed skills transfer across agent frameworks, not just models, 30 skills are deployed on OpenCode (v1.2.27), an open-source coding agent with 120K+ GitHub stars, using its native skill mechanism. OpenCode differs from the authors' pipeline: it has its own system prompt, tool registry, and skill routing via a dedicated skill tool. DeepSeek-V3 is used as the backend and 3 tasks per skill are evaluated under conditions A and C. Results on 30 skills show mean retention of 0.944, consistent with the 0.949 observed in the main baseline comparison (Table IV). Compressed skills score 0.764 vs. originals at 0.751, again exhibiting the less-is-more effect.

## Skill obsolescence
As LLMs grow more capable, skills may become redundant: 10.7% of skills in Stage 1 did not trigger even with original descriptions, and condition D achieves 98.9% on SkillsBench. Yet skills remain essential for weaker models: Qwen2.5-7B shows the largest gap between conditions A and D, suggesting that smaller models benefit most from skill content. This tension motivates adaptive skill lifecycle management: Gate 2 can naturally identify candidates for retirement.

> Finding: RQ4: Compression transfers across four model families (mean retention 0.965) and to an independent agent framework (OpenCode, retention 0.944). Model obsolescence affects 10.7% of skills, motivating adaptive skill lifecycle management.

## Conclusion context captured in chunk
The chunk's conclusion states 55,315 LLM agent skills studied, delta-debugging-based routing compression (48%) and taxonomy-driven progressive disclosure (39% body reduction), achieving an 86% pass rate across 600 skills with a less-is-more effect. Results transfer across five models from four families (retention 0.965) and to an independent agent framework (retention 0.944). Only 4.7% of skills are true compression failures; the remainder stem from skill obsolescence.

**Covers:** chunk 10-suggesting-diminishing-returns-beyond-the-first: RQ3 tail (feedback-triggering difficulty, Table VII sensitivity, RQ3 finding) through RQ4 (cross-model Table VIII, cross-compressor, OpenCode cross-framework, obsolescence, RQ4 finding) plus conclusion context present in extraction
