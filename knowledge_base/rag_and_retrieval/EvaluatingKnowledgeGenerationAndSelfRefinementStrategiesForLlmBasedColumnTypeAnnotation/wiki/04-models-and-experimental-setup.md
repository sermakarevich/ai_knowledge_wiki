[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Models and Experimental Setup
**In one sentence:** The study tests four LLMs (Llama-3.1-8B, Llama-3.1-70B, gpt-4o-mini, gpt-4o) under markdown-serialized prompts with fixed decoding temperatures and Micro-F1/Hamming evaluation, establishing zero-shot, few-shot, and self-consistency baselines.
## Key points
- Four models are tested: Llama-3.1-8B-4-bit, Llama-3.1-70B-4-bit, gpt-4o-mini-2024-07-18, and gpt-4o-2024-03-15, shortened to Llama-8B, Llama-70B, gpt-mini, and gpt-4o, with gpt-4o-2024-08-06 used for fine-tuning experiments.
- Open-source fine-tuning uses Unsloth and Huggingface libraries while OpenAI models use the Langchain library.
- Decoding randomness is minimized by setting temperature to 0 for OpenAI models and 0.001 for Llama-3.1 models.
- Prompts serialize tables in markdown format, include only the first five rows, cap table cells at 20 words, and replace column names with "Column 1", "Column 2", etc. in WikiTURL and Limaye to simulate missing metadata.
- Context (non-annotated) columns are included where available (Limaye, SOTAB V2), but classification is requested only for test-set columns.
- SOTAB V2 is treated as multi-class with class imbalance and evaluated with Micro-F1, while WikiTables-TURL and Limaye are multi-label with imbalance and add the Hamming score; out-of-vocabulary answers are counted as errors, not remapped.
- Open-source models are run 3 times (and fine-tuned with 3 seeds) with averaged metrics, and precision/recall for all experiments are reported in the GitHub repository.
- Baselines are zero-shot prompting, few-shot prompting with 5 demonstrations retrieved by text-embedding-3-small cosine similarity, and self-consistency via 3 runs at temperatures 0, 0.5, 0.7 with majority voting; Llama prompts omit task instructions because instructions harmed their performance.
---
## Models
**Covers:** "Models. To test our methods, we..." paragraph

Four models are selected: two open-source Llama-3.1 models (Llama-3.1-8B-4-bit and Llama-3.1-70B-4-bit) and two OpenAI models (gpt-4o-mini-2024-07-18 and gpt-4o-2024-03-15). For brevity:

> "we will refer to these models as Llama-8B, Llama-70B, gpt-mini and gpt-4o respectively."

For fine-tuning with gpt-4o the available gpt-4o-2024-08-06 model is used. Fine-tuning tooling:

- Open-source models: Unsloth and Huggingface libraries.
- OpenAI models: Langchain library.

Temperature: 0 for OpenAI models, 0.001 for Llama-3.1 models "in order to reduce randomness."

## Serialization
**Covers:** Serialization paragraph

- Tables serialized in markdown format.
- Only the first five rows included in prompts.
- Table cells restricted to 20 words.
- Where context columns (non-annotated columns) exist (Limaye, SOTAB V2), they are included and classification is asked only for test-set columns.
- In WikiTURL and Limaye, where headers and table descriptions exist, they are not used to focus on missing-metadata scenarios; column names substituted to "'Column 1", "Column 2", etc.

## Evaluation Metrics
**Covers:** Evaluation Metrics paragraph

- SOTAB V2 CTA is multi-class with class imbalance; main metric is Micro-F1.
- WikiTables-TURL and Limaye are multi-label with class imbalance; Micro-F1 plus Hamming score.
- Both open-source models run 3 times with averaged metrics; fine-tuning runs 3 times with 3 different seeds, averaged.
- Out-of-vocabulary answers are not remapped to the label space but treated as errors.
- Precision and recall for all experiments are in the GitHub repository.

## Zero-shot, Few-shot and Self-consistency Baselines
**Covers:** Section 4 opening (baselines definitions; results table partially visible)

Three baselines:

- Zero-shot: task description with label set, task instructions on annotation and JSON response format, plus input table; Llama prompts exclude task instructions because "initial experiments showed that instructions harmed the performance of these models."
- Few-shot: 5 demonstrations from the training set picked per test table by similarity between test and training tables, embedded with OpenAI's text-embedding-3-small without ground-truth labels, cosine similarity, top-5 most similar training tables.
- Self-consistency (Wang et al. [47]): prompt multiple times and majority-vote; here 3 runs at temperatures 0, 0.5 and 0.7, selecting per column the label predicted more than once.

Baseline Micro-F1 results (Table 2 as visible in chunk):

| Dataset | Setup | Ll-8B | Ll-70B | gpt-mini | gpt-4o |
|---|---|---|---|---|---|
| SOTAB V2 | 0-shot | 56.0 | 67.4 | 69.4 | 80.9 |
| SOTAB V2 | self-con. | 55.2 | 67.5 | 70.6 | 80.0 |
| SOTAB V2 | 5-shot | 59.3 | 64.6 | 63.4 | 81.8 |
| Limaye | 0-shot | 66.0 | 76.7 | 76.5 | 82.6 |
| Limaye | self-con. | 66.7 | 77.8 | 80.8 | 84.3 |
| Limaye | 5-shot | 90.2 | 81.5 | 91.2 | 89.4 |
| WikiTURL | 0-shot | 15.0 | 54.0 | 53.3 | 55.3 |
| WikiTURL | 5-shot | 40.4 | 54.8 | 56.0 | 61.5 |
| WikiTURL | 0-hier | 31.8 | 57.3 | 61.0 | 70.0 |
| WikiTURL | self-con. | 36.3 | 58.4 | 61.6 | 69.2 |
| WikiTURL | 5-hier | 43.6 | 56.1 | 58.5 | 63.7 |
