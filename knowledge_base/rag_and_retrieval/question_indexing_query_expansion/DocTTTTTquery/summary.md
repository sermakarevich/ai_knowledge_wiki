# Technical Analysis: castorini/docTTTTTquery

**Repository:** https://github.com/castorini/docTTTTTquery
**Version analyzed:** unknown
**Date:** 2026-10-17
**Wiki:** [[index]]

## 1. Overview / What Problem It Solves

Problem space: bag-of-words retrieval (BM25) on MS MARCO passage ranking scores 18.6 Eval MRR@10 at 55 ms, while the accurate alternative BM25 + BERT reaches 36.8 but costs 3500 ms per query (`01-overview.md:22-27`). Vocabulary mismatch between queries and documents limits first-stage recall without query-time neural inference.

How the repo addresses it: trains a T5 model that, given an input document, generates questions the document might answer or queries for which it might be relevant, then appends those predictions to the original documents and indexes as before (`01-overview.md:10-11`). Expensive neural inference is pushed to indexing time, so bag-of-words queries on the augmented collection are only slightly slower due to longer documents but retrieve much better (`01-overview.md:14`). Reported result: docTTTTTquery scores 27.2 Eval MRR@10 at 64 ms, above doc2query at 21.8 and DeepCT at 23.9 and near the best non-BERT system at 27.7 (`01-overview.md:22-27`). Augmented documents can be further reranked by another neural model in a multi-stage architecture (`01-overview.md:15`). Base model is trained on ~500,000 MS MARCO passage-query pairs with 80 top-k sampled predictions per passage; reproduction keeps the first 40 because all 80 give only tiny MRR@10 gain (`01-overview.md:51-54`, `01-overview.md:99-101`).

Primary user: IR researcher or engineer reproducing MS MARCO v1 passage/document ranking with Anserini/Pyserini and studying index-time document expansion.

## 2. High-Level Architecture

```text
MS MARCO TSV corpus          T5-base / T5-large checkpoint
        │                               │
        ▼                               ▼
corpus segmentation ─► T5 inference (top-k sampling, 80 preds/doc)
        │                               │
        │                               ▼
        │                    predicted_queries_*.txt (sharded)
        │                               │
        └─────────────┬─────────────────┘
                      ▼
        converter scripts (append preds to text)
                      │
                      ▼
        expanded JSONL (docs.json / docsXX.json / dt5q_aug_psg*.json)
                      │
                      ▼
        Lucene index via Anserini (IndexCollection)
                      │
                      ▼
        BM25 retrieval (SearchMsmarco, 1000 hits) ─► optional BERT rerank
                      │
                      ▼
        run file ─► msmarco_eval.py / trec_eval
```

Data-flow narrative:

1. Segment: long MS MARCO documents are sentence-segmented with spaCy into overlapping passages for T5 input (`04-top-level-files.md:77-85`, `04-top-level-files.md:135-148`).
2. Predict: T5 generates 80 queries per passage with top-k sampling; artifacts are distributed as `predicted_queries_topk_sampling.zip` (7.9 GB) and Hugging Face expansion datasets (`01-overview.md:60-65`, `02-msmarco-v1.md:42-45`).
3. Expand: converters concatenate original text with space-joined predictions (`\n` or space separator) into `{'id':..., 'contents':...}` JSONL, sharded as needed (`02-msmarco-v1.md:23-31`, `04-top-level-files.md:39-48`).
4. Index: Anserini `IndexCollection` builds a Lucene index on the expanded JSONL (`01-overview.md:115-121`).
5. Retrieve and evaluate: `SearchMsmarco` retrieves 1000 hits per dev query, scored by `msmarco_eval.py` (expected MRR@10 0.2768) (`01-overview.md:123-144`).

Persistent state lives on disk, not in a service: raw `collection.tsv` / `msmarco-docs.tsv.gz`, sharded prediction txt files, expanded `msmarco-passage-expanded/` / `docs.jsonl` / `dt5q_aug_psg*.json`, `lucene-index-*-expanded/` indexes, `run.*.txt` run files, T5 checkpoints (`t5-base.zip`, `t5-large.zip`), and Hugging Face dataset cache (`01-overview.md:64-74`, `04-top-level-files.md:14-35`, `03-msmarco-v2.md:52-55`).

