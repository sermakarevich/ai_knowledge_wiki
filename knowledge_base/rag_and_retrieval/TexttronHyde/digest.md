> [[index|Wiki]] | [[summary|Summary]]

# texttron/hyde — Digest

## 1. [[wiki/01-overview|Overview]]

**In one sentence:** HyDE is a zero-shot dense-retrieval approach that instructs GPT-3 to generate a fictional document and re-encodes it with the unsupervised Contriever retriever to search in embedding space (01-overview.md:11).

## Key points

- The repo implements the paper [HyDE: Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496) (01-overview.md:9).
- HyDE zero-shot instructs GPT-3 to generate a fictional document and re-encodes it with unsupervised retriever Contriever to search in its embedding space (01-overview.md:11).
- HyDE significantly outperforms Contriever across tasks and languages (01-overview.md:12).
- HyDE does not require any human-labeled relevance judgement (01-overview.md:12).
- Dense retrieval and evaluation are conducted with `pyserini` (01-overview.md:20).
- The pipeline needs a prebuilt Contriever FAISS index and a GPT-3 API key, then runs via `hyde-dl19.ipynb` (TREC DL19 experiment) and `hyde-demo.ipynb` (example-query pipeline walkthrough) (01-overview.md:23-35).
- The repo's macro components are `src/` and `top-level-files/` (01-overview.md:39-40).

## 2. [[wiki/02-src|src]]

**In one sentence:** The `src/hyde` package implements HyDE retrieval as prompt → hypothetical-document generation → mean-pooled query+hypothesis embedding → dense search.

## Key points

- The package exposes only three imports from `src/hyde/__init__.py:1-3`: `OpenAIGenerator, CohereGenerator` from `generator`, `Promptor` from `promptor`, and `HyDE` from `hyde`.
- `Generator` is a minimal base class storing `model_name` and `api_key` with a stub `generate()` returning `""` (`src/hyde/generator.py:5-11`).
- `OpenAIGenerator.generate(prompt)` loops on `self.client.chat.completions.create()` with `messages=[{"role":"user","content": prompt}]` and retries/sleeps only when `wait_till_success=True` (`src/hyde/generator.py:45-67`).
- `OpenAIGenerator.parse_response(response)` sorts `response['choices']` by summed `token_logprobs` descending and returns only the texts in that order (`src/hyde/generator.py:29-36`).
- `CohereGenerator.generate(prompt)` calls `self.cohere.generate()` `self.n` times with `p`, `k=0`, and `stop`, returning a list of `response.generations[0].text` strings (`src/hyde/generator.py:70-114`).
- `Promptor.build_prompt(query)` dispatches on eight `task` strings (`web search`, `scifact`, `arguana`, `trec-covid`, `fiqa`, `dbpedia-entity`, `trec-news`, `mr-tydi`) and raises `ValueError('Task not supported')` otherwise (`src/hyde/promptor.py:46-64`).
- `HyDE.encode(query, hypothesis_documents)` encodes `[query] + hypothesis_documents` via `self.encoder.encode(c)`, averages with `np.mean(..., axis=0)`, and reshapes to `(1, dim)` (`src/hyde/hyde.py:19-27`).
- `HyDE.e2e_search(query, k=10)` chains `promptor.build_prompt` → `generator.generate` → `encode` → `searcher.search(hyde_vector, k=k)` in one call (`src/hyde/hyde.py:34-39`).

## 3. [[wiki/03-top-level-files|top-level-files]]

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

## The system in five moves

1. Start from a zero-shot premise: instruct GPT-3 to generate a fictional document for the query, with no human relevance labels required.
2. Select a task-specific prompt template via Promptor across eight supported tasks.
3. Generate hypothesis documents with OpenAI or Cohere generators, ranking or collecting multiple samples.
4. Re-encode query plus hypotheses with the Contriever encoder and mean-pool into a single HyDE vector.
5. Dense-retrieve nearest neighbours for the HyDE vector with a pyserini FaissSearcher over the prebuilt Contriever index, demonstrated in the demo walkthrough and scored on TREC DL19.
