> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** Top-level files provide the runnable `hyde-demo.ipynb` walkthrough and the `hyde-dl19.ipynb` DL19 evaluation plus a minimal `.gitignore`, showing how to wire Promptor, Generator, Encoder, and Searcher into end-to-end HyDE retrieval.
## Key points
- `.gitignore` excludes only `__pycache__/` and `*.egg-info/` (`.gitignore:1-2`).
- `hyde-demo.ipynb` defines the HyDE pipeline as 4 components — Promptor, Generator, Encoder, Searcher — for dense retrieval over a HyDE vector (`hyde-demo.ipynb:24-28`).
- `hyde-demo.ipynb` imports `Promptor, OpenAIGenerator, CohereGenerator, HyDE` from `hyde` alongside pyserini `FaissSearcher`, `LuceneSearcher`, and `AutoQueryEncoder` (`hyde-demo.ipynb:48-52`).
- `hyde-demo.ipynb` wires the demo with `Promptor('web search')`, `OpenAIGenerator('text-davinci-003', KEY)`, `AutoQueryEncoder(encoder_dir='facebook/contriever', pooling='mean')`, `FaissSearcher('contriever_msmarco_index/', encoder)`, and `LuceneSearcher.from_prebuilt_index('msmarco-v1-passage')` (`hyde-demo.ipynb:62-67`).
- `hyde-demo.ipynb` builds the pipeline as `HyDE(promptor, generator, encoder, searcher)` and steps one example query through `hyde.prompt(query)`, `hyde.generate(query)`, `hyde.encode(query, hypothesis_documents)`, and `hyde.search(hyde_vector, k=10)` plus an end-to-end call (`hyde-demo.ipynb:85`, `hyde-demo.ipynb:103`, `hyde-demo.ipynb:131-132`, `hyde-demo.ipynb:173-176`, `hyde-demo.ipynb:202`, `hyde-demo.ipynb:258-262`).
- `hyde-demo.ipynb` records an encode output shape of `(1, 768)` and resolves hits via `corpus.doc(hit.docid).raw()` with `json.loads(...['contents'])` (`hyde-demo.ipynb:196-197`, `hyde-demo.ipynb:258-262`).
- `hyde-dl19.ipynb` is the DL19-passage eval notebook: it builds a Contriever `FaissSearcher` over `contriever_msmarco_index/`, loads `get_topics('dl19-passage')` / `get_qrels('dl19-passage')`, writes a `dl19-contriever-top1000-trec` run with `searcher.search(query, k=1000)`, scores it with `trec_eval` `map` / `ndcg_cut.10` / `recall.1000`, and then starts a `## Run HyDE` section with a `text-davinci-003` helper (`hyde-dl19.ipynb:407-410`, `hyde-dl19.ipynb:427-428`, `hyde-dl19.ipynb:454-463`, `hyde-dl19.ipynb:511-513`, `hyde-dl19.ipynb:526-547`, `hyde-dl19.ipynb:554`).
- Both notebooks are truncated in this chunk, so contents past the cut are not described here: `hyde-demo.ipynb` cuts after the end-to-end-search cell opener and `hyde-dl19.ipynb` cuts mid-HyDE-run stdout (`hyde-demo.ipynb:283-284`, `hyde-dl19.ipynb:579`).
---
## .gitignore
Minimal Python-artifact ignore list (`03-top-level-files.md:6-11`):
```gitignore
__pycache__/
*.egg-info/
```
No package, build, virtualenv, notebook-checkpoint, or index-data rules appear in the 3-line file (`.gitignore:1-2`).
## hyde-demo.ipynb
Demo notebook, 347 lines in chunk header (`03-top-level-files.md:13`).
Pipeline definition, verbatim markdown cell (`hyde-demo.ipynb:23-28`):
```markdown
# HyDE
For a given query, HyDE retrieval pipeline contains 4 components:
1. Promptor: bulid prompt for generator based on specific task.
2. Generator: generates hypothesis documents using Large Language Model.
3. Encoder: encode hypothesis documents to HyDE vector.
4. Searcher: search nearest neighbour for the HyDE vector (dense retrieval).
```
Imports, verbatim code cell (`hyde-demo.ipynb:47-52`):
```python
import json
from pyserini.search.faiss import FaissSearcher
from pyserini.search.lucene import LuceneSearcher
from pyserini.encode import AutoQueryEncoder

from hyde import Promptor, OpenAIGenerator, CohereGenerator, HyDE
```
Component wiring with exact parameter names, verbatim code cell (`hyde-demo.ipynb:62-67`):
```python
KEY = '<api key>' # replace with your API key, it can be OpenAI api key or Cohere api key
promptor = Promptor('web search')
generator = OpenAIGenerator('text-davinci-003', KEY)
encoder = AutoQueryEncoder(encoder_dir='facebook/contriever', pooling='mean')
searcher = FaissSearcher('contriever_msmarco_index/', encoder)
corpus = LuceneSearcher.from_prebuilt_index('msmarco-v1-passage')
```
| Parameter | Value in demo (`hyde-demo.ipynb:62-67`) |
|---|---|
| `Promptor` task | `'web search'` |
| `OpenAIGenerator` engine / key | `'text-davinci-003'`, `KEY` (`'<api key>'`) |
| `AutoQueryEncoder.encoder_dir` | `'facebook/contriever'` |
| `AutoQueryEncoder.pooling` | `'mean'` |
| `FaissSearcher` index | `'contriever_msmarco_index/'` |
| `LuceneSearcher` corpus | `'msmarco-v1-passage'` (prebuilt) |
Pipeline construction, verbatim (`hyde-demo.ipynb:85`):
```python
hyde = HyDE(promptor, generator, encoder, searcher)
```
Step-by-step calls on the example query, verbatim (`hyde-demo.ipynb:103`, `hyde-demo.ipynb:131-132`, `hyde-demo.ipynb:173-176`, `hyde-demo.ipynb:202`, `hyde-demo.ipynb:258-262`):
```python
query = 'how long does it take to remove wisdom tooth'
```
```python
prompt = hyde.prompt(query)
print(prompt)
# stdout: "Please write a passage to answer the question.\nQuestion: how long does it take to remove wisdom tooth\nPassage:\n"
```
```python
hypothesis_documents = hyde.generate(query)
for i, doc in enumerate(hypothesis_documents):
    print(f'HyDE Generated Document: {i}')
    print(doc.strip())
```
```python
hyde_vector = hyde.encode(query, hypothesis_documents)
print(hyde_vector.shape)
# stdout in chunk: "(1, 768)"
```
```python
hits = hyde.search(hyde_vector, k=10)
for i, hit in enumerate(hits):
    print(f'HyDE Retrieved Document: {i}')
    print(hit.docid)
    print(json.loads(corpus.doc(hit.docid).raw())['contents'])
```
End-to-end entry point is a markdown cell stating `e2e search will directly go through all the steps descripted above` (`hyde-demo.ipynb:270-272`); the following code/output cell is cut off in the chunk, so its exact call is not claimed here (`hyde-demo.ipynb:283-284`).
## hyde-dl19.ipynb
Eval notebook, 1095 lines in chunk header (`03-top-level-files.md:287`).
Search-interface imports, verbatim (`hyde-dl19.ipynb:299-303`):
```python
from pyserini.search.faiss import FaissSearcher
from pyserini.search.lucene import LuceneSearcher
from pyserini.encode import AutoQueryEncoder
from pyserini.search import get_topics, get_qrels
from tqdm import tqdm
```
Contriever index setup, verbatim (`hyde-dl19.ipynb:407-410`):
```python
query_encoder = AutoQueryEncoder(encoder_dir='facebook/contriever', pooling='mean')
searcher = FaissSearcher('contriever_msmarco_index/', query_encoder)
corpus = LuceneSearcher.from_prebuilt_index('msmarco-v1-passage')
```
Topics/qrels loading, verbatim (`hyde-dl19.ipynb:427-428`):
```python
topics = get_topics('dl19-passage')
qrels = get_qrels('dl19-passage')
```
Contriever baseline run writing TREC output, verbatim (`hyde-dl19.ipynb:454-463`):
```python
with open('dl19-contriever-top1000-trec', 'w')  as f:
    for qid in tqdm(topics):
        if qid in qrels:
            query = topics[qid]['title']
            hits = searcher.search(query, k=1000)
            rank = 0
            for hit in hits:
                rank += 1
                f.write(f'{qid} Q0 {hit.docid} {rank} {hit.score} rank\n')
```
Scoring commands, verbatim (`hyde-dl19.ipynb:511-513`):
```python
!python -m pyserini.eval.trec_eval -c -l 2 -m map dl19-passage dl19-contriever-top1000-trec
!python -m pyserini.eval.trec_eval -c -m ndcg_cut.10 dl19-passage dl19-contriever-top1000-trec
!python -m pyserini.eval.trec_eval -c -l 2 -m recall.1000 dl19-passage dl19-contriever-top1000-trec
```
Recorded baseline outputs in chunk stdout are `map 0.2399`, `ndcg_cut_10 0.4454`, `recall_1000 0.7459` (`hyde-dl19.ipynb:486`, `hyde-dl19.ipynb:496`, `hyde-dl19.ipynb:506`).
HyDE-run helper with exact parameter names, verbatim signature and call (`hyde-dl19.ipynb:526-547`):
```python
def call_codex_read_api(prompt: str):
    # ...
    result = openai.Completion.create(
        engine='text-davinci-003',
        prompt=prompt,
        api_key=os.getenv()['OPENAI'],
        max_tokens=512,
        temperature=0.7,
        top_p=1,
        n=8,
        stop=['\n\n\n'],
        logprobs=1
    )
    return parse_api_result(result)
```
| `openai.Completion.create` arg | Value in notebook (`hyde-dl19.ipynb:535-544`) |
|---|---|
| `engine` | `'text-davinci-003'` |
| `max_tokens` | `512` |
| `temperature` | `0.7` |
| `top_p` | `1` |
| `n` | `8` |
| `stop` | `['\n\n\n']` |
| `logprobs` | `1` |
The chunk contains the `## Run HyDE` markdown header (`hyde-dl19.ipynb:554`) but truncates inside its first long stdout at chunk line 579 (`03-top-level-files.md:579`, `hyde-dl19.ipynb:579`); remaining HyDE-run cells, if any, are not described here.
**Covers:** `.gitignore`, `hyde-demo.ipynb`, `hyde-dl19.ipynb`
