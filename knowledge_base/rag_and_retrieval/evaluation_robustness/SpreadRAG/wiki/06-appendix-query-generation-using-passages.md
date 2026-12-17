> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Generating Questions Using the Provided Passages

**In one sentence:** The chunk specifies passage-only versus Closed Book generation and a Qwen-judged required-claim coverage evaluation, and shows that SpreadRAG retrieval still collapses at high evidence spread — Recall@20 99.6% → 28.6% between the lowest and highest spread quintiles in a controlled alignment band — even when query-alignment gaps are comparable.

## Key points

- The passage-grounded instruction quoted at the chunk opening says to answer “questions using the provided passages as your only source of facts”; its user instruction explicitly permitted comparison, synthesis, and conclusions provided every factual statement came from the supplied passages, with a genuinely absent fact noted without preventing an answer to the remaining parts.
- Closed Book used the system instruction “You answer questions from your own knowledge,” and generation was deterministic for all conditions.
- Required-claim extraction produced one required claim per gold passage, independently of the answer model and context condition, by asking a judge for the single most important fact from each passage needed for a complete answer, as a standalone sentence with an explicit entity, in passage order.
- Soft required-claim coverage used a fixed Qwen3.6-27B judge that credited an unambiguous paraphrase as “stated,” but marked a fact not stated when the answer only said the information was unavailable or absent, mentioned the topic vaguely, or gave a conflicting value.
- Required-claim coverage is the query-level fraction of passage-aligned facts marked as stated, so it credits semantically equivalent wording while excluding topic-only mentions, abstentions, and contradictions.
- Evidence spread ρ(Eq) is the smallest angular radius with which any single direction can cover the gold passages for query q, rq is the angle from the query embedding to the farthest gold-passage embedding, and the alignment gap Δq = rq − ρ(Eq) is nonnegative by construction and zero when the query points toward a minimum-radius cap center.
- Using Qwen3-Embedding-4B, the median alignment gap was 21.08° on SpreadRAG, 27.57° on MuSiQue, 30.60° on MultiHopRAG, and 23.90° on FanOutQA, and the Spearman correlation between ρ(Eq) and rq was strongest on SpreadRAG (0.896), followed by FanOutQA (0.768), MultiHopRAG (0.604), and MuSiQue (0.502).
- On SpreadRAG, mean query radius rose from 53.20° in the lowest spread quintile to 76.65° in the highest while Recall@20 fell from 93.88% to 23.67%, and restricting to queries with Δq between 9.2° and 17.5° still gave Recall@20 of 99.6% in the lowest quintile versus 28.6% in the highest, so high-spread queries remain harder to retrieve even at comparable alignment gaps.

---
## Generation with provided passages and Closed Book

The chunk opens mid-sentence with the tail of the passage-grounded instruction:

> “questions using the provided passages as your only source of facts.”

The corresponding user instruction explicitly permitted comparison, synthesis, and conclusions provided that every factual statement came from the supplied passages; a genuinely absent fact was to be noted without preventing the model from answering the remaining parts.

Closed Book used the system instruction:

> “You answer questions from your own knowledge.”

Generation was deterministic for all conditions.

## Required-Claim Extraction and Coverage Evaluation

We extracted one required claim per gold passage, independently of the answer model and context condition.

### Extraction judge

**System.** “You extract, from each evidence passage, the key fact that a complete answer to a question must state. Reply with ONE JSON object only.”

**User.** [QUESTION] [NUMBERED GOLD PASSAGES]

> For each passage, write the single most important fact from that passage needed for a complete answer. Make each fact a standalone sentence with an explicit entity, and return the facts in passage order.

### Soft required-claim coverage judge

We then used a fixed Qwen3.6-27B judge for the soft semantic-matching version of required-claim coverage. The prompt used for soft required-claim coverage was:

**System.** “You check whether a candidate answer actually states specific required facts. Reply with ONE JSON object only.”

**User.** [QUESTION] [CANDIDATE ANSWER] [NUMBERED REQUIRED FACTS]

> For each required fact, decide whether the candidate answer states that fact. An unambiguous paraphrase counts. Mark it not stated when the answer only says that the information is unavailable or absent from the passages, mentions the topic vaguely, or gives a conflicting value. For each fact, return a brief reason, the shortest supporting answer span (or NONE), and a Boolean verdict.

Required-claim coverage is the query-level fraction of these passage-aligned facts marked as stated. This soft criterion credits semantically equivalent wording while excluding topic-only mentions, abstentions, and contradictions.

| Stage | System prompt (verbatim) | Required output |
|---|---|---|
| Extraction | “You extract, from each evidence passage, the key fact that a complete answer to a question must state. Reply with ONE JSON object only.” | One standalone-sentence fact per gold passage, with an explicit entity, in passage order |
| Coverage | “You check whether a candidate answer actually states specific required facts. Reply with ONE JSON object only.” | Per fact: a brief reason, the shortest supporting answer span (or NONE), and a Boolean verdict |

