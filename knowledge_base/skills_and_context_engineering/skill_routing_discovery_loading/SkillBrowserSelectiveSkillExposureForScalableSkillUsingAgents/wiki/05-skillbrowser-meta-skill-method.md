> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SkillBrowser Meta-Skill Method
**In one sentence:** SkillBrowser combines Meta-Skill-managed access with SkillGrep retrieval, exposing retrieved Skill contents only when the agent decides procedural support is needed, and outperforms static retrieval baselines while remaining below Gold Exposure on aggregate paired comparisons.
## Key points
- SkillBrowser combines Meta-Skill-managed access with SkillGrep retrieval, changing both query formulation and exposure timing relative to Static SkillGrep which shares the same backend.
- Static BM25 and Static SkillGrep retrieve from the initial task query and expose contents before solving; LLM Selection follows the SR-Agent baseline selecting from a precomputed BM25 top-50 candidate set.
- Gold Exposure directly provides the annotated gold Skill as a relevance-controlled reference, not a performance upper bound, and is surpassed by SkillBrowser in 13 of 30 settings.
- Dense retrieval uses bge-base-en-v1.5 with mean pooling and L2 normalization, retrieval evaluation uses k = 5, and multi-view/fusion weights plus abstention threshold were set by grid search on the development set.
- Selective Skill Exposure is diagnosed with Beneficial Exposure Rate (BER) on skill-beneficial instances and Unnecessary Exposure Rate (UER) on skill-unnecessary instances, each defined as the fraction receiving retrieved Skill contents.
- SkillBrowser beats Static BM25 in 26 of 30 settings and Static SkillGrep in 23 with one tie, with consistent gains on THEOREM QA, MEDCALC BENCH, and TOOL QA but losses remaining on CHAMP and LOGIC BENCH.
- On valid paired predictions pooled across six datasets, SkillBrowser improves over Static SkillGrep (78.59% vs. 74.64%; N = 11,736; p = 1.46 × 10−28) and LLM Selection (75.93% vs. 72.82%; p = 4.41 × 10−10), while remaining below Gold Exposure (78.59% vs. 80.52%; p = 1.49 × 10−8).
- Component analysis finds replacing BM25 with SkillGrep under static exposure improves average accuracy by 3.38 points (largest on LOGIC BENCH +5.12 and MEDCALC BENCH +4.30), while Meta-Skill-managed exposure with BM25 fixed gives a modest average gain with clearest benefit on MEDCALC BENCH (+3.00 points).
---
## Methods and baselines
**Covers:** SkillBrowser method combining meta-skill routing

SkillBrowser combines Meta-Skill-managed access with SkillGrep retrieval. Static BM25 and Static SkillGrep retrieve from the initial task query and expose the retrieved contents before solving; Static SkillGrep shares the full framework's retrieval backend. LLM Selection follows the SR-Agent baseline (Su et al., 2026), selecting Skills from a precomputed BM25 top-50 candidate set.

> "Gold Exposure directly provides the annotated gold Skill as a relevance-controlled reference, not a performance upper bound."

Meta-Skill+BM25 retains managed access with BM25 retrieval for component analysis. Progressive disclosure is evaluated separately as a feasible-budget scaling diagnostic (Figure 2), since exposing metadata for all 26,262 Skills exceeds the evaluated context budget.

## Retrieval configuration
Dense retrieval uses bge-base-en-v1.5 with mean pooling and L2 normalization. Retrieval evaluation uses k = 5. Multi-view weights, fusion weights, and the abstention threshold were selected by grid search on the development set; Appendix A specifies the available scoring configuration.

## Metrics: BER and UER
End-task accuracy is the primary metric. For Selective Skill Exposure, two subsets are constructed separately for each model–benchmark pair: skill-beneficial instances, solved incorrectly without Skills but correctly with the gold Skill, and skill-unnecessary instances, solved correctly under both conditions. Beneficial Exposure Rate (BER) and Unnecessary Exposure Rate (UER) are each defined as the fraction of instances receiving retrieved Skill contents.

> "BER measures exposure to any retrieved Skill, not successful gold-Skill retrieval."

These are described as outcome-conditioned, model-dependent diagnostic partitions, not intrinsic labels of Skill necessity; they omit instances incorrect under both conditions and those harmed by gold exposure. Retrieval quality, end-to-end resource use, and paired correctness comparisons are additionally reported.

## Main results (Table 2)
Table 2 reports accuracy across five models and six benchmarks. SkillBrowser outperforms Static BM25 in 26 of 30 settings and Static SkillGrep in 23, with one tie against the latter. Because Static SkillGrep uses the same retrieval backend, this comparison controls for backend strength while changing both query formulation and exposure timing.

