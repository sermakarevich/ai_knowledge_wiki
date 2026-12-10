# Technical Analysis: texttron/hyde

**Repository:** https://github.com/texttron/hyde
**Version analyzed:** unknown
**Date:** 2026-10-17
**Wiki:** [[index]]

## 1. Overview

Zero-shot dense retrieval without relevance labels is the problem space: unsupervised retrievers such as Contriever underperform when the query embedding alone is a weak proxy for relevant passages, and supervised alternatives require human-labeled relevance judgments per task and language (01-overview.md:11-12).

The repo addresses it with HyDE (Hypothetical Document Embeddings), as defined in the paper [HyDE: Precise Zero-Shot Dense Retrieval without Relevance Labels](01-overview.md:9). The mechanism is stated verbatim (01-overview.md:11):

> **HyDE** zero-shot instructs GPT3 to generate a fictional document and re-encodes it with unsupervised retriever Contriever to search in its embedding space.

The claimed effect is that HyDE significantly outperforms Contriever across tasks and languages without human-labeled relevance judgments (01-overview.md:12). Retrieval and evaluation are conducted with `pyserini` (01-overview.md:20); execution requires a prebuilt Contriever FAISS index, a GPT-3 API key, and two notebooks: `hyde-dl19.ipynb` (TREC DL19 experiment) and `hyde-demo.ipynb` (example-query pipeline walkthrough) (01-overview.md:23-35). The primary user is a retrieval researcher reproducing the paper's zero-shot dense-retrieval experiment or adapting the prompt-generate-encode-search pattern to a new collection.

## 2. High-Level Architecture

```
Query (str)
  │
  ▼
Promptor ── task template (promptor.py) ──► Prompt (str)
  │
  ▼
Generator ── OpenAI / Cohere API ──► Hypothesis documents (list[str], n=8 default)
  │
  ▼
Encoder ── Contriever AutoQueryEncoder, mean pooling ──► HyDE vector (1, 768)
  │
  ▼
Searcher ── FaissSearcher over contriever_msmarco_index/ ──► Top-k hits (docids + scores)
  │
  ▼
Corpus ── LuceneSearcher msmarco-v1-passage ──► Passage contents (JSON)
```

Data-flow narrative:

1. The raw query is mapped to a task-specific instruction prompt by `Promptor.build_prompt` (`src/hyde/promptor.py:42-64`); only the `mr-tydi` branch also consumes a language argument.
2. The prompt is sent to a generative LLM (`OpenAIGenerator` or `CohereGenerator`, `src/hyde/generator.py:45-114`) returning N hypothetical documents (default `n=8`); OpenAI responses are re-ranked by summed token log-probabilities (`src/hyde/generator.py:29-36`).
3. The query plus all hypothesis documents are each encoded by the Contriever query encoder and arithmetically averaged into one HyDE vector via `HyDE.encode` (`src/hyde/hyde.py:19-27`), observed shape `(1, 768)` (`hyde-demo.ipynb:196-197`).
4. The HyDE vector is used as a dense query against a prebuilt Contriever FAISS index via `searcher.search(hyde_vector, k=k)` (`src/hyde/hyde.py:29-31`); the demo resolves returned docids to text through a separate Lucene corpus (`hyde-demo.ipynb:258-262`).
5. The `hyde-dl19.ipynb` notebook repeats this at collection scale for TREC DL19: baseline Contriever top-1000 run, `trec_eval` scoring (`map`, `ndcg_cut.10`, `recall.1000`), then a HyDE run section (`hyde-dl19.ipynb:454-463`, `hyde-dl19.ipynb:511-513`, `hyde-dl19.ipynb:554`).

Persistent state lives outside the Python package: the downloaded `contriever_msmarco_index/` FAISS directory (`hyde-demo.ipynb:62-67`, `hyde-dl19.ipynb:407-410`), the prebuilt `msmarco-v1-passage` Lucene index, the written TREC run file `dl19-contriever-top1000-trec` (`hyde-dl19.ipynb:454-463`), and Python artifact caches excluded by `.gitignore` (`.gitignore:1-2`). The `src/hyde` objects themselves hold no disk state; `HyDE` holds four in-memory references (`src/hyde/hyde.py:4-9`).

## 3. Hypothetical Document and HyDE Vector

