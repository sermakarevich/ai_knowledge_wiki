> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# These cases illustrate how routing quality
**In one sentence:** Three mechanism illustrations drawn from the 3-trial evaluation show routing quality determines end-to-end agent execution, with SkillRouter flipping complete failures to successes in two positive cases but losing to the larger baseline in one specialized multi-skill domain.
## Key points
- Cases are mechanism illustrations from the 3-trial evaluation, not statistical proofs, of how routing quality affects end-to-end agent execution.
- Case A (software-dependency-audit): baseline top-1 retrieves `dependency-security` and scores 0/12 across all four agents, while SKILLROUTER top-1 retrieves `trivy-offline-vulnerability-scanning` and scores 12/12.
- Case A gold skills are `cvss-score-extraction`, `trivy-offline-vulnerability-scanning`, and `vulnerability-csv-reporting` for the query auditing dependencies, extracting CVSS scores, and producing a CSV report.
- Case B (video-tutorial-indexer): Qwen3-Emb-0.6B and Qwen3-Emb-8B rank gold skill `speech-to-text` at positions 25 and 6 while SR-Emb-0.6B ranks it first; baseline top-1 (`video-explorer`) scores 0/12 vs SKILLROUTER top-1 (`speech-to-text`) scoring 9/12 (glm-5 3/3, Kimi-K2.5 2/3, Opus 3/3, Sonnet 1/3).
- Case C (hvac-control, negative): baseline top-1 retrieves gold skill `first-order-model-fitting` and scores 8/12 while SKILLROUTER top-1 retrieves non-gold `simulation-metrics` and scores 4/12; in top-10 the baseline recovers all 5 gold skills vs SKILLROUTER recovering only 1.
- Table 25 reports direct end-to-end agent success rates (%) by model and skill condition with 3 trials per task using the natural (non-synthetic, no Hard-tier distractors) pool, including Gold-skills oracle, No-skills, and Retrieved-skills at Top-1/10 for Qwen3-Pipeline-16B vs SkillRouter-1.2B.
- Supplementary SkillBench-Supp appendix details in this chunk cover GT skill sources (51 OpenClaw + 19 AgentSkillOS + 30 pool-selected), 77,537-skill pool after removing 114 equivalent pairs, and 256 generated queries (168 descriptive + 88 indirect).
---
## Case A (positive): Semantic distractor avoidance
**Covers:** case studies on how routing quality affects agents

Query:
> "Audit project dependencies for known vulnerabilities, extract CVSS scores, and produce a CSV report."

- Gold skills: `cvss-score-extraction`, `trivy-offline-vulnerability-scanning`, `vulnerability-csv-reporting`.
- Retrieval: baseline top-1 retrieves `dependency-security` (described as "a community-contributed skill about general dependency security"), while SKILLROUTER top-1 retrieves `trivy-offline-vulnerability-scanning` ("a gold skill providing the specific offline scanning workflow").
- Result: "Baseline top-1 scores 0/12 across all four agents; SKILLROUTER top-1 scores 12/12."
- Claim: "Every agent transitions from complete failure to complete success when the correct skill is routed. This is the most dramatic case in the dataset and illustrates how semantically similar but functionally distinct skills can completely block downstream execution when the wrong one is selected."

## Case B (positive): Surface-matching trap
Query: "Index a video tutorial by extracting and timestamping its spoken content."

- Gold skill: `speech-to-text`.
- Retrieval ranking: "Qwen3-Emb-0.6B and Qwen3-Emb-8B rank the gold skill at positions 25 and 6, respectively, whereas SR-Emb-0.6B ranks it first."
- Downstream comparison: "the baseline top-1 retrieves video-explorer (matching the surface keyword "video"), while SKILLROUTER retrieves speech-to-text (matching the required function: transcription)."
- Result: "Baseline top-1 scores 0/12; SKILLROUTER top-1 scores 9/12 (glm-5 3/3, Kimi-K2.5 2/3, Opus 3/3, Sonnet 1/3)."
- Claim: "The baseline retriever matches on the task's surface topic (video) rather than its functional requirement (audio transcription), a failure mode that the trained router avoids."

## Case C (negative): Specialized multi-skill domains
Query: "Design and tune a model-predictive HVAC controller with safety interlocks."

- Gold skills: `excitation-signal-design`, `first-order-model-fitting`, `imc-tuning-rules`, `safety-interlocks`, `scipy-curve-fit`.
- Retrieval: "The baseline top-1 retrieves first-order-model-fitting (a gold skill); SKILLROUTER top-1 retrieves simulation-metrics (a related but non-gold control-engineering skill). In the top-10 setting, the baseline recovers all 5 gold skills, while SKILLROUTER recovers only 1."
- Result: "Baseline top-1 scores 8/12; SKILLROUTER top-1 scores 4/12."
- Claim: "This case illustrates where the compact router falls short: in highly specialized multi-skill engineering domains requiring precise vocabulary matching across multiple sub-disciplines, the 16B baseline's deeper domain representation produces substantially better retrieval."