## 3. Expanded Document: Predicted-Query Augmentation

Representation: a JSON line `{'id': doc_id, 'contents': expanded_text}`. For full documents: `expanded_text = f'{doc_url} {doc_title} {doc_text} {predicted_queries}'` (`convert_msmarco_doc_to_anserini.py:8-14`). For v1/v2 Pyserini flow: `output_dict[text_key] = f"{output_dict[text_key]}\n{concatenated_queries}"` where `concatenated_queries = " ".join(predicted_queries)` (`msmarco-v1/augment_corpus.py:46`, `msmarco-v2/augment_corpus.py:31-41`). For segmented passages: id is `{doc_id}#{seg_id}` with `expanded_text = f'{doc_url} {doc_title} {segment} {predicted_queries_partial}'` (`convert_msmarco_passages_doc_to_anserini.py:46-73`). V2 normalizes newlines before appending: `output_dict[text_key].replace("\n", " ")` (`msmarco-v2/augment_corpus.py:26-28`).

Named kinds/types with file:line:

- `passage` expansion: `castorini/msmarco_v1_passage_doc2query-t5_expansions` (`msmarco-v1/augment_corpus.py:63-66`), `castorini/msmarco_v2_passage_doc2query-t5_expansions` (`msmarco-v2/augment_corpus.py:49-52`).
- `segmented-document` expansion: `castorini/msmarco_v1_doc_segmented_doc2query-t5_expansions` (`msmarco-v1/augment_corpus.py:63-66`), `castorini/msmarco_v2_doc_segmented_doc2query-t5_expansions` (`msmarco-v2/augment_corpus.py:49-52`).
- `document` expansion: `castorini/msmarco_v1_doc_doc2query-t5_expansions` (`msmarco-v1/augment_corpus.py:63-66`), `castorini/msmarco_v2_doc_doc2query-t5_expansions` (`msmarco-v2/augment_corpus.py:49-52`).
- `text_key` variants: `"contents"` default in v1 and doc converters (`msmarco-v1/augment_corpus.py:33`, `convert_msmarco_doc_to_anserini.py:8-14`), `"passage"` default with `"document"` option via `--task` in v2 (`msmarco-v2/augment_corpus.py:49-58`).

Key queries, verbatim snippet (`msmarco-v1/augment_corpus.py:46`):

```python
output_dict[text_key] = f"{output_dict[text_key]}\n{concatenated_queries}"
```

Count control, verbatim logic (`msmarco-v2/augment_corpus.py:31-41`): `num_queries == -1` uses all `predicted_queries`, otherwise `" ".join(dataset[i]["predicted_queries"][:num_queries])`. Documents present in the index but absent from the expansion dataset are still emitted with only a trailing newline and counted as `counter_no_exp` (`msmarco-v1/augment_corpus.py:50-55`).

## 4. LLM / External Service Integration

Providers: Hugging Face Transformers-hosted T5 (`castorini/doc2query-t5-base-msmarco`), TensorFlow T5 training/inference path, and Hugging Face Datasets hosting precomputed expansions. No external search API or hosted LLM API; all calls are local model loads.

- Required calls: T5 generation for expansion. PyTorch path loads `T5Tokenizer.from_pretrained('castorini/doc2query-t5-base-msmarco')` and `T5ForConditionalGeneration.from_pretrained(...)` then `model.generate(input_ids, max_length=64, do_sample=True, top_k=10, num_return_sequences=3)` (`01-overview.md:149-174`). Offline alternative: `load_dataset(args.hgf_d2q_dataset, split="train")` to reuse precomputed `predicted_queries` without running T5 (`msmarco-v1/augment_corpus.py:73-84`, `msmarco-v2/augment_corpus.py:61-62`).
- Optional calls: `t5-large.zip` (1.2 GB) inference; output not found to be any better than `t5-base.zip` (357 MB) (`01-overview.md:60-68`). TensorFlow training (`Learning a New Prediction Model: T5 Training`) and TensorFlow inference variants listed as separate guides (`01-overview.md:49-53`).
- Env vars: none documented in the analyzed pages. Configuration is via CLI flags and dataset/index names, plus `--cache_dir` (default `"."`) for the HF dataset cache (`msmarco-v1/augment_corpus.py:70`, `msmarco-v2/augment_corpus.py:49-58`).

