> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Memory Matters, but Retrieval Is Not Enough: An Empirical Study of Memory Systems — Intermediate

## The problem

Modern assistants are expected to carry information across steps, because in multi-step work later decisions depend on
earlier choices, constraints, prices, preferences, tool outputs, and intermediate results. This pattern appears in
software work such as change impact analysis, requirements revision, refactoring, architecture decision maintenance, and
technical documentation, where forgetting a constraint or contradicting an earlier decision breaks later outputs. The
paper asks a practical version of this question: when you give a language model an external memory system, does later
behavior actually improve, and how do you tell whether the memory is helping or only active.

The difficulty is that a memory system is not one thing but a chain of decisions about what to store, how to represent
and update it, what to retrieve for the current step, and how the retrieved material should shape the generated
response. Failure can happen at any link: a constraint may never be written, the wrong records may be returned, outdated
material may be returned, or useful material may be returned but ignored when writing the answer. A system that
retrieves a lot can therefore look busy while adding little value, and aggregate success rates can hide where in a
sequence memory helps and where it does not.

Earlier work had built many pieces of this landscape, including external context management such as MemGPT, a virtual-
context manager that moves information between a limited window and external storage, episodic reflection such as
Reflexion, a method that records verbal feedback for later decisions, retrieval-augmented generation, a family of
methods that retrieve external text during generation, and structured memory managers such as A-MEM, MIRIX, and
Memory-R1. Benchmarks had also moved from conversational recall tests such as LoCoMo, LongMemEval, MemBench, and
MemoryAgentBench toward action-linked tests such as MemoryArena, a multi-session benchmark with explicitly
interdependent subtasks where earlier information is needed for later decisions. What was missing was a matched
comparison under one protocol, with the same tasks, models, interfaces, pipeline, and scoring, so that differences could
be attributed to the memory and model combination rather than to different evaluation setups.

## Main ideas

1. **Matched end-to-end comparison on dependent shopping tasks.** The study compares a stateless baseline with no memory
against three implemented memory systems — Mem0, a system that extracts and consolidates salient information for
semantic retrieval, Hindsight, a reflection-oriented system built around retain, recall, and reflect operations, and
Acontext, a system that stores agent sessions as reusable skill descriptions — on the same 40 bundled-shopping tasks
from MemoryArena, each with six ordered subtasks. Every combination is run with the same three large language models,
GPT-5.5, Claude Opus 4.8, and Gemini 3.5 Flash, with three repeated executions, for 1,440 task-level observations and
8,640 subtask evaluations. The harness uses isolated memory namespaces per task and execution, a fixed retrieve-prompt-
generate-score-write loop, a cap of three retrieved records, and shared internal components, so memory is the only
channel for carrying earlier subtask information forward.

2. **Localize effects by position and by model instead of reporting one average.** Rather than stopping at an overall
score, the design tests where in the six-step sequence memory-associated differences appear, using paired tests with
Holm correction at each subtask position, and separately tests each model with a task-blocked repeated-measures
analysis. This matters because memory should only become useful after something has been written, and because a strong
model in absolute terms is not necessarily the model that gains most from memory. The position and model breakdowns
therefore turn a vague claim such as memory helps into a more usable claim about when and with which model it helps.

3. **Separate how much is retrieved from whether it is used.** The study distinguishes retrieval volume, the number of
records returned, from answer overlap, the token-set Jaccard similarity between retrieved records and the generated
answer, marked usage, the share of retrieved identifiers classified as used in the response, non-contradiction, a
heuristic check against an offline task fact ledger, and an ordered failure classification covering retrieval, writing,
contradiction, usage, consistency, environment, and residual reasoning failures. These diagnostics are reported
alongside task progress rather than instead of it, which makes it possible to see distinct bottlenecks such as repeated
retrieval failure versus high-volume retrieval with low measured use. The central message is that access to stored text
is insufficient unless the retrieved content supports the current response.

## How it works

Each subtask follows the same five-step harness, shown as Figure 1 in the paper, and the evaluated model never sees
conversation history except through memory. First the current question is submitted as the retrieval query, and a
memory-enabled system may return up to three records while the stateless baseline returns none. Then the harness builds
a prompt from static task background plus retrieved records plus the current question, the evaluated model generates one
response, a judge model scores that response, and finally the current question and generated answer are written to
memory. Static background repeats every subtask, judge scores are never shown to the model and never written to memory,
and the next subtask can only benefit from what the write and retrieval steps preserved.

