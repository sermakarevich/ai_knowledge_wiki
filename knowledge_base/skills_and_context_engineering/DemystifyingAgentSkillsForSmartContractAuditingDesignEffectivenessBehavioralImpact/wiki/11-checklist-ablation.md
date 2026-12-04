[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Checklist Ablation (K1/R1) and Skill Activation Footprints
**In one sentence:** This chunk fragment reports with-vs-without skill numbers (e.g., K1 Checklist R1 w/o 79/120, K2 Incident w/ 97/120, W1 .vigilo w/ 100/120), maps 57 skill-activated audits to knowledge/tool/workflow footprints across agent–model configurations with Finding 10, and adds robustness, threats-to-validity, and related-work discussion.
## Key points
- K1 Checklist (count 15) R1 w/o skill is 79/120 (65.8%) with 79/274 = 28.8% and 49.7% on the third reported metric.
- K2 Incident (count 7) w/ skill is 97/120 (80.8%) (+22.8%) with 97/293 = 33.1% (+14.8%) and 71.2% (+43.2%).
- T1 Slither (count 18, Codex/GPT-5.5 context) R2 w/o skill is 79/120 (65.8%) with 79/242 = 32.6% and 64.3%.
- T2 Aderyn (count 15, Codex/GPT-5.5) w/ skill is 95/120 (79.2%) (+20.3%) with 95/284 = 33.5% (+2.5%) and 74.6% (+16.0%).
- T3 Semgrep (count 5) R3 w/o skill is 78/120 (65.0%) with 78/226 = 34.5% and 56.1%, while W1 .vigilo (count 17) w/ skill is 100/120 (83.3%) (+28.2%) with 100/324 = 30.9% (-10.6%) and 73.2% (+30.5%).
- Antigravity/Gemini-3.5-Flash shows only T1 Slither 4 and T2 Aderyn 2 in the fragment, and OpenCode/GLM-5.1 and OpenCode/DeepSeek-V4-Pro show "—" (no consistent footprint).
- Analysis of all 57 skill-activated audits vs paired without-skill executions finds Codex/GPT-5.5 has a comprehensive footprint (K1 checklists, K2 incident reasoning, expanded Slither/Aderyn/Semgrep use, staged/severity-bucketed scaffolds e.g. .vigilo), Gemini-3.5-Flash a partial tool-concentrated footprint, and the two OpenCode configurations no consistent footprint.
- Codex/GPT-5.5 repeated three times under identical settings consistently improves Detect Score and Award with Precision relatively stable, so the direction of improvement is preserved in every run per the robustness analysis.
---
## Ablation / comparison table fragment
**Covers:** chunk lines 1–15 (garbled table rows; exact transcription)

| Row label | Count | Condition | Metric A | Metric B | Metric C |
|---|---|---|---|---|---|
| K1: Checklist | 15 | R1 w/o | 79/120 (65.8%) | 79/274 = 28.8% | 49.7% |
| K2: Incident | 7 | w/ | 97/120 (80.8%) (+22.8%) | 97/293 = 33.1% (+14.8%) | 71.2% (+43.2%) |
| T1: Slither | 18 | R2 w/o | 79/120 (65.8%) | 79/242 = 32.6% | 64.3% |
| T2: Aderyn (Codex / GPT-5.5) | 15 | w/ | 95/120 (79.2%) (+20.3%) | 95/284 = 33.5% (+2.5%) | 74.6% (+16.0%) |
| T3: Semgrep | 5 | R3 w/o | 78/120 (65.0%) | 78/226 = 34.5% | 56.1% |
| W1: .vigilo | 17 | w/ | 100/120 (83.3%) (+28.2%) | 100/324 = 30.9% (-10.6%) | 73.2% (+30.5%) |
| T1: Slither (Antigravity / Gemini-3.5-Flash) | 4 | — | — | — | — |
| T2: Aderyn (Antigravity / Gemini-3.5-Flash) | 2 | — | — | — | — |
| OpenCode / GLM-5.1 | — | — | — | — | — |
| OpenCode / DeepSeek-V4-Pro | — | — | — | — | — |

Note: the chunk is a garbled table extraction; column headers and condition labels (R1/R2/R3, w/ vs w/o) are reproduced exactly as they appear without inferring missing labels.

## Skill activation footprints (57 paired audits)
**Covers:** chunk lines 17–40 (Table VIII mapping; §IV / RQ1.2–RQ1.4 references)

- Method stated in chunk: "we inspect all 57 skill-activated audits and compare each with its paired without-skill execution to characterize the structural footprints induced by skills."
- Mapping stated in chunk: "As shown in Table VIII, we map these footprints to the three skill design dimensions identified in §IV: knowledge representation (RQ1.2), tool dependencies (RQ1.3), and workflow structure (RQ1.4)."
- Codex/GPT-5.5: "exhibits a comprehensive footprint across all three dimensions"; knowledge dimension "applies structured checklists (K1) and incident-based (K2) reasoning patterns"; tool dimension "substantially expands the use of analyzers such as Slither (T1), Aderyn (T2), and Semgrep (T3)"; workflow dimension "instantiates skill-prescribed staged and severity-bucketed scaffolds (e.g., .vigilo)."
- Antigravity/Gemini-3.5-Flash: "exhibits a partial footprint concentrated mainly in the tool dimension, with increased use of Slither and Aderyn but limited changes in knowledge representation or workflow structure."
- Two OpenCode configurations: "show no consistent footprint across any dimension, indicating minimal observable propagation of skill design into execution trajectories."

> "Finding 10. Skill invocation preserves the core audit workflow backbone but introduces distinct activation positions and single or chained usage patterns across audit stages. Its downstream footprint varies across agent–model configurations, affecting knowledge usage, tool invocation, and workflow structure to different degrees."

## Discussion — Robustness Analysis (VII.A)
**Covers:** chunk lines 49–59 (Table IX reference; Codex/GPT-5.5 × 3 runs)

- Motivation: "Given the inherent stochasticity of LLMs, we repeat the Codex/GPT-5.5 experiment three times under identical settings."
- Result as stated: "As shown in Table IX, the with-skills configuration consistently improves Detect Score and Award across all runs, while Precision remains relatively stable with only minor fluctuations."
- Interpretation as stated: "The direction of improvement is preserved in every run, suggesting that the observed gains are not artifacts of random variation but a stable effect of skill augmentation."

## Discussion — Threats to Validity (VII.B)
**Covers:** chunk lines 61–63 plus lines 13–29 (internal/external validity excerpts present in chunk)

- Internal Validity: "Most of our results are based on single-run executions (due to the LLM agent monetary cost), which may be affected by LLM stochasticity. We mitigate this concern with the robustness analysis above, which shows stable directional improvements across repeated Codex/GPT-5.5 runs."
- Autonomous invocation limit: "In addition, we evaluate skills under autonomous invocation, which reflects realistic deployment but does not isolate the effect of each individual skill. Designing standardized benchmarks for per-skill causal attribution is left to future work."
- External Validity: "(i) Although EVM-Bench may raise potential data leak concerns, our study focuses on the relative effect of skill augmentation rather than absolute performance. (ii) Due to monetary constraints, we evaluate a representative set of frontier and cost-effective models rather than exhaustively covering all available agents. (iii) Our skill corpus is a temporal snapshot of a rapidly evolving ecosystem. To support reproducibility and future extension, we release the curated data and evaluation scripts."

## Related Work (VIII, partial)
**Covers:** chunk lines 30–63 (fragment as present)

- Design: "SkillReducer [22] identifies systemic inefficiencies and compresses skills for token efficiency."
- Generation: "AutoSKILL.md [25] mines interaction trajectories into skill documents, OpenClaw-Skill [31] searches a collective skill tree across models, and SkillNet [30] provides open infrastructure for creating and connecting skills at scale."
- Composition: "SkillWeaver [21] uses decompose-retrieve-compose routing, while SkillOpt [54] performs optimization through a transferable text-space optimizer."
- Evaluation and other: "SkillsBench [29] supports paired evaluation of skill efficacy, SkillMAS [38] studies application by co-evolving skills with multi-agent systems, and a security study [33] reports that 26.1% of skills contain vulnerabilities."
- Gap claim: "However, these efforts largely study agent skills in a domain-agnostic manner, often leaving the analysis at a black-box level with no in-depth, domain-specific insights."
- Audit context: mentions "GPTScan [45], PropertyGPT [32], iAudit [35], and LLM-SmartAudit [51]" as LLM-based methods and "EVMBench [50]" as agent-based auditing benchmark; notes "a growing number of smart contract audit skills have been developed" yet "little is known about how such skills are designed, how effective they are in practice, or how they influence agent" (sentence cut off in chunk).

**Covers:** Checklist ablation fragment (K1/R1 w/o 79/120) with with-vs-without rows; 57-audit footprint analysis and Finding 10; Discussion VII.A–B and Related Work VIII partials as present in chunk lines 1–63.