## 5. Index-Time Expansion and Retrieval Pipeline

Step 1 — segment corpus for T5 input with `load_corpus(path)` (`convert_msmarco_doc_to_t5_format.py:7-14`): reads `doc_id, doc_url, doc_title, doc_text` TSV into `{doc_id: (doc_title, doc_text)}`, then spaCy blank-English sentencizer over first 10000 characters slides with `stride` (default 5), takes `max_length` sentences (default 10), prefixes title, strips leading `#` (`convert_msmarco_doc_to_t5_format.py:30-50`). Outputs parallel segment-text and segment-to-doc-id files (`convert_msmarco_doc_to_t5_format.py:17-19`).

Step 2 — generate predicted queries with T5 sampling (`01-overview.md:149-174` function sequence: `T5Tokenizer.from_pretrained` then `T5ForConditionalGeneration.from_pretrained` then `model.generate`): 80 predictions per passage via top-k sampling; reproduction concatenates only first 40 via `paste` over `predicted_queries_topk_sample0[0-3]?.txt${i}-1004000` chunks into `predicted_queries_topk.txt-1004000` with 8,841,823 lines (`01-overview.md:87-104`).

Step 3a — legacy passage expansion with `process_text(text)` (`convert_msmarco_passage_to_anserini.py:26-44`) and `split_new_repeated(pred_text, doc_text)` (`convert_msmarco_passage_to_anserini.py:26-44`): lowercase, strip `. , ?`, remove NLTK stopwords, classify predicted words by membership in source doc set. Main converter shards `docs{file_index:02d}.json` every `max_docs_per_file` (default 1000000) (`convert_msmarco_passage_to_anserini.py:54-55`, `convert_msmarco_passage_to_anserini.py:82-88`); without `--split_predictions` contents are `(doc_text + ' ') * original_copies + (pred_text + ' ') * prediction_copies`, with it repeated/new words are duplicated separately (`convert_msmarco_passage_to_anserini.py:93-114`).

Step 3b — legacy document expansion with `generate_output_dict(doc, predicted_queries)` (`convert_msmarco_doc_to_anserini.py:8-14`): joins grouped predictions, emits `{'id': doc_id, 'contents': expanded_text}`; groups line-aligned doc-ids/predictions per doc with flush-on-id-change plus final flush (`convert_msmarco_doc_to_anserini.py:31-47`).

Step 3c — segmented-document expansion with `create_segments(doc_text, max_length, stride)` (`convert_msmarco_passages_doc_to_anserini.py:14-24`): emits `{doc_id}#{seg_id}` ids, advances gzipped corpus with `while f_doc_id != doc_id` skip loop, writes `url + title + segment [+ predicted_queries]` (`convert_msmarco_passages_doc_to_anserini.py:46-73`).

Step 3d — modern v1 expansion with `augment_corpus_with_doc2query_t5(dataset, searcher, f_out, num_queries, text_key="contents")` (`msmarco-v1/augment_corpus.py:33`): per dataset row fetches `searcher.doc(docid).raw()`, appends joined queries, writes `json.dumps + '\n'`; second loop over `range(searcher.num_docs)` emits unexpanded docs with trailing newline (`msmarco-v1/augment_corpus.py:33-57`).

Step 3e — modern v2 expansion with `augment_corpus_with_doc2query_t5(dataset, expdocid_dict, f_out, start, end, num_queries, text_key="passage")` (`msmarco-v2/augment_corpus.py:26`): operates on slice `[start, end)`, materializes full index into shared `docid2doc` dict (`json.loads(doc.raw())` per doc) before `Pool.apply_async` sharding into `dt5q_aug_psg<i>.json` (`msmarco-v2/augment_corpus.py:71-86`); gap-fills unexpanded docs into last shard and asserts full coverage (`msmarco-v2/augment_corpus.py:90-100`).

