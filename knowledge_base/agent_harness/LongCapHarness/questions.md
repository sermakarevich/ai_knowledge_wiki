---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: LongCapHarness: Capability-Guided Auto-Harnessing for Long-Context Reasoning

### Q1. What does LongCapHarness replace, and what does it do instead?

> [!tip]- Answer
> It replaces the data-synthesis plus LLM post-training pipeline with harnessing of the model's underlying long-context reasoning capabilities. A harnessing agent recursively revises primitive implementations, capability state, and control logic on a development set, with no data synthesis or post-training. Applied to Llama3-8B and transferred to Qwen2.5-3B, it beats NExtLong, PolicyLong, and EntropyLong on HELMET and RULER at under half their development cost. See [[wiki/01-framework-overview|LongCapHarness: Framework Overview]].

### Q2. Why does a monolithic end-to-end call fail at long-context reasoning?

> [!tip]- Answer
> Solving a long-context task requires identifying task structure, localizing relevant evidence, selectively retaining intermediate results, and integrating them into a globally consistent answer. In a single end-to-end call these operations and their dependencies stay implicit, so the model cannot coordinate them while processing the full input at once. Capability decomposition fixes this by breaking the task into operations with defined inputs and outputs. See [[wiki/02-motivation-problem-framing|Motivation and Problem Framing]].

### Q3. How does the harness decouple total input length from any single call's context budget?

> [!tip]- Answer
> The harness preserves shared state across operations and supplies each model call only with the context it needs for its operation. A harnessing agent builds reusable capability harnesses from the development set by identifying the capability, decomposing it into primitives, and revising against the reference answer. The final harness is frozen into a library, and at test time an execution LLM selects and runs the appropriate harness. See [[wiki/02-motivation-problem-framing|Motivation and Problem Framing]].

### Q4. How does LongCapHarness differ from ADAS, AFlow, and AutoHarness?

> [!tip]- Answer
> ADAS searches over code-defined agents using past designs and evaluations, AFlow optimizes workflows through Monte Carlo Tree Search and execution feedback, and AutoHarness synthesizes harnesses and policies from game-environment feedback. LongCapHarness adds explicit capability contracts to guide the construction and refinement of representations, operators, and model calls for long-context reasoning. Like them it searches external execution logic, but it needs neither data synthesis nor LLM post-training. See [[wiki/03-related-work|Related Work — Design Improves Model-Based Systems by Searching]].

### Q5. What three components does the RSI loop revise, and how do they fit together?

> [!tip]- Answer
> The RSI loop iteratively revises the primitive implementations, their control logic, and the capability state, comparing the harness-generated answer against the reference answer as the revision signal. Primitive implementations compute results, control logic schedules and combines those results, and capability state provides the shared workspace for exchanging outputs without losing source identity. Execution under control logic produces the harness-guided answer for each input question. See [[wiki/04-capability-formalism|Capability Formalism: Primitives, Control Logic, and the Capability Harness]].

### Q6. When is a primitive implemented in code versus as an LLM call, and what counts as capability state?

> [!tip]- Answer
> Code is used where execution rules are explicit and unambiguous, such as assignment, occurrence counting, and sorting; LLM calls are used when the primitive's input and output can be represented as text, requiring only the text to supply, a prompt template, and the response format. Capability state is the reusable, input-agnostic protocol for converting new questions into primitive-usable form and retaining intermediate outputs. Per-input runtime state such as the actual question and its intermediate results is created fresh each run and does not count. See [[wiki/04-capability-formalism|Capability Formalism: Primitives, Control Logic, and the Capability Harness]].

### Q7. When does harnessing stop, and what exactly is frozen into the capability library?

> [!tip]- Answer
> Harnessing stops when the gap between the harness-generated answer and the reference answer is small enough, with the stop condition decided by the harnessing agent. The frozen artifact contains the primitive implementations, the control logic, and the capability state. Each library entry also carries a text description of the capability and its input/output information, used at test time to select the harness. See [[wiki/05-harnessing-process-execution|Harnessing Loop End and Test-Time Execution]].

### Q8. How does test-time task execution work?

> [!tip]- Answer
> The execution LLM first selects a capability harness by comparing its text description with the test question, then the runtime loads the harness's code, prompt templates, and execution rules with the question, source text, and task information as input. Control logic initializes fresh per-input state, builds bounded prompts for each LLM-based primitive, and runs code-based primitives directly on stored records. Intermediate results are kept outside the LLM context and fed to later primitives until the final answer is produced. See [[wiki/05-harnessing-process-execution|Harnessing Loop End and Test-Time Execution]].

### Q9. Where are LongCapHarness's biggest wins on HELMET and RULER, and why?

