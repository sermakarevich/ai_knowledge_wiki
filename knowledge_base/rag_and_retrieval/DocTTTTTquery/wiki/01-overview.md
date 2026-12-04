[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** docTTTTTquery trains a T5 model that predicts questions a document might answer and appends those predictions to documents before indexing so that plain bag-of-words retrieval gets much better with only slightly higher query latency.
## Key points
- The model takes an input document and generates questions the document might answer, or more broadly queries for which it might be relevant (`01-overview.md:10-11`).
- Predicted questions are appended to the original documents, which are then indexed as before (`01-overview.md:11`).
- The name docTTTTTquery comes from using T5 as the expansion model (`01-overview.md:12`).
- Expensive neural inference is pushed to indexing time, so bag-of-words queries on the augmented collection are only slightly slower due to longer documents but retrieve much better (`01-overview.md:14`).
- Expanded documents can be further reranked by another neural model in a multi-stage ranking architecture (`01-overview.md:15`).
- The technique was introduced in November 2019 on the MS MARCO passage ranking task, scoring 27.2 Eval MRR@10 at 64 ms versus 18.6 for BM25 at 55 ms (`01-overview.md:17-18`, `01-overview.md:24`, `01-overview.md:27`).
- The base model is trained on ~500,000 MS MARCO passage-query pairs, ships 80 top-k sampled predictions per passage, and the reproduction flow keeps only the first 40 because all 80 give only tiny MRR@10 gain (`01-overview.md:51-54`, `01-overview.md:58`, `01-overview.md:99-101`).
---
## Document-expansion idea
The repo describes "experiments with docTTTTTquery (sometimes written as docT5query or doc2query-T5), the latest version of the doc2query family of document expansion models" (`01-overview.md:9`).

Verbatim mechanism (`01-overview.md:10-12`):

> The basic idea is to train a model, that when given an input document, generates questions that the document might answer (or more broadly, queries for which the document might be relevant).
> These predicted questions (or queries) are then appended to the original documents, which are then indexed as before.
> The docTTTTTquery model gets its name from the use of T5 as the expansion model.

Indexing-time trade-off, verbatim (`01-overview.md:14`):

> The primary advantage of this approach is that expensive neural inference is pushed to _indexing time_, which means that "bag of words" queries against an inverted index built on the augmented document collection are only slightly slower (due to longer documents) &mdash; but the retrieval results are _much_ better.

Follow-up reranking is explicitly allowed: "these documents can be further reranked by another neural model in a [multi-stage ranking architecture](https://arxiv.org/abs/1910.14424)" (`01-overview.md:15`).

## Effectiveness on MS MARCO passage ranking
Introduced "in November 2019 on MS MARCO passage ranking task" (`01-overview.md:17`); results cited are from the "MS MARCO Passage Ranking Leaderboard (Nov 30th 2019)" with columns "Eval MRR@10" and "Latency" (`01-overview.md:18`, `01-overview.md:20`).

| System (`01-overview.md:22-27`) | Eval MRR@10 | Latency |
|---|---|---:|
| BM25 + BERT from (Nogueira et al., 2019) | 36.8 | 3500 ms |
| FastText + Conv-KNRM (Single) (Hofstätter et al. SIGIR 2019) (best non-BERT) | 27.7 | - |
| docTTTTTquery (this code) | 27.2 | 64 ms |
| DeepCT (Dai and Callan, 2019) | 23.9 | 55 ms |
| doc2query (Nogueira et al., 2019) | 21.8 | 61 ms |
| BM25 | 18.6 | 55 ms |

Claim made from the table: "docTTTTTquery is much more effective than doc2query and (almost) as effective as the best non-BERT ranking model, while increasing query latency (time to retrieve 1000 docs per query) only slightly compared to vanilla BM25" (`01-overview.md:18`). Details pointer: "Rodrigo Nogueira and Jimmy Lin. [From doc2query to docTTTTTquery.](https://cs.uwaterloo.ca/~jimmylin/publications/Nogueira_Lin_2019_docTTTTTquery-v2.pdf)" (`01-overview.md:31`).

## Quick links
Section header "Quick Links" (`01-overview.md:37`) lists six guides (`01-overview.md:39-45`):

| Link label | Anchor |
|---|---|
| Data and Trained Models: MS MARCO Passage Ranking Dataset | `#Data-and-Trained-Models-MS-MARCO-Passage-Ranking-Dataset` |
| Reproducing MS MARCO Passage Ranking Results with Anserini | `#Reproducing-MS-MARCO-Passage-Ranking-Results-with-Anserini` |
| Predicting Queries from Passages: T5 Inference with PyTorch | `#Predicting-Queries-from-Passages-T5-Inference-with-PyTorch` |
| Predicting Queries from Passages: T5 Inference with TensorFlow | `#Predicting-Queries-from-Passages-T5-Inference-with-TensorFlow` |
| Learning a New Prediction Model: T5 Training with TensorFlow | `#Learning-a-New-Prediction-Model-T5-Training-with-TensorFlow` |
| Reproducing MS MARCO Document Ranking Results with Anserini | `#Reproducing-MS-MARCO-Document-Ranking-Results-with-Anserini` |
| Predicting Queries from Documents: T5 Inference with TensorFlow | `#Predicting-Queries-from-Documents-T5-Inference-with-TensorFlow` |

## Data and trained models
"The basic docTTTTTquery model is trained on the MS MARCO passage ranking dataset" (`01-overview.md:51`).

| File (`01-overview.md:54-61`) | Content (`01-overview.md:54-61`) |
|---|---|
| `doc_query_pairs.train.tsv` | Approximately 500,000 passage-query pairs used to train the model |
| `queries.dev.small.tsv` | 6,980 queries from the MS MARCO dev set; first column query id, second query text |
| `qrels.dev.small.tsv` | 7,437 pairs of query relevant passage ids; first column query id, third column passage id; second and fourth columns not used |
| `collection.tar.gz` | All passages (8,841,823) in the MS MARCO passage corpus; first column passage id, second passage text |
| `predicted_queries_topk_sampling.zip` | 80 predicted queries for each MS MARCO passage, using T5-base and top-_k_ sampling |
| `run.dev.small.tsv` | ~6,980,000 dev query/passage pairs from passages expanded with docTTTTTquery + BM25; columns query id, passage id, rank; 1000 passages per query |
| `t5-base.zip` | trained T5 model used for generating the expansions |
| `t5-large.zip` | larger trained T5 model; output not found to be any better |

Checksums and mirrors are given in a "File \| Size \| MD5 \| Download" table (`01-overview.md:65`), e.g. `doc_query_pairs.train.tsv` 197 MB `aa673014f93d43837ca4525b9a33422c` (`01-overview.md:67`), `queries.dev.small.tsv` 283 KB `4621c583f1089d223db228a4f95a05d1` (`01-overview.md:68`), `collection.tar.gz` 987 MB `87dd01826da3e2ad45447ba5af577628` (`01-overview.md:70`), `predicted_queries_topk_sampling.zip` 7.9 GB `8bb33ac317e76385d5047322db9b9c34` (`01-overview.md:71`), `t5-base.zip` 357 MB `881d3ca87c307b3eac05fae855c79014` (`01-overview.md:73`), `t5-large.zip` 1.2 GB `21c7e625210b0ae872679bc36ed92d44` (`01-overview.md:74`).

## Reproducing passage ranking with Anserini
Uses "the [Anserini](https://github.com/castorini/anserini) IR toolkit, using the predicted queries provided above" (`01-overview.md:80`).

Setup, verbatim (`01-overview.md:84-91`):

```bash
sudo apt-get install maven
git clone --recurse-submodules https://github.com/castorini/anserini.git
cd anserini
mvn clean package appassembler:assemble
cd tools/eval && tar xvfz trec_eval.9.0.4.tar.gz && cd trec_eval.9.0.4 && make && cd ../../..
cd tools/eval/ndeval && make && cd ../../..
```

Layout assumption: "`anserini` is cloned as a sub-directory of this repo, i.e., `docTTTTTquery/anserini/`" (`01-overview.md:93`). Inputs: download "`queries.dev.small.tsv`, `qrels.dev.small.tsv`, `collection.tar.gz`, and `predicted_queries_topk_sampling.zip`"; first three go in "`docTTTTTquery/`", the zip in "`docTTTTTquery/passage-predictions`" because it "contains a lot of individual files" (`01-overview.md:95-97`).

Concatenation uses only the first 40 of 80 predictions (`01-overview.md:99-101`), verbatim (`01-overview.md:108-114`):

```bash
for i in $(seq -f "%03g" 0 17); do
    echo "Processing chunk $i"
    paste -d" " predicted_queries_topk_sample0[0-3]?.txt${i}-1004000 \
    > predicted_queries_topk.txt${i}-1004000
done

cat predicted_queries_topk.txt???-1004000 > predicted_queries_topk.txt-1004000
```

Result: "40 concatenated predictions per line and 8,841,823 lines, one for each passage in the corpus" (`01-overview.md:100`); sanity check expects (`01-overview.md:120-122`):

```bash
$ wc predicted_queries_topk.txt-1004000
 8841823 2253863941 12517353325 predicted_queries_topk.txt-1004000
```

Append predictions, verbatim (`01-overview.md:130-133`):

```bash
python convert_msmarco_passage_to_anserini.py \
  --collection_path=collection.tsv \
  --predictions=passage-predictions/predicted_queries_topk.txt-1004000 \
  --output_folder=msmarco-passage-expanded
```

Index, verbatim (`01-overview.md:139-142`):

```bash
sh anserini/target/appassembler/bin/IndexCollection \
  -collection JsonCollection -generator DefaultLuceneDocumentGenerator \
  -threads 9 -input msmarco-passage-expanded -index lucene-index-msmarco-passage-expanded
```

Retrieve, verbatim (`01-overview.md:147-150`):

```bash
sh anserini/target/appassembler/bin/SearchMsmarco \
  -index lucene-index-msmarco-passage-expanded -queries queries.dev.small.tsv \
  -output run.msmarco-passage-expanded.dev.small.txt -hits 1000 -threads 8
```

Evaluate, verbatim (`01-overview.md:154-156`):

```bash
python anserini/tools/eval/msmarco_eval.py qrels.dev.small.tsv run.msmarco-passage-expanded.dev.small.txt
```

Expected output, verbatim (`01-overview.md:160-165`):

```
#####################
MRR @10: 0.27680089370991834
QueriesRanked: 6980
#####################
```

## Predicting queries from passages with PyTorch
Uses "the excellent [🤗 Transformers library](https://github.com/huggingface/transformers) by Hugging Face to sample queries from our T5 model" (`01-overview.md:173`); install via `pip install transformers` (`01-overview.md:177-179`).

Load checkpoint, verbatim (`01-overview.md:184-192`):

```python
import torch
from transformers import T5Tokenizer, T5ForConditionalGeneration

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

tokenizer = T5Tokenizer.from_pretrained('castorini/doc2query-t5-base-msmarco')
model = T5ForConditionalGeneration.from_pretrained('castorini/doc2query-t5-base-msmarco')
model.to(device)
```

Sampling setup, verbatim excerpt (`01-overview.md:194-205`):

```python
doc_text = 'The presence of communication amid scientific minds was equally important to the success of the Manhattan Project as scientific intellect was. The only cloud hanging over the impressive achievement of the atomic researchers and engineers is what their success truly meant; hundreds of thousands of innocent lives obliterated.'

input_ids = tokenizer.encode(doc_text, return_tensors='pt').to(device)
outputs = model.generate(
    input_ids=input_ids,
    max_length=64,
    do_sample=True,
    top_k=10,
    num_return_sequences=3)
```

Truncation note: the chunk ends mid-statement at `print(f'samp` (`01-overview.md:207`), so the remainder of the PyTorch sampling snippet and any later sections are not covered here instead of guessed.

## Component map
Macro-component list given at the end of the chunk (`01-overview.md:209-213`):

- `msmarco-v1/` (`01-overview.md:211`)
- `msmarco-v2/` (`01-overview.md:212`)
- `top-level-files/` (`01-overview.md:213`)

These are the dedicated pages `02-msmarco-v1.md`, `03-msmarco-v2.md`, and `04-top-level-files.md`; this page covers only the repo-level overview above.

**Covers:** repo-level README (concept, leaderboard, data/models table, Anserini passage reproduction, PyTorch T5 inference start) and macro-component map `msmarco-v1/`, `msmarco-v2/`, `top-level-files/` as listed in `01-overview.md:209-213`
