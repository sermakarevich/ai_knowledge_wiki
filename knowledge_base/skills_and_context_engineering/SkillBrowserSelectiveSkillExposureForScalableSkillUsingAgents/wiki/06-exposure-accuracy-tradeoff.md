> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Exposure vs Accuracy Tradeoff
**In one sentence:** Selective exposure via SkillBrowser lowers skill exposure relative to static SkillGrep (100%) while improving accuracy on skill-beneficial instances and mitigating degradation on already-solvable instances, with Meta-Skill + SkillGrep giving the strongest overall configuration despite task-dependent losses and added latency.
## Key points
- Table 3 aggregates four diagnostic benchmarks (TheoremQA, LogicBench, CHAMP, MedCalcBench), comparing full SkillBrowser pipeline (SB.) against static SkillGrep retrieval (SG.), with blue-shaded bold values indicating better accuracy between the two methods.
- On Skill-Beneficial instances (exposure up, accuracy up), SB. exposure ranges 30.3–84.0% versus SG. 100.0%, e.g. Qwen3-8B 74.9% exposure / 67.1% accuracy, GLM-5.1 84.0% / 85.3%, GPT-5.4-mini 30.3% / 46.2%, Gemini-3.1-Flash-Lite 34.0% / 26.2%.
- On Skill-Unnecessary instances (exposure down, accuracy up), SB. exposure is 43.4–88.2% versus SG. 100.0% but accuracy is higher, e.g. Qwen3-8B 66.5% exposure / 95.2% accuracy vs 85.4%, and Qwen3.6-Plus 77.4% / 99.1% vs 95.8%.
- Combining Meta-Skill-managed exposure with SkillGrep (Meta + SG., the full SkillBrowser framework) improves over Static + SkillGrep by 1.76 points on average, concentrated on THEOREM QA (+3.88) and MED CALC BENCH (+4.46), with small drops remaining on LOGIC BENCH and CHAMP (−2.60 points on CHAMP).
- Retrieval ablations over the same 26,262-Skill corpus show SkillGrep leads SRA-Bench BGE, TF–IDF, BM25, and Contriever baselines on all six reported retrieval metrics (Appendix D), with GoldHit@5 dropping from 0.623 to 0.463 without dense retrieval and to 0.462 without capability/type signals.
- Across five models with 100 valid ToolQA trajectories each, SkillBrowser makes 383 retrieval calls on 500 trajectories (0.766 calls per trajectory), each searching trajectory invoking SkillGrep exactly once and loading five candidates (3.83 loaded Skills per trajectory), with 278/383 calls retrieving a gold Skill (72.6%).
- Selective access does not imply uniformly lower cost or latency: for GLM-5.1 combined input/output token use is lower on three of six benchmarks and higher on the other three, whereas measured latency is higher on all six, and LLM Selection latency excludes its precomputed BM25 retrieval stage.
---
## Selective Skill Exposure analysis (Table 3)
**Covers:** Table 3 aggregated across TheoremQA, LogicBench, CHAMP, and MedCalcBench

| Group / Model | SB. Exposure (%) | SG. Exposure (%) | SB. Accuracy (%) | SG. Accuracy (%) | N |
|---|---|---|---|---|---|
| Skill-Beneficial (↑ exposure; ↑ accuracy) | | | | | |
| Qwen3-8B | 74.9 | 100.0 | 67.1 | 67.1 | 859 |
| Qwen3.6-Plus | 80.3 | 100.0 | 76.2 | 77.4 | 336 |
| GLM-5.1 | 84.0 | 100.0 | 85.3 | 77.1 | 556 |
| GPT-5.4-mini | 30.3 | 100.0 | 46.2 | 72.4 | 145 |
| Gemini-3.1-Flash-Lite | 34.0 | 100.0 | 26.2 | 74.5 | 141 |
| Skill-Unnecessary (↓ exposure; ↑ accuracy) | | | | | |
| Qwen3-8B | 66.5 | 100.0 | 95.2 | 85.4 | 1216 |
| Qwen3.6-Plus | 77.4 | 100.0 | 99.1 | 95.8 | 2173 |
| GLM-5.1 | 88.2 | 100.0 | 98.2 | 95.1 | 1852 |
| GPT-5.4-mini | 45.1 | 100.0 | 98.8 | 93.6 | 763 |
| Gemini-3.1-Flash-Lite | 43.4 | 100.0 | 97.4 | 93.7 | 772 |

