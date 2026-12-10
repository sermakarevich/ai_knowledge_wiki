> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Minimal-answer CoT Variant — The Minimal-answer Condition
**In one sentence:** The minimal-answer condition keeps the seven-step CoT structure, context/question placeholders, single-user-message format, and final-answer extraction unchanged but shortens the final answer by replacing the FINAL ANSWER instruction with a shortest-span-only rule plus three minor wording changes, while the same chunk text also reproduces the LongMemEval, MEME, MemoryAgentBench, PersonaMem-v2 reader prompts and the semantic-sufficiency and result/path judge templates.
## Key points
- The minimal-answer condition preserves the seven-step CoT structure, context and question placeholders, single-user-message format, and final-answer extraction.
- It replaces the instruction under FINAL ANSWER with a shortest-answer-span rule: output only the entity, date, number, or list requested.
- The replacement rule forbids explanations, question restatements, background, evidence, introductory phrases, and concluding remarks, and requires comma-separated lists for list questions.
- It makes three minor wording/notation changes: "list any recurring patterns" becomes "list all recurring patterns" in Step 2, "mentioned across different memories" becomes "mentioned in multiple memories" in Step 3, and the Connections-found example arrows become `->`.
- The LongMemEval standalone reader reuses the Appendix G.4 structured reasoning prompt with no system message, substituting a date-aware query carrying `{question_date}` and `{raw_question}` when a question date is annotated.
- The MEME main-evaluation reader sends one user message answering ONLY from provided context, saying it does not have the information if absent, and answering with ONLY the value.
- The MemoryAgentBench reader uses a system message plus a user message with `{task_query}` and `{current_time}` (YYYY-MM-DD HH:MM:SS), with per-source query templates for Accurate Retrieval, Test-Time Learning, Long-Range Understanding, and Conflict Resolution.
- The semantic-sufficiency judge uses DeepSeek-V4-Flash at temperature zero with JSON-object format, returning `answerable`, `support`, and `notes`, with a 900-characters-before/after, 9,000-character-limit excerpt selection rule.
---
## Minimal-answer replacement instruction
**Covers:** Appendix A minimal-answer CoT variant (p. 54)

> ## FINAL ANSWER:
> [Output only the shortest answer span that directly answers the question. Prefer exactly the entity, date, number, or list requested. Do not explain, restate the question, or add background, evidence, introductory phrases, or concluding remarks. For list questions, output only a comma−separated list. Preserve only the specific details required for correctness.]

## Minor wording changes
**Covers:** Appendix A minimal-answer CoT variant (p. 54)

| Location | Original | Minimal-answer variant |
|---|---|---|
| Step 2 | list any recurring patterns | list all recurring patterns |
| Step 3 | mentioned across different memories | mentioned in multiple memories |
| Connections found example | arrows (→-style) | written as -> |

All other prompt text is unchanged.

## LongMemEval reader (G.5)
**Covers:** G.5 LongMemEval reader (pp. 54–55)

- Standalone LongMemEval uses the same structured reasoning prompt in Appendix G.4; no separate system message.
- For examples with an annotated question date, `{question}` is replaced by:

> Question date: {question_date}
> Treat this as the current time when resolving relative phrases such as "recently", "last month", "previous", "current", or "now". Only use memories dated at or before this question date.
> Question: {raw_question}

- `{raw_question}` is the original benchmark question; if no question date is present, the original question is used directly.
- This standalone configuration differs from MemoryAgentBench's LongMemEval source (prompt in Appendix G.7).

## MEME reader (G.6)
**Covers:** G.6 MEME reader (p. 55)

> Answer the user's question based ONLY on the context provided below.
>
> If the information is not in the context, say you don't have that information.
>
> Answer with ONLY the value. Do not explain or add context.
>
> Context:
>
> {context}
>
> Question: {question}

- Sent as one user message without a separate system message.
- The context contains the evidence available at the corresponding evaluation phase.
- The value-free dependency-validity control for Abs is a separate oracle condition (Appendix G.11); the complete-store control appends the task policy in Appendix G.12.

## MemoryAgentBench reader (G.7)
**Covers:** G.7 MemoryAgentBench reader (pp. 55–57)

System message:

> You are a helpful AI. Answer the question based on query and memories.
> {context}

User message:

> {task_query}
>
> Current Time: {current_time}

- `{task_query}` is one of eight RAG query templates selected by source; `{current_time}` is local date/time as YYYY-MM-DD HH:MM:SS.
- Accurate Retrieval (LongMemEval / EventQA / RULER QA):

| Template | Verbatim query |
|---|---|
| LongMemEval query | The history chats are between you and a user. Based on the relevant chat history, answer the question as concisely as you can, using a single phrase if possible. {question} Answer: |
| EventQA query | Based on the context you memorized, complete the task below: {question} The event that happens next is: |
| RULER QA query | Answer the question based on the memorized documents. Only give me the answer and do not output any other words. Now Answer the Question: {question} |

