> [[index|Wiki]] | [[summary|Summary]]
# Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework — Digest

## 1. [[wiki/01-eval-driven-development-overview|Eval Driven Development: What It Is and How To Do It Right]]
**In one sentence:** Eval driven development is the top-down practice of building LLM apps around evals first — curate ~100 goldens, define 3–5 metrics correlated with real performance, and iterate until all metrics pass — done with small high-quality datasets rather than TDD-style volume because evals are expensive, slow, and subjective.
## Key points
- EDD is a 3-step loop: curate ~100 goldens (ideally with expected outputs), define ~3–5 correlated metrics, and iterate until all metrics pass on the test cases.
- EDD is the top-down alternative to default bottom-up building (wire up the agent first, check quality later): define the standards separating a good AI app from a great one, then build toward them.
- Treating EDD exactly like TDD causes bottlenecks, high API costs, and frustration, because evals are expensive LLM calls, slow (generation + evaluation), and subjective (LLM-as-a-judge, fuzzy matching) versus free, instantaneous, objective tests.
- Dataset rule from enterprise experience: start with 100 goldens and scale to 500 at most; auto-generating masses of cases turns the dataset into meaningless AI slop.
- Small curated sets beat volume: the LIMA paper shows just 1,000 carefully curated examples can align a 65B model to perform on par with GPT-4, and the same less-is-more principle applies to evals.
- Nobody outside your team can hand you the metric list — success ("good") is product-specific and a source of moat — though TaskCompletionMetric works almost everywhere and custom G-Eval criteria must come from your understanding of users.
- For bounded explicit questions about "good," JevEval is a custom-metric path where Jev answers each question with calibrated probabilities and DeepEval computes the score with fixed math.
- Harness choice has two dimensions: concern type (Security — prompt injection, toxicity, PII leakage, jailbreaks — is non-negotiable; Functionality — task completion, tool-calling accuracy, factual correctness/hallucination) and harness type (component unit tests vs. end-to-end regression tests on goldens).

## 2. [[wiki/02-ai-agents-example|Example 1: AI agents]]
**In one sentence:** EDD for AI agents means the same three steps — load a dataset of goldens, instrument the agent, and evaluate end-to-end with `assert_test` and `TaskCompletionMetric` — with only the instrumentation call differing per framework.
## Key points
- The pattern is identical across frameworks: build an `EvaluationDataset` with `Golden(input=...)` entries, run the agent, then call `assert_test(golden=golden, metrics=[TaskCompletionMetric()])`.
- Tests use `@pytest.mark.parametrize("golden", dataset.goldens)` so each golden runs end-to-end as its own test case.
- The example golden used in most frameworks is `Golden(input="What is pi rounded to 2 decimal places?")` with expected answer "3.14".
- Manual agents are instrumented by wrapping the top-level function with `@observe()` and setting trace fields via `update_current_trace(input=..., output=...)`.
- Framework integrations each need one specific call: `CallbackHandler()` for LangChain/LangGraph, drop-in `deepeval.openai` / `deepeval.anthropic` clients, `instrument_*()` helpers or settings objects for Pydantic AI, AgentCore, Strands, LlamaIndex, Google ADK, and CrewAI.
- The whole suite is run with a single command: `deepeval test run test_llm_app.py`.

## 3. [[wiki/03-rag-pipelines-example|Example 2: RAG pipelines]]
**In one sentence:** For RAG pipelines EDD follows the same three steps as agents but scores the generated answer against the chunks it retrieved using answer relevancy and faithfulness, capturing `retrieval_context` at evaluation time and running the suite with `deepeval test run test_rag.py`.
## Key points
- The same three EDD steps apply to RAG: load a dataset of goldens, instrument the pipeline, then evaluate end-to-end on each golden.
- The answer is scored against the chunks it retrieved, using RAG metrics `AnswerRelevancyMetric` and `FaithfulnessMetric`.
- `retrieval_context` must be captured at evaluation time via `update_current_trace`, because that is what metrics like faithfulness check the answer against.
- The instrumented pipeline is wrapped with `@observe()`: `retrieve(query)` produces chunks, `generate(query, chunks)` produces the answer, then the trace is updated with `input`, `output`, and `retrieval_context`.
- The chunk's dataset example is an `EvaluationDataset` with a `Golden(input="How do I reset my password?")`.
- Each test calls `rag_pipeline(golden.input)` and then `assert_test(golden=golden, metrics=[AnswerRelevancyMetric(), FaithfulnessMetric()])`, parametrized over `dataset.goldens`.
- The whole suite runs with the single command `deepeval test run test_rag.py`.

## The argument in five moves
1. EDD flips default bottom-up building into a top-down loop: curate ~100 goldens, define 3–5 correlated metrics, and iterate until all pass.
2. EDD must not be run like TDD, because evals are expensive, slow, and subjective — so small high-quality datasets (100, at most 500) beat mass auto-generated volume.
3. The metrics that matter cannot be copied from outsiders since product-specific "good" is the moat, though TaskCompletionMetric is a near-universal default alongside security checks and unit plus regression harnesses.
4. For AI agents this loop has one concrete form across every framework: dataset of goldens, one framework-specific instrumentation call, then end-to-end `assert_test` with `TaskCompletionMetric` run via `deepeval test run`.
5. For RAG pipelines the same loop applies with RAG-specific scoring: capture `retrieval_context` at evaluation time and judge the answer against its chunks with answer relevancy and faithfulness.
