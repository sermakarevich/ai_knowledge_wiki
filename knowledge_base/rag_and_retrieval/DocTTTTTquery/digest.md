> [[index|Wiki]] | [[summary|Summary]]
# castorini/docTTTTTquery — Digest

## 1. [[wiki/01-overview|Overview]]
**In one sentence:** docTTTTTquery trains a T5 model that predicts questions a document might answer and appends those predictions to documents before indexing so that plain bag-of-words retrieval gets much better with only slightly higher query latency.
## Key points
- The model takes an input document and generates questions the document might answer, or more broadly queries for which it might be relevant (`01-overview.md:10-11`).
- Predicted questions are appended to the original documents, which are then indexed as before (`01-overview.md:11`).
- The name docTTTTTquery comes from using T5 as the expansion model (`01-overview.md:12`).
- Expensive neural inference is pushed to indexing time, so bag-of-words queries on the augmented collection are only slightly slower due to longer documents but retrieve much better (`01-overview.md:14`).
- Expanded documents can be further reranked by another neural model in a multi-stage ranking architecture (`01-overview.md:15`).
- The technique was introduced in November 2019 on the MS MARCO passage ranking task, scoring 27.2 Eval MRR@10 at 64 ms versus 18.6 for BM25 at 55 ms (`01-overview.md:17-18`, `01-overview.md:24`, `01-overview.md:27`).
- The base model is trained on ~500,000 MS MARCO passage-query pairs, ships 80 top-k sampled predictions per passage, and the reproduction flow keeps only the first 40 because all 80 give only tiny MRR@10 gain (`01-overview.md:51-54`, `01-overview.md:58`, `01-overview.md:99-101`).

## 2. [[wiki/02-msmarco-v1|msmarco-v1]]
**In one sentence:** The `msmarco-v1` component concatenates doc2query-T5 predicted queries onto MS MARCO v1 corpus documents to produce an expanded `docs.jsonl` for retrieval.
## Key points
- The component's whole job is corpus augmentation: it appends predicted queries to each document's text field and writes the result as JSONL (`msmarco-v1/augment_corpus.py:33`, `msmarco-v1/augment_corpus.py:61-62`).
- Expansion comes from a Hugging Face dataset's `predicted_queries` field, joined with spaces and appended after a newline to the document text (`msmarco-v1/augment_corpus.py:43-46`).
- The number of expansions per document is controlled by `num_queries`, where `-1` uses all predicted queries and any other value slices to the first N (`msmarco-v1/augment_corpus.py:42-45`, `msmarco-v1/augment_corpus.py:69`).
- Original document bodies are fetched from a Pyserini index via `searcher.doc(docid).raw()` and re-serialized with `json.dumps` (`msmarco-v1/augment_corpus.py:41`, `msmarco-v1/augment_corpus.py:48`).
- Documents present in the search index but absent from the expansion dataset are still emitted, with only a trailing newline and counted separately as `counter_no_exp` (`msmarco-v1/augment_corpus.py:50-55`, `msmarco-v1/augment_corpus.py:57`).
- The script accepts only three Hugging Face expansion datasets: passage, segmented-document, and document expansions (`msmarco-v1/augment_corpus.py:63-66`).
- The searcher is built from a prebuilt index when the name is one of `msmarco-v1-passage`, `msmarco-v1-doc-segmented`, or `msmarco-v1-doc`, and otherwise treated as a local index path (`msmarco-v1/augment_corpus.py:76-79`).

