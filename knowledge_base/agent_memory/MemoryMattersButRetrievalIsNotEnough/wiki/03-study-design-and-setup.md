[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Study Design and Setup
**In one sentence:** The study runs a matched comparison of three memory systems (Mem0, Hindsight, Acontext) plus a stateless baseline across three LLMs on 40 MemoryArena bundled_shopping tasks using a fixed retrieve-prompt-generate-score-write pipeline with isolated namespaces.
## Key points
- The design compares 1 stateless baseline against 3 memory systems (Mem0, Hindsight, Acontext) across 3 LLMs: GPT-5.5, Claude Opus 4.8, and Gemini 3.5 Flash.
- It uses 40 tasks selected from 150 bundled_shopping MemoryArena tasks by fixed pseudorandom shuffle with seed 42, each task having 6 ordered subtasks where later decisions may depend on earlier ones.
- Each memory-condition × LLM × task cell is executed 3 times (executions 1000, 1001, 1002), giving 4 × 3 × 40 × 3 = 1,440 task-level observations and 8,640 subtask evaluations.
- The per-subtask pipeline is Retrieve (up to 3 records for memory systems, 0 for stateless) → Construct prompt → Generate → Evaluate → Write (current question + answer to memory).
- The evaluated LLM gets no conversation history, earlier answers, or judge scores; static background repeats each subtask and prior-subtask information can only arrive via the memory interface.
- All memory systems use GPT-4o-mini for internal LLM processing and text-embedding-3-small for embeddings; Acontext also starts each namespace with 2 built-in server-supplied skill descriptions.
- The primary outcome is progress_score (proportion of subtasks scoring ≥ 0.6 from a GPT-4o-mini judge at temperature 0), plus mean score, strict success (all 6 subtasks ≥ 0.6), and Pass@k for k ∈ {1,2,3}.
- Analysis uses paired task means (RQ1), position-level paired t-tests with Holm correction (RQ2), task-blocked repeated-measures ANOVA with Greenhouse–Geisser and 9 Holm-adjusted pairs (RQ3), and descriptive diagnostics (RQ4).
---
## Research questions
**Covers:** RQ1–RQ4 definitions and scope

- "RQ1: How does task performance differ between memory-enabled configurations and the stateless baseline?"
- "RQ2: How do task performance and retrieval patterns vary across dependent subtask positions?"
- "RQ3: How do memory-associated performance differences vary across LLMs?"
- "RQ4: What retrieval-volume, answer-overlap, non-contradiction, marked-usage, and failure patterns characterize the evaluated memory systems?"
- "RQ1 assesses overall task performance; RQ2 examines performance and retrieval across six dependent positions; RQ3 examines variation across LLM and memory-system combinations; and RQ4 characterizes operational memory diagnostics."
- "Because the logs do not preserve complete record lineage, RQ2 and RQ4 support configuration-level comparisons rather than causal claims about individual memories."

## Benchmark and task setting
**Covers:** Section 3.2

- "We use the bundled_shopping domain of MemoryArena [4], which requires selecting related products across multi-session tasks."
- "From 150 labeled tasks, we select 40 using a fixed pseudorandom shuffle with seed 42 and use them across all configurations."
- "Each task contains six ordered subtasks in which later decisions may depend on earlier attributes, constraints, prices, and preferences."
- "We use the MemoryArena dataset but not its official runner. Our harness controls prompt construction, LLM and memory-system invocation, logging, and scoring. Results are therefore MemoryArena-based rather than official benchmark scores."
- "Each task, execution, memory condition, and LLM combination receives an isolated namespace, so memory is not shared across tasks or executions."
- Scope is "within-task continuity rather than cross-task transfer or persistent user memory."

## LLM and memory execution pipeline (Fig. 1)
**Covers:** Section 3.3

Five steps per subtask:

| Step | Definition from chunk |
|---|---|
| Retrieve | "The current question is submitted as the retrieval query. A memory-enabled system may return up to three records, whereas the stateless baseline returns none." |
| Construct the prompt | "The harness combines the static task background, retrieved records, and current question using a common prompt structure." |
| Generate | "The evaluated LLM generates one response." |
| Evaluate | "The response is scored using the procedure described in Section 3.5.1." |
| Write | "For memory-enabled conditions, the current question and generated answer are submitted to the memory system." |

- "The evaluated LLM does not receive the preceding conversation, earlier answers, or judge scores."
- "Static background information is repeated at every subtask, while information introduced during previous subtasks can be carried forward only through the memory-system interface."
- "Judge outputs are neither shown to the evaluated LLM nor written to memory. The findings should therefore be interpreted under this fixed write-and-retrieve protocol."

## Experimental conditions
**Covers:** Section 3.4

| Condition | Definition from chunk |
|---|---|
| Stateless | "performs no memory writing or retrieval." |
| Mem0 | "extracts information from submitted records and supports semantic retrieval [3]." |
| Hindsight | "provides a reflection-oriented retain-and-recall mechanism [6]." |
| Acontext | "derives skill-like descriptions from stored session messages and retrieves the resulting descriptions [1]." |

- "The systems are integrated through a common adapter supporting initialization, namespace management, retrieval, and writing."
- "All memory-enabled systems use GPT-4o-mini for their internal LLM-based processing and text-embedding-3-small for embeddings."
- "Acontext initializes each namespace with two built-in, server-supplied skill descriptions before the first benchmark interaction. These records are treated as part of the evaluated Acontext configuration."
- LLMs: "We evaluate every condition with GPT-5.5, Claude Opus 4.8, and Gemini 3.5 Flash."
- Repetitions: "Each combination of memory condition, LLM, and task is executed three times. The execution identifiers 1000, 1001, and 1002 define separate namespaces but are not passed as sampling seeds to the LLM APIs."
- "These executions therefore represent repeated stochastic observations rather than deterministically reproducible model generations."
- Scale: "The evaluation contains 4 × 3 × 40 × 3 = 1,440 task-level observations and 8,640 subtask evaluations."

## Measures
**Covers:** Section 3.5.1–3.5.4

Response scoring:

- "All responses are scored by GPT-4o-mini using temperature 0."
- "For each subtask, the judge receives the question, expected answer, evaluation rubric, and generated response and returns a score between 0 and 1."
- "Unparseable responses receive a score of zero."
- "A subtask is classified as completed when its score is at least 0.6. This cutoff is fixed by the evaluation harness and is not estimated from the present observations."
- "We treat the resulting scores as operational evaluation measures rather than human-validated ground truth."

Task performance (per task-level observation):

- "Score: the mean judge score across the six subtasks."
- "progress_score: the proportion of subtasks with a score of at least 0.6."
- "Strict success: an indicator equal to one when all six subtasks meet the threshold."
- "The primary performance outcome for RQ1 and RQ3 is progress_score."
- Pass@k: "For an LLM-task cell with c strict successes among three repeated executions," the Pass@k contribution is computed from c and k, "averaged over the 120 LLM-task cells in each memory condition," for "k ∈ {1, 2, 3}."

Within-task progression:

- "At each subtask position, we examine the judge score, thresholded completion, and number of retrieved records."
- "Because the event logs do not preserve repeated-execution identifiers, RQ2 averages the three pooled observations for each memory-condition, LLM, task, and position combination."
- "We use the continuous judge score for position-level inference because progress_score summarizes completion across the complete six-subtask task."

Memory-behavior diagnostics (memory-enabled observations only):

- "Answer overlap: the mean token-set Jaccard overlap between retrieved records and the generated response, with an LLM-based fallback assessment when the overlap is zero;"
- "Non-contradiction: a heuristic indicator of whether retrieved records conflict with an offline task fact ledger that is not shown to the evaluated LLM or memory system;"
- "Marked usage: the proportion of retrieved identifiers reported as used when used_memory_ids are available, otherwise estimated using an answer-overlap threshold and an LLM-based fallback; and"
- "Failure category: an ordered classification of retrieval, writing, contradiction, usage, consistency, environment, or residual reasoning failures."
- "These indicators correspond to the logged relevance, correctness, usage, and failure fields but use names that more accurately reflect their operational definitions."
- "They are diagnostic measures rather than independently human-validated assessments of memory quality."

## Data analysis
**Covers:** Section 3.6

- RQ1: "we average the three repeated executions within each memory-condition, LLM, and task cell and then average across LLMs. This produces 40 paired task means for each comparison with the stateless baseline. We apply two-sided paired t-tests to progress_score, use Holm correction across the three comparisons, and report paired dz."
- RQ2: "we average the three pooled event scores for each memory-condition, LLM, task, and subtask position. At each position, this produces 120 matched LLM-task observations per comparison. We apply paired t-tests to the judge score, report dz, and use Holm correction across the 18 memory-system and position comparisons."
- RQ3: "we average repeated executions within each task, memory condition, and LLM cell. We apply a task-blocked repeated-measures ANOVA with memory condition and LLM as within-task factors, report Greenhouse–Geisser-adjusted p-values and partial ηp², and conduct nine Holm-adjusted paired comparisons with the corresponding stateless conditions, reporting dz."
- RQ4: "we report descriptive means over valid observations. For each pairwise comparison of answer overlap and marked usage, we first compute differences within matched LLM-task-execution cells having valid values for both systems and then average those differences within each task. This produces 40 task-level differences per contrast. We apply paired t-tests" with "Holm" correction.

## Table 1 included in chunk
**Covers:** Table 1. Performance of memory systems relative to the stateless baseline

| Memory system | Mean progress | Median progress | IQR | Pass@1 | Pass@2 | Pass@3 | Gain vs. stateless | Holm p vs. stateless |
|---|---|---|---|---|---|---|---|---|
| Stateless | 0.238 | 0.167 | 0.167 | 0.0% | 0.0% | 0.0% | 0.000 | N/A |
| Mem0 | 0.316 | 0.333 | 0.333 | 1.4% | 1.9% | 2.5% | +0.079 | < 0.001 |
| Hindsight | 0.311 | 0.333 | 0.333 | 0.8% | 1.7% | 2.5% | +0.074 | < 0.001 |
| Acontext | 0.261 | 0.167 | 0.167 | 0.0% | 0.0% | 0.0% | +0.023 | 0.0125 |

- "Note. Each memory condition contains 360 task-level observations: 3 LLMs × 40 tasks × 3 repeated executions. Mean, median, and IQR are computed over these observations."
- "Pass@k is computed within each of the 120 LLM–task cells containing three repeated executions and then averaged across the cells."
- "Gain and Holm-adjusted p-values are based on 40 paired task means."
- "N/A indicates that no comparison applies to the baseline."

**Covers:** RQ1–RQ4 setup, Sections 3.2–3.6, Fig. 1 pipeline, conditions, LLMs, measures, analysis, and Table 1 as included in the chunk
