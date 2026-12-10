[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Case Study Session Questions, Error Analysis, and Prompts
**In one sentence:** A Session 16 photo-level case study shows question-level judging over 21 session questions, post-training errors fall on all three benchmarks with visual/temporal/answering-side errors remaining, and the manager, revision proposer, answer agent, and judge prompts define the memory and evaluation loop.
## Key points
- Figure 14 covers a held-out Mem-Gallery history where Liam shares 17 photos in Session 16, with green frames marking the two photos that questions ask for by description.
- The species question is asked once for each of four photos of the bird not in the history, and the figure rows include all six questions that SC-GRPO misses.
- The last row of Figure 14 counts the 21 questions about the session with a judge score of at least 0.5, reported as 15 of 21 judged correct versus 21 of 21.
- After training, fewer answers fall below the judge threshold of 0.5 on all three benchmarks (Fig. 15), with count changes from MemRSI -Env of −15 (−33%) on Mem-Gallery, −55 (−16%) on MemEye, and −50 (−18%) on LoCoMo.
- Among remaining errors, visual choice and counting dominate on MemEye, while LoCoMo shows more temporal and answer-side reasoning errors, and refusals on supported questions stay rare at every stage.
- The manager prompt uses State/History/Records layers (entity_overview, entity_episode, atomic memories), ADD as the normal operation, and one atomic visual_observation memory per useful image.
- The answer agent must use only retrieved memory plus deduplicated chronological source-round evidence, preferring original evidence when a summary conflicts, and relying on the most recent information for the same event.
- The judge scores answers 0, 0.25, 0.5, 0.75, or 1 against ground truth and outputs strictly `{"score": <...>, "reasoning": "<short explanation>"}`.
---
## Session 16 photo-level records (Figure 14)
**Covers:** Figure 14, Session 16, 21 questions about the session

Top: the 17 photos Liam shares in Session 16; green frames mark the two photos that questions ask for by description. Middle: the notes each manager stores for the session (1). Bottom: questions about the session (2).

| Item | Detail from chunk |
|---|---|
| Photos shared in Session 16 | 17 photos by Liam |
| Photos asked for by description | 2 photos, marked with green frames |
| Species question | Asked once for each of four photos of the bird not in the history |
| SC-GRPO misses shown | Rows include all six questions that SC-GRPO misses |
| Judge threshold row | Last row counts the 21 questions about the session with judge score ≥ 0.5 |
| Reported correct counts | "15 of 21" and "21 of 21" judged correct |

## Error analysis (Figure 15)
**Covers:** Appendix D, Error Analysis, Figure 15, answers below 0.5

> "After training, fewer answers fall below the judge threshold on all three benchmarks (Fig. 15). Among the remaining errors, visual choice and counting dominate on MemEye, while LoCoMo shows more temporal and answer-side reasoning errors. Refusals on questions the evidence supports stay rare at every stage. These error types arise when the answer agent must discriminate fine visual details or reason over time from the retrieved evidence, suggesting that part of the remaining gap lies on the answering side rather than in the stored memory."

Error-type legend in figure: "No clue in Top-10 provenance", "Choice/count error", "Other reasoning/wording", "Unsupported refusal", "Temporal error", "No clue annotation". Each answer has one type. "No clue in Top-10 provenance" means the annotated source round was not retrieved; "No clue annotation" means questions without an annotated source round. Memory comes from the Mem-Gallery-trained policy.

| Benchmark | Change from MemRSI -Env (answers below 0.5) | Counts shown |
|---|---|---|
| (a) Mem-Gallery | −15 (−33%), from 46 | 46 shown |
| (b) MemEye | −55 (−16%), 353 shown; 305 and 298 also shown; 50, 31 shown | 400, 353, 305, 298, 50, 31, 300, 200, 100 |
| (c) LoCoMo | −50 (−18%), 277 shown; 238 and 227 shown | 300, 277, 238, 227, 200, 100 |

## Prompts
**Covers:** Appendix E, Prompts — manager, revision proposer, answer agent, judge

Key excerpt note (verbatim): "Key excerpts of the prompts of the manager, revision proposer, answer agent, and judge are shown below; [. . . ] marks omitted passages, wording is condensed in places, and {braces} mark inputs filled at run time. In the manager prompt, entity_overview, entity_episode, and atomic memories form the State, History, and Records layers of the memory bank."

### Memory manager
Priorities, in order:
- "Preserve useful information faithfully. Never destroy meaningful historical evidence."
- "Store each independently useful coherent fact, event, list, decision, procedure, or state transition as a fine-grained atomic memory."
- "Keep entity identity consistent across sessions."
- "Represent meaningful corrections and state transitions explicitly."
- "Preserve exact provenance and image metadata."

Three-layer design:
- "Every substantive information unit in the incoming dialogue must be represented by at least one grounded atomic memory."
- "For each main entity or coherent thread that meaningfully develops in the current session, ADD at most one entity_episode memory describing what happened to or about that entity in this session."
- "entity_overview is a compact current-state anchor for a canonical entity. It is not the entity's event history and does not replace entity_episode or atomic memories."

Operation rules: "ADD is the normal operation for new information. UPDATE is rare." Correction means "the old claim was actually wrong" → "UPDATE the exact incorrect memory." Historical transition means "both the old and new states were true at different times" → "Preserve the old historical memory. ADD a new state_transition memory containing both states and the change time." Also: "Every useful image should normally produce one atomic visual_observation memory."

Output format:
`{"actions": [{"operation": "ADD|UPDATE|DELETE|NOOP", "target_memory_indices": [], "memory": {"text": [. . . ], "metadata": {"memory_type", "main_subject", "source_dialogue_ids", "source_image_ids", "temporal_status", [. . . ]}, "images": [[. . . ]]}}]}`

Input: `Existing memories: [{index}] text: {memory text} metadata: {type, subject, sources} images: {image fields} [. . . ]` and `New incoming conversation: Observation {index} metadata: {session, turn, timestamp} text: {turn text} images: {image fields} [. . . ]`

### Revision proposer
> "You are the sole scientific proposer for the next frontier candidate in a controlled Recursive Policy–Harness Evolution experiment for a multimodal personal memory manager trained with online GRPO."
> "Return exactly one high-confidence, bounded, experimentally testable change to the harness. This is not brainstorming, ablation enumeration, or a proposal portfolio. One proposal may couple several implementation details only when they realize one causal hypothesis."
> "Use the appended reports and source as authoritative evidence."
> "Choose the single approach best supported by the evidence."
> "Preserve [. . . ] the frozen evaluation."
> "Specify the change mathematically or procedurally, [. . . ] and what formal result would retain it. Return one JSON object with the keys title, hypothesis, measured_bottleneck, algorithm, [. . . ]"
> "{evidence packet: protocol, retained and rejected round reports, training configuration and metrics, harness source}"

### Answer agent
System: "You are an AI assistant evaluated on multimodal long-term conversational memory." Rules: "If multiple pieces of information about the same event appear in the conversation, always rely on the most recent information." / "Only answer using information contained within the multimodal conversation. Do not hallucinate. Always remain consistent and grounded in the dialogue history."

User: "The retrieved memory contents are as follows: [Memory {index}] timestamp: {timestamp} memory_content: {memory text} image_id: {image id} image_content: {image} [. . . ]" plus "Original source-round evidence for the retrieved memories follows. These are deduplicated original conversation rounds, ordered chronologically. Use them to verify the memory summaries; if a summary conflicts with its source round, prefer the original evidence. [Evidence Round {dialogue id}] related_memories: [{memory indices}] timestamp: {timestamp} {original round} [. . . ]" and "Your task is to answer the question [. . . ] with the help of memory content." / "The current question is as follows: {question}"

### Judge
User: "You are an impartial judge evaluating the memory capabilities of an AI assistant with the question-answering task. Your task is to compare the Assistant's Answer against the Ground Truth and assign a score of 0, 0.25, 0.5, 0.75, or 1."

- `Score 0 (Incorrect / Miss): The answer contradicts the Ground Truth.`
- `Score 0.25 (Poor / Tangential): The answer touches on the topic but misses the core entity or key value required.`
- `Score 0.5 (Partial / Vague): The answer captures the main entity or concept correctly but misses a part of the required supporting details.`
- `Score 0.75 (Good / Minor Imperfection): It misses only minor details that do not alter the main truth.`
- `Score 1 (Correct / Exact): The answer is accurate, precise, and confident.`

Input/output: `Question: {question} Ground Truth: {reference answer} Assistant Answer: {model answer}` → `Output strictly in the following JSON format: {"score": <0, 0.25, 0.5, 0.75, or 1>, "reasoning": "<short explanation>"}`
