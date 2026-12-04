# Eval Driven Development: What it is, how to do it right, and real examples to learn from | DeepEval - The LLM Evaluation Framework

**Article:** [Eval Driven Development: What it is, how to do it right, and real examples to learn from](https://deepeval.com/blog/eval-driven-development) — DeepEval

## Human Readable TL;DR

Building computer helpers that answer questions is hard because it is not always clear when an answer is good enough. This guide recommends deciding what good means first, then gathering about one hundred real examples to check progress against. You keep improving the helper until it handles those examples well, instead of building first and checking quality later. A small set of carefully picked examples works better than thousands of automatically made ones. The same basic approach works for chat helpers and for helpers that answer using documents they look up.

## TL;DR

Eval Driven Development (EDD) is a top-down workflow for building language model apps and agents where evals come first: curate around 100 goldens with expected outputs, define 3–5 metrics that correlate with real performance, and iterate until all metrics pass. It borrows the spirit of test-driven development but deliberately rejects high-volume testing, because evals are expensive, slow, and subjective compared to free, instant, objective software tests. Success criteria are product-specific and a source of competitive advantage, so teams must find them through human review of outputs and metric alignment rather than copying a standard list. The workflow is supported by two harness dimensions covering security and functionality concerns with component-level unit tests and end-to-end regression tests, and it is demonstrated with concrete DeepEval implementations for AI agents across many frameworks and for RAG pipelines scored against retrieved context.

---

## Problem & Motivation

The default way teams build AI apps is bottom-up: wire up an agent or pipeline first and only later ask whether it is any good. That order makes quality an afterthought and leaves teams optimizing for vanity measures or chasing full coverage without knowing what actually matters to users. EDD is proposed as the opposite order, where the team first defines the standards that separate a good app from a great one and then builds toward them, using evals as those standards. The motivation is practical as well as methodological, because every eval run costs money and time while depending on model-based judgment, so teams cannot afford to test everything and must focus effort on the small set of checks that truly reflect product success.

## Main Original Ideas

1. **Top-down EDD loop:** EDD is defined as a three-step cycle of curating a dataset of around 100 goldens ideally with expected outputs, defining about three to five metrics that correlate well with how the agent performs in practice, and iterating until all metrics pass on the test cases. For agents this extends naturally into component-level evaluation of sub-agents alongside end-to-end checks.

2. **EDD is not TDD:** the article makes the differences explicit in quantity, cost, speed, and nature, arguing that copying test-driven habits one-to-one leads to bottlenecks, high API costs, and frustration. Where traditional testing favors as many free, instant, objective tests as possible, EDD favors a small number of expensive, slow, subjective evals focused on what actually matters.

3. **Small curated datasets beat volume:** the recommended rule from enterprise experience is to start with 100 goldens and scale to at most 500, avoiding mass auto-generation that turns the dataset into meaningless low-quality filler. This is supported by the LIMA finding that 1,000 carefully curated examples can align a large model to strong performance, showing that the same less-is-more principle applies to eval data.

4. **Success definitions as moat:** the questions teams most often ask about which metrics others use or which metrics fit a given use case are treated as unanswerable from outside, because no one outside the team knows what good looks like for its users. That product-specific understanding of success is framed as good news rather than a limitation, since insight into users that competitors cannot easily copy is where lasting advantage comes from.

5. **Two-dimensional harness design:** test setup is organized first by concern type, with security issues such as prompt injection, toxicity, PII leakage, and jailbreaks treated as non-negotiable alongside functionality issues such as task completion, tool-calling accuracy, and factual correctness, and second by harness type, with unit tests for individual components such as retrieval precision and recall or tool selection separated from regression tests run end-to-end on goldens after prompts, models, or architecture change.

6. **Framework-agnostic agent pattern:** the agent example shows an identical three-part implementation everywhere, where an EvaluationDataset of goldens is loaded, the agent is instrumented with a framework-specific call, and each golden is run end-to-end through pytest parametrization with assert_test and TaskCompletionMetric. Only the instrumentation differs, from wrapping a manual function with observe and update_current_trace to using CallbackHandler, drop-in instrumented clients, instrument helpers, or tracing processors for LangChain, LangGraph, OpenAI, Anthropic, Pydantic AI, AgentCore, Strands, LlamaIndex, Google ADK, CrewAI, and OpenAI Agents, all executed with a single deepeval test run command.

7. **RAG scoring against retrieved context:** the RAG example keeps the same three steps but changes the scoring so the generated answer is judged against the chunks it retrieved using AnswerRelevancyMetric and FaithfulnessMetric. The key mechanism is capturing retrieval_context at evaluation time inside the observed pipeline, so that after retrieve produces chunks and generate produces the answer, the trace records input, output, and retrieval_context for the metrics to check against.

## Key Findings

A small high-quality set of around 100 goldens is far more effective than thousands of low-quality auto-generated cases, and scaling beyond about 500 risks degrading the signal. TaskCompletionMetric is broadly useful as a default across many agent applications, while the criteria that truly move results must come from the team's own understanding of users, including custom G-Eval criteria and, where good can be written as explicit bounded questions, a JevEval path with calibrated probabilities and fixed scoring math. Human alignment remains central, with the recommended method being to divide annotation of around 100 outputs across the team and then select the metric combination with the highest agreement with those human judgments. Component tests and end-to-end regression tests are complementary rather than exclusive, and the same load, instrument, and evaluate structure ports across agent frameworks and RAG pipelines with only small changes to instrumentation and metric choice.

## Suggestions & Future Directions

Teams should begin with about 100 carefully chosen goldens with expected outputs, grow only toward 500 when needed, and resist auto-generating large volumes of filler. They should define a small set of three to five metrics tied to observed user success, validate that combination against human annotations, and treat security evals as mandatory before judging functionality. They should maintain both component-level unit tests for steps like retrieval and tool use and regression suites rerun after every prompt, model, or architecture change, following the full walkthroughs in the agent and RAG evaluation quickstarts.

## Authors & Institutions

The wiki sources do not name individual authors; the article is presented as DeepEval editorial content from the DeepEval team.
