[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Extract Explicit Atomic Facts from the Source Memory Chunk
**In one sentence:** The chunk specifies exact JSON-only prompts for atomic-fact extraction, raw-summary extraction, and graph-link judgment plus the LoCoMo LLM judge and RAW-RAG reader prompts with parsing, scoring, and failure-attribution rules.
## Key points
- Atomic-fact extraction allows at most 6 high-salience facts, each under 28 words, with source quotes under 12 words and entities capped at 5 names.
- Extraction must preserve names, titles, locations, dates, event order, speaker labels, and serial numbers exactly, with larger serial numbers meaning newer facts.
- Raw-summary extraction outputs `summary`, `key_events`, `entities`, `time_order`, and `conflicts_or_updates`, explicitly mentioning serial-number newer/older ordering.
- Graph-link judgment connects chunks only when useful for multi-hop retrieval or joint QA (same entity, event, relationship, evolving state, cause/effect chain, or follow-up), otherwise returning no related chunks.
- LoCoMo judge grades CORRECT/WRONG generously on topic or same date/time-period match, requiring a one-sentence reasoning plus a JSON `{"label": ...}` output.
- Response parsing accepts brace-delimited JSON in the first matching Markdown code block or embedded object, uppercases the label, counts only exact CORRECT as 1, and rejects bare CORRECT/WRONG text with no format-repair retry.
- Scoring uses 3 independent judgments per fixed answer with question-weighted mean 100(3N)⁻¹ ΣΣ y_ir, N=1,540; RAW-RAG verification covers 4,620 judgments per condition (18,480 total) with zero missing slots.
---
## Extract explicit atomic facts prompt
**Covers:** Extract explicit atomic facts from the source memory chunk (rules + JSON schema)

Rules (verbatim):
- "Use only facts directly supported by the text. Do not infer hidden causes."
- "Preserve names, titles, locations, dates, event order, speaker labels, and serial numbers exactly."
- "For conflict−resolution facts, keep the original serial number. Larger serial numbers mean newer facts; do not drop this ordering clue."
- "Return at most 6 high−salience facts for retrieval and question answering."
- "Prefer concrete events, state changes, decisions, locations, dates, names, and conflict/newness cues."
- "Omit generic commentary, style descriptions, duplicate details, and low−value micro−actions when the chunk has many candidates."
- "Keep each fact under 28 words."
- "Keep each source quote under 12 words."
- "Keep entities to at most 5 names."
- "Ignore wrapper instructions such as "I have memorized"; extract from the actual remembered content."
- "Return JSON only."

Required JSON schema:
```json
{
  "facts": [
    {
      "fact": "one concise standalone fact",
      "speaker": "speaker if present, else empty string",
      "time": "time/date if present, else empty string",
      "order": 0,
      "serial_number": "exact serial/newness marker if present, else empty string",
      "entities": ["up to 5 entity names"],
      "source_quote": "short exact quote supporting the fact"
    }
  ]
}
```

Placeholders: `Conversation ID: {conversation_id}`, `Source chunk id: {source_chunk_id}`, `Source chunk index: {source_chunk_index}`, `SOURCE MEMORY CHUNK: {source_memory_chunk}`.

## Raw-summary extraction prompt
**Covers:** Raw-summary extraction (rules + JSON schema)

Rules (verbatim):
- "Use only source−supported information."
- "Preserve event order, entities, dates/times, speaker names, and serial numbers."
- "For conflict−resolution facts, explicitly mention serial numbers and newer/older ordering."
- "Do not replace the raw text; produce a compact structured companion summary."
- "Return JSON only."

Required JSON schema:
```json
{
  "summary": "dense factual summary",
  "key_events": ["ordered event or state update"],
  "entities": ["important entities"],
  "time_order": ["date/time/order/serial cues"],
  "conflicts_or_updates": ["conflicts, revisions, newest facts, if any"]
}
```

Same placeholders: `{conversation_id}`, `{source_chunk_id}`, `{source_chunk_index}`, `{source_memory_chunk}`.

## Graph-link judgment prompt
**Covers:** Graph-link judgment (linking rule + JSON schema)

- "Judge which existing chunks are genuinely related to the new chunk and should be connected by an undirected graph edge."
- "Link chunks only when their connection would be useful for multi−hop retrieval or joint question answering: for example, they describe the same entity, event, relationship, evolving state, cause/effect chain, or a concrete follow−up."
- "Topical or stylistic similarity alone is not enough. Use only the supplied text."
- "It is valid to return no related chunks. Return JSON only."

Required JSON schema:
```json
{
  "related_chunks": [
    {"chunk_index": 0, "reason": "brief source−supported connection"}
  ]
}
```

Placeholders: `New chunk index: {new_chunk_index}`, `NEW CHUNK: {new_chunk}`, `CANDIDATE EXISTING CHUNKS (embedding Top−10): {candidate_existing_chunks}`.

## G.3 LoCoMo LLM judge
**Covers:** G.3 LoCoMo LLM judge (system/user messages, parsing, scoring, failure attribution)

System message (verbatim): "You are an expert grader that determines if answers to questions match a gold standard answer"

User message structure:
- Labels answer as 'CORRECT' or 'WRONG' given (1) question, (2) 'gold' answer, (3) generated answer.
- "The point of the question is to ask about something one user should know about the other user based on their prior conversations."
- Example: "Question: Do you remember what I got the last time I went to Hawaii?" / "Gold answer: A shell necklace" — "you should be generous with your grading − as long as it touches on the same topic as the gold answer, it should be counted as CORRECT."
- Time rule: generous grading for same date/time period even with different format (e.g., "May 7th" vs "7 May") or relative references like "last Tuesday" or "next month".
- Template: "Question: {question} Gold answer: {golden_answer} Generated answer: {generated_answer}"
- "First, provide a short (one sentence) explanation of your reasoning, then finish with CORRECT or WRONG." / "Do NOT include both CORRECT and WRONG in your response." / 'Just return the label CORRECT or WRONG in a json format with the key as "label".'
- Wording preserves Mem0 and EverMemOS grading prompts [4, 10]; fields `{golden_answer}` and `{generated_answer}` substituted.

Response parsing and scoring:
- Judge requests use temperature zero without JSON-only response constraint.
- Parser selects brace-delimited object in first matching Markdown code block (optional json tag); else first non-nested brace-delimited object with quoted label key, including embedded in explanatory text; else parses whole whitespace-trimmed response as JSON.
- Selected text must decode to object; label stripped and uppercased; only exact CORRECT scores 1; explanatory text around valid JSON accepted; bare CORRECT/WRONG rejected.
- WRONG scores 0; empty/malformed/missing/unusable labels and other labels score 0, as do request exceptions; all outcomes stay in denominator; no format-repair retry at evaluator level.
- "Three independent judgments are requested per fixed answer, and the reported accuracy is their question-weighted mean, 100(3N )−1 ∑iN=1 ∑3r=1 yir , with N = 1,540 and yir ∈ {0, 1}."

Failure attribution:
- Historical records contain binary scores; raw responses and per-judgment parse/request status unavailable; zero may be valid WRONG, formatting failure, or failed request.
- For four RAW-RAG conditions in Tables 10 and 11: all 4,620 expected binary judgments per condition verified (18,480 total), zero missing slots.
- Zero-score counts: 505 and 291 for text-embedding-3-small conditions, and 502 and 252 for Qwen3 conditions, in GPT-4o-mini/GPT-4.1-mini reader order; format failures bounded between zero and each zero-score count; scores reported unchanged.

## G.4 LoCoMo reader
**Covers:** G.4 LoCoMo reader (structured reasoning prompt, 7 steps + FINAL ANSWER)

- "The standard RAW-RAG reader receives the following structured reasoning prompt as one user message, without a separate system message."
- "Evaluation uses the text following FINAL ANSWER:, or the full response if that marker is absent."
- Header: "You are an intelligent memory assistant tasked with retrieving accurate information from episodic memories."
- Context: "You have access to episodic memories from conversations between two speakers. These memories contain timestamped information that may be relevant to answering the question."
- Must follow structured Chain-of-Thought, synthesize across memories, perform logical inference and state connections rather than dismissing them as speculation.

Critical requirements (verbatim):
1. 'NEVER omit specific names − use "Amy's colleague Rob" not "a colleague"'
2. "ALWAYS include exact numbers, amounts, prices, percentages, dates, times"
3. 'PRESERVE frequencies exactly − "every Tuesday and Thursday" not "twice a week"'
4. "MAINTAIN all proper nouns and entities as they appear"

Response format steps:
- STEP 1: RELEVANT MEMORIES EXTRACTION — list each related memory with timestamp.
- STEP 2: KEY INFORMATION IDENTIFICATION — names, numbers/quantities, dates/times, frequencies, other entities.
- STEP 3: CROSS−MEMORY LINKING — shared entities, connections (e.g., "Memory 1 mentions A moved from hometown → Memory 2 mentions A's hometown is LA → Therefore A moved from LA"), inferred facts.
- STEP 4: TIME REFERENCE CALCULATION — e.g., "last year" from May 2022 → "2021".
- STEP 5: CONTRADICTION CHECK — conflicting info and resolution by most recent/reliable.
- STEP 6: DETAIL VERIFICATION CHECKLIST — names, locations, numbers, frequencies, dates/times, proper nouns.
- STEP 7: ANSWER FORMULATION, then "FINAL ANSWER:" with concise answer preserving all details.
- Placeholders: `{context}`, `Question: {question}`.

**Covers:** chunk 20-extract-explicit-atomic-facts-from-the (pp. 50–53 in extracted text); plan row 20: Prompt/procedure for extracting explicit atomic facts