Step 4 — index, retrieve, evaluate: `IndexCollection -collection JsonCollection -generator DefaultLuceneDocumentGenerator` (`01-overview.md:115-121`), `SearchMsmarco -hits 1000` (`01-overview.md:123-129`), `python anserini/tools/eval/msmarco_eval.py qrels.dev.small.tsv run....txt` expecting `MRR @10: 0.27680089370991834` over 6980 queries (`01-overview.md:131-144`).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `msmarco-v1/augment_corpus.py` | `msmarco-v1/augment_corpus.py:25-84` | Single-process v1 corpus augmentation: HF expansion dataset + Pyserini `SimpleSearcher` to `docs.jsonl` (`02-msmarco-v1.md:13-63`) |
| `msmarco-v2/augment_corpus.py` | `msmarco-v2/augment_corpus.py:26-100` | Multiprocess v2 augmentation with shared `docid2doc`, sharded `dt5q_aug_psg*.json`, gap-fill assert (`03-msmarco-v2.md:13-105`) |
| `convert_msmarco_passage_to_anserini.py` | `convert_msmarco_passage_to_anserini.py:1-114` | Passage TSV + predictions to sharded Anserini JSONL with copy factors and new/repeated split (`04-top-level-files.md:96-120`) |
| `convert_msmarco_doc_to_anserini.py` | `convert_msmarco_doc_to_anserini.py:8-47` | Full-doc + grouped predictions to `{'id','contents'}` JSONL (`04-top-level-files.md:37-62`) |
| `convert_msmarco_passages_doc_to_anserini.py` | `convert_msmarco_passages_doc_to_anserini.py:14-73` | Gzipped docs segmented to `{doc_id}#{seg_id}` passages with optional predictions (`04-top-level-files.md:134-161`) |
| `convert_msmarco_doc_to_t5_format.py` | `convert_msmarco_doc_to_t5_format.py:7-59` | spaCy segmentation to T5 input TSV + doc-id map (`04-top-level-files.md:64-95`) |
| `requirements.txt` | `requirements.txt:1-5` | Pinned runtime: sentencepiece, spacy, tensorflow, transformers, datasets (`04-top-level-files.md:172-180`) |
| `.gitignore` | `.gitignore:1-28` | Excludes generated indexes, prediction folders, run files, raw corpora (`04-top-level-files.md:13-35`) |
| `doc_query_pairs.train.tsv` | `01-overview.md:54-67` | ~500k passage-query training pairs, 197 MB (`01-overview.md:58-69`) |
| `collection.tar.gz` | `01-overview.md:54-70` | 8,841,823 MS MARCO passages, 987 MB (`01-overview.md:58-70`) |
| `predicted_queries_topk_sampling.zip` | `01-overview.md:60-71` | 80 T5-base top-k predictions per passage, 7.9 GB (`01-overview.md:58-71`) |
| `t5-base.zip` / `t5-large.zip` | `01-overview.md:60-74` | Trained T5 checkpoints, 357 MB / 1.2 GB; large no better (`01-overview.md:58-74`) |
| `queries.dev.small.tsv` / `qrels.dev.small.tsv` | `01-overview.md:60-68` | 6,980 dev queries and 7,437 qrels for eval (`01-overview.md:58-69`) |
| `run.dev.small.tsv` | `01-overview.md:60-66` | Reference BM25 run on expanded corpus, 1000 passages per query (`01-overview.md:58-66`) |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `sentencepiece` | `==0.1.95` | T5 tokenization dependency (`requirements.txt:1-5`) |
| `spacy` | `==2.1.6` | Sentence segmentation via blank-English sentencizer (`requirements.txt:1-5`, `convert_msmarco_doc_to_t5_format.py:30-50`) |
| `tensorflow` | `==2.4.1` | T5 training and TensorFlow inference paths (`requirements.txt:1-5`) |
| `transformers` | `>=4.6.0` | PyTorch T5 inference (`T5Tokenizer`, `T5ForConditionalGeneration`) (`requirements.txt:1-5`, `01-overview.md:147-160`) |
| `datasets` | unspecified in `requirements.txt` | Loads `castorini/msmarco_*_doc2query-t5_expansions` (`requirements.txt:1-5`, `msmarco-v1/augment_corpus.py:25-30`) |
| `pyserini` | unspecified in analyzed pages | `SimpleSearcher` / `from_prebuilt_index` for v1/v2 augmentation (`msmarco-v1/augment_corpus.py:25-30`, `msmarco-v2/augment_corpus.py:63-65`) |
| `nltk` | unspecified in analyzed pages | English stopword set for new-vs-repeated split (`convert_msmarco_passage_to_anserini.py:7-22`) |
| `anserini` + `maven` + `trec_eval`/`ndeval` | unspecified in analyzed pages | External IR toolkit: `mvn clean package`, `IndexCollection`, `SearchMsmarco`, eval (`01-overview.md:74-83`) |

