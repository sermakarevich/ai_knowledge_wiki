> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Dataset-Level Gold-Evidence Probe and Stage Annotators
**In one sentence:** The dataset-level gold-evidence probe tests each question and answer model once at temperature 0 using only annotated gold turns as evidence, while the stage annotators transcribe which stage (S1/S2/S3) an author explicitly blames without re-diagnosing the failure.
## Key points
- The dataset-level probe of Appendix E.5 runs once per question and answer model at temperature 0 with annotated gold turns as the only evidence.
- The per-failure probe of Section 2 differs: it answers from the gold turns with the system's own answer prompt.
- The gold-evidence probe instructs brief answers (short phrase, date, name, number, or yes/no) and to reply exactly `Not mentioned` only when the evidence has nothing relevant.
- The EvolveMem stage annotator (Appendix C.3) reads each diagnosis with two samples at temperature 0 and keeps a stage set only when both samples parse and agree.
- Stage definitions are fixed: S1 is memory formation/extraction into the bank, S2 is retrieval/selection/ranking, S3 is answering/generation from retrieved context.
- The annotator task is transcription only: record the stage the author explicitly blames, never decide the true fault or complete the author's reasoning.
- The ARC diagnosis form reads failure_pattern, suspected_stage, and target lines, with special rules for the suspected_stage line (one stage counts, two joined stages count as a set, three or more options carries no information).
- MemPro and GEPA revisions are annotated from the parent-to-child diff alone with the edit prompt, using stages S1/S2/S3/MIXED/UNKNOWN plus an operation label.
---
## Gold-evidence probe (Appendix E.5)
**Covers:** Appendix E.5 dataset-level probe vs Section 2 per-failure probe

The chunk states the dataset-level probe "sends the following system and user messages once per question and answer model at temperature 0, with the annotated gold turns as the only evidence," while "The per-failure probe of Section 2 instead answers from the gold turns with the system's own answer prompt."

Verbatim prompts:

> Gold-evidence probe, system message
> You answer questions about a person's past conversations. Use only the
> evidence provided. Answer as briefly as possible: a short phrase, a
> date, a name, a number, or yes/no. Only if the evidence contains
> nothing relevant to the question, reply exactly: Not mentioned.

> Gold-evidence probe, user message
> Evidence:
> {evidence}
>
> Question: {question}
> Answer:

## Stage annotators (D.3 / Appendix C.3)
**Covers:** D.3 stage annotator setup and forms

The stage annotator "reads each EvolveMem diagnosis with the system message and the user message below, two samples at temperature 0, and a stage set is kept only when both samples parse and agree." The ARC form and configuration-field form "replace the subject of the user message and follow the same stage definitions." "MemPro and GEPA revisions are annotated from their parent-to-child diff alone with the edit prompt, and MemPro's diagnosis texts with the claim prompt."

Verbatim system message:

> Stage annotator, system message
> You are a careful annotator. Answer with a single JSON object and
> nothing else.

## EvolveMem root-cause form: S1/S2/S3 definitions
**Covers:** S1 memory_formation, S2 retrieval, S3 answering definitions

The user message defines the three LoCoMo stages:

- S1 memory_formation (extraction / writing): "an LLM reads the conversation session by session and writes a bank of memories, each with content, keywords, persons, entities, timestamp and topic. This stage is fixed during the optimisation. A failure belongs to S1 when the fact needed for the answer never made it into the bank, or was written in a form that does not answer the question (paraphrased away, wrong date, merged with other facts)."
- S2 retrieval (selection / ranking): "for each question the system searches the bank with a BM25 keyword view, a dense (BGE) semantic view and structured indices over persons / entities / topics, fuses the views (keyword_only, weighted_sum, rrf, with per-view top-k and weights), optionally decomposes the question into sub-queries or plans intents, optionally reranks for diversity (MMR), and keeps at most max_context memories. A failure belongs to S2 when the right memory exists in the bank but is not in the retrieved list, is ranked below the context cut-off, or is crowded out by irrelevant memories."
- S3 answering (generation): "the answer LLM receives the question and the retrieved memories formatted as context (up to 25 items), under an answer prompt / style (concise, explanatory, verifying), optionally followed by a verification pass; the output is scored with token F1 against the gold answer. A failure belongs to S3 when the needed memory is in the context but the model still answers wrongly, abstains ('Not mentioned'), gives a vague or incomplete answer, or answers in a form that does not match the gold answer."

Input fields quoted in the chunk:

> cause_1: {cause_1}
> cause_2: {cause_2}
> cause_3: {cause_3}
> priority_actions: {priority_actions}

