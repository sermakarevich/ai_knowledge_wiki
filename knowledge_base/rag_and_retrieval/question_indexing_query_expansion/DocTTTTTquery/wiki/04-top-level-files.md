> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The top-level files convert MS MARCO docs/passages into T5 training segments and Anserini-indexable expanded JSONL, plus declare runtime dependencies and index-artifact ignores.
## Key points
- `convert_msmarco_doc_to_t5_format.py` sentence-segments each MS MARCO document with spaCy and writes paired passage-text and doc-id files for query prediction (`convert_msmarco_doc_to_t5_format.py:31-54`).
- `convert_msmarco_doc_to_anserini.py` joins each full MS MARCO doc (`doc_id, doc_url, doc_title, doc_text`) with its grouped predicted queries into `{'id': doc_id, 'contents': expanded_text}` JSONL (`convert_msmarco_doc_to_anserini.py:8-14`).
- `convert_msmarco_passages_doc_to_anserini.py` re-segments gzipped MS MARCO docs into `{doc_id}#{seg_id}` passages prefixed by URL and title, optionally appending per-segment predicted queries (`convert_msmarco_passages_doc_to_anserini.py:14-25`, `convert_msmarco_passages_doc_to_anserini.py:64-72`).
- `convert_msmarco_passage_to_anserini.py` merges the passage TSV with line-aligned predictions into sharded `docsXX.json` files, with duplication factors that simulate BM25F and an optional new-vs-repeated word split (`convert_msmarco_passage_to_anserini.py:58-67`, `convert_msmarco_passage_to_anserini.py:82-88`).
- The new-vs-repeated split lowercases, strips `. , ?`, removes NLTK English stopwords, and classifies each predicted word by membership in the source document's word set (`convert_msmarco_passage_to_anserini.py:26-44`).
- `.gitignore` excludes generated retrieval artifacts — expanded indexes, prediction folders, run files, and the raw `collection.tsv` / `msmarco-docs.tsv.gz` corpora (`.gitignore:1-28`).
- `requirements.txt` pins `sentencepiece==0.1.95`, `spacy==2.1.6`, `tensorflow==2.4.1` with `transformers>=4.6.0` and `datasets` (`requirements.txt:1-5`).
---
## .gitignore
Repo-root ignore list for generated MS MARCO passage/doc artifacts (`.gitignore:1-28`):
```gitignore
anserini/
collection.tar.gz
passage-predictions/
qrels.dev.small.tsv
queries.dev.small.tsv
collection.tsv
lucene-index-msmarco-passage-expanded/
msmarco-passage-expanded/
run.msmarco-passage-expanded.dev.small.txt
doc-predictions/
msmarco-docs.tsv.gz
msmarco_doc_passage_ids.txt
msmarco-doc-expanded/
lucene-index-msmarco-doc-expanded/
run.msmarco-doc-expanded.dev.small.txt
msmarco-doc-expanded-passage/
lucene-index-msmarco-doc-expanded-passage/
run.msmarco-doc-expanded-passage.dev.small.txt
```
It ignores both passage-expansion outputs (`passage-predictions/`, `lucene-index-msmarco-passage-expanded/`) and doc-expansion outputs (`doc-predictions/`, `msmarco-doc-expanded/`, `msmarco-doc-expanded-passage/`) (`.gitignore:13-28`).

## convert_msmarco_doc_to_anserini.py
Concatenates original MS MARCO docs with predicted queries into Anserini JSONL (`convert_msmarco_doc_to_anserini.py:16-17`).
Core expansion verbatim (`convert_msmarco_doc_to_anserini.py:8-14`):
```python
def generate_output_dict(doc, predicted_queries):
    doc_id, doc_url, doc_title, doc_text = doc[0], doc[1], doc[2], doc[3]
    doc_text = doc_text.strip()
    predicted_queries = ' '.join(predicted_queries)
    expanded_text = f'{doc_url} {doc_title} {doc_text} {predicted_queries}'
    output_dict = {'id': doc_id, 'contents': expanded_text}
    return output_dict
```
Groups line-aligned `doc_ids_path` / `predictions_path` rows per `doc_id`, flushing one JSON line per doc when the id changes plus a final flush after the loop (`convert_msmarco_doc_to_anserini.py:31-47`).

| Flag | Required | Help string |
|---|---|---|
| `--original_docs_path` | yes | `MS MARCO .tsv corpus file.` |
| `--doc_ids_path` | yes | `File mapping segments to doc ids.` |
| `--predictions_path` | yes | `File containing predicted queries.` |
| `--output_docs_path` | yes | `Output file in the anserini jsonl format.` |

Creates the output parent directory and streams a gzipped corpus (`convert_msmarco_doc_to_anserini.py:25-28`):
```python
os.makedirs(os.path.dirname(args.output_docs_path), exist_ok=True)
f_corpus = gzip.open(args.original_docs_path, mode='rt')
```

## convert_msmarco_doc_to_t5_format.py
Creates the T5-formatted passage TSV plus doc-id mapping consumed downstream by prediction (`convert_msmarco_doc_to_t5_format.py:17-19`).
Corpus loader keeps `(doc_title, doc_text)` keyed by `doc_id` (`convert_msmarco_doc_to_t5_format.py:7-14`):
```python
def load_corpus(path):
    print('Loading corpus...')
    corpus = {}
    for line in tqdm(open(path)):
        doc_id, doc_url, doc_title, doc_text = line.split('\t')
        doc_text = doc_text.strip()
        corpus[doc_id] = (doc_title, doc_text)
    return corpus
```
Segments with a blank-English spaCy sentencizer over the first 10000 characters, slides with `stride`, takes up to `max_length` sentences, prefixes the title, and strips leading `#` characters that T5 skips (`convert_msmarco_doc_to_t5_format.py:30-50`):
```python
nlp = spacy.blank("en")
nlp.add_pipe(nlp.create_pipe("sentencizer"))
# ...
segment = ' '.join(sentences[i:i + args.max_length])
segment = doc_title + ' ' + segment
segment = re.sub(r'^#*', '', segment)
```
Counts and reports `Wrote {n_passages} passages from {len(corpus)} docs.` and `{n_no_passages} docs without passages` (`convert_msmarco_doc_to_t5_format.py:35-59`).