## 8. CLI / Usage Surface

Entry points: `msmarco-v1/augment_corpus.py`, `msmarco-v2/augment_corpus.py`, `convert_msmarco_doc_to_t5_format.py`, `convert_msmarco_doc_to_anserini.py`, `convert_msmarco_passage_to_anserini.py`, `convert_msmarco_passages_doc_to_anserini.py`, plus Anserini `IndexCollection`, `SearchMsmarco`, `msmarco_eval.py`.

Representative commands (verbatim in wiki):

```bash
python convert_msmarco_passage_to_anserini.py --collection_path=collection.tsv --predictions=passage-predictions/predicted_queries_topk.txt-1004000 --output_folder=msmarco-passage-expanded
sh anserini/target/appassembler/bin/IndexCollection -collection JsonCollection -generator DefaultLuceneDocumentGenerator -threads 9 -input msmarco-passage-expanded -index lucene-index-msmarco-passage-expanded
sh anserini/target/appassembler/bin/SearchMsmarco -index lucene-index-msmarco-passage-expanded -queries queries.dev.small.tsv -output run.msmarco-passage-expanded.dev.small.txt -hits 1000 -threads 8
python anserini/tools/eval/msmarco_eval.py qrels.dev.small.tsv run.msmarco-passage-expanded.dev.small.txt
```

Config tables:

| Script | Flag | Default | Meaning |
|---|---|---|---|
| v1 `augment_corpus.py` | `--hgf_d2q_dataset` | required | One of three `castorini/msmarco_v1_*_expansions` (`msmarco-v1/augment_corpus.py:63-66`) |
| v1 | `--prebuilt_index` | required | Prebuilt name (`msmarco-v1-passage`, `msmarco-v1-doc-segmented`, `msmarco-v1-doc`) or local path (`msmarco-v1/augment_corpus.py:76-79`) |
| v1 | `--output_psg_path` | required | Output dir; writes `docs.jsonl` (`msmarco-v1/augment_corpus.py:68`, `msmarco-v1/augment_corpus.py:80-83`) |
| v1 | `--num_queries` | `-1` | Expansions used; `-1` = all (`msmarco-v1/augment_corpus.py:69`, `msmarco-v1/augment_corpus.py:42-45`) |
| v1 | `--cache_dir` | `"."` | HF dataset cache (`msmarco-v1/augment_corpus.py:70`) |
| v2 `augment_corpus.py` | `--hgf_d2q_dataset` / `--index_path` / `--output_psg_path` | required | Dataset choice, input index, output dir (`msmarco-v2/augment_corpus.py:49-58`) |
| v2 | `--num_workers` | `1` | Worker processes; remainder to last shard (`msmarco-v2/augment_corpus.py:49-58`, `msmarco-v2/augment_corpus.py:76-86`) |
| v2 | `--num_queries` / `--cache_dir` / `--task` | `-1` / `"."` / `"passage"` | Expansion count, cache, `passage` or `document` as `text_key` (`msmarco-v2/augment_corpus.py:49-58`) |
| `convert_msmarco_passage_to_anserini.py` | `--collection_path` / `--predictions` / `--output_folder` | required | Inputs and sharded output dir (`convert_msmarco_passage_to_anserini.py:48-50`) |
| same | `--max_docs_per_file` / `--original_copies` / `--prediction_copies` | `1000000` / `1` / `1` | Sharding and BM25F-simulating duplication (`convert_msmarco_passage_to_anserini.py:54-55`, `convert_msmarco_passage_to_anserini.py:93-114`) |
| same | `--split_predictions` / `--repeated_prediction_copies` / `--new_prediction_copies` | `False` / `1` / `1` | Separate repeated/new predicted words (`convert_msmarco_passage_to_anserini.py:93-114`) |
| `convert_msmarco_doc_to_t5_format.py` | `--corpus_path` / `--output_passage_texts_path` / `--output_passage_doc_ids_path` | required | Input TSV and parallel outputs (`convert_msmarco_doc_to_t5_format.py:88-94`) |
| same | `--stride` / `--max_length` | `5` / `10` | Sentence step and sentences per segment (`convert_msmarco_doc_to_t5_format.py:88-94`) |

