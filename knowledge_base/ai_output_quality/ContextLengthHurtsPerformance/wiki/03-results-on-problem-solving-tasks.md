> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Results on Problem-Solving Tasks

**In one sentence:** Even when the model retrieves all the evidence correctly (retrieval drops by at most single digits), accuracy on VarSum, GSM8K, MMLU and HumanEval falls sharply with longer inputs, and this still happens when the filler text is replaced by whitespace, though closed-source models degrade less than the open-source Llama and Mistral.

## Key points

- Earlier studies cannot rule out retrieval failure as the cause of long-context drops; this paper measures retrieval on the exact evidence of the problem being solved, so it can isolate the effect of sheer length. The authors say they are "among the first attempts to measure long-context performance under explicit control for perfect retrieval."
- Retrieval (exact match) degrades only marginally until about 30K tokens; for inputs under 15K tokens both models extract the problem description except for no more than 8.2% of problems.
- Accuracy drops much more than retrieval on almost all tasks and lengths (the exception is Llama3 on GSM8K at 7k tokens). A large part of the drop happens within 7k tokens, well below the length where retrieval starts to degrade.
- On Var Sum, accuracy falls 59% from Llama's 96% baseline and 44% from Mistral's 0-context 68%, while retrieval falls only 8% and 2%. On HumanEval, Mistral's retrieval even increases on longer inputs while its accuracy keeps decreasing.
- With whitespace instead of essay text (minimum distraction), both open models still drop on every task: at least 7% at 30K space tokens (Llama on GSM8K), with a 48% drop for Llama on VarSum and 30% for Mistral on GSM8K.
- Closed-source models (GPT-4o, Claude, Gemini-2.0) are more robust: GPT-4o and Gemini reach perfect VarSum throughout. But most models and tasks still show substantial, mostly consistent degradation, with notable outliers such as Claude on MMLU (-41.7 at 7500, -67.6 at 30000).
- The authors frame perfect retrieval as an "upper bound" and do not diminish retrieval's importance; they ask the complementary question of whether the model can still use retrieved information in long contexts.

---

## 3.1 (end) Why isolating retrieval matters

Other benchmarks involve retrieval, aggregation and relatively simple reasoning over multiple evidence pieces (needles), and "suggest multiple causes for the gap, such as the model's failure to extract or aggregate all needles. In both types of studies, retrieval cannot be conclusively excluded as a possible failure mode."

By contrast, measuring retrieval on the evidence for the exact problems the model must solve "allow[s] us to isolate the effect of retrieval failures" and investigate "the effect of the sheer context length on problem solving."

## 3.2 Performance Drops Despite Perfect Retrieval

**Models.** Llama-v3.1-8B-Instruct (128K claimed context) and Mistral-v0.3-7B-Instruct (32K claimed context). Chosen for long-context capability and good short-context performance. Both are widely used for post-training and have different architectures, which makes conclusions more broadly relevant.

**Setup (Fig. 3).** "Context length" is the total number of input tokens per problem, made by inserting PaulGrahamEssay tokens between evidence and question. Accuracy (problem solving) and retrieval (exact match) are plotted per model.

**Results.**

| Observation | Detail |
|---|---|
| Retrieval drop | Relatively marginal until 30K tokens |
| Retrieval under 15K tokens | Both models extract the problem description except for no more than 8.2% of problems |
| Accuracy drop | Larger than the retrieval drop across almost all tasks and lengths (except Llama3 on GSM8K at 7k) |
| Where the drop happens | A large portion within 7k tokens, well below the limit where retrieval degrades |
| Var Sum, Llama | 59% off the baseline 96%; retrieval drops 8% |
| Var Sum, Mistral | 44% off the 0-context 68%; retrieval drops 2% |
| HumanEval, Mistral | Retrieval increases on longer inputs while accuracy keeps decreasing |

Caveat from the paper: "the retrieval score is calculated by exact match and a failure does not necessarily mean the model cannot extract the evidence."

