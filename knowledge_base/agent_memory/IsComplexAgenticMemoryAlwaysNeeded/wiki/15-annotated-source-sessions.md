[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Annotated Source Sessions and Complete-Store Diagnostic
**In one sentence:** The MEME complete-store diagnostic packs gold-selected, phase-eligible evidence from 34 annotated source sessions into a nominal 5,000-token budget plus task policy to compare stored information against native retrieval.
## Key points
- Both raw-control and store conditions use the same 34 annotated source sessions with the same gold fields within a nominal 5,000-token context budget plus the Appendix G.12 task policy.
- The task policy supplies phase, task type, target identifiers, and transition semantics, including an after-phase Abs branch stating the upstream entity changed without a replacement target, and is value-free.
- Gold-informed selector ranks stored objects by `s(m) = sum_h (4 + min(4, |h|/3)) + 2|words(m) ∩ Q| / max(1,|Q|)` (Eq. 5) with no retrieval-similarity term, admitting only objects with a phrase hit or query-word overlap.
- "Complete" means enumerating persisted reader-visible representations per Table 33, filtered by provenance (nonempty mapped source-session set with max index ≤ question cutoff) with normalized duplicates removed keeping the first export.
- Except EMem's explicit before/after snapshots, exports reflect the final store filtered by source metadata, so overwritten or deleted objects are unavailable and survivors may contain later revisions, especially for Mem0 which maps creation time.
- Packing uses o200k_base counting with policy tokens reserved first: ordinary blocks keep a token prefix of an oversized first block then skip-and-continue, RAG chunks are indivisible and source-ordered, EMem chronological packers skip non-fitting EDUs without truncation, and the raw control truncates an oversized first session.
- The no-cap budget relaxation removes only the 5,000-token stopping condition while preserving candidate sets, scores, order, policy, reader model, and scoring, with byte-identical inputs reusing answers and changed inputs answered by GPT-4o-mini-2024-07-18 with fingerprint and prompt-token verification.
---
## Gold-informed selection and ranking
**Covers:** pp. 34–35, selection and Eq. (5)

The selector matches each question to its annotated task and collects target-entity before values, plus after values and history for after-phase questions; it also collects before/after values of a cascade source when present, the question's annotated entity values, the expected answer, and target/cascade entity names with underscores replaced by spaces. Strings are lowercased, normalized to word sequences, and deduplicated.

> "For a stored object m, let H(m) be the set of normalized phrases occurring as substrings and let Q be the question's word set."

| Symbol | Meaning |
|---|---|
| `H(m)` | Normalized gold phrases occurring as substrings in object m |
| `Q` | Question word set |
| `\|h\|` | Word count of phrase h |

> "s(m) = sum_{h in H(m)} (4 + min(4, |h|/3)) + 2|words(m) ∩ Q| / max(1, |Q|) , (5)"

> "where |h| counts words. No retrieval-similarity term contributes to this complete-store ranking."

Objects without a phrase hit or query-word overlap are not selected; ties in descending score are resolved by enumeration order. Per the chunk: "Gold values and answers guide this offline selector only. The reader's context contains the selected memory text and the task policy." Compared with the answer-location oracle, "selection, context assembly, budget, and readout instructions all change."

## Provenance, snapshots, and eligibility
**Covers:** pp. 35–36, Table 33 and temporal rules

| System | Exported reader evidence | Provenance and scope |
|---|---|---|
| Mem0 [4] | All stored textual memories, excluding auxiliary entity graph | Match each memory to its conversation and map creation time (or recorded timestamp if unavailable) to source session; final local mutable store |
| MemOS [21] | All memories in fine-grained stores used by Native condition, incl. preference, tool, skill memories | Map source-message timestamps to sessions; source-message content excluded from reader text |
| MemU [31] | All item summaries and any nonempty linked category summaries in local stores; no original resource text | Resource timestamps map items to sessions incl. segmented resources; category-item links supply union of source sessions; category visible only after all mapped sources; empty category summaries checked but excluded |
| EMem [59] | All EDUs in the 200 stored before/after snapshots | Use largest completed snapshot when multiple copies exist; snapshot boundaries determine visibility; graph attributes map EDU IDs to sessions for display order; no source transcript appended |
| EverMemOS [10] | Every episode text and atomic-fact text in per-conversation persisted vector-index files | Map original-message timestamps to sessions; original-message content excluded; historical versions unavailable |
| MemMachine [49] | All episodic and semantic memories plus persisted working-memory summaries; episodic text with timestamp/speaker, semantic text as category/name/value | Use episodic source metadata and database citation episodes; uncited semantic features and current summaries conservatively depend on all sessions; citations locate source episodes only |
| RAW-RAG | All stored 256-token chunks with 32-token overlap; embeddings excluded | Chunk turn ranges map through turn timestamps to MEME sessions; exclude chunks crossing cutoff; never crop a chunk or expand into unselected turns |

Eligibility rules verbatim in substance:
- "a candidate must have a nonempty mapped source-session set whose maximum index does not exceed the question cutoff."
- "Normalized duplicate texts are removed, keeping the first exported occurrence."
- "EMem instead uses its actual before/after snapshot and deduplicates within that snapshot."
- "Raw provenance text is used for provenance checks or session mapping, never substituted for an extracted memory."
- "Exported model-control-token literals are escaped as text."

Snapshot limitation:
> "Except for EMem's explicit phase snapshots, exports reflect the final store and are filtered using source metadata. Overwritten or deleted objects are unavailable, and surviving objects may contain later revisions. Mem0 is particularly subject to this limitation because it maps object creation time."

> "Missing or unmappable required provenance invalidates an export unless an explicit conservative rule applies; the MemMachine rule above is an explicit exception for uncited consolidated objects."

> "'Phase-visible' refers to visibility under these export and filtering rules."

## Ordering, truncation, and packing
**Covers:** pp. 35–36, budget and packing rules 1–4

Counting: "The diagnostic uses o200k_base token counting and reserves the task-policy tokens before evidence packing. The nominal 5,000-token budget covers formatted evidence and policy; the outer reader prompt and question are excluded, and the joining newline is added afterward."

1. Ordinary memory objects (Mem0, MemOS, MemU, EverMemOS, MemMachine): "present separately delimited memory blocks in gold-relevance order. If the first block exceeds the available evidence budget, retain its token prefix; subsequently skip any non-fitting block and continue to later candidates. Headers count toward the budget."
2. RAG whole chunks: "Add one point to s(m) when a chunk overlaps an annotated phase-visible evidence session, and admit location-matching chunks even without lexical hits." Then "Greedily select fitting chunks by new phrase coverage, then score, then enumeration order; finally display them in source-text order. Skip oversized chunks without truncating them."
3. EMem: "Agg and Del use the ordinary relevance-order packer. ER keeps the full ranked list but packs whole EDUs and then restores chronology. Tr, Cas, and Abs first select a compact set covering each available gold-value phrase once, add at most two target/cascade-label EDUs, and fall back to the first three ranked EDUs if none were selected." Then "Pack fitting whole EDUs, then sort by earliest source session and enumeration order; EDUs without session provenance appear last. This chronological packer skips non-fitting EDUs rather than truncating them." EDUs are elementary discourse units.
4. Raw control: "Among annotated sessions at or before the cutoff, retain sessions with at least one gold-phrase hit; if none match, fall back to all visible annotated sessions. Display selected sessions chronologically. Truncate an oversized first session to the evidence budget; skip later non-fitting sessions and continue." Per the chunk: "This differs both from untruncated answer-location readout and from RAG's indivisible chunk packing."

## Budget relaxation and interpretive limits
**Covers:** p. 36, no-cap intervention and limitations

> "The no-cap intervention removes only the 5,000-token stopping condition from the packers above. It preserves each condition's exported candidate set, gold-informed relevance scores, admission rules, display order, task policy, reader model, and scoring procedure."

Consequences and checks:
- "Thus every admitted candidate appears in the same final display order; the raw control is unchanged because all of its selected evidence already fits."
- "Reader inputs that are byte-identical to the 5,000-token condition reuse the corresponding answer and judgment; changed inputs are answered with the same GPT-4o-mini snapshot."
- "All accepted new reader responses identify the GPT-4o-mini-2024-07-18 snapshot; responses identifying a different model are discarded and the original requests are retried."
- "Each accepted request is checked against its prepared input fingerprint, and its server-reported prompt token count must match the full prepared prompt."
- "No condition exceeds the context window."
- For MemMachine: "16 unchanged inputs reuse historical results and 1,172 inputs receive new reader responses."
- "Intervals use 20,000 paired episode-bootstrap resamples, conditional on the observed outputs."
- "Before-phase gates are recomputed over the full paired set before after-phase task scores and affected-subset scores are formed. The resulting contrasts are reported in Table 30."

Interpretive limitations:
> "The raw-to-store gap reflects both stored information and the process used to present it to the reader. Export coverage and temporal provenance define the candidate evidence; selection, ordering, packing, and reading determine how that evidence is used. The comparison therefore does not isolate information loss during ingestion."

> "Native-to-complete gains likewise combine broader access to stored evidence with changes to task information and readout policy. Relations missed by native retrieval may remain in the store."

> "Task scores in Appendix A.5.2 show where the aggregate comparison needs care: raw evidence scores below 100%, and system rankings vary by task. On MEME Abs, missing evidence can elicit an 'uncertain' answer that receives credit, so a correct answer does not necessarily indicate successful dependency reconstruction."
**Covers:** pp. 34–36 (chunk 15/22)