> "Table 3: Selective Skill Exposure analysis aggregated across the four diagnostic benchmarks (TheoremQA, LogicBench, CHAMP, and MedCalcBench). SB. denotes the full SKILLBROWSER pipeline and SG. denotes static SKILLGREP retrieval. Blue-shaded bold values indicate the better accuracy between the two methods. Full model–benchmark results are provided in Appendix C."
> "Skill use remains challenging for tasks resembling ordinary internal reasoning."

## Component analysis (Table 4)
**Covers:** Table 4 component analysis averaged across backbone models

| Exposure | Retriever | THEO. | LOGIC | CHAMP | MED CALC |
|---|---|---|---|---|---|
| Static | BM25 | 74.42 | 73.20 | 74.00 | 74.66 |
| Static | SG. | 76.12 | 78.32 | 76.40 | 78.96 |
| Meta | BM25 | 75.52 | 74.32 | 71.40 | 77.66 |
| Meta | SG. | 80.00 | 77.78 | 75.62 | 83.42 |

> "Table 4: Component analysis averaged across backbone models, measured by end-task accuracy (%). Static and Meta denote static exposure and Meta-Skill-managed exposure, respectively; SG. denotes SKILLGREP. Meta + SG. is the full SKILLBROWSER framework. Blue-shaded values indicate the best result in each column."
> "Combining Meta-Skill-managed exposure with SKILLGREP produces the strongest overall configuration, improving over Static + SKILLGREP by 1.76 points on average."
> "The gains are concentrated on THEOREM QA and MED CALC BENCH (+3.88 and +4.46 points), while small drops remain on LOGIC BENCH and CHAMP."
> "decreases on CHAMP (−2.60 points), where models may not request external support for tasks that appear solvable through internal reasoning."
> "Together with the SSE analysis, these results indicate that improved retrieval and selective exposure are complementary when the required procedural capability is identifiable during solving, while recognizing beneficial"

## Retrieval components and ablations
**Covers:** SkillGrep vs baselines; leave-one-component-out ablations

> "Using initial task descriptions as queries over the same 26,262-Skill corpus, SkillGrep leads the SRA-Bench BGE, TF–IDF, BM25, and Contriever baselines on all six reported retrieval metrics (Appendix D)."
> "Leave-one-component-out ablations show contributions from dense retrieval, sparse views, reciprocal-rank-fusion scoring, and capability/type signals."
> "GoldHit@5 drops from 0.623 to 0.463 without dense retrieval and to 0.462 without capability/type signals."
> "Removing the compatibility penalty has negligible effect, so it is not a demonstrated source of gains on this benchmark."

## Efficiency and Access Overhead
**Covers:** Section 5.5 Efficiency and Access Overhead; ToolQA trajectories

> "Across five models with 100 valid ToolQA trajectories each, SkillBrowser makes 383 retrieval calls on 500 trajectories (0.766 calls per trajectory)."
> "Every searching trajectory invokes SkillGrep exactly once and loads five candidates, yielding 3.83 loaded Skills per trajectory; 278/383 calls retrieve a gold Skill (72.6%)."
> "These are cross-model totals, distinct from the GLM-5.1 token and latency measurements."
> "Total ToolQA LLM calls vary by backbone: SkillBrowser uses more calls than LLM Selection for four models but fewer for GLM-5.1."
> "For GLM-5.1, combined input/output token use is lower on three of six benchmarks and higher on the other three, whereas measured latency is higher on all six."
> "LLM Selection uses precomputed BM25 candidates and its latency excludes that retrieval stage."
> "Thus, selective access does not imply uniformly lower cost or latency. Appendix F reports complete-trajectory token counts, LLM calls, and measured latency."

## Conclusion and limitations fragment
**Covers:** Section 6 Conclusion fragment present in chunk

> "In this work, we formulate Selective Skill Exposure as a central problem for scaling Skill-using LLM agents: procedural support should be introduced according to the agent's current need, without exposing excessive metadata or unnecessary Skill contents."
> "Meta-Skill-managed access further mitigates the degradation caused by unnecessary Skill exposure on already-solvable instances."
> "Under-invocation, task-dependent losses, and additional latency remain limitations of the approach."

**Covers:** Chunk 06-8-exposure-accuracy-skill (Tables 3–4, retrieval ablations, Sec. 5.5 Efficiency and Access Overhead, Sec. 6 Conclusion fragment)
