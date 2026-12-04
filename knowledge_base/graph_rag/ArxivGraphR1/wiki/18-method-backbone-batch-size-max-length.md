[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Method Backbone Batch Size Max Length
**In one sentence:** The chunk lists per-method backbone, batch size, max length, Top-K, algorithm, and epoch settings and opens a case-study comparison (Table 4) on the query "When was the director of film Ingmar'S Inheritance born?".
## Key points
- NaiveGeneration and StandardRAG use Qwen2.5 / GPT-4o-mini backbones with Max Length "∞" and no batch size listed ("–").
- StandardRAG retrieves "5 Chunks" while GraphRAG, LightRAG, PathRAG, HippoRAG2, and HyperGraphRAG all use GPT-4o-mini with Top-K "60" and Max Length "∞".
- SFT uses Qwen2.5 (1.5B, 3B, 7B) with Batch Size 16, Max Length 4096, Top-K N/A, Algo LoRA, and 3 Epochs.
- R1, Search-R1, R1-Searcher, and Graph-R1 (ours) all use Qwen2.5 (1.5B, 3B, 7B) with Batch Size 128, Max Length 4096, Algo GRPO, and 1 Epoch.
- Search-R1 and R1-Searcher use "5 Chunks / Turn" while Graph-R1 (ours) uses "5 / Turn" as the Top-K setting.
- The case-study query is "When was the director of film Ingmar'S Inheritance born?" with Golden Answers "['18 November 1888']".
- Table 4 compares "NaiveGeneration, StandardRAG, HyperGraphRAG based on GPT-4o-mini, with R1 (7B), Search-R1 (7B), and Graph-R1 (7B)" on generation quality, reporting e.g. F1 0.00 / 3.70 / 0.00 and G-E 55.71 / 55.71 / 60.00 for the three GPT-4o-mini columns shown.
---
## Training and inference configuration
**Covers:** Training config: backbone, batch size, max length.

| Method | Backbone | Batch Size | Max Length | Top-K | Algo | Epochs |
|---|---|---|---|---|---|---|
| NaiveGeneration | Qwen2.5 / GPT-4o-mini | – | ∞ | N/A | – | – |
| StandardRAG | Qwen2.5 / GPT-4o-mini | – | ∞ | 5 Chunks | – | – |
| GraphRAG | GPT-4o-mini | – | ∞ | 60 | – | – |
| LightRAG | GPT-4o-mini | – | ∞ | 60 | – | – |
| PathRAG | GPT-4o-mini | – | ∞ | 60 | – | – |
| HippoRAG2 | GPT-4o-mini | – | ∞ | 60 | – | – |
| HyperGraphRAG | GPT-4o-mini | – | ∞ | 60 | – | – |
| SFT | Qwen2.5 (1.5B, 3B, 7B) | 16 | 4096 | N/A | LoRA | 3 |
| R1 | Qwen2.5 (1.5B, 3B, 7B) | 128 | 4096 | N/A | GRPO | 1 |
| Search-R1 | Qwen2.5 (1.5B, 3B, 7B) | 128 | 4096 | 5 Chunks / Turn | GRPO | 1 |
| R1-Searcher | Qwen2.5 (1.5B, 3B, 7B) | 128 | 4096 | 5 Chunks / Turn | GRPO | 1 |
| Graph-R1 (ours) | Qwen2.5 (1.5B, 3B, 7B) | 128 | 4096 | 5 / Turn | GRPO | 1 |

## Case study analysis (Table 4, partial)
**Covers:** Training config: backbone, batch size, max length. Plus H. Case Study Analysis fragment present in chunk.

Verbatim header from chunk:

> "H. Case Study Analysis"
> "Table 4. Case study on generation quality under a query, comparing NaiveGeneration, StandardRAG, HyperGraphRAG based on GPT-4o-mini, with R1 (7B), Search-R1 (7B), and Graph-R1 (7B)."
> "Query When was the director of film Ingmar'S Inheritance born?"
> "Golden Answers ['18 November 1888']"

Generations shown in chunk (truncated, GPT-4o-mini columns only):

- NaiveGeneration answers "Ingmar Bergman was born on July 14, 1918", reasoning that "Ingmar's Inheritance" was "directed by the Swedish director, 'Ingmar Bergman'".
- StandardRAG states the knowledge "does not include information about the film 'Ingmar's Inheritance' or its director" and mentions "Bille August ... was born on November 9, 1948".
- HyperGraphRAG identifies the director as "Gustaf Molander" for the "silent drama film directed by Gustaf Molander" but states "The birthdate of Gustaf Molander ... is not provided in the knowledge base, so I cannot answer the question."

Evaluation scores shown in chunk for these three columns:

| Evaluation Score | F1 | R-S | G-E |
|---|---|---|---|
| GPT-4o-mini / NaiveGeneration column | 0.00 | – | 55.71 |
| StandardRAG column | 3.70 | 39.52 | 55.71 |
| HyperGraphRAG column | 0.00 | 38.93 | 60.00 |

Note: the chunk breaks off at the header row "Qwen2.5 -7B-Instruct R1 (7B) Search -R1 (7B) Graph -R1 (7B)"; the R1 / Search-R1 / Graph-R1 generation cells and scores are not present in this chunk.
