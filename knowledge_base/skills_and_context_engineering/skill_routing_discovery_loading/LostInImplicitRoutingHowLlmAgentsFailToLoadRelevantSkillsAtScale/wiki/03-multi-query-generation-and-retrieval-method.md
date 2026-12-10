[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Multi-Query Generation and Retrieval Method
**In one sentence:** The chunk describes a controlled skill-scaling setup (Figure 2) where instruction, files, verifier, and golden skills are fixed while distractor count varies, routed through multi-query generation, per-query retrieval, quota aggregation, and LLM/RAG/hybrid preselection capped at five skills before final selection and agent execution.
## Key points
- The setup keeps the task instruction, files, verifier, and relevant (golden) skills fixed and varies only the number of added irrelevant skills.
- The pipeline lists: 1) Multi-query Generation (LLM), 2) Retrieve by Each Query, 3) Quota Aggregation, then LLM Preselection (Context-Limited), RAG Preselection, and Hybrid Preselection.
- Downstream steps are: 4) LLM Final Selector (Query-Aware), 5) Selected Skill Subset, 6) Agent Execution (Load SKILL.md & resources), 7) Verifier (Evaluate Output).
- The chunk annotates: "Hybrid preselection is the most robust strategy across scales", "Preselection is clearly effective", and "Naive exposure drops sharply at 100 skills".
- Distractors are sampled with fixed seed (42) so they are identical across models and strategies, with scales s in {0, 10, 100, 1000, 10000} and golden skills always installed.
- Every preselector exposes at most five skills: LLM-based selectors choose up to five, and RAG returns the top five by embedding similarity.
- Main experiments use three open-weight executors (GLM-5, Kimi K2.5, MiniMax M2.5) with Qwen text-embedding-v4 for RAG/hybrid, averaging over three runs per task-condition for more than 15,000 trajectories and 10 billion tokens.
---
## Figure 2: controlled skill-scaling setup and routing strategies
**Covers:** Figure 2 caption and diagram labels

Starting from an existing Skills-Bench task, the setup keeps "the instruction, files, verifier, and relevant skills fixed while varying only the number of added irrelevant skills."

Diagram labels present in the chunk:

| Stage | Label in chunk |
|---|---|
| 1 | Multi-query Generation (LLM) |
| 2 | Retrieve by Each Query |
| 3 | Quota Aggregation; LLM Preselection (Context-Limited) "(Scales, but Noisy)"; RAG Preselection; Hybrid Preselection |
| 4 | LLM Final Selector (Query-Aware) |
| 5 | Selected Skill Subset |
| 6 | Agent Execution; "Load SKILL.md & resources" |
| 7 | Verifier; "Evaluate Output" |

Other verbatim annotations in the diagram region:

- "Thousands of skills; only a few are relevant (golden)."
- "Same task, same verifier; only skill inventory grows."
- "Golden (Relevant) Skills", "Distractor (Irrelevant) Skills", "Process / Step"
- "Hybrid preselection is the most robust strategy across scales."
- "Preselection is clearly effective."
- "Naive exposure drops sharply at 100 skills."

## Scale, distractors, and preselector cap
**Covers:** distractor sampling and scale paragraph

- Distractors are sampled "with a fixed seed (42), so the distractors are identical across models and strategies."
- Evaluated scales: "s ∈ {0, 10, 100, 1000, 10000}, always installing the golden skills."
- "Every preselector exposes at most five skills: LLM-based selectors choose up to five, and RAG returns the top five by embedding similarity."

## Models and scale
**Covers:** models-and-scale paragraph

- "the main experiments use three open-weight executors: GLM-5 (Zeng et al., 2026), Kimi K2.5 (Bai et al., 2026), and MiniMax M2.5 (MiniMax AI, 2026)"
- "RAG and hybrid preselection use Qwen text-embedding-v4 embeddings."
- "Each model runs every task and condition three times, and we average over the task–model–run grid, for more than 15,000 trajectories and 10 billion tokens in total."
- "A budget-limited validation on Claude Opus 4.6, Gemini 3.1 Pro, and GPT-5.4 yields consistent conclusions (Appendix E)."

## Adjacent results fragment included in this chunk (garbled OCR)
**Covers:** Sections 3.2–3.2.2 fragment and Figure 3 axis labels present in the chunk

The chunk also contains a partial OCR fragment of the implicit-routing results, reproduced here without completion because the text breaks off mid-sentence:

- "3.2 Lost in Implicit Routing" / "3.2.1 Implicit loading degrades before task success" / "3.2.2 Library growth suppresses skill use"
- "Figure 3 shows implicit routing for the three open-weight models. Implicit routing collapses as irrelevant skills grow. With only 100 irrelevant skills, loaded-skill recall already falls by 24.6, 15.6, and 20.7 points for GLM-5, Kimi K2.5" [breaks off]
- "Table 1 shows that from zero to 1,000 distractors, the average number of loaded skills falls from 1.72 to 0.66 and the zero-load rate rises from 9.2% to 50.8%."
- "Non-golden loading is rare (2.32% of evaluations), and only 0.95% of evaluations load a non-golden skill whose embedding cosine similarity to a missed golden skill exceeds" [breaks off]
- Figure 3 panel titles present: "End-to-end Pass@3", "Loaded-skill recall", "Zero-load rate"; x-axes: "Added irrelevant skills" with ticks "0, 10, 100, 1k"; legend entries "GLM-5", "Kimi K2.5", "MiniMax M2.5".

**Covers:** Method chunk: multi-query generation (LLM) retrieval approach (chunk slug 03-1-multi-query-generation-llm-2; Figure 2 through models-and-scale paragraph plus truncated 3.2/Figure 3 fragment)
