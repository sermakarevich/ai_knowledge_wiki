> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Example 2: RAG pipelines
**In one sentence:** For RAG pipelines EDD follows the same three steps as agents but scores the generated answer against the chunks it retrieved using answer relevancy and faithfulness, capturing `retrieval_context` at evaluation time and running the suite with `deepeval test run test_rag.py`.
## Key points
- The same three EDD steps apply to RAG: load a dataset of goldens, instrument the pipeline, then evaluate end-to-end on each golden.
- The answer is scored against the chunks it retrieved, using RAG metrics `AnswerRelevancyMetric` and `FaithfulnessMetric`.
- `retrieval_context` must be captured at evaluation time via `update_current_trace`, because that is what metrics like faithfulness check the answer against.
- The instrumented pipeline is wrapped with `@observe()`: `retrieve(query)` produces chunks, `generate(query, chunks)` produces the answer, then the trace is updated with `input`, `output`, and `retrieval_context`.
- The chunk's dataset example is an `EvaluationDataset` with a `Golden(input="How do I reset my password?")`.
- Each test calls `rag_pipeline(golden.input)` and then `assert_test(golden=golden, metrics=[AnswerRelevancyMetric(), FaithfulnessMetric()])`, parametrized over `dataset.goldens`.
- The whole suite runs with the single command `deepeval test run test_rag.py`.
---
## Same three steps, different scoring
> "For RAG, the same three steps apply, except you score the answer against the chunks it retrieved using RAG metrics like answer relevancy and faithfulness."

**Covers:** Example 2: RAG pipelines — scoring rule

## Capture retrieval_context at evaluation time
> "The key is capturing the retrieval_context at evaluation time, since that's what metrics like faithfulness check the answer against"

Mechanism in the chunk: inside the `@observe()`-wrapped `rag_pipeline`, after `chunks = retrieve(query)` and `answer = generate(query, chunks)`, the code calls:

```python
update_current_trace(input=query, output=answer, retrieval_context=chunks)
```

**Covers:** Example 2: RAG pipelines — grounding mechanism

## test_rag.py walkthrough
The chunk's `test_rag.py` has three numbered parts:

1. Load dataset of goldens:
```python
dataset = EvaluationDataset(goldens=[Golden(input="How do I reset my password?")])
```
2. Instrument the RAG pipeline:
```python
@observe()
def rag_pipeline(query: str) -> str:
    chunks = retrieve(query)            # your retrieval logic
    answer = generate(query, chunks)    # your LLM call
    update_current_trace(input=query, output=answer, retrieval_context=chunks)
    return answer
```
3. Evaluate end-to-end on each golden:
```python
@pytest.mark.parametrize("golden", dataset.goldens)
def test_rag(golden: Golden):
    rag_pipeline(golden.input)
    assert_test(golden=golden, metrics=[AnswerRelevancyMetric(), FaithfulnessMetric()])
```

Relevant imports shown in the chunk: `pytest`, `assert_test` from `deepeval`, `EvaluationDataset, Golden` from `deepeval.dataset`, `observe, update_current_trace` from `deepeval.tracing`, `AnswerRelevancyMetric, FaithfulnessMetric` from `deepeval.metrics`.

**Covers:** Example 2: RAG pipelines — test_rag.py

## Run command
> "Then run the whole suite with a single command:"

```
deepeval test run test_rag.py
```

> "That's it. You can get started with the full walkthrough in the RAG evaluation quickstart."

**Covers:** Example 2: RAG pipelines — run step

**Covers:** Covers the article's Example 2 applying EDD to RAG pipelines.