## Evidence Spread and Query Alignment

Evidence spread ρ(Eq) is the smallest angular radius with which any single direction can cover the gold passages for query q. To measure the radius required by the encoded query itself, let rq denote the angle from its embedding to the farthest gold-passage embedding. The alignment gap

Δq = rq − ρ(Eq)

is nonnegative by construction and is zero when the query points toward a minimum-radius cap center.

This distinction lets us ask whether high-spread queries remain harder to retrieve even when their alignment gaps are comparable.

Using Qwen3-Embedding-4B, we measured both quantities on four benchmarks:

| Benchmark | Median alignment gap Δq | Spearman correlation between ρ(Eq) and rq |
|---|---:|---:|
| SpreadRAG | 21.08° | 0.896 |
| MuSiQue | 27.57° | 0.502 |
| MultiHopRAG | 30.60° | 0.604 |
| FanOutQA | 23.90° | 0.768 |

On SpreadRAG, the mean query radius increased from 53.20° in the lowest spread quintile to 76.65° in the highest, while Recall@20 fell from 93.88% to 23.67%. To examine whether this decline persisted at comparable alignment gaps, we restricted the comparison to queries with Δq between 9.2° and 17.5°. Within this band, Recall@20 was 99.6% in the lowest spread quintile and 28.6% in the highest. Thus, even when the encoded query incurred a similar excess radius over the geometric minimum, retrieval recovered a smaller fraction of the gold passages at high spread.

| SpreadRAG comparison | Lowest spread quintile | Highest spread quintile |
|---|---:|---:|
| Mean query radius rq | 53.20° | 76.65° |
| Recall@20 (all queries) | 93.88% | 23.67% |
| Recall@20 (only Δq between 9.2° and 17.5°) | 99.6% | 28.6% |

## Appendix figures across native encoders

The source chunk splits each multi-panel appendix figure into separate panel images; representative first panels are embedded below, and the remaining figure captions are listed so the full set is accounted for without duplicating near-identical small panels.

Figure 10: **Benchmark coverage across native embedding models.** Columns are ordered Arctic-Embed-L, E5-Mistral-7B, EmbeddingGemma-300M, LFM2.5-350M (top row), then Nemotron-3-Embed-1B and Qwen3-Embedding 0.6B, 4B, and 8B (bottom row).

![Figure 10, first panel: benchmark coverage versus evidence spread](images/source-p13-1.png)

Figure 11: **Recall@10 versus evidence spread for all native encoders.** Panel order follows Figure 10.

![Figure 11, first panel: Recall@10 versus evidence spread](images/source-p13-9.png)

Figure 12: **Recall@20 versus evidence spread for all native encoders.**

![Figure 12, first panel: Recall@20 versus evidence spread](images/source-p14-1.png)

Figure 13: **nDCG@10 versus evidence spread for all native encoders.**

Figure 14: **nDCG@20 versus evidence spread for all native encoders.**

Figure 15: **MRR@10 versus evidence spread for all native encoders.**

Figure 16: **MRR@20 versus evidence spread for all native encoders.**

## Worked example: Table 4

Table 4: **Knowledge representation and an applied AI system (m = 2).** Evidence 1 defines the representational components requested by the query, while Evidence 2 identifies the concrete monitoring application. Public query ID: spreadrag_003701.

| Item | Released text (relevant excerpt) |
|---|---|
| Query | How do the foundational components of AI knowledge representation, such as ontologies and knowledge bases, support the development of specialized applications like the opioid sleep monitoring system created by Fullpower and OPOS? |
| Evidence 1 — *Artificial intelligence*, Passage 1891 | A knowledge base is a body of knowledge represented in a form that can be used by a program. An ontology is the set of objects, relations, concepts, and properties used by a particular domain of knowledge. |
| Evidence 2 — *Fullpower Technologies*, Passage 236172 | Fullpower develops an application in conjunction with opioid risk management company OPOS that combines artificial intelligence and sleep sensors to help monitor the effects of opioids on a patient’s sleep cycles. |

The chunk then begins a second example table (“How do hybrid algorithms and local search methods both utilize cycle cutsets to manage complexity in constraint satisfaction problems?”, Evidence 1 *Hybrid algorithm (constraint satisfaction)*, Passage 64234) and ends mid-excerpt, so no further evidence from that example is present in this chunk.

**Covers:** Appendix continuation opening with the provided-passages / Closed Book generation instructions, followed by “Required-Claim Extraction and Coverage Evaluation,” Figures 10–16 (benchmark coverage, Recall@10/@20, nDCG@10/@20, and MRR@10/@20 versus evidence spread for all native encoders), “Evidence Spread and Query Alignment,” Table 4, and the start of the next example table at the chunk boundary.