Env-var table: none documented; all configuration is flags plus fixed file layout (`anserini/` as subdirectory `docTTTTTquery/anserini/`, predictions in `passage-predictions/`) (`01-overview.md:93-97`). Sanity check: `wc predicted_queries_topk.txt-1004000` must show `8841823 2253863941 12517353325` (`01-overview.md:99-104`).

## 9. Extensibility Points

- New corpus version or chunking: edit `create_segments` in `convert_msmarco_passages_doc_to_anserini.py:14-24` (`max_length`, `stride`, 10000-char window) or the spaCy pipeline in `convert_msmarco_doc_to_t5_format.py:30-50`; per-extension output id scheme `{doc_id}#{seg_id}` lives in the same files.
- New expansion source: add dataset name to `choices` in `msmarco-v1/augment_corpus.py:63-66` or `msmarco-v2/augment_corpus.py:49-52` and corresponding prebuilt-index branch (`msmarco-v1/augment_corpus.py:76-79`, `msmarco-v2/augment_corpus.py:63-65`).
- Expansion count or text key: change `--num_queries` slicing in `msmarco-v1/augment_corpus.py:42-45` / `msmarco-v2/augment_corpus.py:31-41` and `--task` / `text_key` default (`msmarco-v2/augment_corpus.py:58`).
- Term-weighting experiments: adjust duplication factors in `convert_msmarco_passage_to_anserini.py:93-114` (`original_copies`, `prediction_copies`, `repeated/new_prediction_copies`) or `process_text` / `split_new_repeated` tokenization in `convert_msmarco_passage_to_anserini.py:26-44`.
- New T5 model or sampling: replace `from_pretrained('castorini/doc2query-t5-base-msmarco')` and `model.generate(..., top_k=10, num_return_sequences=3, max_length=64)` parameters described in `01-overview.md:149-174`.
- Reranking stage: keep expanded index as first stage and add neural reranker after `SearchMsmarco` output, per multi-stage allowance (`01-overview.md:15`).

## 10. Limitations and Gotchas

- **40-of-80 truncation is load-bearing:** generation ships 80 predictions but reproduction concatenates only the first 40 via a fragile `paste` over `sample0[0-3]?.txt${i}-1004000` chunks; using all 80 costs storage and indexing for tiny MRR gain (`01-overview.md:87-101`).
- **Prediction artifacts are large and layout-sensitive:** `predicted_queries_topk_sampling.zip` is 7.9 GB expanding to a 12.5 GB txt that must hit exactly 8,841,823 lines, and `anserini/` must be a subdirectory `docTTTTTquery/anserini/` (`01-overview.md:70-73`, `01-overview.md:93-104`).
- **T5-large gives no measured benefit:** both `t5-base.zip` and `t5-large.zip` are shipped but large output is not found to be any better, so extra compute buys nothing on this task (`01-overview.md:60-68`).
- **Segmentation truncates long docs:** spaCy segmentation reads only `doc_text[:10000]` with a blank-English sentencizer and strips leading `#` that T5 skips, silently dropping tail content (`convert_msmarco_doc_to_t5_format.py:30-50`, `convert_msmarco_passages_doc_to_anserini.py:14-24`).
- **Unexpanded docs are silently passed through:** ids in the index but missing from the expansion set are written with only a trailing newline (v1) or appended to the last shard (v2); a large `counter_no_exp` or `doc {id} not expanded` volume indicates coverage mismatch (`msmarco-v1/augment_corpus.py:50-57`, `msmarco-v2/augment_corpus.py:90-100`).
- **Text processing is lossy and hardcoded:** `process_text` lowercases, strips only `. , ?`, and uses a fixed NLTK English stopword list before the new/repeated split (`convert_msmarco_passage_to_anserini.py:26-44`).