The central concept is the hypothetical (fictional) document set and its mean-pooled embedding, the HyDE vector. Representation: a Python `list[str]` of N generated passages plus the original query string, collapsed by the encoder into a single `numpy` array of shape `(1, dim)` (dim 768 in the demo) (`src/hyde/hyde.py:19-27`; `hyde-demo.ipynb:196-197`).

Named kinds/types with file:line:

- `Generator` base class storing `model_name`, `api_key` with stub `generate()` returning `""` (`src/hyde/generator.py:5-11`).
- `OpenAIGenerator` chat-completion generator with logprob-ranked `parse_response` (`src/hyde/generator.py:15-67`).
- `CohereGenerator` generate-call generator returning `response.generations[0].text` per call, looped `n` times (`src/hyde/generator.py:70-114`).
- Eight prompt kinds dispatched by `Promptor.task`: `web search`, `scifact`, `arguana`, `trec-covid`, `fiqa`, `dbpedia-entity`, `trec-news`, `mr-tydi` (`src/hyde/promptor.py:42-64`); only `mr-tydi` is parameterized by `language`.
- `HyDE` four-dependency orchestrator (`promptor`, `generator`, `encoder`, `searcher`) (`src/hyde/hyde.py:4-9`).

Key queries over the abstraction are the five `HyDE` methods (`src/hyde/hyde.py:11-39`): `prompt(query)`, `generate(query)`, `encode(query, hypothesis_documents)`, `search(hyde_vector, k=10)`, `e2e_search(query, k=10)`. Verbatim core operation (`src/hyde/hyde.py:19-27`):

```
def encode(self, query, hypothesis_documents):
    all_emb_c = []
    for c in [query] + hypothesis_documents:
        c_emb = self.encoder.encode(c)
        all_emb_c.append(np.array(c_emb))
    all_emb_c = np.array(all_emb_c)
    avg_emb_c = np.mean(all_emb_c, axis=0)
    hyde_vector = avg_emb_c.reshape((1, len(avg_emb_c)))
    return hyde_vector
```

The query is always included in the mean with equal weight to each hypothesis document; there is no weighting, filtering, or truncation step.

## 4. LLM / External Service Integration

Providers: OpenAI (chat completions path in `src/hyde/generator.py:45-67`; legacy `openai.Completion.create` with `engine='text-davinci-003'` in `hyde-dl19.ipynb:526-547`) and Cohere (`self.cohere.generate()` in `src/hyde/generator.py:70-114`). The demo wires `OpenAIGenerator('text-davinci-003', KEY)` (`hyde-demo.ipynb:62-67`); the DL19 notebook uses `text-davinci-003` with `n=8`, `max_tokens=512`, `temperature=0.7`, `top_p=1`, `stop=['\n\n\n']`, `logprobs=1` (`hyde-dl19.ipynb:535-544`).

Required vs optional calls: the LLM `generate` call is required — without hypothesis documents `encode` degenerates to the query embedding alone. The encoder call (`AutoQueryEncoder` Contriever) and the FAISS `search` call are required. The Lucene `corpus.doc(...).raw()` lookup is optional (display only). Logprob-ranked reordering (`OpenAIGenerator.parse_response`, `src/hyde/generator.py:29-36`) is built in, not optional.

Env vars: the README setup uses verbatim `export OPENAI = <your key>` including spacing (01-overview.md:31-33); the DL19 notebook reads `os.getenv()['OPENAI']` (sic) as the API key argument (`hyde-dl19.ipynb:526-547`). The demo instead uses an in-notebook `KEY = '<api key>'` placeholder for either an OpenAI or Cohere key (`hyde-demo.ipynb:62-67`). No other credentials are documented. External data services: Dropbox-hosted `contriever_msmarco_index.tar.gz` and pyserini prebuilt `msmarco-v1-passage` (01-overview.md:23-27; `hyde-demo.ipynb:62-67`).

## 5. The HyDE Retrieval Pipeline

Step by step, each function with file:line:

