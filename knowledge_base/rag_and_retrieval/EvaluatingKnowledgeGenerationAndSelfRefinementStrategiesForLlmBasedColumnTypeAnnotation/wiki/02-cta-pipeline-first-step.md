> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# CTA two-step pipeline and experimental scope
**In one sentence:** The paper tests a two-step CTA pipeline in which a first LLM annotates test-set columns and a second reviewer LLM corrects those annotations, evaluated under low-data, no-metadata conditions across three datasets and four LLMs.
## Key points
- First step annotates columns of the test set with an LLM; second step initializes an LLM as a reviewer to review and correct the first model's annotations.
- Focus is fine-tuning LLMs specifically for the CTA task, unlike prior work [29, 52] focused on generic models for multiple table-related tasks.
- Assumes low amounts of training data and no table metadata such as headers or table captions, motivated by expensive labeled data and missing metadata.
- Uses three datasets covering different topical domains and both multi-class and multi-label CTA: Limaye [30], WikiTURL [12], and SOTAB V2 [27].
- Subsamples and restricts examples per label for WikiTURL and SOTAB V2 because the original training sets include more than 40,000 tables.
- Evaluates four LLMs: Llama-3.1-8B-4-bit, Llama-3.1-70B-4-bit, gpt-4o-mini-2024-07-18, and gpt-4o-2024-03-15.
- Paper roadmap spans baselines (Section 4), knowledge/self-refine definitions (Section 5), two-step self-correction (Section 6), and fine-tuning setups (Section 7).
---
## Two-step pipeline
> "pipeline, where in the first step an LLM annotates the columns of the test set, while in the second step we initialize an LLM with the role of a reviewer to review and correct the annotations of the first model."

**Covers:** chunk 02-pipeline-where-in-the-first-step (two-step self-correction pipeline definition)
## Scope and focus
- Prior papers [29, 52] focused on training generic models to enhance performance across multiple table-related tasks; this work focuses on fine-tuning LLMs specifically for the CTA task.
- Targets a scenario with "low amounts of training data and no table metadata, such as headers or table captions."

**Covers:** chunk 02-pipeline-where-in-the-first-step (motivation and task scope)
## Datasets and models
| Item | Detail from chunk |
|---|---|
| Datasets | Limaye [30], WikiTURL [12], SOTAB V2 [27]; cover different topical domains and both multi-class and multi-label CTA |
| Subsampling | Restrict number of examples per label for WikiTURL and SOTAB V2; original training sets include more than 40,000 tables |
| LLMs | Llama-3.1-8B-4-bit and Llama-3.1-70B-4-bit (open-source); gpt-4o-mini-2024-07-18 and gpt-4o-2024-03-15 (closed-source) |

**Covers:** chunk 02-pipeline-where-in-the-first-step (datasets and four LLMs)
## Main findings summarized in chunk
- No single best strategy: best method depends on model/dataset combination, inline with entity-matching findings [40].
- Knowledge generation prompting improves OpenAI models 0.8–9.5% F1 on 2 of 3 datasets vs five-shot, at 1.3–6x inference tokens.
- Self-refinement via validation-set errors increases F1 in 10 of 12 cases by at least 1.5% and 3.9% average, at >40x generation token usage.
- Self-correction harms performance vs one-step CTA in more than half of 36 cases (3 datasets × 4 models); with label definitions, larger gpt-4o gains at least 1.7% on two of three datasets.
- Fine-tuning brings at least 6.3% F1 increase in 7 of 8 cases; inference tokens 6–10x less than no-fine-tuning self-refinement, favoring fine-tuning for large annotation workloads.
- Fine-tuned gpt-4o plus refined definitions gains an additional 3% over fine-tuned zero-shot on two fine-tuning datasets, at 4- to 8-fold token increase; self-refinement not token- or performance-efficient for smaller models.

**Covers:** chunk 02-pipeline-where-in-the-first-step (main-findings list)
## Paper roadmap
- Section 2: related work; Section 3: experimental setup.
- Section 4: zero-shot, few-shot and self-consistency prompting baselines.
- Section 5: knowledge prompting via three types of label definitions and LLM self-refinement of definitions.
- Section 6: two-step self-correction pipeline for CTA.
- Section 7: fine-tuning setups including knowledge generation; Section 8: conclusions.

**Covers:** chunk 02-pipeline-where-in-the-first-step (Sections 2–8 outline)
## Related-work organization
- Organized in four parts: table annotation systems, column type annotation methods, LLM-based column type annotation, and general prompting techniques.
- Table annotation covers CTA, column property annotation (CPA), and cell entity annotation (CEA), including KB-based linking and SemTab [22] systems like DAGOBAH [33] and MTab [36].
- Representation models cited: TURL [12] (TinyBERT [21] further pre-trained) and TABBIE [20] (two Transformers [45], BERT [14] with Cell Corruption Detection objective).

**Covers:** chunk 02-pipeline-where-in-the-first-step (Related Work intro through TABBIE)
