[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dataset statistics and evaluation setup (Table 1)
**In one sentence:** The paper evaluates on three fixed datasets — LoCoMo (1,540), LongMemEval-S (500), and BEAM-100K (400) — using full sets for main comparisons, the full LoCoMo set for ablations, and fixed stratified subsets for Reader-effort analysis.
## Key points
- LoCoMo covers 4 QA types with 1,540 full questions and a 100-question Reader-effort subset; component ablations use the full LoCoMo set.
- LongMemEval-S covers 6 QA types with 500 questions and no subset (500 / –).
- BEAM-100K covers 10 capabilities with 400 full questions and a 200-question subset.
- Main method comparisons use the complete evaluation sets; Reader-effort analyses use fixed subsets.
- Subsets are stratified by conversation and question type, selected independently of model outputs and scores, and all conditions within one analysis use the same subset.
- LoCoMo and LongMemEval-S use GPT-4o-mini (temperature 0) as judge on complete, unmodified answers, reporting LLM-judge accuracy by type and overall (proportion correct).
- BEAM-100K scores each rubric criterion 0, 0.5, or 1, averages criteria within a question then over questions for the nugget score, plus pass rate for scores ≥ 0.5.
---
## Table 1: evaluation datasets
**Covers:** Table 1 dataset/benchmark statistics + surrounding evaluation-scope and metric text in chunk 04

| Dataset | Task scope | Full / subset |
|---|---|---|
| LoCoMo | 4 QA types | 1,540 / 100 |
| LongMemEval-S | 6 QA types | 500 / – |
| BEAM-100K | 10 capabilities | 400 / 200 |

Verbatim scope rules from the chunk:
- "Component ablations use the full LoCoMo set."
- "The main method comparisons use the complete evaluation sets; component ablations use the full LoCoMo set, and Reader-effort analyses use fixed subsets."
- "Subsets are stratified by conversation and question type and selected independently of model outputs and scores."
- "Within each analysis, all conditions use the same subsets."

## BEAM-100K capabilities
**Covers:** capability list in chunk 04

The 10 capabilities are: information extraction (IE), multi-session reasoning (MR), temporal reasoning (TR), knowledge update (KU), contradiction resolution (CR), event ordering (EO), instruction following (IF), preference following (PF), summarization (SUM), and abstention (ABS).

## Evaluation metrics
**Covers:** Evaluation Metrics paragraph in chunk 04

- "We use GPT-4o-mini as the judge with temperature 0 to evaluate complete, unmodified answers."
- "For LoCoMo and LongMemEval-S, the judge assesses correctness based on the question, reference answer, and task-specific requirements."
- "We report LLM-judge (LJ) accuracy by question type and overall."
- "Overall accuracy is the proportion of correctly answered questions across the evaluation set."
- "For BEAM-100K, each rubric criterion receives a score of 0, 0.5, or 1; we average criteria within each question and then average over questions to obtain the overall nugget score."
- "We also report the pass rate, counting questions with a score of at least 0.5 as passes."

## Implementation details (comparison setup)
**Covers:** Implementation Details paragraph in chunk 04

- Compared methods: "A-Mem (Xu et al., 2025), Mem0 (Chhikara et al., 2025), MemoryOS (Kang et al., 2025), Nemori (Ma et al., 2026), LightMem (Fang et al., 2026), and E-mem (Wang et al., 2026a)."
- "In the primary comparisons, GPT-6 Luna serves as both the memory-construction model (Writer) and the question-answering model (Reader) for every memory method, while each method retains its own memory organization and retrieval pipeline; no Reader uses reasoning effort."
- "Full Context uses the same Reader and answers directly from the complete original history, without truncation or retrieval tools."
- "We additionally report S O M EM with other backbones, each serving as both Writer and Reader; these rows are excluded from the ranking."
- "Bold and underline mark the best and second-best distinct values among methods with the shared Reader, including ties."
- "The cross-model and Reader-effort analyses further use GPT-5.6 Luna, Gemini 3 Flash, DeepSeek V4 Flash, Qwen 3.8 Flash, GPT-6.1 Sol, and GLM-5.3 Flash."
