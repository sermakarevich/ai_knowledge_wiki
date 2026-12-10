> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context-Length Policies
**In one sentence:** Main RAW-RAG has no evidence-token cap or head–tail clipping with full inputs retried verbatim on overflow, while SimpleMem/Memora, Full-context, and the 5k interventions use explicit prefix/expansion-aware budgets, and Appendices C.1–C.5 formalize coverage/utilization, write-policy controls, and memory-management ablations.
## Key points
- Main RAW-RAG conditions have no additional evidence-token cap and no automatic head–tail clipping after turn expansion; in all seven examined benchmark–model conditions saved reader evidence is identical to assembled retrieval evidence with no recorded answer-generation error responses.
- Overflow policy submits the full input plus a separate output allowance, and if a provider rejects an oversized request the default three-attempt retry resends the same input, scoring exhaustion as an answer-generation failure.
- SimpleMem and Memora use a 100,000-token evidence cap that keeps the beginning in order, clips at the token boundary, omits a truncation marker, uses the reader's recognized tiktoken encoding falling back to o200k_base, and excludes the question and fixed prompt.
- The local Full-context condition budgets the assembled request within 128,000 tokens, reserving 4,096 output tokens and a 256-token margin, keeping approximately equal character-length prefixes and suffixes with an explicit truncation marker, and failing if prompt plus question alone cannot fit.
- The two 5k interventions freeze retrieved items and budget only formatted evidence display including headers/separators under 5,000 o200k_base tokens with no truncation marker and outer prompt/question outside the budget, using prefix-only versus expansion-aware (disable turn expansion first, then prefix fallback) rules.
- Memory-management ablations share a 256-token window / 32-token overlap, text-embedding-3-small, retrieve-128, rerank, top-15 pipeline with gpt-4o-mini-2024-07-18 at temperature zero, differing only in atomic-fact replacement (≤6 facts, ≤28 words each, ≤12-word quotes) versus raw+summary augmentation versus graph expansion (32 seeds plus all one-hop neighbors).
- Coverage is `C̄s = 1/N Σ Cis` and utilization is `Ūs = Σ Cis Yis / Σ Cis` (undefined when no question is sufficient), with `C̄s Ūs` as sufficient-set score and `N⁻¹ Σ (1−Cis)Yis` as outside-sufficient-set accuracy, plus Mem0 proposed-versus-effective mutation audit over 500 LongMemEval conversations.
---
## B.3. Context-length policies
**Covers:** Appendix B.3, pp.31–32

> "The following rules distinguish ordinary reader-input assembly from the explicit context-budget interventions."

Actual evidence-length distributions and resulting capped scores are reported in Appendix A.4.

### Truncation and overflow (main RAW-RAG)
- No additional evidence-token cap and no automatic head–tail clipping after turn expansion.
- In all seven examined benchmark–model conditions, the saved reader evidence is identical to the assembled retrieval evidence, with no recorded answer-generation error responses.
- Reader receives evidence plus task prompt and question; configured output allowance is separate.
- Pipeline submits full input with that allowance.
- If provider rejects oversized request, default three-attempt retry resends the same input.
- Request exhausting these attempts is scored as an answer-generation failure.

### Other explicit policies
| Condition | Budget | Rule |
|-----------|--------|------|
| SimpleMem and Memora | 100,000-token evidence cap | Keep beginning of assembled context in existing order, clip at token boundary, omit truncation marker; uses reader's recognized tiktoken encoding, falling back to o200k_base; cap excludes question and fixed prompt |
| Local Full-context | 128,000 tokens total, reserve 4,096 output + 256 margin | When needed keep approximately equal character-length prefixes and suffixes of history, insert explicit truncation marker, check resulting request length; fail if prompt and question alone cannot fit |
| MEME complete-store packing | specified separately | See Appendix C.5 |

## C. Diagnostic Procedures and Statistical Methods
**Covers:** Appendix C intro, p.32

> "This appendix defines the diagnostic procedures and statistical methods used in our analyses."

Formalizes evidence coverage, utilization, executable-path retention; describes memory-management ablations, write-policy and context-budget interventions, source-oracle and complete-store controls; clarifies limits of interpretation; specifies paired tests, bootstrap CIs, and multiple-comparison corrections.

## C.1. Coverage, utilization, and path retention
**Covers:** Appendix C.1, p.32

For question `i` and system `s`, `Cis ∈ {0,1}` indicates assessed evidence sufficiency and `Yis ∈ [0,1]` is evaluated answer score:

```
C̄s = 1/N Σi Cis ,  Ūs = Σi Cis Yis / Σi Cis    (4)
```

- Utilization is undefined if no question is judged sufficient.
- Product `C̄s Ūs` is score contributed by questions with sufficient evidence.
- Total accuracy additionally includes `N⁻¹ Σi (1 − Cis)Yis`.
- Correct answers outside sufficient set may reflect sufficiency-label errors, partial evidence, prior knowledge, or guessing.
- Official macro-averages use different weights.
- MemoryAgentBench uses semantic sufficiency judgments; MEME task-specific assessment checks required values, temporal cues, deletion evidence, and dependency triggers.
- Deletion coverage requires an explicit deletion event.
- For chain-sensitive after-state questions, result coverage and executable-path coverage are judged separately.
- Conditional path retention is the fraction of result-covered questions whose context also contains the required path.
- Paired uncertainty estimates in Appendix A.5.1; statistical procedures in Appendix C.6.

Task-specific sufficiency:

| Task | Requires |
|------|----------|
| ER | target value |
| Agg | all aggregated values |
| Tr | all aggregated values + chronology |
| Del-after | explicit deletion event |
| Cas-after | new target, dependency rule, upstream trigger |
| Abs-after | old target, dependency, invalidating trigger |

