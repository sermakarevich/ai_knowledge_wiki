[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Implicit-Routing Scaling by Execution (Figure 3)
**In one sentence:** As added irrelevant skills grow from 0 to 1,000, implicit routing collapses through under-loading rather than substitution — average skills loaded fall 1.72 to 0.66, zero-load rate rises 9.2% to 50.8%, and loaded-skill recall falls 73.5% to 27.6% — even though the same LLMs can still explicitly select the golden skills at high recall.
## Key points
- Figure 3 plots implicit-routing scaling by execution model with (a) end-to-end Pass@3, (b) loaded-skill recall, and (c) zero-load rate, varying only the number of added irrelevant skills.
- Table 1 (86 tasks, slightly broader set than the main study) shows average skills loaded falling 1.72 / 1.54 / 1.20 / 0.66 across s = 0 / 10 / 100 / 1000.
- Zero-load rate rises 9.2% / 13.0% / 27.9% / 50.8% and loaded-skill recall (Load Rec.) falls 73.5% / 67.8% / 52.9% / 27.6% across the same s = 0 / 10 / 100 / 1000 scale.
- Routing collapse is under-loading, not substitution: at 1,000 irrelevant skills loaded-skill precision is still 88.6%, 87.2%, and 76.4% for the three models, and by construction no distractor duplicates a golden skill.
- Above-threshold loads concentrate at s = 1000 (7.19% and 3.79%, respectively), and the above-threshold cases are near-duplicates such as pdf-reader for pdf or excel for xlsx.
- At 1,000 irrelevant skills the implicit-vs-explicit gap is large: GLM-5 loads 20.9% but selects 82.5%, Kimi K2.5 loads 40.5% but selects 80.7%, and MiniMax M2.5 loads 21.5% but selects 58.4%.
- Narrowing the visible skill set with preselection reduces the scale effect on Pass@3, loaded-skill recall, and zero-load rate; at 100 added skills LLM preselection raises aggregate loaded-skill recall from 53.3% to 73.0% and Pass@3 from 49.4% to 54.9%, while at 10,000 hybrid preselection reaches 55.2% recall and 50.4% Pass@3 versus 48.5% and 41.5% for RAG.
---
## Figure 3: Implicit-routing scaling by execution
**Covers:** Figure 3 caption

Verbatim:

> "Figure 3: Implicit-routing scaling by execution model. (a) End-to-end Pass@3. (b) Loaded-skill recall. (c) Zero-load rate. Only the number of added irrelevant skills changes."

## Skill-loading behavior as distractors grow (Table 1)
**Covers:** Table 1 and caption fragment

| s | Avg. skills loaded | ZeroLoad (%) | Load Rec. (%) |
|---|---|---|---|
| 0 | 1.72 | 9.2 | 73.5 |
| 10 | 1.54 | 13.0 | 67.8 |
| 100 | 1.20 | 27.9 | 52.9 |
| 1000 | 0.66 | 50.8 | 27.6 |

Verbatim:

> "Table 1: Skill-loading behavior as the number of irrelevant skills grows. ZeroLoad and loaded-skill recall are percentages. This analysis covers 86 tasks, a slightly broader set than the main study (Appendix I)."

## Under-loading, not substitution
**Covers:** Section 3.2 fragment preceding 3.2.3

Verbatim:

> "0.8. Such loads concentrate at s = 1000 (7.19% and 3.79%, respectively), and the above-threshold cases are near-duplicates such as pdf-reader for pdf or excel for xlsx."
> "When agents do load skills, the loads are mostly correct: under implicit routing at 1,000 irrelevant skills, loaded-skill precision is still 88.6%, 87.2%, and 76.4% for the three models (Appendix F)."
> "By construction, no distractor duplicates a golden skill."
> "Routing collapse therefore primarily reflects under-loading, not substitution (details in Appendix I)."

## The same skills are recognizable when selected explicitly (Table 2)
**Covers:** Section 3.2.3 and Table 2

| Model | Measure | 0 | 10 | 100 | 1k |
|---|---|---|---|---|---|
| GLM-5 | Implicit loaded | 79.6 | 71.8 | 55.0 | 20.9 |
| GLM-5 | Explicit selected | 98.4 | 93.1 | 91.7 | 82.5 |
| Kimi K2.5 | Implicit loaded | 78.8 | 74.4 | 63.2 | 40.5 |
| Kimi K2.5 | Explicit selected | 98.5 | 93.3 | 90.7 | 80.7 |
| MiniMax M2.5 | Implicit loaded | 62.3 | 58.2 | 41.6 | 21.5 |
| MiniMax M2.5 | Explicit selected | 98.3 | 88.0 | 83.6 | 58.4 |

Verbatim:

> "Table 2: Implicit loaded-skill recall (%) versus explicit LLM selected-skill recall (%) by model and number of added irrelevant skills."
> "Are the relevant skills intrinsically hard to recognize?"
> "Table 2 compares implicit loaded-skill recall with routing-only selected-skill recall for the same models and scales."
> "The same LLMs still identify the needed skills when selection is explicit."
> "At 1,000 irrelevant skills, GLM-5 loads 20.9% of golden skills but selects 82.5%, and Kimi K2.5 loads 40.5% but selects 80.7%; MiniMax M2.5 shows a smaller but still large gap (21.5% vs. 58.4%)."
> "The full metadata list thus often suffices for recognition when selection is the sole objective; the failure arises when selection is folded into reading files, planning commands, and completing the task."

## Explicit routing across library sizes (Figure 4)
**Covers:** Sections 3.3–3.3.1 and Figure 4 caption

Verbatim:

> "Since the bottleneck lies in routing during execution, we next ask how much preselection helps when the executor sees only the selected subset."
> "We do not propose a new routing algorithm; we compare simple preselectors to show when this design helps and what it costs."
> "Figure 4 compares implicit routing with the three preselectors. Narrowing the visible skill set reduces the scale effect: Pass@3, loaded-skill recall, and zero-load rate all become less sensitive to library size."
> "The best strategy depends on scale. LLM preselection is strongest around 100 added skills, whereas hybrid preselection is strongest at 1,000 and remains usable at 10,000, where full-list LLM preselection is omitted as infeasible."
> "At 100 added skills, LLM preselection raises aggregate loaded-skill recall from 53.3% to 73.0% and Pass@3 from 49.4% to 54.9%; at 10,000, hybrid preselection reaches 55.2% recall and 50.4% Pass@3, versus 48.5% and 41.5% for RAG (Appendix D.2)."
> "Table 3 shows the same pattern for each executor: at 1,000 added skills, for instance, LLM preselection raises Pass@3 from 42.7% to 58.5% for GLM-5 and from 29.3% to 42.7% for MiniMax M2.5."
> "Figure 4: Skill scaling curves by routing strategy. (a) End-to-end Pass@3. (b) Loaded-skill recall. (c) Zero-load rate."

Note: the chunk ends with a truncated Table 3 header fragment ("Model w/o 0 10 100 1k 10k ... s Strat. A-In A-Out P-In P-Out Total") with no complete rows in this chunk.

**Covers:** Figure 3 chunk: how implicit routing scales with execution (Figure 3 caption; Table 1; Section 3.2 under-loading fragment; Section 3.2.3 and Table 2; Sections 3.3–3.3.1 and Figure 4 caption)
