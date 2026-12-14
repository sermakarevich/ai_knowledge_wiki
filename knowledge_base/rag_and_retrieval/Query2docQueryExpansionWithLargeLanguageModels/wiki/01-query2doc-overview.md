[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Query2doc: Query Expansion with Large Language Models
**In one sentence:** Query2doc few-shot prompts a large language model to generate a pseudo-document that is concatenated with the original query, improving BM25 by 3% to 15% without fine-tuning and also improving strong dense retrievers in-domain and out-of-domain.
## Key points
- Query2doc first generates a pseudo-document by few-shot prompting an LLM and then expands the query with that pseudo-document, motivated by LLMs memorizing web-scale knowledge that can aid query disambiguation and guide retrievers.
- The prompt is a brief instruction _“Write a passage that answers the given query:”_ plus _k = 4_ labeled pairs randomly sampled from a training set, sampling at most 128 tokens at default temperature 1 from _text-davinci-003_.
- For sparse retrieval the expanded query is _q+ = concat({q} × n, d')_ with _n = 5_ to balance the short query against the longer pseudo-document; for dense retrieval it is _q+ = concat(q, [SEP], d')_, with maximum query length increased to 144.
- BM25 + query2doc without fine-tuning rises from 18.4 to 21.4 MRR@10 on MS-MARCO dev, 58.5 to 65.3 R@50, 85.7 to 91.8 R@1k, 51.2 to 66.2 nDCG@10 on TREC DL 2019, and 47.7 to 62.9 nDCG@10 on TREC DL 2020, while BM25 + RM3 only marginally improves R@1k.
- Dense retrievers also benefit: DPR goes 33.7 to 35.1 MRR@10, 80.5 to 82.6 R@50, 95.9 to 97.2 R@1k, 64.7 to 68.7 on TREC 19 and 64.1 to 67.1 on TREC 20; SimLM goes 41.1 to 41.5 MRR@10 and 71.4 to 72.9 / 69.7 to 71.6 on TREC 19 / 20; E5 goes 40.7 to 41.5 MRR@10 and 74.3 to 74.9 / 70.7 to 72.5, with gains diminishing under distillation from a strong cross-encoder re-ranker.
- Unlike pseudo-relevance feedback, query2doc does not rely on noisy top-k initial retrieval results but exploits LLMs to generate documents more likely to contain relevant terms; the chunk introduces but truncates the finding that performance steadily improves from the 1.3B model upward and that query2doc works best with the most capable LLMs.
---
## Abstract
By Liang Wang, Nan Yang, and Furu Wei, Microsoft Research.

The chunk states:

> "This paper introduces a simple yet effective query expansion approach, denoted as _query2doc_, to improve both sparse and dense retrieval systems. The proposed method first generates pseudo-documents by few-shot prompting large language models (LLMs), and then expands the query with generated pseudodocuments."

> "LLMs are trained on web-scale text corpora and are adept at knowledge memorization. The pseudo-documents from LLMs often contain highly relevant information that can aid in query disambiguation and guide the retrievers."

> "Experimental results demonstrate that _query2doc_ boosts the performance of BM25 by 3% to 15% on ad-hoc IR datasets, such as MSMARCO and TREC DL, without any model fine-tuning. Furthermore, our method also benefits state-of-the-art dense retrievers in terms of both in-domain and out-of-domain results."

Generations from _text-davinci-003_ are released at `intfloat/query2doc_msmarco`.

## Introduction: short queries need external knowledge
Information retrieval locates relevant documents for a user query, with two mainstream paradigms: lexical-based sparse retrieval such as BM25 and embedding-based dense retrieval. The chunk notes dense retrievers perform better with large amounts of labeled data, while BM25 remains competitive on out-of-domain datasets.

Query expansion rewrites the query from pseudo-relevance feedback or external sources such as WordNet; for sparse retrieval it can bridge the lexical gap, but RM3 has shown only limited success on popular datasets and most state-of-the-art dense retrievers do not use it. Document expansion such as doc2query has proven effective for sparse retrieval.

The paper's claim:

> "Given that search queries are often short, ambiguous, or lack necessary background information, LLMs can provide relevant information to guide retrieval systems, as they memorize an enormous amount of knowledge and language patterns by pre-training on trillions of tokens."

> "Our proposed method, called _query2doc_, generates pseudo-documents by few-shot prompting LLMs and concatenates them with the original query to form a new query."

The method is described as simple, requiring no changes to training pipelines or model architectures, and therefore orthogonal to progress in LLMs and retrieval.

In-domain evaluation uses MS-MARCO passage ranking and TREC DL 2019 / 2020, with pseudo-documents from an improved GPT-3 _text-davinci-003_. The reported pattern is large BM25 gains without fine-tuning, especially on hard TREC DL queries, smaller but consistent gains for DPR, SimLM, and E5, diminishing gains when distilling from a strong cross-encoder re-ranker, stronger out-of-domain results than baselines on most datasets, and best results with the most capable LLMs.

## Method: prompt, then concatenate
Given a query _q_, few-shot prompting generates a pseudo-document _d'_ as depicted in Figure 1; the chunk notes some in-context examples are omitted for space. The prompt comprises the instruction _“Write a passage that answers the given query:”_ and _k_ labeled pairs randomly sampled from a training set, with _k = 4_ throughout. Then _q_ is rewritten to _q+_ by concatenating with _d'_, with slight differences for sparse and dense retrievers.

### Sparse retrieval
Since _q_ is typically much shorter than the pseudo-document, query term weights are boosted by repeating the query _n_ times before concatenation:

_q+ = concat({q} × n, d')_ (1)

The chunk states _n = 5_ is generally good and is not tuned per dataset, and that _q+_ is used as the new query for BM25.

### Dense retrieval
The new query is a simple concatenation of _q_ and _d'_ separated by _[SEP]_:

_q+ = concat(q, [SEP], d')_ (2)

Two dense-training settings are investigated. The first trains DPR initialized from BERT-base with BM25 hard negatives only under a standard contrastive loss over embeddings **h**_q_ and **h**_d_ with hard-negative set N:

![contrastive loss numerator and denominator terms](images/source-p2-1.png)

![contrastive loss denominator with hard negatives](images/source-p2-2.png)

The second builds on state-of-the-art dense retrievers and distills from a cross-encoder teacher with KL divergence:

_min D_KL(p_ce, p_stu) + αL_cont_ (4)

where _p_ce_ and _p_stu_ are the cross-encoder and student probabilities and _α_ balances distillation and contrastive losses. Dense training factors mentioned include hard-negative mining, intermediate pre-training, and distillation from a cross-encoder re-ranker.

### Comparison with pseudo-relevance feedback
The chunk states:

> "Our proposed method is related to the classic method of pseudo-relevance feedback (PRF)."

> "In conventional PRF, the feedback signals for query expansion come from the top-k documents obtained in the initial retrieval step, while our method prompts LLMs to generate pseudo-documents."

> "Our method does not rely on the quality of the initial retrieval results, which are often noisy or irrelevant. Rather, it exploits cutting-edge LLMs to generate documents that are more likely to contain relevant terms."

## Experiments: setup and main results
### Setup
In-domain: MS-MARCO passage ranking, TREC DL 2019, and TREC DL 2020. Zero-shot out-of-domain: five low-resource BEIR datasets. Metrics: MRR@10, R@k with _k ∈ {50, 1k}_, and nDCG@10.

Hyperparameters in this chunk: sparse BM25 / RM3 use default Pyserini; dense training mostly follows SimLM except maximum query length is increased to 144 to include pseudo-documents; LLM prompting uses 4 in-context examples and default temperature 1 to sample at most 128 tokens.

### Main in-domain results
Table 1 as given in the chunk, with Fine-tuning indicating whether labeled-data fine-tuning is required:

| Method | Fine-tuning | MS-MARCO dev MRR@10 | R@50 | R@1k | TREC DL 19 nDCG@10 | TREC DL 20 nDCG@10 |
|---|---|---|---|---|---|---|
| BM25 | ✗ | 18.4 | 58.5 | 85.7 | 51.2 | 47.7 |
| + query2doc | ✗ | 21.4 [+3.0] | 65.3 [+6.8] | 91.8 [+6.1] | 66.2 [+15.0] | 62.9 [+15.2] |
| BM25 + RM3 | ✗ | 15.8 | 56.7 | 86.4 | 52.2 | 47.4 |
| docT5query | ✓ | 27.7 | 75.6 | 94.7 | 64.2 | - |
| ANCE | ✓ | 33.0 | - | 95.9 | 64.5 | 64.6 |
| HyDE | ✗ | - | - | - | 61.3 | 57.9 |
| DPR BERT-base | ✓ | 33.7 | 80.5 | 95.9 | 64.7 | 64.1 |
| + query2doc | ✓ | 35.1 [+1.4] | 82.6 [+2.1] | 97.2 [+1.3] | 68.7 [+4.0] | 67.1 [+3.0] |
| RocketQAv2 | ✓ | 38.8 | 86.2 | 98.1 | - | - |
| AR2 | ✓ | 39.5 | 87.8 | 98.6 | - | - |
| SimLM | ✓ | 41.1 | 87.8 | 98.7 | 71.4 | 69.7 |
| + query2doc | ✓ | 41.5 [+0.4] | 88.0 [+0.2] | 98.8 [+0.1] | 72.9 [+1.5] | 71.6 [+1.9] |
| E5-base + KD | ✓ | 40.7 | 87.6 | 98.6 | 74.3 | 70.7 |
| + query2doc | ✓ | 41.5 [+0.8] | 88.1 [+0.5] | 98.7 [+0.1] | 74.9 [+0.6] | 72.5 [+1.8] |

The chunk's interpretation:

> "For sparse retrieval, 'BM25 + query2doc' beats the BM25 baseline with over 15% improvements on TREC DL 2019 and 2020 datasets."

Manual inspection attributes this to TREC DL queries being mostly long-tailed entity-centric queries that benefit more from exact lexical match. RM3 only marginally improves R@1k. Although docT5query has better MS-MARCO dev numbers, it requires training a T5-based query generator on all available labeled data, while BM25 + query2doc requires no model fine-tuning.

For dense retrieval, query2doc variants outperform corresponding baselines on all metrics, but gains diminish with intermediate pre-training or knowledge distillation, as shown by SimLM + query2doc and E5 + query2doc.

### Zero-shot out-of-domain results
Table 2 reports nDCG@10, with in-context prompting examples from the MS-MARCO training set:

| Method | DBpedia | NFCorpus | Scifact | Trec-Covid | Touche2020 |
|---|---|---|---|---|---|
| BM25 | 31.3 | 32.5 | 66.5 | 65.6 | 36.7 |
| + query2doc | 37.0 [+5.7] | 34.9 [+2.4] | 68.6 [+2.1] | 72.2 [+6.6] | 39.8 [+3.1] |
| SimLM | 34.9 | 32.7 | 62.4 | 55.0 | 18.9 |
| + query2doc | 38.3 [+3.4] | 32.1 [-0.6] | 59.5 [-2.9] | 59.9 [+4.9] | 25.6 [+6.7] |
| E5-base + KD | 40.7 | 35.0 | 70.4 | 74.1 | 30.9 |
| + query2doc | 42.4 [+1.7] | 35.2 [+0.2] | 67.5 [-2.9] | 75.1 [+1.0] | 31.7 [+0.8] |

The chunk states results are mixed, entity-centric datasets like DBpedia see the largest improvements, and NFCorpus / Scifact show minor decreases likely due to distribution mismatch between training and evaluation.

## Analysis opening: scaling LLMs
The section heading in the chunk is _Scaling up LLMs is Critical_. The question posed is how model scale affects query-expansion quality, with the claim that Table 3 shows performance steadily improving from the 1.3B model upward. The table itself and the remainder of the analysis are not in this chunk; the available text breaks off at:

> "Table 3 shows that the performance steadily improves as we go from the 1.3B model"

**Covers:** chunk 01-query2doc-query-expansion-with-large-language-mo — Abstract through Section 4 opening on LLM scale, including Section 2 sparse/dense concatenation and PRF comparison, Section 3.1 setup, Tables 1–2 main and zero-shot results, and the truncated Table 3 scale statement.