## C.2. Write-policy and evidence controls
**Covers:** Appendix C.2, p.32–33

Mem0 mutation audit:
- Distinguishes emitted decisions, returned actions, and persisted history records.
- Proposed mutation rates count UPDATE and DELETE decisions relative to all emitted decisions, including NONE.
- Effective update must have persisted record with available old and new text that differ; persisted deletion also counts as effective mutation.
- Effectiveness is defined by persisted text changes.
- In ADD/NONE-only intervention, proposed updates become additions and proposed deletions become no-ops.
- Figure 2 orders all 500 LongMemEval conversations by proposed mutation rate, pairing each proposed rate (orange) with effective rate (blue).
- Experiment tests usefulness of that mutation policy for downstream QA.

Evidence interventions: candidate sets, selection rules, packing budgets, and reader instructions for answer-location source oracle and gold-informed complete-store diagnostic are specified below (see C.5).

## C.3. Memory-management ablations
**Covers:** Appendix C.3, pp.33–34

Three variants in Table 5 reuse RAW-RAG retrieval and reader stack, changing representation built at ingestion or candidate set passed to reranking. Shared defaults:

- Tokenize each conversation into 256-token windows with 32-token overlap
- Embed with text-embedding-3-small
- Retrieve 128 highest cosine-similarity candidates
- Rerank with same cross-encoder
- Pass final 15 items to reader
- All LLM calls for these operations use gpt-4o-mini-2024-07-18, temperature zero, JSON object containing only requested fields; malformed or empty outputs retried, repeated failure aborts build

Atomic facts:
- Per raw window, extractor returns at most six standalone facts.
- Each fact contains fact text, speaker, time, within-window order, serial/newness marker, up to five entities, short supporting quote.
- Restricted to information explicitly supported by window; names, dates, speaker labels, event order, serial numbers preserved.
- Each fact capped at 28 words; each source quote at 12 words.
- Raw window replaced in searchable index by one retrieval item per fact, retaining source-window identifier and token span, rendered with fact fields and provenance before embedding.
- Does not present original window as reader evidence.

Raw summary:
- Per raw window, companion summary with five fields: dense factual summary, ordered key events, important entities, temporal or serial-order cues, conflicts or updates.
- Searchable item contains both complete raw window and structured summary, so summary augments rather than replaces source text.
- Retains source-window identifier and token span.
- Changes indexed text and embedding while preserving raw evidence in each retrieved item.

Graph-expanded raw:
- Graph nodes are original raw windows.
- During ingestion, each new window compared by embedding similarity with up to ten nearest earlier windows.
- LLM selects genuinely related candidates and returns short reason per accepted link.
- Links accepted only from candidate set, stored as undirected edges though created from earlier window to new window.
- At query time, question embedding selects 32 seed windows; candidate set expanded by adding every one-hop neighbor of each seed; no positive candidate cap in evaluated configuration.
- Expanded raw windows (not graph descriptions) reranked; top 15 shown to reader; graph cues disabled in reader context.
- Changes candidate recall but preserves reader-visible source text.

Shared configuration:
- Separate local, conversation-scoped indices.
- Concurrent ingestion with maxima 80 (atomic facts), 16 (raw summaries), 32 (graph-expanded raw).
- Embeddings in batches of 128.
- MemoryAgentBench condition disables display-time turn expansion and treats each prepared fact as complete message with no overlap; other benchmarks retain ordinary display-time policy.
- Exact prompts and JSON schemas in Appendix G.2.

## C.4. Context-budget interventions
**Covers:** Appendix C.4, pp.33–34

Two 5k interventions start from original retrieved items and alter only display and packing; outer prompt and question outside budget; results per display policy and systems in Appendix A.4.

Prefix-based truncation:
- Freezes retrieved evidence, applies 5,000-token ceiling to formatted evidence including headers and separators, using o200k_base.
- Preserves longest prefix of complete ranked entries that fits; stops at first non-fitting entry.
- If first entry alone too long, keeps that entry's first 5,000 tokens (sole partial-entry case).
- Resulting prefix passed to reader without truncation marker, remaining budget unused.

Expansion-aware budgeting:
- Freezes selected top-15 chunks and ordering for main GPT-4o-mini LoCoMo and MEME conditions and GPT-4.1-mini LongMemEval condition.
- Evidence already within 5,000 o200k_base tokens left verbatim.
- For each over-budget question, first disable turn expansion for all selected chunks and display original token-window text including headers/separators.
- If still over ceiling, fallback is longest prefix of complete entries in existing display order, with token-prefix clipping only when first entry alone exceeds budget.
- Same prefix rule as six-system intervention, including omission of truncation marker.
- MEME uses chronological order; LoCoMo and LongMemEval use relevance order.
- No deduplication or task-specific readout instruction added; ceiling excludes outer prompt and question.

## C.5. Complete-store and oracle evaluations (partial)
**Covers:** Appendix C.5, p.34 (chunk truncates mid-sentence)

> "The following diagnostic conditions provide source-oracle evidence or gold-informed access to the complete store and its raw control."

Answer-location source oracle (Table 2):
- Supplies all annotated supporting sessions at or before question's cutoff, in chronological order.
- Selection uses neither question, gold answer, nor entity values to choose among those sessions; no token cap or truncation.
- Non-Abs tasks use standard reader prompt; Abs alone uses value-free dependency-validity instruction in Appendix G.11.

Complete-store access:
- Denotes native retrieval by N, complete-store condition by C, raw-evidence control by R.
- Complete-store condition replaces native retrieval with gold-informed selection over exported persisted representations.
- Raw control filters phase-visible [chunk truncates here].

**Covers:** Appendix B.3–C.5, pp.31–34 (C.5 truncated in chunk at "filters phase-visible")