| Model | Method | THEO. | LOGIC | CHAMP | MEDCALC | BIGCODE | TOOLQA |
|---|---|---|---|---|---|---|---|
| Qwen3-8B | SkillBrowser | 71.0 | 79.5 | 68.2 | 65.4 | 46.7 | 44.0 |
|  | Static SkillGrep | 61.7 | 72.0 | 69.0 | 60.6 | 46.7 | 17.0 |
|  | Static BM25 | 53.0 | 72.0 | 67.3 | 51.4 | 45.8 | 17.0 |
|  | LLM Selection | 56.0 | 80.0 | 61.0 | 71.0 | 42.0 | 13.0 |
|  | Gold Exposure | 58.9 | 87.0 | 66.8 | 75.0 | 50.0 | 51.0 |
| Qwen3.6-Plus | SkillBrowser | 84.5 | 84.1 | 81.2 | 93.0 | 61.0 | 57.0 |
|  | Static SkillGrep | 83.1 | 80.9 | 82.1 | 90.1 | 57.3 | 27.0 |
|  | Static BM25 | 83.9 | 80.0 | 81.6 | 87.8 | 58.3 | 32.0 |
|  | LLM Selection | 83.0 | 84.0 | 80.0 | 92.0 | 54.0 | 40.0 |
|  | Gold Exposure | 83.5 | 90.5 | 84.3 | 91.7 | 59.7 | 76.0 |
| GLM-5.1 | SkillBrowser | 82.5 | 84.3 | 74.9 | 90.7 | 61.7 | 51.0 |
|  | Static SkillGrep | 78.1 | 80.3 | 79.4 | 80.5 | 59.3 | 39.0 |
|  | Static BM25 | 77.9 | 73.0 | 78.5 | 73.2 | 60.0 | 37.0 |
|  | LLM Selection | 78.0 | 84.0 | 77.0 | 88.0 | 57.0 | 41.0 |
|  | Gold Exposure | 78.1 | 89.7 | 80.3 | 87.2 | 60.0 | 73.0 |
| GPT-5.4-mini | SkillBrowser | 80.7 | 71.7 | 78.9 | 85.0 | 62.0 | 43.0 |
|  | Static SkillGrep | 76.7 | 77.7 | 76.2 | 81.0 | 57.7 | 32.0 |
|  | Static BM25 | 74.3 | 68.3 | 73.5 | 81.0 | 59.3 | 33.0 |
|  | LLM Selection | 75.0 | 81.0 | 78.0 | 83.0 | 55.0 | 31.0 |
|  | Gold Exposure | 78.0 | 85.3 | 76.2 | 84.1 | 63.0 | 71.0 |
| Gemini-3.1-Flash-Lite | SkillBrowser | 81.3 | 69.3 | 74.9 | 83.0 | 58.0 | 61.0 |
|  | Static SkillGrep | 81.0 | 80.7 | 75.3 | 82.6 | 56.3 | 18.0 |
|  | Static BM25 | 83.0 | 72.7 | 69.1 | 79.9 | 57.7 | 17.0 |
|  | LLM Selection | 81.0 | 75.0 | 79.0 | 82.0 | 52.0 | 38.0 |
|  | Gold Exposure | 83.0 | 87.7 | 71.3 | 81.7 | 59.3 | 70.0 |

Against LLM Selection, the reported comparison yields 21 wins, four ties, and five losses at whole-percentage-point reporting precision. Improvements are task-dependent: the advantage over Static SkillGrep is consistent across all five models on THEOREM QA, MEDCALC BENCH, and TOOL QA, whereas losses remain on CHAMP and LOGIC BENCH. On ToolQA, SkillBrowser reaches 43–61% accuracy versus 17–39% for static retrieval.

Gold Exposure does not consistently achieve the highest accuracy: SkillBrowser surpasses it in 13 of 30 settings, comprising four on TheoremQA, four on MedCalcBench, three on CHAMP, and two on BigCodeBench. The chunk states this does not establish that retrieved Skills are more relevant than gold annotations, noting relevant instructions may be redundant, may have mismatched granularity, or may alter an otherwise successful reasoning trajectory.

Paired statistical evidence on valid paired predictions pooled across six datasets: SkillBrowser vs Static SkillGrep 78.59% vs 74.64% (N = 11,736; two-sided exact McNemar p = 1.46 × 10−28); vs LLM Selection 75.93% vs 72.82% (p = 4.41 × 10−10); vs Gold Exposure 78.59% vs 80.52% (p = 1.49 × 10−8). These pooled comparisons use baseline-specific valid intersections, so accuracies need not match macro-averages of Table 2.

## Selective Skill Exposure analysis
Table 3 compares Meta-Skill-managed access with Static SkillGrep under the same retrieval backend. Static SkillGrep exposes retrieved Skill contents for every query, whereas Meta-Skill-managed access allows the agent to decide whether external procedural support should enter its reasoning context.

On skill-unnecessary instances, Meta-Skill-managed access reduces exposure and improves accuracy for every model after aggregation across the four diagnostic benchmarks. The chunk states even retrieved procedural contents can disturb otherwise correct reasoning when introduced unconditionally, supporting control of both which Skills are retrieved and whether contents should be exposed at all.

On beneficial Skills, Appendix C results show model-dependent behavior: Qwen3-8B, Qwen3.6-Plus, and GLM-5.1 expose Skills more often on beneficial than unnecessary instances in multiple benchmarks, while GPT-5.4-mini and Gemini-3.1-Flash-Lite frequently under-invoke Skills on beneficial instances, particularly on LogicBench and CHAMP.

## Component analysis
Table 4 examines retrieval backend and exposure policy contributions. Under static exposure, replacing BM25 with SkillGrep improves average accuracy by 3.38 points, with largest gains on LOGIC BENCH (+5.12) and MEDCALC BENCH (+4.30). With BM25 fixed, Meta-Skill-managed exposure yields a modest average improvement, with clearest benefit on MEDCALC BENCH (+3.00 points), consistent with long clinical queries where the required procedure can be better articulated during solving.
