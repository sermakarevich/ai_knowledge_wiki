> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix A: The LLM-as-a-Judge prompt and the Mem0 answer-generation prompt

**In one sentence:** The appendix publishes the two prompts behind the evaluation: a lenient CORRECT/WRONG judge prompt adapted from Packer et al. (2023), and the Mem0 answer-generation prompt that gives the model both speakers' timestamped memories plus eight rules (prefer recent memories, convert relative dates, answer in 5–6 words).

## Key points
- The LLM-as-a-Judge prompt adapts elements from the prompt released by Packer et al. (2023).
- The judge labels a generated answer "CORRECT" or "WRONG" given a question, a gold (ground-truth) answer and the generated answer.
- The judge is told to be generous: a longer generated answer counts as CORRECT if it touches on the same topic as the gold answer.
- For time questions, relative references ("last Tuesday", "next month") and different formats ("May 7th" vs "7 May") count as CORRECT if they point to the same date or period.
- The judge gives a one-sentence explanation, then returns only the label as JSON with the key "label"; including both labels would break the evaluation script.
- The Mem0 results-generation prompt supplies memories for two users (`{speaker_1_memories}`, `{speaker_2_memories}`) and the `{question}`.
- Its 8 instructions include: use timestamps, prefer the most recent memory when memories contradict, convert relative time to absolute dates, and keep the answer under 5–6 words.
- The same results-generation prompt is reused for the second variant (the page ends with "(same as previous)").

---

## Prompt template for LLM-as-a-Judge
Task: label an answer to a question as "CORRECT" or "WRONG". Inputs: (1) a question posed by one user to another, (2) a "gold" ground-truth answer, (3) a generated answer to score.

- The question asks about something one user should know about the other from prior conversations. The gold answer is usually short, for example:
  - Question: "Do you remember what I got the last time I went to Hawaii?"
  - Gold answer: "A shell necklace"
- "The generated answer might be much longer, but you should be generous with your grading - as long as it touches on the same topic as the gold answer, it should be counted as CORRECT."
- For time questions the gold answer is a specific date, month or year. The generated answer may be longer or use relative references, but is CORRECT if it refers to the same date or period, even if the format differs.
- Slots filled in: `{question}`, `{gold_answer}`, `{generated_answer}`.
- Output: a short (one sentence) explanation, then CORRECT or WRONG. Do NOT include both. Then "Just return the label CORRECT or WRONG in a json format with the key as 'label'."

## Prompt template for results generation (Mem0)
Role: "an intelligent memory assistant tasked with retrieving accurate information from conversation memories."

**# CONTEXT:** The model has memories from two speakers in a conversation. These contain timestamped information that may be relevant to the question.

**# INSTRUCTIONS:**

| # | Instruction |
|---|---|
| 1 | Carefully analyze all provided memories from both speakers |
| 2 | Pay special attention to the timestamps to determine the answer |
| 3 | For a specific event or fact, look for direct evidence in the memories |
| 4 | If memories contradict, prioritize the most recent memory |
| 5 | For time references ("last year", "two months ago"), calculate the actual date from the memory timestamp. Example: a memory from 4 May 2022 saying "went to India last year" means the trip occurred in 2021 |
| 6 | Always convert relative time references to specific dates, months or years (e.g. "last year" to "2022", "two months ago" to "March 2023") based on the memory timestamp. Ignore the reference while answering |
| 7 | Focus only on memory content from both speakers; do not confuse character names in memories with the actual users who created them |
| 8 | The answer should be less than 5-6 words |

The "# APPROACH (Think step by step)" list, the memory slots and the closing `Answer:` appear after this chunk's heading and are covered in the next page. The slots are `Memories for user {speaker_1_user_id}: {speaker_1_memories}` and `Memories for user {speaker_2_user_id}: {speaker_2_memories}`, then `Question: {question}`.

A second heading, "Prompt Template for Results Generation (Mem0)", follows with only the note "(same as previous)".

**Covers:** Appendix A (Prompts), pp. 18–19: LLM-as-a-Judge template and the Mem0 results-generation template up to the instructions section
