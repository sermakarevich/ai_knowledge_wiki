> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Full Results of Selective Skill Exposure (Appendix C)
**In one sentence:** Meta-Skill-managed access sharply reduces unnecessary Skill exposure (micro-averaged UER 100.0% → 70.9% with accuracy 93.2% → 97.9%) while its effect on skill-beneficial instances is model- and task-dependent, with strong gains on some MEDCALC BENCH / THEOREM QA settings but sharp drops where agents fail to invoke needed Skills.
## Key points
- Each model–benchmark pair is partitioned separately because external procedural support utility depends on the backbone model's native capability.
- Skill-beneficial instances are answered incorrectly without Skills but correctly with the annotated gold Skill; skill-unnecessary instances are answered correctly under both conditions.
- Meta-Skill (Meta-Skill-managed access) is compared against SkillGrep (static retrieval through the same hybrid retrieval backend).
- On skill-beneficial instances the reported metrics are Beneficial Exposure Rate (BER), the percentage of instances on which retrieved Skill contents are exposed, plus downstream accuracy.
- On skill-unnecessary instances the reported metric is Unnecessary Exposure Rate (UER), where lower is better, plus downstream accuracy.
- On skill-unnecessary instances Meta-Skill lowers exposure versus static SkillGrep in 19 of 20 model–benchmark pairs (with one tie) and improves accuracy in 18 of 20 pairs; micro-aggregated UER falls from 100.0% to 70.9% while accuracy rises from 93.2% to 97.9%.
- On skill-beneficial instances gains include +15.2 points on GLM-5.1 / MEDCALC BENCH (97.6% vs 82.4%) and +11.9 points on GLM-5.1 / THEOREM QA (90.5% vs 78.6%), but there are substantial drops on GPT-5.4-mini and Gemini-3.1-Flash-Lite, e.g. near-zero exposure and accuracy on several beneficial subsets.
---
## Partition construction
**Covers:** Appendix C — full results of selective exposure (Tables 7–8)

> "We provide the complete model–benchmark level results for the Selective Skill Exposure analysis."

- For each model–benchmark pair, two subsets are constructed from outcomes under the no-Skill and gold-Skill reference conditions.
- Verbatim definitions:
  - "An instance is skill-beneficial if the model answers incorrectly without external Skills but correctly when provided with the annotated gold Skill."
  - "An instance is skill-unnecessary if the model answers correctly under both conditions."
- "This partition is constructed separately for each model–benchmark pair because the utility of external procedural support depends on the backbone model's native capability."

## Comparison setup and metrics
- "We compare Meta-Skill, which denotes Meta-Skill-managed Skill access, with SkillGrep, which statically retrieves Skills through the same hybrid retrieval backend."
- "On skill-beneficial instances, we report Beneficial Exposure Rate (BER), i.e., the percentage of instances on which retrieved Skill contents are exposed, together with downstream accuracy."
- "On skill-unnecessary instances, we report Unnecessary Exposure Rate (UER), where lower values indicate less unnecessary procedural exposure."

## Results on skill-unnecessary instances (Table 8)
- "On skill-unnecessary instances, the advantage is highly consistent: Meta-Skill-managed access lowers unnecessary exposure relative to static SkillGrep retrieval in 19 of 20 model–benchmark pairs (with one tie), and improves downstream accuracy in 18 out of 20 pairs."
- "Micro-aggregated across all settings, it reduces UER from 100.0% to 70.9% while improving accuracy from 93.2% to 97.9%."
- "These results support the central motivation of Selective Skill Exposure: blindly injecting retrieved procedural contents can disrupt tasks already solvable without external assistance."

| Model | Benchmark | #Unn. | UER ↓ Meta-Skill | UER ↓ SkillGrep | Accuracy ↑ Meta-Skill | Accuracy ↑ SkillGrep |
|---|---|---:|---:|---:|---:|---:|
| Qwen3-8B | CHAMP | 90 | 36.7 | 100.0 | 94.4 | 91.1 |
| Qwen3-8B | LOGIC BENCH | 517 | 72.9 | 100.0 | 92.8 | 83.0 |
| Qwen3-8B | MEDCALC BENCH | 381 | 45.4 | 100.0 | 97.6 | 86.9 |
| Qwen3-8B | THEOREM QA | 228 | 99.1 | 100.0 | 96.9 | 86.0 |
| Qwen3.6-Plus | CHAMP | 173 | 31.2 | 100.0 | 98.8 | 97.7 |
| Qwen3.6-Plus | LOGIC BENCH | 565 | 52.0 | 100.0 | 98.6 | 89.4 |
| Qwen3.6-Plus | MEDCALC BENCH | 859 | 90.6 | 100.0 | 99.3 | 97.8 |
| Qwen3.6-Plus | THEOREM QA | 576 | 96.5 | 100.0 | 99.3 | 98.6 |
| GLM-5.1 | CHAMP | 147 | 61.2 | 100.0 | 91.2 | 94.6 |
| GLM-5.1 | LOGIC BENCH | 487 | 68.4 | 100.0 | 97.5 | 91.2 |
| GLM-5.1 | MEDCALC BENCH | 714 | 99.4 | 100.0 | 98.9 | 95.8 |
| GLM-5.1 | THEOREM QA | 504 | 99.4 | 100.0 | 100.0 | 98.0 |
| GPT-5.4-mini | CHAMP | 146 | 13.7 | 100.0 | 99.3 | 95.9 |
| GPT-5.4-mini | LOGIC BENCH | 186 | 5.9 | 100.0 | 97.8 | 88.7 |
| GPT-5.4-mini | MEDCALC BENCH | 226 | 56.6 | 100.0 | 99.1 | 94.2 |
| GPT-5.4-mini | THEOREM QA | 205 | 90.2 | 100.0 | 99.0 | 95.6 |
| Gemini-3.1-Flash-Lite | CHAMP | 147 | 10.2 | 100.0 | 97.3 | 91.8 |
| Gemini-3.1-Flash-Lite | LOGIC BENCH | 192 | 7.3 | 100.0 | 97.9 | 89.6 |
| Gemini-3.1-Flash-Lite | MEDCALC BENCH | 205 | 100.0 | 100.0 | 94.1 | 96.1 |
| Gemini-3.1-Flash-Lite | THEOREM QA | 228 | 44.3 | 100.0 | 100.0 | 96.1 |

