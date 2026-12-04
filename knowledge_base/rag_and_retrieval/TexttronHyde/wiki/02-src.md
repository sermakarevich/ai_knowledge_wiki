[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# src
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
---
## Package exports
Re-exports the public surface; no logic:
```
from .generator import OpenAIGenerator, CohereGenerator
from .promptor import Promptor
from .hyde import HyDE
```
Cited at `src/hyde/__init__.py:1-3`.

## generator.py — hypothetical-document generators
Defines `Generator`, `OpenAIGenerator`, and `CohereGenerator` (`src/hyde/generator.py:5-114`).

Base class:
```
class Generator:
    def __init__(self, model_name, api_key):
        self.model_name = model_name
        self.api_key = api_key

    def generate(self):
        return ""
```

`OpenAIGenerator` constructor signature (verbatim, `src/hyde/generator.py:15`):
```
def __init__(self, model_name, api_key, base_url=None, n=8, max_tokens=512, temperature=0.7, top_p=1, frequency_penalty=0.0, presence_penalty=0.0, stop=['\n\n\n'], wait_till_success=False):
```

| Parameter | Default | Use |
|---|---|---|
| `model_name` | (required) | Passed as `model=` to `chat.completions.create` (`src/hyde/generator.py:51`) |
| `api_key` | (required) | Passed to `openai.OpenAI(api_key=...)` in `_client_init` (`src/hyde/generator.py:39-42`) |
| `base_url` | `None` | Passed as `base_url=` to `openai.OpenAI`, assigned after `_client_init` (`src/hyde/generator.py:26-42`) |
| `n` | `8` | Passed as `n=`; inline comment notes `some models only support n=1` (`src/hyde/generator.py:57`) |
| `max_tokens` | `512` | Passed as `max_completion_tokens=` (`src/hyde/generator.py:52`) |
| `temperature` | `0.7` | Passed as `temperature=` (`src/hyde/generator.py:53`) |
| `top_p` | `1` | Passed as `top_p=` (`src/hyde/generator.py:56`) |
| `frequency_penalty` | `0.0` | Passed through (`src/hyde/generator.py:54`) |
| `presence_penalty` | `0.0` | Passed through (`src/hyde/generator.py:55`) |
| `stop` | `['\n\n\n']` | Passed as `stop=` (`src/hyde/generator.py:58`) |
| `wait_till_success` | `False` | On exception: `time.sleep(1)` and retry if true, else `raise e` (`src/hyde/generator.py:62-66`) |

Fixed request extras: `logprobs=1` with comment `some models are not compatible with this setting` (`src/hyde/generator.py:59`).

Logprob ranking (verbatim, `src/hyde/generator.py:29-36`):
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

`CohereGenerator` constructor signature (verbatim, `src/hyde/generator.py:71`):
```
def __init__(self, model_name, api_key, n=8, max_tokens=512, temperature=0.7, p=1, frequency_penalty=0.0, presence_penalty=0.0, stop=['\n\n\n'], wait_till_success=False):
```

| Parameter | Default | Note vs OpenAI variant |
|---|---|---|
| `p` | `1` | Passed as `p=` instead of `top_p` (`src/hyde/generator.py:102`) |
| `k` | (fixed `0`) | Hard-coded `k=0` in every `cohere.generate` call (`src/hyde/generator.py:103`) |
| others | same defaults | Same `n=8`, `max_tokens=512`, `temperature=0.7`, penalties `0.0`, `stop`, `wait_till_success` retry loop (`src/hyde/generator.py:71-112`) |

Cohere response handling returns only the first generation per call and loops `n` times to build the list (`src/hyde/generator.py:85-114`):
```
@staticmethod
def parse_response(response):
    text = response.generations[0].text
    return text
```

## hyde.py — orchestration and mean-pooled encoding
Holds the four-dependency orchestrator (`src/hyde/hyde.py:4-39`):
```
class HyDE:
    def __init__(self, promptor, generator, encoder, searcher):
        self.promptor = promptor
        self.generator = generator
        self.encoder = encoder
        self.searcher = searcher
```

| Method | Signature | Behavior |
|---|---|---|
| `prompt` | `prompt(self, query)` | Returns `self.promptor.build_prompt(query)` (`src/hyde/hyde.py:11-12`) |
| `generate` | `generate(self, query)` | Builds prompt, then `self.generator.generate(prompt)` → hypothesis documents (`src/hyde/hyde.py:14-17`) |
| `encode` | `encode(self, query, hypothesis_documents)` | Encodes `[query] + hypothesis_documents`, `np.mean(axis=0)`, reshape `(1, dim)` (`src/hyde/hyde.py:19-27`) |
| `search` | `search(self, hyde_vector, k=10)` | Delegates to `self.searcher.search(hyde_vector, k=k)` (`src/hyde/hyde.py:29-31`) |
| `e2e_search` | `e2e_search(self, query, k=10)` | Full chain: prompt → generate → encode → search (`src/hyde/hyde.py:34-39`) |

Encoding body (verbatim, `src/hyde/hyde.py:19-27`):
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

## promptor.py — task-specific prompt templates
Eight module-level templates plus a `task`/`language` dispatcher (`src/hyde/promptor.py:1-64`).

| Constant | Template text (verbatim) |
|---|---|
| `WEB_SEARCH` (`src/hyde/promptor.py:1-3`) | `Please write a passage to answer the question.\nQuestion: {}\nPassage:` |
| `SCIFACT` (`src/hyde/promptor.py:6-8`) | `Please write a scientific paper passage to support/refute the claim.\nClaim: {}\nPassage:` |
| `ARGUANA` (`src/hyde/promptor.py:11-13`) | `Please write a counter argument for the passage.\nPassage: {}\nCounter Argument:` |
| `TREC_COVID` (`src/hyde/promptor.py:16-18`) | `Please write a scientific paper passage to answer the question.\nQuestion: {}\nPassage:` |
| `FIQA` (`src/hyde/promptor.py:21-23`) | `Please write a financial article passage to answer the question.\nQuestion: {}\nPassage:` |
| `DBPEDIA_ENTITY` (`src/hyde/promptor.py:26-28`) | `Please write a passage to answer the question.\nQuestion: {}\nPassage:` |
| `TREC_NEWS` (`src/hyde/promptor.py:31-33`) | `Please write a news passage about the topic.\nTopic: {}\nPassage:` |
| `MR_TYDI` (`src/hyde/promptor.py:36-38`) | `Please write a passage in {} to answer the question in detail.\nQuestion: {}\nPassage:` |

Dispatcher (verbatim, `src/hyde/promptor.py:41-64`):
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
Only `mr-tydi` uses `self.language`; all others format with `query` alone.

**Covers:** `src/hyde/__init__.py`, `src/hyde/generator.py`, `src/hyde/hyde.py`, `src/hyde/promptor.py`