1. `Promptor.__init__(self, task: str, language: str = 'en')` (`src/hyde/promptor.py:41-42`) — stores task selector and language (language used only by `mr-tydi`).
2. `Promptor.build_prompt(self, query: str)` (`src/hyde/promptor.py:42-64`) — eight-way `if/elif` returning the matching `WEB_SEARCH` / `SCIFACT` / `ARGUANA` / `TREC_COVID` / `FIQA` / `DBPEDIA_ENTITY` / `TREC_NEWS` / `MR_TYDI` template formatted with the query; raises `ValueError('Task not supported')` otherwise.
3. `HyDE.__init__(self, promptor, generator, encoder, searcher)` (`src/hyde/hyde.py:4-9`) — stores the four collaborators; no validation.
4. `HyDE.prompt(self, query)` (`src/hyde/hyde.py:11-12`) — returns `self.promptor.build_prompt(query)`.
5. `Generator.__init__(self, model_name, api_key)` (`src/hyde/generator.py:8-11`) / `OpenAIGenerator.__init__(...)` (`src/hyde/generator.py:15-42`) / `CohereGenerator.__init__(...)` (`src/hyde/generator.py:71-81`) — store sampling parameters (`n=8`, `max_tokens=512`, `temperature=0.7`, stop `['\n\n\n']`, retry flag).
6. `OpenAIGenerator.generate(self, prompt)` (`src/hyde/generator.py:45-67`) — loops on `self.client.chat.completions.create()` with single user message, `logprobs=1`; on exception sleeps 1s and retries only if `wait_till_success=True`, else re-raises; returns `parse_response` output. `CohereGenerator.generate(self, prompt)` (`src/hyde/generator.py:85-114`) — loops `self.n` times calling `self.cohere.generate()` with `p`, hard-coded `k=0`, stop; collects `parse_response` per call.
7. `OpenAIGenerator.parse_response(response)` (`src/hyde/generator.py:29-36`) / `CohereGenerator.parse_response(response)` (`src/hyde/generator.py:84-87`) — OpenAI: sort choices by summed `token_logprobs` descending, return texts; Cohere: return `response.generations[0].text`.
8. `HyDE.generate(self, query)` (`src/hyde/hyde.py:14-17`) — builds prompt then delegates to `self.generator.generate(prompt)`.
9. `HyDE.encode(self, query, hypothesis_documents)` (`src/hyde/hyde.py:19-27`) — encodes `[query] + hypothesis_documents`, `np.mean(axis=0)`, reshape `(1, dim)`.
10. `HyDE.search(self, hyde_vector, k=10)` (`src/hyde/hyde.py:29-31`) — delegates to `self.searcher.search(hyde_vector, k=k)`.
11. `HyDE.e2e_search(self, query, k=10)` (`src/hyde/hyde.py:34-39`) — chains prompt → generate → encode → search in one call.
12. Demo/notebook driver cells (`hyde-demo.ipynb:103`, `hyde-demo.ipynb:131-132`, `hyde-demo.ipynb:173-176`, `hyde-demo.ipynb:202`, `hyde-demo.ipynb:258-262`) — step one example query (`'how long does it take to remove wisdom tooth'`) through `prompt` / `generate` / `encode` / `search` plus docid-to-text resolution via `json.loads(corpus.doc(hit.docid).raw())['contents']`.
13. DL19 eval driver (`hyde-dl19.ipynb:427-463`, `hyde-dl19.ipynb:511-513`) — `get_topics('dl19-passage')` / `get_qrels('dl19-passage')`, per-topic `searcher.search(query, k=1000)` TREC run write, `trec_eval` scoring (`map 0.2399`, `ndcg_cut_10 0.4454`, `recall_1000 0.7459` recorded for the Contriever baseline).

## 6. Key Files

