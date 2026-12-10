---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework

### Q1. What is eval driven development and what are its three steps?
> [!tip]- Answer
> Eval driven development is the top-down practice of defining the standards that separate a good AI app from a great one before building toward them. The three steps are curating ~100 goldens with expected outputs, defining 3–5 metrics correlated with real performance, and iterating until all metrics pass. For agents the metrics can extend into component-level evaluation of sub-agents. See [[wiki/01-eval-driven-development-overview|Eval Driven Development: What It Is and How To Do It Right]].

### Q2. How does EDD differ from TDD, and why does treating EDD exactly like TDD fail?
> [!tip]- Answer
> EDD uses a small high-quality set of ~100 goldens while TDD wants as many tests as possible, because evals are expensive LLM calls and slow while unit tests are free and instant. Evals are also subjective (LLM-as-a-judge, fuzzy matching) versus objective pass/fail tests. Mapping TDD 1:1 onto EDD therefore causes bottlenecks, high API costs, and frustration instead of useful signal. See [[wiki/01-eval-driven-development-overview|Eval Driven Development: What It Is and How To Do It Right]].

### Q3. What is the dataset size rule in EDD and what evidence supports keeping datasets small?
> [!tip]- Answer
> Start with 100 goldens and scale to 500 at most, since auto-generating masses of cases turns the dataset into meaningless AI slop. The LIMA paper supports this: just 1,000 carefully curated examples aligned a 65B model to perform on par with GPT-4. The same less-is-more principle applies to evals, where a small curated set beats thousands of low-quality cases. See [[wiki/01-eval-driven-development-overview|Eval Driven Development: What It Is and How To Do It Right]].

### Q4. A team proposes auto-generating 5,000 test cases, copying a competitor's metric list, and running EDD exactly like TDD. What do you recommend and why?
> [!tip]- Answer
> Recommend against all three: keep ~100 hand-curated goldens (500 at most) because mass auto-generation produces AI slop, and define product-specific metrics since "good" is your moat that outsiders cannot hand you. Run EDD as a slow, expensive, subjective loop rather than TDD-style volume, using TaskCompletionMetric plus security and functionality harnesses as the starting point. This focuses spend on what correlates with real user success instead of vanity coverage. See [[wiki/01-eval-driven-development-overview|Eval Driven Development: What It Is and How To Do It Right]].

### Q5. How do you find the metrics that matter, and what are the two dimensions of eval harnesses?
> [!tip]- Answer
> Start with TaskCompletionMetric since it works almost everywhere, then derive custom G-Eval criteria (or JevEval bounded questions with calibrated probabilities) from your understanding of users, validating the mix by annotating ~100 outputs and picking the combination with the highest human alignment rate. Harness choice has a concern dimension (non-negotiable Security such as prompt injection, toxicity, PII leakage, jailbreaks versus Functionality such as task completion, tool-calling accuracy, hallucination) and a harness-type dimension (component unit tests versus end-to-end regression tests on goldens). The two harness types are not mutually exclusive. See [[wiki/01-eval-driven-development-overview|Eval Driven Development: What It Is and How To Do It Right]].

### Q6. What is the three-step EDD pattern for AI agents in DeepEval, and how is a manual agent instrumented?
> [!tip]- Answer
> Load a dataset of goldens, instrument the agent, and evaluate end-to-end with `assert_test`, parametrizing each golden via `@pytest.mark.parametrize("golden", dataset.goldens)` and running everything with `deepeval test run test_llm_app.py`. A manual agent is instrumented by wrapping its top-level function with `@observe()` and setting trace fields with `update_current_trace(input=..., output=...)`. The canonical example golden asks what pi is rounded to 2 decimal places with expected answer 3.14. See [[wiki/02-ai-agents-example|Example 1: AI agents]].

### Q7. How does RAG-pipeline EDD differ from agent EDD, and what does the `test_rag.py` walkthrough capture?
> [!tip]- Answer
> RAG follows the same three steps but scores the answer against the chunks it retrieved using `AnswerRelevancyMetric` and `FaithfulnessMetric` instead of `TaskCompletionMetric`. The key mechanism is capturing `retrieval_context` at evaluation time via `update_current_trace(input=query, output=answer, retrieval_context=chunks)`, since faithfulness checks the answer against those chunks. The walkthrough loads a golden such as "How do I reset my password?", wraps `retrieve` plus `generate` in an `@observe()` pipeline, evaluates each golden with `assert_test`, and runs via `deepeval test run test_rag.py`. See [[wiki/03-rag-pipelines-example|Example 2: RAG pipelines]].