| Flag | Default | Meaning |
|---|---|---|
| `--corpus_path` | required, `''` | input MS MARCO doc TSV |
| `--output_passage_texts_path` | required, `''` | output segment texts |
| `--output_passage_doc_ids_path` | required, `''` | parallel segment→doc-id file |
| `--stride` | `5` | sentence step between segments |
| `--max_length` | `10` | sentences per segment |

## convert_msmarco_passage_to_anserini.py
Converts the MS MARCO passage TSV plus predictions to sharded Anserini JSONL (`convert_msmarco_passage_to_anserini.py:1`, `convert_msmarco_passage_to_anserini.py:48-50`). Sharding opens `docs{file_index:02d}.json` every `max_docs_per_file` docs (default 1000000) (`convert_msmarco_passage_to_anserini.py:54-55`, `convert_msmarco_passage_to_anserini.py:82-88`).
Text processing verbatim (`convert_msmarco_passage_to_anserini.py:26-44`):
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
Uses a hardcoded NLTK English stopword set (`convert_msmarco_passage_to_anserini.py:7-22`). Without `--split_predictions`, contents are `(doc_text + ' ') * original_copies + (pred_text + ' ') * prediction_copies`; with it, repeated and new predicted words are duplicated separately and the fraction of new words is printed (`convert_msmarco_passage_to_anserini.py:93-114`):
```python
contents += (doc_text + ' ') * args.original_copies
contents += (' '.join(pred_repeated) + ' ') * args.repeated_prediction_copies
contents += (' '.join(pred_new) + ' ') * args.new_prediction_copies
```

| Flag | Default | Meaning |
|---|---|---|
| `--collection_path` | required | `MS MARCO .tsv collection file` |
| `--predictions` | required | `File containing predicted queries.` |
| `--output_folder` | required | `output folder` |
| `--max_docs_per_file` | `1000000` | `maximum number of documents in each jsonl file.` |
| `--original_copies` | `1` | `number of original text duplicates.` |
| `--prediction_copies` | `1` | `number of predicted text duplicates.` |
| `--split_predictions` | `False` | `separate predicted text into repeated and new.` |
| `--repeated_prediction_copies` | `1` | `number of repeated predicted text duplicates, must set split_predictions to true.` |
| `--new_prediction_copies` | `1` | `number of new predicted text duplicates, must set split_predictions to true.` |

## convert_msmarco_passages_doc_to_anserini.py
Segments gzipped docs and appends URL, title, and predicted queries into indexable JSON (`convert_msmarco_passages_doc_to_anserini.py:1-5`). Segmenter verbatim (`convert_msmarco_passages_doc_to_anserini.py:14-24`):
```python
def create_segments(doc_text, max_length, stride):
    doc_text = doc_text.strip()
    doc = nlp(doc_text[:10000])
    sentences = [sent.string.strip() for sent in doc.sents]
    segments = []
    for i in range(0, len(sentences), stride):
        segment = " ".join(sentences[i:i+max_length])
        segments.append(segment)
        if i + max_length >= len(sentences):
            break
    return segments
```
Tracks `doc_id_ref` / `seg_id`, emits `{doc_id}#{seg_id}` ids, advances the gzipped corpus with a `while f_doc_id != doc_id` skip loop, and writes `url + title + segment [+ predicted_queries]` (`convert_msmarco_passages_doc_to_anserini.py:46-73`):
```python
doc_seg = f'{doc_id}#{seg_id}'
if seg_id < len(segments):
    segment = segments[seg_id]
    if args.predictions_path is None:
        expanded_text = f'{doc_url} {doc_title} {segment}'
    else:
        predicted_queries_partial = doc_id_query[1]
        expanded_text = f'{doc_url} {doc_title} {segment} {predicted_queries_partial}'
    output_dict = {'id': doc_seg, 'contents': expanded_text}
```
When `--predictions_path` is `None` it zips only the doc-ids file, otherwise zips doc-ids with predictions (`convert_msmarco_passages_doc_to_anserini.py:49-52`).

| Flag | Default | Meaning |
|---|---|---|
| `--original_docs_path` | required | `MS MARCO .tsv corpus file.` |
| `--doc_ids_path` | required | `File mapping segments to doc ids.` |
| `--output_docs_path` | required | `Output file in the anserini jsonl format.` |
| `--predictions_path` | `None` | `File containing predicted queries.` |
| `--max_length` | `10` | segment length in sentences |
| `--stride` | `5` | sentence stride |

## requirements.txt
Pinned runtime (`requirements.txt:1-5`):
```
sentencepiece==0.1.95
spacy==2.1.6
tensorflow==2.4.1
transformers>=4.6.0
datasets
```

**Covers:** `.gitignore`, `convert_msmarco_doc_to_anserini.py`, `convert_msmarco_doc_to_t5_format.py`, `convert_msmarco_passage_to_anserini.py`, `convert_msmarco_passages_doc_to_anserini.py`, `requirements.txt`
