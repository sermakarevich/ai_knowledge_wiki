> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Detection Performance Results (Table 16)
**In one sentence:** On a 100-skill subset, SkillScan achieves the highest recall (82.0%) and F1 (83.9%) plus the only prompt-injection detection (78.6% PI recall), while existing tools match or exceed it on precision but miss 32–42% of vulnerable skills.
## Key points
- Table 16 compares four tools on a 100-skill subset reporting precision, recall, F1, and PI recall for prompt-injection patterns.
- Bandit reaches 91.2% precision but only 58.0% recall and 70.9% F1, with 0% PI recall.
- Semgrep reaches 87.4% precision, 64.0% recall, and 73.9% F1, with 0% PI recall.
- Snyk Code reaches 84.8% precision, 68.0% recall, and 75.5% F1, with 0% PI recall.
- SkillScan (ours) reaches 86.0% precision, 82.0% recall, and 83.9% F1, with 78.6% PI recall.
- Existing tools miss 32–42% of vulnerable skills despite comparable or higher precision, and none detected any prompt-injection patterns.
- SkillScan's recall advantage is attributed to agent-skill-specific patterns and LLM-based semantic analysis for obfuscation, while existing tools matched or exceeded it on code-level supply-chain patterns.
---
## Table 16: Tool comparison on 100-skill subset
**Covers:** Results — Table 16 summarizes detection performance

PI = Prompt Injection patterns (instruction-level).

| Tool | Prec. | Recall | F1 | PI Recall |
|---|---|---|---|---|
| Bandit | 91.2% | 58.0% | 70.9% | 0% |
| Semgrep | 87.4% | 64.0% | 73.9% | 0% |
| Snyk Code | 84.8% | 68.0% | 75.5% | 0% |
| SkillScan (ours) | 86.0% | 82.0% | 83.9% | 78.6% |

## Key Findings
- "Existing tools achieve comparable or higher precision but substantially lower recall, missing 32–42% of vulnerable skills"
- "No existing tool detected any prompt injection patterns (PI Recall = 0%)—these instruction-level threats are outside their design scope"
- "SkillScan's recall advantage stems from (1) agent-skill-specific patterns (instruction override, exfiltration commands) and (2) LLM-based semantic analysis for obfuscation"
- "Existing tools excelled at code-level supply chain patterns (unpinned dependencies, unsafe deserialization) where they matched or exceeded SkillScan"

## Interpretation
- "These results suggest SkillScan provides incremental value specifically for agent-skill threats, while existing tools remain effective for traditional code vulnerabilities."
- "A defense-in-depth approach combining SkillScan with established SAST tools would maximize coverage."