The task instruction is: "record the stage or stages that the author explicitly blames for the failures. This is a transcription task, not a diagnosis: do not decide which stage is actually at fault, and do not complete the author's reasoning for them. Read all four lines; each line can name a cause."

What counts: "a phrase that says the stage's own output was insufficient, irrelevant, shallow, misaligned, missing or wrong," with counting examples such as "insufficient or irrelevant retrieval" and "the facts exist in the bank but are not retrieved," versus non-counting examples such as "facts are missed despite 5 retrieved memories" or "low F1 after retrieval."

Ordered rules: (1) symptom descriptions never count (zero-score counts, abstentions, 'not mentioned' answers, vague/verbose/incomplete/wrong answers, 'missing key facts'); (2) a count or category name is not evidence; (3) intended improvements/recipes/flags or what a change is meant to achieve are not evidence; (4) the evidence field must be a verbatim quote or the answer is the empty list; (5) when in doubt, the empty list is correct — "An empty list is never a mistake here; an inferred stage is."

Return format: `{"stages": [<zero or more of "S1", "S2", "S3">], "evidence": "<verbatim quote or empty>", "reason": "<one sentence naming the rule applied>"}`

## ARC diagnosis form
**Covers:** ARC optimisation-agent diagnosis annotation

Reads "the first three lines of the '## Diagnosis' section an optimisation agent wrote before changing the configuration":

> failure_pattern: {failure_pattern}
> suspected_stage: {suspected_stage}
> target: {target}

Same transcription task over all three lines. Rules: (1) symptom descriptions never count (low or zero F1, abstentions, 'Not mentioned' answers, vague/incomplete/wrong/overly long answers, 'facts were missed'); (2) suspected_stage line alone — "if it repeats three or more of the options, that line carries no information (the other two lines are still read); if it names exactly one stage, that stage counts; if it names two stages joined by '|', '/', 'or' and no other line commits to one of them, the answer is the set of those two; if it says 'mixed, but primarily / dominant X', X alone counts"; (3) intended improvements are not evidence; (4) verbatim-quote evidence required; (5) when in doubt, empty list.

Same JSON return format as the EvolveMem form.

## Configuration-field form
**Covers:** per-field stage mapping from documentation

Input:

> field: {field}
> documentation: {documentation}
> proposed_change: {proposed_change}
> agent_explanation: {agent_explanation}

Task: "record the stage or stages this field acts on directly. This is a transcription of the documentation, not a judgement about whether the change helps; do not guess from the field name alone when the documentation says nothing."

Stage mapping given in the chunk: "S1: how memories are written into the bank. S2: which memories are retrieved or how they are ranked (retrieval views, per-view top-k, fusion mode and weights, query decomposition or intent planning, coverage checks that trigger more retrieval, reranking, entity or graph expansion, time decay and its anchor date). S3: how the answer is generated from the retrieved context (answer prompt or style, verification passes, the answer model). A field that sets how many retrieved memories are handed to the answer prompt acts on both S2 and S3."

Rules: (1) agent explanation may confirm documentation but cannot add an unsupported stage; (2) a protocol-forced default still maps to its stage, while a grouping-only field (container of per-category overrides, recipe name) maps to no stage; (3) evidence must be a verbatim documentation quote (or explanation only when documentation is missing and the explanation states the mechanism); (4) when in doubt, empty list.

Same JSON return format.

## MemPro and GEPA edit annotation
**Covers:** parent-to-child diff classification into S1/S2/S3/MIXED/UNKNOWN

Stage scope for these systems: "S1 is persistent memory formation: creation or rewriting of stored abstracts and raw memory pages. S2 is the complete research loop up to the final integrated summary: planning, retrieval, integration, date/identity processing, information checks, stopping, and follow-up search. S3 is the final answer module after that summary: answer prompt, router, validator, and answer postprocessing. Integration and InfoCheck are S2."

Instruction: "Classify the operation that the supplied edit actually changes, not the likely reason it was proposed," ignoring "evaluation results, gold evidence, diagnosis notes, or selected/rejected status; they are intentionally absent. A prompt or function that spans more than one stage may be MIXED. If the diff does not establish a stage, use UNKNOWN. Quote exact short lines from the supplied edit as evidence."

Return format: `{"stages":["S1|S2|S3|MIXED|UNKNOWN"],"operation":"memory_formation|planning|retrieval|integration|info_check|answer_generation|router_validation|mixed|unknown","evidence":["exact quote"],"reason":"brief"}` with input `EDIT (the only evidence available): {edit}`.

**Covers:** Appendix E.5 dataset-level gold-evidence probe prompts and D.3 / Appendix C.3 stage-annotator prompts (EvolveMem, ARC, configuration-field, and MemPro/GEPA edit forms)
