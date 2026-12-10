> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Other methods, including ColBERT (full retrieval),
**In one sentence:** BERT raises MRR@10 by almost 7% but costs tens of thousands of milliseconds per query while NLU-augmented BM25 saves latency at a large precision loss, so ColBERT proposes contextualized late interaction — separately-encoded query/document embeddings scored by summed MaxSim — to keep fine-grained matching with offline document encoding, vector-index full-collection retrieval, 170× speedup and 14,000× fewer FLOPs for re-ranking, and 9M-passage indexing in ~3 hours.
## Key points
- Other methods including ColBERT (full retrieval) directly retrieve the top-1000 results from the entire collection, rather than only re-ranking term-based output.
- BERT raises MRR@10 by almost 7% against the best previous methods but increases latency by up to tens of thousands of milliseconds even with a high-end GPU, while even 100ms of added response time is known to harm user experience and measurably diminish revenue [17].
- NLU-augmented BM25 methods — Nogueira et al. [26, 28] expanding documents with NLU-generated queries before BM25 indexing, and Dai & Callan [2] replacing BM25 term frequency with NLU-estimated term importance — cut latency but reduce precision substantially relative to BERT.
- Under late interaction, query q and document d are separately encoded into two sets of contextual embeddings and relevance is evaluated with cheap, pruning-friendly computations that enable ranking without exhaustively evaluating every candidate.
- Interaction-based rankers (Figure 2 (b) and (c)) tend to be superior for IR tasks [8, 21], while representation-focused rankers (Figure 2 (a)) isolate q–d computation so document representations can be precomputed offline [41].
- Every query embedding interacts with all document embeddings via a MaxSim operator computing maximum similarity (e.g., cosine), summed across query terms; this shifts document encoding offline, amortizes query encoding once across all ranked documents, and enables vector-similarity indexes (e.g., [1, 15]) for direct top-k full-collection retrieval with substantially better recall.
- ColBERT serves queries in tens or few hundreds of milliseconds; as "ColBERT (re-rank)" it delivers over 170× speedup and requires 14,000× fewer FLOPs than existing BERT-based models while beating every non-BERT baseline, and it indexes the 9M-passage MS MARCO collection in about 3 hours on a single four-GPU server with a footprint as small as a few tens of GiBs.
---
## BERT effectiveness–latency tradeoff
> "As the figure shows, BERT considerably improves search precision, raising MRR@10 by almost 7% against the best previous methods; simultaneously, it increases latency by up to tens of thousands of milliseconds even with a high-end GPU."

| Measure | Value (from chunk) |
|---|---|
| MRR@10 gain vs best previous methods | almost 7% |
| Latency increase | up to tens of thousands of ms, even with high-end GPU |
| User-impact threshold | as little as 100ms raises response time, impacts experience and measurably diminishes revenue [17] |

## NLU-augmented traditional retrieval
> "To tackle this problem, recent work has started exploring using Natural Language Understanding (NLU) techniques to augment traditional retrieval models like BM25 [32]."

- Nogueira et al. [26, 28] expand documents with NLU-generated queries before indexing with BM25 scores.
- Dai & Callan [2] replace BM25's term frequency with NLU-estimated term importance.
- Claim: "Despite successfully reducing latency, these approaches generally reduce precision substantially relative to BERT."

## Late interaction proposal
> "To reconcile efficiency and contextualization in IR, we propose ColBERT, a ranking model based on contextualized late interaction over BERT."

> "Under late interaction, q and d are separately encoded into two sets of contextual embeddings, and relevance is evaluated using cheap and pruning-friendly computations between both sets—that is, fast computations that enable ranking without exhaustively evaluating every possible candidate."

## Figure 2 neural matching paradigms
- Figure 2 (a), representation-focused rankers: "independently compute an embedding for q and another for d and estimate relevance as a single similarity score between two vectors [12, 41]."
- Figure 2 (b), interaction-focused rankers: "model word- and phrase-level relationships across q and d and match them using a deep neural network (e.g., with CNNs/MLPs [22] or kernels [36])" and in the simplest case "feed the neural network an interaction matrix that reflects the similiarity between every pair of words across q and d."
- Figure 2 (c), BERT-style paradigm: "models the interactions between words within as well as across q and d at the same time, as in BERT's transformer architecture [25]."
- Tension stated: "These increasingly expressive architectures are in tension. While interaction-based models (i.e., Figure 2 (b) and (c)) tend to be superior for IR tasks [8, 21], a representation-focused model—by isolating the computations among q and d—makes it possible to precompute document representations offline [41], greatly reducing the computational load per query."
- Figure 2 (d), ColBERT: "every query embedding interacts with all document embeddings via a MaxSim operator, which computes maximum similarity (e.g., cosine similarity), and the scalar outputs of these operators are summed across query terms."
- Consequences claimed: exploit deep LM-based representations while "shifting the cost of encoding documents offline and amortizing the cost of encoding the query once across all ranked documents" plus "leverage vector-similarity search indexes (e.g., [1, 15]) to retrieve the top-k results directly from a large document collection, substantially improving recall over models that only re-rank the output of term-based retrieval."

## Efficiency, indexing, and ablation claims
> "As Figure 1 illustrates, ColBERT can serve queries in tens or few hundreds of milliseconds."

| Claim | Exact number / condition (from chunk) |
|---|---|
| ColBERT (re-rank) speedup vs existing BERT-based models | over 170× speedup |
| FLOPs reduction vs BERT-based models | 14,000× fewer FLOPs |
| Effectiveness vs non-BERT baselines | more effective than every non-BERT baseline (§4.2 & 4.3) |
| MS MARCO indexing time | 9M passages in about 3 hours, single server with four GPUs (§4.5) |
| Index space footprint | as little as few tens of GiBs, retaining effectiveness |
| Ablation (§4.4) | late interaction, MaxSim implementation, and crucial BERT-encoder design choices are all essential to effectiveness |
| Full retrieval mode | directly retrieves top-1000 results from the entire collection |

## Main contributions
> "Our main contributions are as follows."

1. "(1) We propose late interaction (§3.1) as a paradigm for efficient and effective neural ranking."
2. "(2) We present ColBERT (§3.2 & 3.3), a highly-effective model that employs novel BERT-based query and document encoders within the late interaction paradigm."
3. "(3) We show how to leverage ColBERT both for re-ranking on top of a term-based retrieval model (§3.5) and for searching a full collection using vector similarity indexes (§3.6)."
4. "(4) We evaluate ColBERT on MS MARCO and TREC CAR, two recent passage search collections."

**Covers:** Introduction tail: prior neural rankers, BERT cost tradeoff, and ColBERT contributions.