## 3. [[wiki/03-msmarco-v2|msmarco-v2]]
**In one sentence:** Concatenates the MS MARCO V2 corpus with predicted doc2query-T5 queries to produce an augmented JSON corpus for retrieval.
## Key points
- Expands each corpus entry by appending space-joined `predicted_queries` to the passage/document text with a `\n` separator (`msmarco-v2/augment_corpus.py:26,35-39`).
- Honors a `num_queries` limit, using all predicted queries when `num_queries == -1` and only the first N otherwise (`msmarco-v2/augment_corpus.py:26,34-37`).
- Loads expansions from a Hugging Face dataset selected by `--hgf_d2q_dataset` and the original texts from a Pyserini index at `--index_path` (`msmarco-v2/augment_corpus.py:49-53,62,65`).
- Materializes the full index into a shared `docid2doc` dict (`json.loads(doc.raw())` per doc) before sharding work across processes (`msmarco-v2/augment_corpus.py:71-75`).
- Fans out over `--num_workers` shards writing `dt5q_aug_psg<i>.json` files via `Pool.apply_async` over `augment_corpus_with_doc2query_t5` (`msmarco-v2/augment_corpus.py:76,79-86`).
- Re-appends any document missing from the expansion set to the last shard and asserts full coverage before exiting (`msmarco-v2/augment_corpus.py:90-98`).
- Supports passage, segmented-document, and full-document V2 settings through the dataset choices and the `--task` text-key argument (`msmarco-v2/augment_corpus.py:49-52,58`).

## 4. [[wiki/04-top-level-files|top-level-files]]
**In one sentence:** The top-level files convert MS MARCO docs/passages into T5 training segments and Anserini-indexable expanded JSONL, plus declare runtime dependencies and index-artifact ignores.
## Key points
- `convert_msmarco_doc_to_t5_format.py` sentence-segments each MS MARCO document with spaCy and writes paired passage-text and doc-id files for query prediction (`convert_msmarco_doc_to_t5_format.py:31-54`).
- `convert_msmarco_doc_to_anserini.py` joins each full MS MARCO doc (`doc_id, doc_url, doc_title, doc_text`) with its grouped predicted queries into `{'id': doc_id, 'contents': expanded_text}` JSONL (`convert_msmarco_doc_to_anserini.py:8-14`).
- `convert_msmarco_passages_doc_to_anserini.py` re-segments gzipped MS MARCO docs into `{doc_id}#{seg_id}` passages prefixed by URL and title, optionally appending per-segment predicted queries (`convert_msmarco_passages_doc_to_anserini.py:14-25`, `convert_msmarco_passages_doc_to_anserini.py:64-72`).
- `convert_msmarco_passage_to_anserini.py` merges the passage TSV with line-aligned predictions into sharded `docsXX.json` files, with duplication factors that simulate BM25F and an optional new-vs-repeated word split (`convert_msmarco_passage_to_anserini.py:58-67`, `convert_msmarco_passage_to_anserini.py:82-88`).
- The new-vs-repeated split lowercases, strips `. , ?`, removes NLTK English stopwords, and classifies each predicted word by membership in the source document's word set (`convert_msmarco_passage_to_anserini.py:26-44`).
- `.gitignore` excludes generated retrieval artifacts — expanded indexes, prediction folders, run files, and the raw `collection.tsv` / `msmarco-docs.tsv.gz` corpora (`.gitignore:1-28`).
- `requirements.txt` pins `sentencepiece==0.1.95`, `spacy==2.1.6`, `tensorflow==2.4.1` with `transformers>=4.6.0` and `datasets` (`requirements.txt:1-5`).

## The system in five moves
1. Train a T5 expansion model on ~500K MS MARCO passage-query pairs to predict questions a document might answer.
2. Sample dozens of predicted queries per passage/document (80 via top-k, keeping 40 for indexing) and append them to the original texts.
3. Convert and segment MS MARCO docs/passages into T5-ready chunks and Anserini-indexable expanded JSONL with the top-level converters.
4. Build augmented corpora for MS MARCO v1 and v2 by joining Hugging Face predicted-queries datasets with Pyserini index texts, gap-filling unexpanded docs.
5. Index the expanded collection once so plain bag-of-words BM25 retrieval is only slightly slower but much more effective, with optional neural reranking on top.
