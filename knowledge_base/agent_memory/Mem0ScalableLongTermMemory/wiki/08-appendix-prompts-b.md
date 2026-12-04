> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix B: Answer Prompt Approach, ChatGPT Prompt, Update Algorithm, Baselines

**In one sentence:** The appendix ends the answer prompt with an 8-step "think step by step" procedure over two users' memories and graph relations, then gives the ChatGPT memory-extraction prompt, Algorithm 1 (ADD/UPDATE/DELETE/NOOP memory updates), and short descriptions of the LoCoMo, ReadAgent, MemoryBank, MemGPT and A-Mem baselines.

## Key points
- The answer prompt tells the model to reason in 8 steps, from examining related memories to checking that the final answer is specific and avoids vague time references.
- The prompt is filled per question with four slots: memories and graph relations for speaker 1, memories and graph relations for speaker 2, then the question.
- Step 6 limits the answer to "solely the evidence in the memories", and step 4 asks the model to show its work for relative-time calculations.
- The OpenAI ChatGPT prompt asks it to "extract relevant information from this conversation and create memory entries for each user mentioned", stored with the timestamp. The example is a Caroline/Melanie dialogue dated 8 May 2023.
- Algorithm 1 handles each extracted fact with one of four operations: ADD, UPDATE, DELETE or NOOP.
- Classification order: not semantically similar gives ADD; contradicts gives DELETE; augments gives UPDATE; otherwise NOOP.
- UPDATE replaces an existing memory only if the new fact has more information content than the old one.
- Five baselines are described: LoCoMo (short-term summaries plus long-term observations and a temporal event graph), ReadAgent (pagination, gisting, lookup; documents up to 20 times longer than the context window), MemoryBank (storage, dual-tower retrieval, forgetting), MemGPT (main vs. external context) and A-Mem (linked, evolving notes).

---

## Answer prompt: approach (think step by step)

The chunk begins with the final section of the answer prompt:

| Step | Instruction |
|---|---|
| 1 | First, examine all memories that contain information related to the question |
| 2 | Examine the timestamps and content of these memories carefully |
| 3 | Look for explicit mentions of dates, times, locations, or events that answer the question |
| 4 | If the answer requires calculation (e.g., converting relative time references), show your work |
| 5 | Analyze the knowledge graph relations to understand the user's knowledge context |
| 6 | Formulate a precise, concise answer based solely on the evidence in the memories |
| 7 | Double-check that your answer directly addresses the question asked |
| 8 | Ensure your final answer is specific and avoids vague time references |

The template then supplies its inputs:

```
Memories for user {speaker_1_user_id}:
{speaker_1_memories}

Relations for user {speaker_1_user_id}:
{speaker_1_graph_memories}

Memories for user {speaker_2_user_id}:
{speaker_2_memories}

Relations for user {speaker_2_user_id}:
{speaker_2_graph_memories}

Question:   {question}

Answer:
```

## Prompt template for OpenAI ChatGPT

> Can you please extract relevant information from this conversation and create memory entries for each user mentioned? Please store these memories in your knowledge base in addition to the timestamp provided for future reference and personalized interactions.

The example conversation is a timestamped dialogue (1:56 pm on 8 May, 2023) between Caroline and Melanie. Melanie says she is "swamped with the kids & work", and Caroline says she went to an LGBTQ support group the day before. The chunk elides the rest with "...".

## B. Algorithm

Algorithm 1, "Memory Management System: Update Operations".

- **Input:** a set of retrieved facts F and the existing memory store M = {m1, ..., mn}.
- **Output:** the updated store M'.
- **Loop:** for each fact f in F, `ClassifyOperation(f, M)` picks the operation.

| Operation | Action |
|---|---|
| ADD | Generate a unique ID and add the new fact |
| UPDATE | Find the related memory mi. If InformationContent(f) > InformationContent(mi), replace it with the richer fact |
| DELETE | Find the contradicted memory mi and remove it |
| NOOP | No operation (the fact already exists or is irrelevant) |

`ClassifyOperation` rules, in order:

| Condition | Result | Meaning |
|---|---|---|
| not SemanticallySimilar(f, M) | ADD | New information not present in memory |
| Contradicts(f, M) | DELETE | Information conflicts with existing memory |
| Augments(f, M) | UPDATE | Enhances existing information in memory |
| otherwise | NOOP | No change required |

## C. Selected Baselines

| Baseline | Mechanism in the appendix |
|---|---|
| LoCoMo | Splits memory into short-term and long-term. After each session, agents generate summaries (short-term). Each turn becomes an "observation": a factual statement about a speaker's persona and life events, stored long-term with references to the source dialog turns. Responses use the latest session summary plus retrieved observations, and a temporal event graph tracks causally connected life events between sessions. It targets conversations of hundreds of turns and dozens of sessions. |
| ReadAgent | Three stages: Episode Pagination (segment text at natural cognitive boundaries), Memory Gisting (concise summaries that cut token count), Interactive Lookup (examine gists, then retrieve only the relevant original segments). Handles documents up to 20 times longer than the normal context window. |
| MemoryBank | Memory Storage (conversation logs, hierarchical event summaries, evolving user personality profiles), Memory Retrieval (dual-tower dense retrieval), Memory Updating (a forgetting mechanism: memories strengthen when recalled and decay over time if unused). |
| MemGPT | Operating-system-inspired: a hierarchical memory system, self-directed memory operations and an event-based control flow. "Main context" (like RAM) holds system instructions, recent history and editable working memory. "External context" (like disk) holds unlimited archival data and full histories. The LLM uses function calls to page information in and out, giving "the illusion of infinite context". |
| A-Mem | Agentic memory made of interconnected notes with LLM-generated keywords, contextual descriptions and tags. A new memory retrieves related notes by semantic embeddings, and an LLM links them. Memory evolution updates existing notes as new relevant memories arrive. Retrieval is by semantic similarity. |

**Covers:** Final part of the answer prompt ("APPROACH (Think step by step)"), the ChatGPT prompt template, Appendix B (Algorithm 1), Appendix C (Selected Baselines), pages 20-23.
