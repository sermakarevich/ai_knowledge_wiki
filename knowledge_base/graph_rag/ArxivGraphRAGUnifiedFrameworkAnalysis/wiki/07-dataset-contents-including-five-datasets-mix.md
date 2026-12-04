> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Dataset Contents, Including Five Datasets: Mix
**In one sentence:** The study uses five datasets — Mix [72], MultihopSum [82], Agriculture [72], CS [72], and Legal [72] — with dataset-provided questions for specific QA and 125 GPT-4o-generated questions per dataset for abstract QA, evaluated with Accuracy/Recall, ALCE string metrics, and four GPT-4o-judged abstract-QA metrics under a fixed Llama-3-8B + BGE-M3 + top-k=4 setup.
## Key points
- Covers five datasets: Mix [72], MultihopSum [82], Agriculture [72], CS [72], and Legal [72], whose token counts, question counts, and QA types are reported in Table 4.
- For specific QA (both complex and simple), uses the questions provided by each dataset; for abstract QA, follows [16] using GPT-4o to generate 125 questions per dataset with controlled difficulty.
- MultihopQA and MultihopSum originate from the same source but differ in question type: the former focuses on complex QA tasks, the latter on abstract QA tasks.
- Specific QA is evaluated with Accuracy and Recall on the first five datasets (gold-answer inclusion, not exact match); ALCE uses string recall (STRREC), string exact matching (STREM), and string hit (STRHIT); abstract QA uses Comprehensiveness, Diversity, Empowerment, and Overall via head-to-head GPT-4o comparison.
- Default LLM is Llama-3-8B [15] with maximum token length 8,096 and greedy decoding for deterministic output; top-k = 4 for chunk/entity selection; BGE-M3 [61] embeddings across all methods.
- Chunking uses expert pre-split chunks when available, otherwise 1,200-token chunks; baselines are Zeroshot [5] and VanillaRAG [43]; runs on Ascend 910B-3 NPUs [35], with methods not finishing in two days marked N/A / "—".
---
## Dataset contents
**Covers:** chunk 07 dataset-contents section through Exp.3 generation-costs slice

The chunk states:

> "dataset contents, including five datasets: Mix [72], Multi-hopSum [82], Agriculture [72], CS [72], and Legal [72]."
> "Their statistics, including the numbers of tokens, and questions, and the question-answering (QA) types are reported in Table 4."

Question sourcing:

> "For specific (both complex and simple) QA datasets, we use the questions provided by each dataset. While for abstract QA datasets, We follow the question generation method introduced in [16], using GPT-4o to generate 125 questions per dataset with controlled difficulty, which is also aligned with existing works [16, 20, 25, 70]."
> "The details and prompt template used for question generation are provided in our technical report [74]."
> "Note that MultihopQA and MultihopSum originate from the same source, but differ in the types of questions they include—the former focuses on complex QA tasks, while the latter on abstract QA tasks."

## Evaluation metrics
For specific QA tasks:

> "we use Accuracy and Recall to evaluate performance on the first five datasets based on whether gold answers are included in the generations instead of strictly requiring exact matching, following [60, 76]."

For ALCE:

> "answers are typically full sentences rather than specific options or words. Following existing works [21, 75], we use string recall (STRREC), string exact matching (STREM), and string hit (STRHIT) as evaluation metrics."

For abstract QA:

> "we adopt four evaluation metrics following prior works [16, 25]: Comprehensiveness, Diversity, Empowerment, and Overall, which assess answer quality from different perspectives."
> "We employ a head-to-head comparison strategy using GPT-4o as the evaluator. Specifically, for each pair of answers, the LLM is prompted to judge which one is better with respect to a given metric, rather than assigning explicit scores."
> "This comparative approach is motivated by the strong performance of LLMs as evaluators of natural language generation, often matching or exceeding human judgments [85, 100]."

## Implementation and hyperparameter settings
Implementation verbatim:

> "We implement all the algorithms in Python with our proposed unified framework and try our best to ensure a native and effective implementation."
> "All experiments are run on 350 Ascend 910B-3 NPUs [35]."
> "Zeroshot [5], and vanilla RAG (denoted by VanillaRAG) [43] are also included in our study, which typically represent the model's inherent capability and the performance improvement brought by basic RAG, respectively."
> "If a method cannot finish in two days, we mark its result as N/A in the figures and "—" in the tables."

Hyperparameters verbatim:

> "In our experiments, we use Llama-3-8B [15] as the default LLM, not only because it is the most widely adopted model in recent RAG studies [98], but also due to its strong capabilities in language understanding and reasoning [15], as well as its practical efficiency for deployment."
> "For LLM, we set the maximum token length to 8,096, and use greedy decoding to generate one sample for the deterministic output."
> "For each method requiring top-k selection (e.g., chunks or entities), we set k = 4 to accommodate the token length limitation."
> "We use one of the most advanced text-encoding models, BGE-M3 [61], as the embedding model across all methods to generate embeddings for vector search."
> "If an expert annotator pre-splits the dataset into chunks, we use those as they preserve human insight. Otherwise, following existing works [16, 25], we divide the corpus into 1,200-token chunks."
> "For other hyperparameters of each method, we adopt the original code settings when available; otherwise, we reproduce them based on the configurations described in the corresponding papers."

## Generation-cost table included in chunk (Table 6)
The chunk includes Table 6: Time and token costs of all methods on specific QA (average per query), reproduced here exactly as in the chunk:

| Method | MultihopQA time | MultihopQA token | PopQA time | PopQA token | ALCE time | ALCE token |
|---|---|---|---|---|---|---|
| ZeroShot | 3.23 s | 270.3 | 1.17 s | 82.2 | 2.41 s | 177.2 |
| VanillaRAG | 2.35 s | 3,623.4 | 1.41 s | 644.1 | 1.04 s | 849.1 |
| G-retriever | 6.87 s | 1,250.0 | 37.51 s | 3,684.5 | 101.16 s | 5,096.1 |
| ToG | 69.74 s | 16,859.6 | 42.02 s | 11,224.2 | 34.94 s | 11,383.2 |
| KGP | 38.86 s | 13,872.2 | 37.49 s | 6,738.9 | 105.09 s | 9,326.6 |
| DALK | 28.03 s | 4,691.5 | 16.33 s | 2,496.5 | 17.04 s | 4,071.9 |
| LLightRAG | 19.28 s | 5,774.1 | 10.71 s | 2,447.5 | 10.34 s | 4,427.9 |
| GLightRAG | 18.37 s | 5,951.5 | 12.10 s | 3,255.6 | 13.02 s | 4,028.1 |
| HLightRAG | 19.31 s | 7,163.2 | 17.71 s | 5,075.8 | 16.55 s | 6,232.3 |
| FastGraphRAG | 7.17 s | 5,874.8 | 13.25 s | 6,157.0 | 25.82 s | 6,010.9 |
| HippoRAG | 3.46 s | 3,261.1 | 2.32 s | 721.3 | 2.94 s | 858.2 |
| LGraphRAG | 2.98 s | 6,154.9 | 1.72 s | 4,325.2 | 2.11 s | 5,441.1 |
| RAPTOR | 3.18 s | 3,210.0 | 1.36 s | 1,188.3 | 1.54 s | 793.6 |

**Covers:** chunk 07 lines 1–107 (five-dataset list through Table 6 Exp.3 slice); Table 4 statistics cited but values not present in chunk body.