| File | Lines | What It Does |
|---|---|---|
| `README` (overview chunk) | 01-overview.md:7-40 | States HyDE mechanism, paper link, pyserini/index/key/notebook run steps |
| `approach.png` | 01-overview.md:14 (ref) | Approach diagram referenced by README; no further detail in chunk |
| `src/hyde/__init__.py` | 1-3 | Re-exports `OpenAIGenerator, CohereGenerator, Promptor, HyDE`; no logic |
| `src/hyde/generator.py` | 5-11 | `Generator` base class; stores `model_name`/`api_key`, stub `generate` |
| `src/hyde/generator.py` | 15-67 | `OpenAIGenerator`: client init, chat-completion loop, logprob ranking |
| `src/hyde/generator.py` | 70-114 | `CohereGenerator`: `n`-looped `cohere.generate` calls, first-generation extraction |
| `src/hyde/promptor.py` | 1-64 | Eight task templates plus `Promptor.build_prompt` dispatcher |
| `src/hyde/hyde.py` | 4-39 | `HyDE` orchestrator: prompt, generate, mean-pooled encode, search, e2e_search |
| `hyde-demo.ipynb` | 23-28, 47-85 | Pipeline definition, imports, `Promptor`/`Generator`/`Encoder`/`Searcher` wiring |
| `hyde-demo.ipynb` | 103-262 | Stepped example query: prompt, generate, encode `(1, 768)`, search, text resolution |
| `hyde-dl19.ipynb` | 299-463 | Contriever FAISS setup, topics/qrels load, top-1000 TREC run writer |
| `hyde-dl19.ipynb` | 511-579 | `trec_eval` scoring cells and start of `## Run HyDE` section (truncated) |
| `contriever_msmarco_index/` | external artifact | Prebuilt Contriever FAISS index (Dropbox tarball, `tar -xvf`) |
| `.gitignore` | 1-2 | Excludes `__pycache__/` and `*.egg-info/` only |

## 7. Dependencies

| Package | Version constraint | Purpose |
|---|---|---|
| `pyserini` | unknown (install per linked guide; no constraint string in wiki) | Dense retrieval (`FaissSearcher`), corpus lookup (`LuceneSearcher`), query encoding (`AutoQueryEncoder`), topics/qrels, `trec_eval` |
| `openai` | unknown (no constraint string in wiki) | `OpenAIGenerator` chat/completion calls; DL19 `openai.Completion.create` helper |
| `cohere` | unknown (no constraint string in wiki) | `CohereGenerator.cohere.generate` calls |
| `numpy` | unknown (no constraint string in wiki) | Mean pooling and reshape in `HyDE.encode` |
| `facebook/contriever` encoder weights | unknown (referenced as `encoder_dir` string) | Query/hypothesis encoding via `AutoQueryEncoder` with `pooling='mean'` |
| `tqdm` | unknown (no constraint string in wiki) | Progress loop in DL19 run writer |
| `jupyter` / notebook runtime | unknown (implicit; no constraint string in wiki) | Executes `hyde-demo.ipynb` and `hyde-dl19.ipynb`, the only entry points |

No requirements file, lockfile, or version pin is evidenced in the wiki pages; all constraint strings are therefore reported as unknown.

## 8. CLI / Usage Surface

There is no CLI. Entry points are the two notebooks plus direct Python imports.

| Entry point | Invocation | Purpose |
|---|---|---|
| `hyde-demo.ipynb` | Open and run cells top to bottom | Single-query HyDE walkthrough (prompt → generate → encode → search) |
| `hyde-dl19.ipynb` | Open and run cells top to bottom | DL19 Contriever baseline + HyDE eval with `trec_eval` |
| `from hyde import Promptor, OpenAIGenerator, CohereGenerator, HyDE` | Python import (`hyde-demo.ipynb:47-52`, `src/hyde/__init__.py:1-3`) | Programmatic pipeline construction |

| Env var | Where read | Meaning |
|---|---|---|
| `OPENAI` (verbatim `export OPENAI = <your key>`) | Shell setup (01-overview.md:31-33) | GPT-3 API key (note nonstandard spaced form as documented) |
| `os.getenv()['OPENAI']` (sic) | `hyde-dl19.ipynb:526-547` | Key argument passed as `api_key=` to `openai.Completion.create` |
| `KEY = '<api key>'` | `hyde-demo.ipynb:62-67` | In-notebook OpenAI-or-Cohere key placeholder |

