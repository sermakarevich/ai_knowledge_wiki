[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# msmarco-v1
**In one sentence:** The `msmarco-v1` component concatenates doc2query-T5 predicted queries onto MS MARCO v1 corpus documents to produce an expanded `docs.jsonl` for retrieval.
## Key points
- The component's whole job is corpus augmentation: it appends predicted queries to each document's text field and writes the result as JSONL (`msmarco-v1/augment_corpus.py:33`, `msmarco-v1/augment_corpus.py:61-62`).
- Expansion comes from a Hugging Face dataset's `predicted_queries` field, joined with spaces and appended after a newline to the document text (`msmarco-v1/augment_corpus.py:43-46`).
- The number of expansions per document is controlled by `num_queries`, where `-1` uses all predicted queries and any other value slices to the first N (`msmarco-v1/augment_corpus.py:42-45`, `msmarco-v1/augment_corpus.py:69`).
- Original document bodies are fetched from a Pyserini index via `searcher.doc(docid).raw()` and re-serialized with `json.dumps` (`msmarco-v1/augment_corpus.py:41`, `msmarco-v1/augment_corpus.py:48`).
- Documents present in the search index but absent from the expansion dataset are still emitted, with only a trailing newline and counted separately as `counter_no_exp` (`msmarco-v1/augment_corpus.py:50-55`, `msmarco-v1/augment_corpus.py:57`).
- The script accepts only three Hugging Face expansion datasets: passage, segmented-document, and document expansions (`msmarco-v1/augment_corpus.py:63-66`).
- The searcher is built from a prebuilt index when the name is one of `msmarco-v1-passage`, `msmarco-v1-doc-segmented`, or `msmarco-v1-doc`, and otherwise treated as a local index path (`msmarco-v1/augment_corpus.py:76-79`).
---
## augment_corpus.py — expansion routine
Core function verbatim:

```python
def augment_corpus_with_doc2query_t5(dataset, searcher, f_out, num_queries, text_key="contents"):
```

Behavior, in order (`msmarco-v1/augment_corpus.py:33-57`):
1. Opens `f_out` for writing and initializes `counter = 0` and `set_d2q_ids = set()` (`msmarco-v1/augment_corpus.py:35-37`).
2. For each dataset row, records `dataset[i]["id"]`, loads the matching indexed doc with `searcher.doc(docid).raw()`, parses it with `json.loads`, and appends `" ".join(...)` of `predicted_queries` (`msmarco-v1/augment_corpus.py:38-46`).
3. Appends with this exact expression (`msmarco-v1/augment_corpus.py:46`):

```python
output_dict[text_key] = f"{output_dict[text_key]}\n{concatenated_queries}"
```

4. Writes each expanded dict as `json.dumps(output_dict) + '\n'` (`msmarco-v1/augment_corpus.py:48`).
5. Second loop iterates `range(searcher.num_docs)`, and any `searcher.doc(i).docid()` not in `set_d2q_ids` is written with only `f"{output_dict[text_key]}\n"` and counted in `counter_no_exp` (`msmarco-v1/augment_corpus.py:50-55`).
6. Prints `f'{counter + counter_no_exp} lines output. {counter_no_exp} lines with no expansions.'` (`msmarco-v1/augment_corpus.py:57`).

## augment_corpus.py — CLI and wiring
CLI description verbatim (`msmarco-v1/augment_corpus.py:61-62`):

```python
description='Concatenate MS MARCO V1 corpus with predicted queries'
```

| Flag | Required | Default | Meaning |
|---|---|---|---|
| `--hgf_d2q_dataset` | yes | — | Expansion dataset; `choices` are `castorini/msmarco_v1_passage_doc2query-t5_expansions`, `castorini/msmarco_v1_doc_segmented_doc2query-t5_expansions`, `castorini/msmarco_v1_doc_doc2query-t5_expansions` (`msmarco-v1/augment_corpus.py:63-66`) |
| `--prebuilt_index` | yes | — | Prebuilt index name or local index path (`msmarco-v1/augment_corpus.py:67`, `msmarco-v1/augment_corpus.py:76-79`) |
| `--output_psg_path` | yes | — | Output directory; the augmented corpus is written to `os.path.join(args.output_psg_path, "docs.jsonl")` (`msmarco-v1/augment_corpus.py:68`, `msmarco-v1/augment_corpus.py:80-83`) |
| `--num_queries` | no | `-1` | Number of expansions used; `-1` means all (`msmarco-v1/augment_corpus.py:69`, `msmarco-v1/augment_corpus.py:42-45`) |
| `--cache_dir` | no | `"."` | Path to cache the Hugging Face dataset (`msmarco-v1/augment_corpus.py:70`) |

Wiring verbatim (`msmarco-v1/augment_corpus.py:73-84`):

```python
os.makedirs(args.output_psg_path, exist_ok=True)
dataset = load_dataset(args.hgf_d2q_dataset, split="train", cache_dir=args.cache_dir)
if args.prebuilt_index in ['msmarco-v1-passage', 'msmarco-v1-doc-segmented', 'msmarco-v1-doc']:
    searcher = SimpleSearcher.from_prebuilt_index(args.prebuilt_index)
else:
    searcher = SimpleSearcher(args.prebuilt_index)
augment_corpus_with_doc2query_t5(dataset,
                                 searcher,
                                 os.path.join(args.output_psg_path, "docs.jsonl"),
                                 args.num_queries)
```

Imports used: `argparse`, `datasets.load_dataset`, `os`, `json`, `tqdm.tqdm`, `pyserini.search.SimpleSearcher` (`msmarco-v1/augment_corpus.py:25-30`).

**Covers:** `msmarco-v1/augment_corpus.py`