The task sample and scale are fixed so that every configuration faces the same workload. Forty tasks are selected from
150 bundled-shopping MemoryArena tasks by a fixed pseudorandom shuffle with seed 42, each task has six ordered subtasks
where later choices may depend on earlier attributes and constraints, and each memory condition by model by task cell is
executed three times under execution identifiers 1000, 1001, and 1002. That yields 4 conditions times 3 models times 40
tasks times 3 executions, or 1,440 task-level observations. All memory systems use GPT-4o-mini, a small efficient chat
model, for internal processing and text-embedding-3-small, an OpenAI embedding model, for embeddings, while Acontext
additionally starts each namespace with two built-in server-supplied skill descriptions.

Scoring and analysis are standardized across conditions to make the comparisons interpretable. Every response is scored
from 0 to 1 by GPT-4o-mini at temperature 0 using the question, expected answer, rubric, and generated response, a
subtask counts as completed at a fixed threshold of 0.6, the primary outcome progress_score is the share of the six
subtasks completed, and strict success requires all six subtasks to pass. Pass at k, for k in 1, 2, and 3, summarizes
whether at least one success appears across the three repeated executions of each model-task cell. The main contrasts
use paired task means with Holm correction and paired effect sizes, position-level tests use 120 matched model-task
observations per position with correction across 18 comparisons, and model-specific tests use task-blocked repeated-
measures analysis with Greenhouse-Geisser adjustment.

## Evidence & results

Memory improves partial progress but does not deliver reliable full-task completion. Averaged across models and tasks,
mean progress_score is 0.238 for the stateless baseline, 0.316 for Mem0 with a gain of 0.079 and a medium-to-large
paired effect, 0.311 for Hindsight with a gain of 0.074, and 0.261 for Acontext with a smaller gain of 0.023 that
remains significant in the task-aware analysis. The practical limit is visible in strict completion: Pass at 1 stays
below 1.5 percent for every memory system, Pass at 3 reaches only 2.5 percent for Mem0 and Hindsight, and neither the
stateless baseline nor Acontext completes any task in all three executions. Memory therefore helps configurations
advance further through dependent work without making end-to-end success dependable.

The gains are position-specific rather than uniform across the sequence. Mem0 shows corrected gains around 0.10 judge-
score points at subtask 1 and subtask 3, with weaker or borderline evidence at subtask 5 depending on the sensitivity
analysis, while Hindsight shows larger gaps near 0.137 and 0.138 at subtasks 1 and 3 that are sensitive to excluding the
fallback-affected Hindsight with GPT-5.5 condition. Acontext shows no reliable position-specific gain at any of the six
positions, with its largest uncorrected gap near 0.061 at subtask 3 disappearing after correction. Retrieval volume
rises as records accumulate, with Mem0 growing from zero records at subtask 0 to about 1.214 at subtask 1 and 2.775 by
subtask 5, and Hindsight reaching the three-record cap from subtask 3 onward, yet both systems hit the cap at positions
with no significant advantage, so volume alone does not explain when memory helps.

Effectiveness also depends strongly on which model the memory is paired with. GPT-5.5 starts from the lowest stateless
baseline near 0.178 but shows the largest memory gains, about 0.165 with Mem0 and 0.125 with Hindsight, while Claude
Opus 4.8 has the highest absolute progress near 0.351 overall and smaller but still significant gains near 0.072 and
0.069. Gemini 3.5 Flash shows small differences near zero that are not statistically reliable for any memory system. The
memory-by-model interaction is significant and driven mainly by GPT-5.5, remaining significant when Hindsight is
excluded but not when GPT-5.5 is excluded, which is why the authors warn against selecting a memory system independently
of the intended model.

The retrieval diagnostics confirm that more retrieval does not mean better application. Per run, Acontext retrieves the
most records at about 14.675, followed by Hindsight at about 14.536 and Mem0 at about 11.408, yet conditional on
successful retrieval Mem0 has the highest answer overlap near 0.111 and marked usage near 0.842, Hindsight is
intermediate near 0.098 and 0.712, and Acontext is lowest near 0.039 and 0.148. All six pairwise task-level contrasts
preserve the order Mem0 above Hindsight above Acontext after correction, non-contradiction sits near the ceiling for all
systems and therefore discriminates little, and failure labels differ with Mem0 dominated by cross-step inconsistency
plus 27 failed retrievals while Acontext is dominated by 327 incorrect-use labels. Associations with progress are modest
and explicitly non-causal, such as overlap with progress near 0.345 for Mem0, so the diagnostics are best read as clues
about bottlenecks rather than proof that one retrieved record caused a later success.