| Config | Values evidenced | Notes |
|---|---|---|
| `Promptor(task, language='en')` | 8 task strings; `mr-tydi` additionally uses `language` | Unsupported task raises `ValueError` (`src/hyde/promptor.py:42-64`) |
| `OpenAIGenerator(model_name, api_key, base_url=None, n=8, max_tokens=512, temperature=0.7, top_p=1, frequency_penalty=0.0, presence_penalty=0.0, stop=['\n\n\n'], wait_till_success=False)` | Demo: `('text-davinci-003', KEY)` | `base_url` enables alternate endpoints; `wait_till_success` toggles retry (`src/hyde/generator.py:15-67`) |
| `CohereGenerator(model_name, api_key, n=8, max_tokens=512, temperature=0.7, p=1, ...)` | Same sampling defaults; `k=0` fixed | `p` replaces `top_p` (`src/hyde/generator.py:71-114`) |
| `AutoQueryEncoder(encoder_dir='facebook/contriever', pooling='mean')` | Fixed in both notebooks | Contriever query encoder (`hyde-demo.ipynb:62-67`; `hyde-dl19.ipynb:407-410`) |
| `FaissSearcher('contriever_msmarco_index/', encoder)` | Local index path | Dense search backend |
| `LuceneSearcher.from_prebuilt_index('msmarco-v1-passage')` | Prebuilt corpus | Docid-to-text resolution only |

## 9. Extensibility Points

- New retrieval task: edit `src/hyde/promptor.py:1-64` — add a module-level template constant and an `elif self.task == ...` branch in `Promptor.build_prompt`; multilingual tasks should follow the `MR_TYDI` pattern that consumes `self.language`.
- New LLM provider: subclass or mirror `Generator` in `src/hyde/generator.py:5-11` — implement `__init__` storing `model_name`/`api_key`/sampling params and `generate(prompt) -> list[str]` plus a `parse_response` helper; export it from `src/hyde/__init__.py:1-3`.
- Alternate generation policy: modify `OpenAIGenerator.generate` retry block (`src/hyde/generator.py:62-66`) or `parse_response` ranking (`src/hyde/generator.py:29-36`); e.g. replace logprob sorting with filtering or deduplication.
- Alternate embedding fusion: modify `HyDE.encode` (`src/hyde/hyde.py:19-27`) — currently unweighted mean of query plus hypotheses; weighted pooling, hypothesis-only, or max-pooling variants go here.
- Alternate retriever: swap the `searcher` argument to `HyDE.__init__` (`src/hyde/hyde.py:4-9`) — any object with `.search(vector, k=k)` works; notebook wiring to change is `FaissSearcher(...)` in `hyde-demo.ipynb:62-67` / `hyde-dl19.ipynb:407-410`.
- New evaluation: copy the `hyde-dl19.ipynb:454-513` block — topics/qrels load, TREC run write, `trec_eval` invocations — with a different `get_topics`/`get_qrels` collection key.

## 10. Limitations and Gotchas

- **Truncated notebooks bound what is verified.** `hyde-demo.ipynb` cuts after the end-to-end-search cell opener and `hyde-dl19.ipynb` cuts mid-HyDE-run stdout (`hyde-demo.ipynb:283-284`, `hyde-dl19.ipynb:579`); HyDE-side DL19 numbers are not evidenced in the wiki.
- **API surface is stale relative to current providers.** The DL19 helper calls legacy `openai.Completion.create(engine='text-davinci-003', ...)` (`hyde-dl19.ipynb:535-544`) while `src/hyde/generator.py:45-67` uses `chat.completions.create` with `max_completion_tokens` and `logprobs=1` (commented as incompatible with some models); `text-davinci-003`-era code and logprob sorting may not transfer to current chat models.
- **Setup instructions contain likely-broken shell.** The key export is documented verbatim as `export OPENAI = <your key>` (01-overview.md:31-33), which is invalid shell (spaces around `=`), and the notebook reads `os.getenv()['OPENAI']` (`hyde-dl19.ipynb:526-547`), which is a `TypeError` (`os.getenv` takes no arguments this way and returns `str`, not a mapping) — both require correction before running.
- **No filtering between generation and retrieval.** Every generated hypothesis is encoded with equal weight alongside the query (`src/hyde/hyde.py:19-27`); hallucinated or off-topic hypotheses directly shift the HyDE vector, and `CohereGenerator` keeps only the first generation per call while looping `n` times (`src/hyde/generator.py:85-114`), which is cost-inefficient.
- **Hard-coded task closed set.** Only the eight `Promptor` task strings are accepted; anything else raises `ValueError('Task not supported')` (`src/hyde/promptor.py:42-64`), and all tasks except `mr-tydi` ignore `language`, limiting non-English reuse.
- **Heavyweight external state with minimal ignore hygiene.** The FAISS index tarball, prebuilt Lucene index, and run files live alongside the repo while `.gitignore` covers only `__pycache__/` and `*.egg-info/` (`.gitignore:1-2`); large index and run artifacts are easy to dirty the tree.