## 11. How It Compares to Alternatives

- `doc2query` (Nogueira et al., 2019, seq2seq predecessor): 21.8 MRR@10 at 61 ms vs docTTTTTquery 27.2 at 64 ms; T5 replaces the earlier Transformer for large effectiveness gain at similar latency (`01-overview.md:22-27`).
- `DeepCT` (Dai and Callan, 2019, learned term weights): 23.9 at 55 ms vs 27.2 at 64 ms; term-reweighting preserves latency but underperforms explicit query-term appending (`01-overview.md:22-27`).
- `FastText + Conv-KNRM (Single)` (Hofstätter et al. SIGIR 2019, best non-BERT): 27.7 vs 27.2; nearly equal effectiveness with neural matching at query time, while docTTTTTquery keeps BM25 retrieval (`01-overview.md:22-27`).
- `BM25 + BERT` (Nogueira et al., 2019, multi-stage reranker): 36.8 at 3500 ms vs 27.2 at 64 ms; reranking is far more effective but two orders of magnitude slower, so it fits as an optional second stage over expanded candidates rather than a replacement (`01-overview.md:15-27`).

Positioning: docTTTTTquery is an index-time expansion that keeps first-stage BM25 latency and improves recall, complementary to query-time rerankers rather than a substitute for them.

## Appendix: Selected Code Snippets

1. V1 expansion append (`msmarco-v1/augment_corpus.py:42-48`):

```python
output_dict[text_key] = f"{output_dict[text_key]}\n{concatenated_queries}"
output.write(json.dumps(output_dict) + '\n')
```

2. V2 per-document worker (`msmarco-v2/augment_corpus.py:31-41`):

```python
docid = dataset[i]["id"]
output_dict = docid2doc[docid]
expdocid_dict[docid] = 1
if num_queries == -1:
    concatenated_queries = " ".join(dataset[i]["predicted_queries"])
else:
    concatenated_queries = " ".join(dataset[i]["predicted_queries"][:num_queries])
output_dict[text_key] = output_dict[text_key].replace("\n", " ")
output_dict[text_key] = f"{output_dict[text_key]}\n{concatenated_queries}"
```

3. Document converter core (`convert_msmarco_doc_to_anserini.py:8-14`):

```python
def generate_output_dict(doc, predicted_queries):
    doc_id, doc_url, doc_title, doc_text = doc[0], doc[1], doc[2], doc[3]
    doc_text = doc_text.strip()
    predicted_queries = ' '.join(predicted_queries)
    expanded_text = f'{doc_url} {doc_title} {doc_text} {predicted_queries}'
    output_dict = {'id': doc_id, 'contents': expanded_text}
    return output_dict
```

4. New-vs-repeated split (`convert_msmarco_passage_to_anserini.py:26-44`):

```python
def process_text(text):
    processed = text.lower().replace('.', ' ').replace(',', ' ').replace('?', ' ')
    return [word for word in processed.split() if word not in stop_words]
def split_new_repeated(pred_text, doc_text):
    pred_repeated = []
    pred_new = []
    doc_text_set = set(process_text(doc_text))
    processed_pred_text = process_text(pred_text)
    for word in processed_pred_text:
        if word in doc_text_set:
            pred_repeated.append(word)
        else:
            pred_new.append(word)
    return pred_new, pred_repeated
```
