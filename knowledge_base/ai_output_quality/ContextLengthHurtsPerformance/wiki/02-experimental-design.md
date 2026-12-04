> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experimental Design: Related Work and Setup

**In one sentence:** The paper argues that long-context work wrongly treats retrieval as the main bottleneck, and builds a controlled benchmark (evidence + distraction tokens + question; math, QA, code) where retrieval is made perfect and measured by strict exact match, so that the effect of length alone can be isolated.

## Key points
- Prevailing view: long-context ability = (1) retrieve relevant information, then (2) solve the task with it; so better retrieval (needle-in-a-haystack, passkey tests) is read as progress. The paper questions this premise.
- Headline example: Llama-3.1-8B Instruct (claimed 128K context) recites all evidence with exact match on 970 of 1000 MMLU problems extended to 30k tokens, matching its short-context retrieval, yet accuracy drops 24.2% versus the short-context case.
- The drop persists even when the irrelevant tokens are minimal whitespace, when the evidence sits right before the question, and (separate experiment) when all irrelevant tokens are masked so the model attends only to the evidence.
- Proposed mitigation: retrieve-then-reason. The model recites the evidence and it is prepended directly before the question, forming a short prompt; on GPT-4o with RULER this improves performance by up to 4% over an already high baseline.
- Retrieval is measured in the strictest way: the model must recite evidence and question verbatim; any difference gives a score of zero. Retrieval is evaluated separately from problem solving (no recitation before solving).
- Benchmark input form is `[Evidence] [Distraction Tokens] [Question]`; evidence is one consecutive chunk placed at the beginning (easiest position per Lost-in-the-Middle), question at the end; Paul Graham essays are the default distraction.
- Four tasks: VarSum (synthetic, 50 integer variables, sum of 3), GSM8K (math), MMLU (multiple-choice QA), HumanEval (coding); test sets used.
- Three distraction types ordered by decreasing strength: essay tokens, whitespace, masking all distraction tokens.

---

## Introduction (end): motivation and implications
Recent long-context efforts (Yu et al. 2023; Peng et al. 2023; Xiong et al. 2024; and others) rest on the premise that retrieval is the key. The paper's controlled experiments across **5 open- and closed-source models** on math, QA and code generation show performance degrades substantially as input length grows even with 100% exact-match recitation of all evidence (§3).

> "These findings reveal a previously-unrealized limitation: the sheer length of the input alone can hurt LLM performance, independent of retrieval quality and without any distraction."

Hypothesis: even with perfect retrieval, performance can improve by limiting the number of input tokens. Mitigation (§5): prompt the model to recite the retrieved evidence and prepend it before the question, "effectively convert[ing] the long-context task into a short-context one." On GPT-4o with RULER: up to +4%.

Implications stated:
- Offers a possible explanation for RAG observations that performance saturates or degrades as more documents are added (Cuconasu et al. 2024; Jin et al. 2024; Yu et al. 2024), and for findings that long CoTs can hurt (Zeng et al. 2025).
- Benchmarks isolating retrieval as a standalone capability may overestimate progress; long-context ability should be evaluated holistically.
- The mitigation is model-agnostic, simple, and effective.

## 2 Background and Related Work
- Dichotomy: (1) retrieve from long inputs, (2) solve using retrieved evidence. Motivates needle-in-a-haystack (Kamradt 2023) and passkey retrieval (Mohtashami and Jaggi 2023). Core intuition: a model that retrieves accurately should use the information as well as in short context.
- Later benchmarks add reasoning over multiple evidence pieces (multi-step inference, variable binding, multi-document QA). They show strong synthetic retrieval does not always transfer to complex tasks, suggesting models struggle to use long-context information as effectively as short-context information.
- Such failures are typically attributed to suboptimal retrieval: dropping with more distractors, when aggregation of multiple evidence is needed, with low lexical overlap, or when evidence is in the middle (Liu et al. 2024b). Some studies note irrelevant tokens distract reasoning (Shi et al. 2023; Wu et al. 2024a).
- Gap: controlled experiments that disentangle context length, token-level distraction and task complexity are scarce. Central question: *what prevents a model from solving a problem when it already has perfect access to all the information it needs?* The finding: the sheer context length is an overlooked factor, complementing (not replacing) retrieval-failure and distraction explanations.

## 3 Measuring Long-context Performance under Perfect Retrieval
§3.1 sets up controlled experiments asking: when a model can perfectly retrieve all needed information, can it solve long-context tasks as effectively as short ones? Result (§3.2): a consistent and substantial drop across 5 open and closed models even at 100% exact-match retrieval.

### 3.1 A Long-Context Synthetic Benchmark Covering Math, QA, and Coding
Long-context tasks are formed from short-context ones. Each problem has:
- **Evidence:** all information needed to solve the task.
- **Question:** the query and format requirements.

Distraction tokens are inserted between them to reach target lengths: `[Evidence] [Distraction Tokens] [Question]`. This simulates a chat user in a long dialogue where the model must retrieve evidence from earlier to answer the current query.

Design choices to make retrieval as easy as possible (unlike prior benchmarks that scatter evidence or vary its position):
1. Evidence kept in a single consecutive chunk (no aggregation of scattered evidence).
2. Evidence placed at the beginning (easiest location per Lost-in-the-Middle); question at the end to mimic real applications.

Following Kamradt (2023), Paul Graham Essays are the distraction tokens; other evidence locations and distraction tokens are explored in §4.

**Tasks** (chosen because models perform consistently well in short context):

| Task | Type | Evidence | Question |
|---|---|---|---|
| Variable Summation (VarSum) | Variable Tracking | Values of 50 integer variables | The sum of 3 random variables |
| GSM8K | Math | Problem description with chain-of-thought steps | Specific question |
| MMLU | Multiple Choice QA | Problem description | Question and four options |
| HumanEval | Coding | Function definition w/ docstring | Instruction |

VarSum is synthetic (inspired by Variable Tracking, Distractor Variable Assignment, RV-Bench) to test whether degradation applies to very simple problems: basic arithmetic by summing a subset of variables.

**Figure 2 (caption):** Left: each long-context problem is made by splitting a short-context problem into evidence and question and extending length with distraction tokens. Right: three distraction types, ordered by decreasing strength: Essay tokens (Section 3), Whitespace (Section 4.1), masking out all distraction tokens (Section 4.2).

### Measuring retrieval with exact match
The model is prompted to recite both evidence and question exactly as in the input. Score is zero if the output differs at all from the original. Retrieval is evaluated separately from actual performance; in the latter the model is not asked to recite first.

The strictness is deliberate, to rule out retrieval failures as a source of error. Prior works report a similar gap between retrieval and reasoning, but some compare retrieval and problem solving on different tasks, where a perfect retrieval score does not guarantee no retrieval failures on the solving task.

**Covers:** end of the Introduction (§1), §2 Background and Related Work, §3 and §3.1 up to the start of the retrieval-measurement discussion (text ends at the Figure 2 caption).