> [!tip]- Answer
> The largest gains are in Recall, reaching 100.00 with both execution models, and in RULER at 94.62 with Llama and 94.28 with Qwen, outperforming RRSI by roughly 60 points on RULER. The mechanism is that these primitives have explicit rules code can execute across longer inputs, such as keyword matching and lookup for Recall or relation following, state tracking, and counting for RULER. The model never has to hold the complete task state in its context. See [[wiki/05-harnessing-process-execution|Harnessing Loop End and Test-Time Execution]].

### Q10. What are the LongBench-v2 results, and where are gains uneven?

> [!tip]- Answer
> With Qwen2.5-3B, LongCapHarness scores 34.47 on the Medium subset (32K–128K) and 27.85 on Long (128K–2M), leading PolicyLong by 7.37 points on Medium but trailing by 3.65 on Long. Gains are also mixed on ICL, RAG, and LongQA: RAG trails RRSI with both models, and Qwen falls below RRSI on ICL and LongQA. This pattern reflects continued reliance on model capabilities for inferring mappings from demonstrations and identifying and integrating evidence. See [[wiki/06-main-results|Main results: LongBench-v2, cross-model transfer, and primitive evolution]].

### Q11. What does cross-model transfer show about code-based versus semantic primitives?

> [!tip]- Answer
> Replacing Llama3-8B with Qwen2.5-3B drops the average by only 0.59 points, from 79.32 to 78.73, with Recall staying at 100.00 because code-based primitives follow the same execution rules across models. Semantic primitives instead depend on the new model's judgements: reranking improves by 16.61 points with Qwen while LongQA decreases by 10.39 points. Cross-model generalization is therefore strong for code-based components but model-dependent for semantic ones. See [[wiki/06-main-results|Main results: LongBench-v2, cross-model transfer, and primitive evolution]].

### Q12. How did the HELMET reranking primitives evolve from V0 to V2?

> [!tip]- Answer
> V0 used BM25 scoring with numeric sorting for a 40.35 mean, V1 switched relevance judgement to independent LLM scoring while keeping numeric sort, and V2 moved to relative LLM comparison with group ordering and merging. V1 helped mainly at 8K–16K while V0 stayed stronger at longer inputs, but V2 with Qwen reached a 56.28 mean and led at every length, gaining 26.75 points over V1 at 128K. RSI thus improves performance by jointly refining local judgements and their composition, with gains depending on model and length. See [[wiki/06-main-results|Main results: LongBench-v2, cross-model transfer, and primitive evolution]].

### Q13. What ethical concerns does the paper identify?

> [!tip]- Answer
> The authors report no additional ethical concerns specific to the method in this experimental setting. The method builds and refines capability harnesses without additional LLM training, uses only publicly available benchmark datasets containing no personal information, and involves no human subjects. All LLMs used are publicly available models or accessible through public APIs. See [[wiki/07-costs-limitations-conclusion|Ethical Considerations]].

### Q14. What prices and data totals underpin the cost and scale claims?

> [!tip]- Answer
> Development API pricing uses GPT-5.6-Sol Standard short-context rates of $4/$0.40/$20 per million ordinary-input, cache-read, and output tokens, with Llama3-8B at $0.02/$0.04 and Qwen2.5-3B at $0.10/$0.10. Training rental at $3.85 per H100 GPU-hour puts NExtLong near $3,696 for 64 GPUs over 15 hours and PolicyLong near $1,858.82 by FLOPs scaling. The data total is 2,242 development and 59,826 test records, split as HELMET 2,080/27,035, RULER 112/32,388, and LongBench-v2 50/403. See [[wiki/08-references|References]].

### Q15. What does the appendix split table reveal about development versus test coverage?

> [!tip]- Answer
> The HELMET/RULER appendix covers 34 subtasks with 2,192 development, 59,423 test, and 61,615 total records, using tiny development samples per subtask to test reuse on unseen inputs. Recall subtasks total 500 records each, RAG subtasks 1,500–3,000 each, and every ICL and RULER subtask totals 2,500 records with only 5–15 development examples. LongBench-v2 contributes 50 development records, ten per each of five non-code domains, plus 403 held-out evaluation records. See [[wiki/09-appendix-splits|Appendix Splits: Category Subtask Dev/Test Totals and Recall]].

### Q16. Your team has a limited budget and a new long-context task: should you adopt LongCapHarness or data-synthesis post-training?

> [!tip]- Answer
> Choose LongCapHarness when the task decomposes into operations with explicit rules, especially code-executable ones like matching, lookup, counting, or tracking, since it beat synthesis baselines on HELMET and RULER at under half the development cost and transferred across models with little loss. Prefer synthesis plus post-training when success hinges on semantic judgement such as evidence integration or very long inputs, where the harness trailed PolicyLong on LongBench-v2 Long by 3.65 points and showed mixed RAG and LongQA results. Match the method to whether the bottleneck is computable structure or model-bound interpretation. See [[wiki/01-framework-overview|LongCapHarness: Framework Overview]].