## Table 25: Direct end-to-end agent success rates (%)
Table caption verbatim: "Table 25: Direct end-to-end agent success rates (%) by model and skill condition. Each task is evaluated three times per condition. Retrieved skills use the natural pool, i.e., the non-synthetic benchmark pool without Hard-tier distractors."

| Model | Skill Condition | Router / Source | Top-K | Single | Multi | Overall |
|---|---|---|---|---|---|---|
| Kimi-K2.5 | No skills | None | – | 12.50 | 9.15 | 10.22 |
| Kimi-K2.5 | Gold skills | Oracle ground-truth | GT | 20.83 | 25.49 | 24.00 |
| Kimi-K2.5 | Retrieved skills | Qwen3-Pipeline-16B | 1 | 20.83 | 11.76 | 14.67 |
| Kimi-K2.5 | Retrieved skills | SkillRouter-1.2B | 1 | 20.83 | 16.34 | 17.78 |
| Kimi-K2.5 | Retrieved skills | Qwen3-Pipeline-16B | 10 | 16.67 | 21.57 | 20.00 |
| Kimi-K2.5 | Retrieved skills | SkillRouter-1.2B | 10 | 19.44 | 17.65 | 18.22 |
| glm-5 | No skills | None | – | 11.11 | 12.42 | 12.00 |
| glm-5 | Gold skills | Oracle ground-truth | GT | 37.50 | 23.53 | 28.00 |
| glm-5 | Retrieved skills | Qwen3-Pipeline-16B | 1 | 36.11 | 19.61 | 24.89 |
| glm-5 | Retrieved skills | SkillRouter-1.2B | 1 | 36.11 | 16.99 | 23.11 |
| glm-5 | Retrieved skills | Qwen3-Pipeline-16B | 10 | 19.44 | 21.57 | 20.89 |
| glm-5 | Retrieved skills | SkillRouter-1.2B | 10 | 30.56 | 22.22 | 24.89 |
| Claude Sonnet 4.6 | No skills | None | – | 13.89 | 22.22 | 19.56 |
| Claude Sonnet 4.6 | Gold skills | Oracle ground-truth | GT | 40.28 | 43.79 | 42.67 |
| Claude Sonnet 4.6 | Retrieved skills | Qwen3-Pipeline-16B | 1 | 31.94 | 34.64 | 33.78 |
| Claude Sonnet 4.6 | Retrieved skills | SkillRouter-1.2B | 1 | 36.11 | 37.25 | 36.89 |
| Claude Sonnet 4.6 | Retrieved skills | Qwen3-Pipeline-16B | 10 | 33.33 | 38.56 | 36.89 |
| Claude Sonnet 4.6 | Retrieved skills | SkillRouter-1.2B | 10 | 36.11 | 42.48 | 40.44 |
| Claude Opus 4.6 | No skills | None | – | 12.50 | 20.26 | 17.78 |
| Claude Opus 4.6 | Gold skills | Oracle ground-truth | GT | 25.00 | 41.18 | 36.00 |
| Claude Opus 4.6 | Retrieved skills | Qwen3-Pipeline-16B | 1 | 18.06 | 35.29 | 29.78 |
| Claude Opus 4.6 | Retrieved skills | SkillRouter-1.2B | 1 | 26.39 | 35.29 | 32.44 |
| Claude Opus 4.6 | Retrieved skills | Qwen3-Pipeline-16B | 10 | 12.50 | 29.41 | 24.00 |
| Claude Opus 4.6 | Retrieved skills | SkillRouter-1.2B | 10 | 18.06 | 32.03 | 27.56 |

## Appendix N fragment in this chunk: SkillBench-Supp construction
- N statement: "This appendix provides the full construction details, query-generation prompts, quality assurance measures, and complete results for the supplementary benchmark referenced in Section 5.4."
- N.1 GT skill sources: "The 100 GT skills are drawn from three independent sources to ensure breadth:" OpenClaw official repository (51 skills), AgentSkillOS benchmark (19 skills), Pool-selected skills (30 skills stratified-sampled from the 78K base pool across 25 domains, uniquely named, body length 1,000–15,000 characters).
- N.2 Pool construction: candidate pool from the same ~78K base pool; two deduplication steps: (1) content deduplication removing identical/near-identical content to any GT skill, (2) functional-overlap removal retrieving top-5 similar pool entries via BM25 (name + description + body) plus LLM equivalence judgment (Claude Sonnet), removing 114 equivalent pairs across 49 GT skills (github, docx, xlsx, pptx each with 5 equivalents, the maximum observed); final pool contains 77,537 skills.
- N.3 Query generation: 2–3 queries per GT skill using Claude Sonnet (claude-sonnet-4-6) at temperature 0.8; Descriptive queries (168 total: Scenario 82 queries 80–250 words, Developer 86 queries 40–120 words) and Indirect queries (88 total, 50–180 words); automated QC on skill-name leakage, CLI command-name leakage, and length compliance with up to 3 regenerations; final 256 queries (lengths min 43, max 226, mean 117 words).

**Covers:** case studies on how routing quality affects agents
