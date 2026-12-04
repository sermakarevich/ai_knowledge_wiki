[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Method comparison across KU / MS / SSA / SSP / SSU metrics
**In one sentence:** The chunk compares methods on KU, MS, SSA, SSP, SSU, TR and Overall scores plus LoCoMo ablations, Writer–Reader reuse, and Reader reasoning-effort scaling, with S O M EM on top and memory reusable across Readers.
## Key points
- S O M EM leads Overall at 76.50, and S O M EM† reaches 90.20, but the † row uses DeepSeek V4 Flash and is excluded from the ranking while all other rows use GPT-6 Luna.
- On the KU/MS/SSA/SSP/SSU breakdown, leaders vary by column: Full Context leads KU (92.31) and SSA (tied 96.43), LightMem leads MS (75.56) and SSP (86.67), and S O M EM leads SSU (98.57, 100.00 with †).
- Removing Source hurts most in the LoCoMo ablation: Overall falls from 88.96 (Full) to 80.32, with SH 83.35, MH 82.98, OD 52.08, TR 78.50.
- Frozen Writer memory is reusable: other Readers can use the same documents and evidence references without rebuilding memory, so Writer and Reader can be chosen separately.
- Reader choice changes the task profile: DeepSeek V4 Flash has higher multi-hop accuracy than GPT-5.6 Luna and Gemini 3 Flash, while Qwen 3.8 Flash consistently has the highest open-domain accuracy.
- More Reader reasoning effort generally helps, with more sustained gains on BEAM's longer histories, but gains saturate and can reverse at the highest setting depending on Reader and task.
- Higher effort does not always cost more tokens: on BEAM-100K, moving GPT-6 Luna from High to xHigh improves quality while reducing searches, document reads, Reader calls, and cumulative token usage.
---
## Method scores by KU / MS / SSA / SSP / SSU / TR / Overall
**Covers:** chunk table "Method KU MS SSA SSP SSU TR Overall"

| Method | KU | MS | SSA | SSP | SSU | TR | Overall |
|---|---|---|---|---|---|---|---|
| Full Context | 92.31 | 51.13 | 96.43 | 53.33 | 90.00 | 42.11 | 65.80 |
| A-Mem | 75.64 | 49.62 | 96.43 | 30.00 | 92.86 | 45.86 | 62.80 |
| Mem0 | 91.03 | 60.90 | 76.79 | 73.33 | 91.43 | 62.41 | 72.80 |
| MemoryOS | 73.08 | 36.09 | 87.50 | 66.67 | 72.86 | 30.08 | 53.00 |
| Nemori | 79.49 | 51.88 | 82.14 | 33.33 | 92.86 | 60.15 | 66.40 |
| LightMem | 91.67 | 75.56 | 25.00 | 86.67 | 92.86 | 71.80 | 74.50 |
| E-mem | 87.18 | 46.62 | 94.64 | 26.67 | 85.71 | 56.39 | 65.20 |
| S O M EM | 77.56 | 58.65 | 99.11 | 73.33 | 98.57 | 73.31 | 76.50 |
| S O M EM† | 91.03 | 83.46 | 100.00 | 76.67 | 100.00 | 90.23 | 90.20 |

Note from chunk: "Writer and Reader: † DeepSeek V4 Flash. This row is excluded from the ranking; all other rows use GPT-6 Luna."

## LoCoMo component ablations (Table 5)
**Covers:** Table 5 LoCoMo component ablations on all 1,540 questions (LJ accuracy, %)

Table note in chunk: "Bold marks the Full reference, not the best score."

| Condition | SH | MH | OD | TR | Overall |
|---|---|---|---|---|---|
| Full | 94.53 | 83.33 | 59.38 | 88.16 | 88.96 |
| w/o Topic | 92.51 | 76.95 | 57.29 | 85.67 | 86.04 |
| w/o Core | 93.10 | 86.52 | 58.33 | 89.41 | 88.96 |
| w/o Source | 83.35 | 82.98 | 52.08 | 78.50 | 80.32 |
| w/o Recent | 92.51 | 81.91 | 57.29 | 89.10 | 87.66 |
| w/o Timeline | 93.22 | 85.46 | 53.12 | 86.92 | 87.99 |
| w/o Graph | 92.87 | 84.04 | 61.46 | 86.92 | 88.05 |

## Writer–Reader reuse (Table 6)
**Covers:** Table 6 LoCoMo accuracy (%) for Writer–Reader combinations on all 1,540 questions

Table note in chunk: "Each Writer's frozen memory is reused by all Readers. Bold marks the best Reader for each Writer and task, including ties."

| Writer | Reader | SH | MH | OD | TR | Overall |
|---|---|---|---|---|---|---|
| GPT-5.6 Luna | GPT-5.6 Luna | 95.36 | 91.49 | 72.92 | 90.97 | 92.34 |
| GPT-5.6 Luna | Gemini 3 Flash | 96.67 | 91.49 | 67.71 | 91.28 | 92.79 |
| GPT-5.6 Luna | DeepSeek V4 Flash | 96.79 | 92.91 | 69.79 | 90.97 | 93.18 |
| GPT-5.6 Luna | Qwen 3.8 Flash | 95.01 | 93.97 | 73.96 | 93.77 | 93.25 |
| Gemini 3 Flash | GPT-5.6 Luna | 96.08 | 91.13 | 64.58 | 90.03 | 91.95 |
| Gemini 3 Flash | Gemini 3 Flash | 94.89 | 91.13 | 63.54 | 89.72 | 91.17 |
| Gemini 3 Flash | DeepSeek V4 Flash | 96.79 | 94.68 | 60.42 | 91.90 | 93.12 |
| Gemini 3 Flash | Qwen 3.8 Flash | 94.65 | 90.07 | 66.67 | 90.65 | 91.23 |
| DeepSeek V4 Flash | GPT-5.6 Luna | 95.24 | 91.49 | 69.79 | 90.65 | 92.01 |
| DeepSeek V4 Flash | Gemini 3 Flash | 96.91 | 91.84 | 68.75 | 90.34 | 92.86 |
| DeepSeek V4 Flash | DeepSeek V4 Flash | 95.96 | 93.26 | 65.62 | 91.90 | 92.73 |
| DeepSeek V4 Flash | Qwen 3.8 Flash | 92.39 | 89.01 | 70.83 | 90.97 | 90.13 |

Verbatim claims from chunk:
- "The usefulness of the constructed memory therefore extends beyond the model that produced it: other Readers can use the same documents and evidence references without rebuilding memory."
- "Reader choice also changes the task profile of the same memory."
- "Multi-hop questions require combining recorded facts, while open-domain questions require inferences from conversational context; these distinct requirements make the task breakdown more informative than a single overall Reader ranking."
- "Qwen 3.8 Flash's lower single-hop accuracy also explains why its open-domain advantage does not consistently yield the highest overall score: single-hop questions account for a much larger share of LoCoMo."
- "These results support choosing Writers and Readers separately according to task requirements."

## Scaling reasoning effort (Section 3.5)
**Covers:** Section 3.5 Scaling + Figure 3 axes ((a) LoCoMo 100 questions; (b) BEAM-100K 200 questions)

- Setup: "We vary the Reader's requested reasoning effort while reusing constructed memory and fixed question sets within each sweep."
- Measurement: "We measure actual usage as the mean cumulative input and output tokens across Reader calls per question, excluding memory construction and evaluation."
- "Increasing reasoning effort generally improves answer quality, with more sustained gains on BEAM's longer histories (Figure 3)."
- "These tasks require locating clues, following up on original records, and integrating evidence distributed across the history, leaving more scope for additional reasoning to support evidence acquisition and synthesis."
- "By allowing the Reader to continue searching and reading as needed, S O M EM provides a way to use additional inference resources over existing memory."
- "The gains nevertheless exhibit saturation and occasional reversals. On LoCoMo, some Readers continue to improve at higher effort levels, whereas others plateau or decline at the highest tested setting."
- "Higher reasoning effort need not increase total token usage either. On BEAM-100K, increasing GPT-6 Luna's requested reasoning effort from High to xHigh improves answer quality while reducing searches, document reads, Reader calls, and cumulative token usage."
- Figure axes as parsed in chunk (garbled): "(a) LoCoMo · 100 questions" with "LJ accuracy (%)" roughly 91–96, and "(b) BEAM-100K · 200 questions" with "Mean score (%)" roughly 55–70, across effort levels L / M / H / XH / Max / N / NH.

**Covers:** chunk 05-method-ku-ms-ssa-ssp-ssu (method KU/MS/SSA/SSP/SSU table, Table 5 ablations, Table 6 Writer–Reader combinations, Section 3.5 scaling text, Figure 3 axes)