**Discussion.** Even when a model accurately retrieves all the evidence, it may still fail a long-context task whose short-context version it can solve. This aligns with existing reports of performance drops under long input (Li et al., 2024a; Kuratov et al., 2024) while adding a new angle: existing conclusions "often entangle retrieval accuracy with task performance." Failures in locating info among distractors or reasoning over aggregated evidence may come from retrieval, aggregation (not discussed here), reasoning, or input length itself. The paper claims to present, for the first time, systematic evidence that reasoning, QA and coding capabilities degrade with longer inputs and contribute to failures even when retrieval is perfect.

> "Our findings never seek to diminish the importance of the retrieval; rather, by simulating an 'upper bound' — perfect retrieval — they raise a complementary question that is often overlooked: in addition to improving models' ability to retrieve the right information, we must also ask can the model still use that information effectively in long-context settings?"

## 4 Models Struggle Even Without Distraction

The section asks: what prevents a model from effectively using information it has successfully retrieved? Besides distraction from irrelevant tokens (Shi et al., 2023; Wu et al., 2024a), the surprising finding is that "the sheer length of the context alone can negatively impact the model's performance, even when there is little (§4.1) to no (§4.2) distraction."

### 4.1 Performance Degradation with Minimum Distraction

The §3.1 benchmark is modified by replacing natural-language tokens with whitespace, all else the same. Whitespace is chosen because it carries minimal information and is a natural separator, creating the least distraction (Zhang et al., 2025c).

**Llama and Mistral (Fig. 4a).** Whitespace is inserted between evidence and question (Fig. 4b instead inserts it before the evidence, with the question adjacent to the evidence). Results are generally better than under essay distraction (Fig. 3), but drops remain substantial for both models on all tasks:

- at least 7% at 30K space tokens (Llama on GSM8K)
- 48% drop for Llama on VarSum
- 30% drop for Mistral on GSM8K

**Closed-source models (Table 2).** GPT-4o, Claude and Gemini-2.0 were tested on selected tasks. They show a different pattern: smaller drops as context grows. Both GPT-4o and Gemini-2.0 are perfect on VarSum throughout. Closed-source models are generally more robust than open-source ones, "However, substantial and mostly consistent degradation is still observed in most models and tasks, despite varying trends among tasks."

Table 2: change in performance (points) versus the 0-token baseline, by number of whitespace tokens between evidence and question.

| Model | Task | 0 | 7500 | 15000 | 30000 |
|---|---|---|---|---|---|
| GPT-4o | VarSum | 100.0 | 0.0 | 0.0 | 0.0 |
| GPT-4o | GSM8K | 87.8 | -7.0 | -8.5 | -7.0 |
| GPT-4o | MMLU | 82.4 | -2.1 | -0.3 | -1.0 |
| GPT-4o | HumanEval | 68.3 | 0.0 | 0.0 | -3.1 |
| Claude-3.5 | VarSum | 90.2 | -0.6 | -5.4 | -4.8 |
| Claude-3.5 | GSM8K | 95.3 | -3.8 | -5.2 | -6.0 |
| Claude-3.5 | MMLU | 82.2 | -41.7 | -38.8 | -67.6 |
| Claude-3.5 | HumanEval | 90.2 | -0.6 | -5.4 | -4.8 |
| Gemini | VarSum | 100.0 | 0.0 | 0.0 | 0.0 |
| Gemini | GSM8K | 83.2 | +7.7 | +8.6 | +6.2 |
| Gemini | MMLU | 81.9 | -3.0 | -3.5 | -3.9 |
| Gemini | HumanEval | 86.0 | -11.0 | -2.5 | -1.8 |

Notes on the source: the table labels the model "Claude-3.5" while the body text names Claude-3.7-Sonnet; the Claude HumanEval row repeats the VarSum numbers exactly (90.2, -0.6, -5.4, -4.8), which may be a transcription artifact in the source. Gemini GSM8K is the one case that improves (+6.2 to +8.6).

**Covers:** end of §3.1 through §3.2 (Fig. 3, Table 2) and §4 / §4.1 (Fig. 4 caption), up to the start of §4.2