> "Table 8: Full results on skill-unnecessary instances. These instances are answered correctly both without external Skills and with the annotated gold Skill. UER denotes Unnecessary Exposure Rate, i.e., the percentage of instances on which retrieved Skill contents are exposed although they are not necessary for correctness under the evaluated model."

## Results on skill-beneficial instances (Table 7)
- "On skill-beneficial instances, Meta-Skill-managed access exhibits a more task- and model-dependent pattern."
- "It achieves strong gains on several MEDCALC BENCH and THEOREM QA settings, including improvements of 15.2 points on GLM-5.1/MEDCALC BENCH and 11.9 points on GLM-5.1/THEOREM QA."
- "These results indicate that capability-oriented access can improve the utility of exposed Skills when the agent successfully articulates its need."
- "However, substantial drops on GPT-5.4-mini and Gemini-3.1-Flash-Lite for LOGIC BENCH and CHAMP show that some agents do not reliably invoke Skill access when external support would be beneficial."

| Model | Benchmark | #Ben. | BER ↑ Meta-Skill | BER ↑ SkillGrep | Accuracy ↑ Meta-Skill | Accuracy ↑ SkillGrep |
|---|---|---:|---:|---:|---:|---:|
| Qwen3-8B | CHAMP | 59 | 59.3 | 100.0 | 67.8 | 78.0 |
| Qwen3-8B | LOGIC BENCH | 144 | 77.8 | 100.0 | 53.5 | 50.0 |
| Qwen3-8B | MEDCALC BENCH | 444 | 64.0 | 100.0 | 60.4 | 64.2 |
| Qwen3-8B | THEOREM QA | 212 | 100.0 | 100.0 | 90.1 | 81.6 |
| Qwen3.6-Plus | CHAMP | 15 | 26.7 | 100.0 | 33.3 | 53.3 |
| Qwen3.6-Plus | LOGIC BENCH | 123 | 59.3 | 100.0 | 52.8 | 64.2 |
| Qwen3.6-Plus | MEDCALC BENCH | 150 | 97.3 | 100.0 | 94.7 | 88.7 |
| Qwen3.6-Plus | THEOREM QA | 48 | 97.9 | 100.0 | 91.7 | 83.3 |
| GLM-5.1 | CHAMP | 32 | 43.8 | 100.0 | 65.6 | 78.1 |
| GLM-5.1 | LOGIC BENCH | 195 | 63.6 | 100.0 | 70.8 | 69.7 |
| GLM-5.1 | MEDCALC BENCH | 245 | 100.0 | 100.0 | 97.6 | 82.4 |
| GLM-5.1 | THEOREM QA | 84 | 100.0 | 100.0 | 90.5 | 78.6 |
| GPT-5.4-mini | CHAMP | 24 | 8.3 | 100.0 | 62.5 | 70.8 |
| GPT-5.4-mini | LOGIC BENCH | 70 | 4.3 | 100.0 | 11.4 | 64.3 |
| GPT-5.4-mini | MEDCALC BENCH | 22 | 54.5 | 100.0 | 81.8 | 77.3 |
| GPT-5.4-mini | THEOREM QA | 29 | 93.1 | 100.0 | 89.7 | 89.7 |
| Gemini-3.1-Flash-Lite | CHAMP | 12 | 0.0 | 100.0 | 0.0 | 83.3 |
| Gemini-3.1-Flash-Lite | LOGIC BENCH | 71 | 4.2 | 100.0 | 2.8 | 66.2 |
| Gemini-3.1-Flash-Lite | MEDCALC BENCH | 37 | 100.0 | 100.0 | 81.1 | 81.1 |
| Gemini-3.1-Flash-Lite | THEOREM QA | 21 | 38.1 | 100.0 | 23.8 | 85.7 |

> "Table 7: Full results on skill-beneficial instances. These instances are answered incorrectly without external Skills but correctly when the annotated gold Skill is provided. BER denotes Beneficial Exposure Rate, i.e., the percentage of instances on which retrieved Skill contents are exposed."

## Overall conclusion (verbatim)
- "Overall, Meta-Skill management provides a robust mechanism for avoiding unnecessary Skill exposure, while improving the recognition of beneficial Skill use remains an important direction for future work."
