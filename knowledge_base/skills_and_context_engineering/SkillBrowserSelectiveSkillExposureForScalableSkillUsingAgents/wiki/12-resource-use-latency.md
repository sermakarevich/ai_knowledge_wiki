[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# F Resource Use and Latency Retrieval
**In one sentence:** SkillBrowser's resource cost is characterized by frequent but selective SkillGrep retrieval, more LLM calls than LLM Selection except on GLM-5.1, mixed token savings, and uniformly higher latency due to its online query-generation–retrieval–loading path.
## Key points
- ToolQA retrieval-call analysis covers 500 valid model–instance trajectories across five runs, with 383 SkillGrep calls (76.6% search rate, 0.766 calls per trajectory).
- Each searching trajectory makes one SkillGrep call and loads five candidate Skills, averaging 3.83 loaded Skills per trajectory overall.
- Of the 383 calls, 278 retrieve a gold Skill (72.6%), where the conditional aggregate is computed from counts rather than averaging five model-specific conditional rates.
- Average total LLM calls per ToolQA instance (Table 12): SkillBrowser requires more calls than LLM Selection for four backbones and fewer for GLM-5.1, and one SkillGrep call does not imply only one additional LLM call.
- Combined complete-trajectory token use for GLM-5.1 (Table 13) is lower than LLM Selection on TheoremQA, MedCalcBench, and BigCodeBench, and higher on LogicBench, CHAMP, and ToolQA.
- Latency is higher than comparators on all six benchmarks because SkillBrowser's online path includes query generation, retrieval, and Skill loading, while Gold Exposure directly loads the annotated Skill and LLM Selection starts from a precomputed BM25 top-50 set with BM25 retrieval excluded from reported latency.
- Input/output tokens are a pricing-independent resource proxy but not a universal monetary-cost estimate, and the measurements characterize the evaluated configurations rather than equal-stage online latency.
---
## Retrieval calls
**Covers:** resource use and retrieval latency in appendix F

> "The five ToolQA runs contain 500 valid model–instance trajectories in total. They contain 383 SkillGrep calls (76.6% search rate, 0.766 calls per trajectory). Each searching trajectory makes one call and loads five candidate Skills, averaging 3.83 loaded Skills per trajectory. Of these calls, 278 retrieve a gold Skill (72.6%). The conditional aggregate is computed from counts, rather than averaging the five model-specific conditional rates."

## LLM calls
> "SkillBrowser requires more calls than LLM Selection for four backbones and fewer for GLM-5.1. Its cost depends on both retrieval invocation and subsequent tool use; one SkillGrep call does not imply only one additional LLM call."

Table 12: Average total LLM calls per ToolQA instance:

| Model | SkillBrowser | Gold Exposure | LLM Selection |
|---|---|---|---|
| Qwen3-8B | 8.66 | 4.30 | 5.30 |
| Qwen3.6-Plus | 8.60 | 6.80 | 6.90 |
| GLM-5.1 | 5.35 | 3.30 | 6.70 |
| GPT-5.4-mini | 5.96 | 3.30 | 5.50 |
| Gemini-3.1-Flash-Lite | 5.40 | 2.20 | 4.80 |

ToolQA accuracy and retrieval behavior context (Table 11, 100 valid trajectories per model):

| Model | Method | Accuracy | Recall@5 | Search | R@5/Search |
|---|---|---|---|---|---|
| Qwen3-8B | Static BM25 | 0.17 | 0.00 | 1.00 | 0.00 |
| Qwen3-8B | Static SKILLGREP | 0.17 | 0.00 | 1.00 | 0.00 |
| Qwen3-8B | SKILLBROWSER | 0.44 | 0.50 | 0.93 | 0.54 |
| Qwen3-8B | Gold Exposure | 0.51 | - | - | - |
| Qwen3.6-Plus | Static BM25 | 0.32 | 0.00 | 1.00 | 0.00 |
| Qwen3.6-Plus | Static SKILLGREP | 0.27 | 0.00 | 1.00 | 0.00 |
| Qwen3.6-Plus | SKILLBROWSER | 0.57 | 0.66 | 0.90 | 0.73 |
| Qwen3.6-Plus | Gold Exposure | 0.76 | - | - | - |
| GLM-5.1 | Static BM25 | 0.37 | 0.00 | 1.00 | 0.00 |
| GLM-5.1 | Static SKILLGREP | 0.39 | 0.00 | 1.00 | 0.00 |
| GLM-5.1 | SKILLBROWSER | 0.51 | 0.34 | 0.34 | 1.00 |
| GLM-5.1 | Gold Exposure | 0.73 | - | - | - |
| GPT-5.4-mini | Static BM25 | 0.33 | 0.00 | 1.00 | 0.00 |
| GPT-5.4-mini | Static SKILLGREP | 0.32 | 0.00 | 1.00 | 0.00 |
| GPT-5.4-mini | SKILLBROWSER | 0.43 | 0.40 | 0.66 | 0.61 |
| GPT-5.4-mini | Gold Exposure | 0.71 | - | - | - |
| Gemini-3.1-Flash-Lite | Static BM25 | 0.17 | 0.00 | 1.00 | 0.00 |
| Gemini-3.1-Flash-Lite | Static SKILLGREP | 0.18 | 0.00 | 1.00 | 0.00 |
| Gemini-3.1-Flash-Lite | SKILLBROWSER | 0.61 | 0.88 | 1.00 | 0.88 |
| Gemini-3.1-Flash-Lite | Gold Exposure | 0.70 | - | - | - |

> "Dashes indicate that search metrics do not apply to direct gold exposure."

## Tokens and latency
> "Tables 13 and 14 report average complete-trajectory input/output token counts and latency for GLM-5.1. Token counts include the trajectory's repeated model interactions rather than only the final answer."

Table 13: Average GLM-5.1 input / output tokens per instance over the complete trajectory:

| Benchmark | SkillBrowser | Gold Exposure | LLM Selection |
|---|---|---|---|
| TheoremQA | 3014.1 / 947.7 | 1095.6 / 419.4 | 4035.1 / 411.9 |
| LogicBench | 6014.4 / 1714.3 | 1392.1 / 527.3 | 4661.2 / 563.5 |
| CHAMP | 3372.4 / 3850.1 | 1857.9 / 693.7 | 6319.6 / 879.3 |
| MedCalcBench | 3395.4 / 797.6 | 1489.8 / 278.6 | 6120.9 / 293.6 |
| ToolQA | 44569.1 / 798.5 | 16279.7 / 214.1 | 40386.3 / 982.5 |
| BigCodeBench | 1627.2 / 627.7 | 4827.5 / 272.4 | 4492.0 / 301.9 |

> "Combined token use is lower than LLM Selection on TheoremQA, MedCalcBench, and BigCodeBench, and higher on LogicBench, CHAMP, and ToolQA. Latency is higher on all six benchmarks."
> "SkillBrowser's online path includes query generation, retrieval, and Skill loading; Gold Exposure directly loads the annotated Skill, whereas LLM Selection starts from a precomputed BM25 top-50 set and excludes BM25 retrieval from its reported latency."
> "These measurements characterize the evaluated configurations rather than equal-stage online latency."
> "Input/output tokens provide a pricing-independent resource proxy, but not a universal monetary-cost estimate."
