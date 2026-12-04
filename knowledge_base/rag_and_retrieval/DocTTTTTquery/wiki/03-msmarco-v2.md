[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# msmarco-v2
**In one sentence:** Concatenates the MS MARCO V2 corpus with predicted doc2query-T5 queries to produce an augmented JSON corpus for retrieval.
## Key points
- Expands each corpus entry by appending space-joined `predicted_queries` to the passage/document text with a `\n` separator (`msmarco-v2/augment_corpus.py:26,35-39`).
- Honors a `num_queries` limit, using all predicted queries when `num_queries == -1` and only the first N otherwise (`msmarco-v2/augment_corpus.py:26,34-37`).
- Loads expansions from a Hugging Face dataset selected by `--hgf_d2q_dataset` and the original texts from a Pyserini index at `--index_path` (`msmarco-v2/augment_corpus.py:49-53,62,65`).
- Materializes the full index into a shared `docid2doc` dict (`json.loads(doc.raw())` per doc) before sharding work across processes (`msmarco-v2/augment_corpus.py:71-75`).
- Fans out over `--num_workers` shards writing `dt5q_aug_psg<i>.json` files via `Pool.apply_async` over `augment_corpus_with_doc2query_t5` (`msmarco-v2/augment_corpus.py:76,79-86`).
- Re-appends any document missing from the expansion set to the last shard and asserts full coverage before exiting (`msmarco-v2/augment_corpus.py:90-98`).
- Supports passage, segmented-document, and full-document V2 settings through the dataset choices and the `--task` text-key argument (`msmarco-v2/augment_corpus.py:49-52,58`).
---
## augment_corpus_with_doc2query_t5
Per-document expansion worker operating on the slice `[start, end)` (`msmarco-v2/augment_corpus.py:26`):
```python
def augment_corpus_with_doc2query_t5(dataset, expdocid_dict, f_out, start, end, num_queries, text_key="passage"):
```
It looks up each id, marks it expanded, joins the predicted queries, normalizes newlines, and appends the expansions (`msmarco-v2/augment_corpus.py:31-41`):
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
Each shard writes one JSON object per line and reports its count (`msmarco-v2/augment_corpus.py:28,41-43`):
```python
    output = open(f_out, 'w')
        output.write(json.dumps(output_dict) + '\n')
    print(f'{counter} lines output. Done!')
```
## CLI and configuration flags
Entry point parses concatenation options (`msmarco-v2/augment_corpus.py:46-48`):
```python
    parser = argparse.ArgumentParser(
        description='Concatenate MS MARCO V2 corpus with predicted queries')
```
| Flag | Required | Default | Meaning (`msmarco-v2/augment_corpus.py:49-58`) |
|---|---|---|---|
| `--hgf_d2q_dataset` | yes | — | One of `castorini/msmarco_v2_passage_doc2query-t5_expansions`, `castorini/msmarco_v2_doc_segmented_doc2query-t5_expansions`, `castorini/msmarco_v2_doc_doc2query-t5_expansions` |
| `--index_path` | yes | — | Input index path (prebuilt name or local path) |
| `--output_psg_path` | yes | — | Output directory for the d2q-t5 augmented corpus |
| `--num_workers` | no | `1` | Number of worker processes used |
| `--num_queries` | no | `-1` | Number of expansions used (`-1` = all) |
| `--cache_dir` | no | `"."` | Path to cache the Hugging Face dataset |
| `--task` | no | `"passage"` | One of `passage` or `document`; passed as `text_key` to the worker |
## Index loading and corpus materialization
Creates the output directory and loads the expansion dataset's `train` split (`msmarco-v2/augment_corpus.py:61-62`):
```python
    os.makedirs(args.output_psg_path, exist_ok=True)
    dataset = load_dataset(args.hgf_d2q_dataset, split="train", cache_dir=args.cache_dir)
```
Resolves prebuilt V2 indexes by name and falls back to a local index path otherwise (`msmarco-v2/augment_corpus.py:63-65`):
```python
    if args.index_path in ['msmarco-v2-passage', 'msmarco-v2-passage-augmented',
                           'msmarco-v2-doc-segmented', 'msmarco-v2-doc']:
        searcher = SimpleSearcher.from_prebuilt_index(args.index_path)
    else:
        searcher = SimpleSearcher(args.index_path)
```
Warns on size mismatch and copies every indexed doc (`json.loads(doc.raw())`) into the shared `docid2doc` dict (`msmarco-v2/augment_corpus.py:68-75`):
```python
    if searcher.num_docs != len(dataset):
        print("Total number of expanded queries: {}".format(len(dataset)))
    print('Total passages loaded: {}'.format(searcher.num_docs))
    manager = Manager()
    docid2doc = manager.dict()
    for i in tqdm(range(searcher.num_docs)):
        doc = searcher.doc(i)
        docid2doc[doc.docid()] = json.loads(doc.raw())
```
## Multiprocess sharding and gap-fill
Splits `[0, searcher.num_docs)` into `num_workers` ranges, giving the remainder to the last worker, and dispatches each shard asynchronously (`msmarco-v2/augment_corpus.py:76-86`):
```python
    pool = Pool(args.num_workers)
    expdocid_dict = manager.dict()
    for i in range(args.num_workers):
        f_out = os.path.join(args.output_psg_path, 'dt5q_aug_psg' + str(i) + '.json')
        start = i * (searcher.num_docs // args.num_workers)
        end = (i + 1) * (searcher.num_docs // args.num_workers)
        if i == args.num_workers - 1:
            end = searcher.num_docs
        pool.apply_async(augment_corpus_with_doc2query_t5,
                         args=(dataset, expdocid_dict, f_out, start, end, args.num_queries, args.task, ))
    pool.close()
    pool.join()
```
After the pool joins, appends any unexpanded docs to the last shard, asserts no gaps remain, and prints final counts (`msmarco-v2/augment_corpus.py:90-100`):
```python
    if len(docid2doc) != len(expdocid_dict):
        f_out = os.path.join(args.output_psg_path, 'dt5q_aug_psg' + str(args.num_workers - 1) + '.json')
        with open(f_out, 'a') as output:
            for id in tqdm(docid2doc.keys()):
                if id not in expdocid_dict:
                    print(f"doc {id} not expanded")
                    output.write(json.dumps(docid2doc[id]) + '\n')
                    expdocid_dict[id] = 1
        assert len(docid2doc) == len(expdocid_dict)
    print('Done!')
    print(f'{searcher.num_docs} documents and {len(dataset)} expanded documents.')
```
**Covers:** `msmarco-v2/augment_corpus.py`