## 11. How It Compares to Alternatives

- **Contriever (unsupervised dense retriever):** the repo's own baseline and encoder (`facebook/contriever`, `contriever_msmarco_index/`); HyDE is a wrapper that averages Contriever embeddings of generated pseudo-documents with the query embedding rather than a standalone retriever, trading one encoder call for N+1 encoder calls plus LLM cost (01-overview.md:11-12; `src/hyde/hyde.py:19-27`).
- **Pyserini BM25 / Lucene lexical search (`msmarco-v1-passage`):** present in the repo only as the corpus text resolver (`hyde-demo.ipynb:62-67`); a pure BM25 baseline needs no LLM or FAISS index and is deterministic, while HyDE adds generative variance and API dependence for the reported zero-shot gains.
- **DPR / supervised dense retrievers:** require labeled query-passage pairs for training; HyDE's stated advantage is needing no human-labeled relevance judgments (01-overview.md:12), at the cost of per-query LLM inference that supervised bi-encoders avoid at serving time.
- **Query2doc / query-expansion hybrids:** same family (LLM-generated pseudo-documents appended to the query for lexical or dense search) but typically concatenate text rather than mean-pool embeddings; HyDE's distinguishing choice is embedding-space averaging including the original query (`src/hyde/hyde.py:19-27`) with logprob-ranked generation ordering (`src/hyde/generator.py:29-36`).

Positioning: use this repo when reproducing the paper's zero-shot Contriever-plus-LLM result or when no relevance labels exist; prefer supervised bi-encoders or BM25 when labels, determinism, or per-query cost dominate.

## Appendix: Selected Code Snippets

1. Mean-pooled HyDE encoding (`src/hyde/hyde.py:19-27`):

```
def encode(self, query, hypothesis_documents):
    all_emb_c = []
    for c in [query] + hypothesis_documents:
        c_emb = self.encoder.encode(c)
        all_emb_c.append(np.array(c_emb))
    all_emb_c = np.array(all_emb_c)
    avg_emb_c = np.mean(all_emb_c, axis=0)
    hyde_vector = avg_emb_c.reshape((1, len(avg_emb_c)))
    return hyde_vector
```

2. Logprob-ranked OpenAI response parsing (`src/hyde/generator.py:29-36`):

```
def parse_response(response):
    to_return = []
    for _, g in enumerate(response['choices']):
        text = g['text']
        logprob = sum(g['logprobs']['token_logprobs'])
        to_return.append((text, logprob))
    texts = [r[0] for r in sorted(to_return, key=lambda tup: tup[1], reverse=True)]
    return texts
```

3. Task dispatcher (`src/hyde/promptor.py:41-64`):

```
class Promptor:
    def __init__(self, task: str, language: str = 'en'):
        self.task = task
        self.language = language

    def build_prompt(self, query: str):
        if self.task == 'web search':
            return WEB_SEARCH.format(query)
        elif self.task == 'scifact':
            return SCIFACT.format(query)
        elif self.task == 'arguana':
            return ARGUANA.format(query)
        elif self.task == 'trec-covid':
            return TREC_COVID.format(query)
        elif self.task == 'fiqa':
            return FIQA.format(query)
        elif self.task == 'dbpedia-entity':
            return DBPEDIA_ENTITY.format(query)
        elif self.task == 'trec-news':
            return TREC_NEWS.format(query)
        elif self.task == 'mr-tydi':
            return MR_TYDI.format(self.language, query)
        else:
            raise ValueError('Task not supported')
```

4. Demo wiring and stepped calls (`hyde-demo.ipynb:62-67`, `hyde-demo.ipynb:85`):

```python
KEY = '<api key>' # replace with your API key, it can be OpenAI api key or Cohere api key
promptor = Promptor('web search')
generator = OpenAIGenerator('text-davinci-003', KEY)
encoder = AutoQueryEncoder(encoder_dir='facebook/contriever', pooling='mean')
searcher = FaissSearcher('contriever_msmarco_index/', encoder)
corpus = LuceneSearcher.from_prebuilt_index('msmarco-v1-passage')
```

```python
hyde = HyDE(promptor, generator, encoder, searcher)
```