## How to apply it

Treat adding memory as choosing and measuring a complete configuration, not as adding a uniformly beneficial layer.
Start by pairing the candidate memory system with the exact model you plan to deploy, because the study finds the same
memory backend can produce a large gain with one model and almost no gain with another. Evaluate that pair on
representative task sequences where later steps genuinely depend on earlier constraints and decisions, and report both
partial progress and full- task success rather than only one of them. If you only track aggregate success, you will miss
the more common pattern in which memory moves a workflow from two completed steps to three without ever making all six
steps reliable.

Instrument the write, retrieve, and apply chain rather than counting retrievals. Log what was written after each step,
what the retrieval query returned, how much of the returned text overlaps the next answer, whether the model marks
retrieved identifiers as used, and whether downstream scores improve at the positions where memory should matter. For
Mem0-like behavior, where extraction and semantic retrieval produce fewer but better-used records, prioritize retrieval
reliability and inspect failed retrievals first, because 27 failed runs in this study carried no diagnostic values and
bounded the apparent advantage. For Acontext-like behavior, where many skill-like records are returned but measured use
is low, prioritize selection and response conditioning: shorten, filter, rewrite, or constrain how retrieved skills
enter the prompt, and test whether less but more targeted context raises overlap and completion.

Use position-level analysis during pilots to decide whether memory is earning its place. Compare memory against a no-
memory baseline separately at early, middle, and late steps, because early steps have little stored history while later
steps test whether earlier constraints are preserved and applied. If gains appear only at one or two positions, focus
prompt and retrieval work there instead of assuming the whole workflow is fixed. Keep the completion threshold, judge,
retrieval cap, and write policy constant while comparing systems, then vary them deliberately once a leading
configuration emerges, since each choice can shift progress scores without changing the underlying workflow.

## Limitations & open questions

The diagnostics are operational proxies, not human-validated measures of memory quality, and that limits how strongly
they can be interpreted. Answer overlap is token-set similarity rather than semantic relevance, marked usage depends on
reported identifiers or overlap and model-based fallbacks rather than proof that a record was relevant or necessary, and
non-contradiction is a heuristic against an offline ledger rather than independent verification of correctness. Mem0
diagnostics are also conditional on successful retrieval, so its overlap and usage advantage does not include its
failed-retrieval runs. Outcomes additionally depend on the fixed 0.6 completion cutoff and on a single GPT-4o-mini judge
from the same provider as GPT-5.5 and the memory systems internal processing, which standardizes scoring but leaves open
provider or style bias.

The protocol itself constrains what the results can show about memory systems in general. Retrieval is capped at three
records per subtask, the retrieval query is fixed to the raw current question without rewriting or constraint-directed
search, and after each subtask the harness writes one question-plus-answer record rather than full reasoning traces,
rejected alternatives, tool traces, or each systems native memory-management policy. Logs do not preserve complete
record lineage or execution identifiers for position-level analysis, incomplete traces were replaced by reruns, and one
Hindsight with GPT-5.5 configuration repeatedly invoked a local fallback, so the findings identify configuration-level
patterns consistent with reuse rather than proving that a particular memory caused a later gain.

Generality and deployment readiness remain open. The evidence covers one MemoryArena domain with 40 tasks, four
conditions, three models, three repeated executions, memory reset before each task, no cross-task transfer, no
persistent user or organizational memory, no comparison against a long- context baseline containing prior history, and
near-floor strict completion that limits conclusions about reliable end-to-end success. Software-specific artifacts such
as requirements, issue reports, code changes, architecture decisions, documentation, review comments, tool outputs,
revised decisions, and longer horizons were not tested, and operational concerns such as cost, latency, privacy,
poisoning, staleness, trust, and human acceptance were not evaluated. The sensible next step is to repeat the same kind
of matched, position-aware, model-specific measurement on your own workflows before treating any memory backend as
production-ready.