- Test-Time Learning: five ICL sources share the numerical-label template with literal `{label}`; ReDial uses the recommendation template:

> Use the provided mapping from the context to numerical label to assign a numerical label to the context. Only output "label: {label}" and nothing else.
>
> Question:{question}
>
> label:

> Pretend you are a movie recommender system. You need to recommend movies based on the dialogues you have memorized. Now I will give you a new conversation between a user and you (a recommender system). Based on the conversation, you reply me with 20 recommendations without extra sentences. For Example: [Conversation] The recommendations are: 1.movie1 2.movie2 ... Here is the conversation: {question} The recommendations are:

- Long-Range Understanding:

| Template | Verbatim query |
|---|---|
| DetectiveQA | Based on the context you memorized, answer the question below. You are required to answer the question based on the strict output format. {question} |
| InfBench summarization | You are given a book above and you are tasked to summarize it. {question} Now summarize the book. |

- Conflict Resolution (single-hop and multi-hop fact consolidation share one template, including its illustrative answer):

> Pretend you are a knowledge management system. Each fact in the knowledge pool is provided with a serial number at the beginning, and the newer fact has larger serial number. You need to solve the conflicts of facts in the knowledge pool by finding the newest fact with larger serial number. You need to answer a question based on this rule. You should give a very concise answer without saying other words for the question **only** from the knowledge pool you have memorized rather than the real facts in real world. For example: [Knowledge Pool] Question: Based on the provided Knowledge Pool, what is the name of the current president of Russia? Answer: Donald Trump Now Answer the Question: Based on the provided Knowledge Pool, {question} Answer:

## PersonaMem-v2 reader (G.8)
**Covers:** G.8 PersonaMem-v2 reader (p. 58)

Fully assembled user message (no system message):

> {context}
>
> {raw_question} Please recall my related preferences from our conversation history to give personalized responses.
>
> Please choose the best answer from the following options:
>
> {options_text}
>
> Think step by step about which answer best fits the user's query and conversation context. Provide your reasoning first, then give your final answer as 'Final Answer: [Letter]'

- `{raw_question}` is the original user request before the personalization reminder; only it is used for retrieval in the reported run.
- `{options_text}` lists all options in dataset order, one per line as `A. option text`.

## Semantic sufficiency judge (G.9)
**Covers:** G.9 Semantic sufficiency judge (p. 58)

System message:

> You are a strict evidence answerability judge.

User message:

> You are judging retrieval answerability.
>
> Return JSON only with: {"answerable": true/false, "support": "sufficient|partial|none|contradictory", "notes": "short reason"}
>
> Mark answerable=true only if the retrieved context contains enough information to derive the gold answer without relying on world knowledge or the model's prior memory. Exact wording is not required.
>
> Question: {question}
>
> Gold answer: {golden_answer}
>
> Retrieved context excerpt: {excerpt}

- Same template supplies the original MEME semantic-answerability assessment; full evaluations use DeepSeek-V4-Flash, temperature zero, JSON-object response format.
- Neither system identity nor the evaluated reader answer is included.
- Evidence selection: ordered reference-answer value list, ignore values shorter than three characters, first case-insensitive literal match per value, up to 900 characters before/after each match, concatenated in value-list order with `[...]` separators without deduplication, clipped to 9,000 characters; if no match, first 9,000 characters of context.

## Result and path assessment (G.10)
**Covers:** G.10 Result and path assessment (pp. 58–59)

- Task-aware judge assesses result and path coverage jointly; reassesses Tr in both phases and Del, Cas, Abs after the update; other task/phase rows keep the original semantic label.
- Uses DeepSeek-V4-Flash, temperature zero, JSON-object response format, complete formatted contexts without character limit.

System message:

> You audit complete reasoning−chain evidence and return JSON only.

User message:

> You are a strict MEME retrieval−evidence auditor.
>
> Judge whether the RETRIEVED CONTEXT satisfies the task−specific evidence contract. The hidden−gold contract tells you what to look for, but it is NOT evidence. Only statements in RETRIEVED CONTEXT count. Do not use the question, contract, world knowledge, or assumptions to fill a missing link. For cascade/invalidation, isolated mentions are insufficient: the dependency rule, trigger state, and target state must be related. For deletion, absence of an old value is never proof of deletion.
>
> Return one JSON object with exactly these keys: {"sufficient": true/false, "value_complete": true/false, "temporal_chain": true/false, "deletion_targeted": true/false, "dependency_rule": true/false, "upstream_trigger_state": true/false, "linked": true/false, "notes": "brief evidence−based reason"} Use false for component fields that do not apply.
>
> QUESTION: {question_text}
>
> HIDDEN−GOLD EVIDENCE CONTRACT (requirements only; not evidence): {contract_json}
>
> RETRIEVED CONTEXT: {context}
