[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Table Unionability Score and Filter-and-Verification Query Processing
**In one sentence:** Table unionability is scored as a thresholded maximum weighted bipartite matching over column cosine similarities, and top-k union search is scaled by a filter-and-verification framework that uses LSH/HNSW candidate generation plus cheap greedy lower/upper-bound pruning to avoid exact matching.
## Key points
- Example 4.1 uses tables _S_ (4 columns) and _T_ (3 columns) with column-unionability threshold _τ_ = 0.5; the edge between _s_3 and _t_3 has cosine similarity 0.3 and is discarded.
- The maximum bipartite matching in the example consists of ⟨_s_1,_t_1⟩, ⟨_s_2,_t_2⟩ and ⟨_s_4,_t_3⟩ with total table unionability score _U_(_S_,_T_) = 2.15.
- Exact top-k search by linear scan with a cardinality-_k_ min-heap is expensive because weighted bipartite matching costs O(_n_^3 log _n_), where _n_ is the total number of columns in the two tables.
- Algorithm 3 (Online Query Processing) replaces the linear scan with filter-and-verification: `findCandidates` builds candidate set C (Section 4.2), then LB/UB bounds decide direct insert, direct discard, or exact `Verify`(_S_,_T_) (Section 4.3).
- Candidate generation is high-dimensional similarity search: simHash LSH for cosine similarity, plus HNSW multi-layer proximity-graph search, which improves query time by orders of magnitude and supports the 50M-table WDC corpus.
- Index structures are approximate, so false negatives are possible, but effectiveness loss is reported as reasonable while query time drops by one to three orders of magnitude.
- Upper bound **UB**(_S_,_T_) drops the one-edge-per-node constraint and greedily adds edges in descending weight order until all columns of _S_ or _T_ are covered; lower bound **LB**(_S_,_T_) greedily picks descending edges and removes conflicting edges; both cost O(|_E_| log |_E_| + _n_).
---
## Computing the table unionability score (Example 4.1)
**Covers:** Example 4.1 (Figure 7)

> "_Example 4.1._ We show an example of computing the table unionability score in Figure 7."

Suppose tables _S_ and _T_ have 4 and 3 columns respectively and the threshold _τ_ for column unionability score is 0.5. The chunk states:

> "Since the cosine similarity between _s_3 and _t_3 is 0.3 (_<_ _τ_), the edge between them is discarded (denoted with a dash line)."

Remaining dashed non-edges are omitted for presentation. The maximum bipartite matching (red solid edges) is:

| Matched pair | Role in matching |
|---|---|
| ⟨_s_1,_t_1⟩ | matched edge |
| ⟨_s_2,_t_2⟩ | matched edge |
| ⟨_s_4,_t_3⟩ | matched edge |

Total score: 2.15.

## Online query processing: linear scan vs filter-and-verification (Algorithm 3)
**Covers:** Section 4 introduction and Algorithm 3

The straightforward top-k method is a linear scan: keep a min-heap of cardinality _k_, compute _U_(_S_,_T_) for every lake table _T_, and replace the heap top when the new score is higher. This is expensive because:

> "since the time complexity of weighted bipartite matching is O(_n_[3] log _n_), where _n_ is the total number of columns in two tables, it is rather expensive to traverse all tables in a data lake."

The stated scalable solution must reduce "(i) the number of accessed tables and (ii) the computational overhead of verifying each pair of tables."

Algorithm 3 implements this as filter-and-verification:

| Step | Mechanism |
|---|---|
| Filter (line 3) | For each query column _s_ ∈ _S_, C = C ∪ findCandidates(_s_,_τ_,T); reduces expensive `Verify`(_S_,_T_) calls |
| Heap fill (lines 5–6) | If \|H\| < _k_, compute `Verify`(_S_,_T_) and add _T_ to H |
| Direct insert (lines 9–10) | If **LB**(_S_,_T_) > _X_ (current heap-top score), replace heap top with _T_ without further verification |
| Direct discard (lines 11–12) | Else if **UB**(_S_,_T_) ≤ _X_, discard _T_ |
| Verify fallback (lines 13–14) | Else if `Verify`(_S_,_T_) > _X_, replace heap top with _T_ |

**Algorithm 3: Online Query Processing — Inputs/Output (verbatim):** Input _S_: the query table; T: the set of data lake tables; _k_: the number of desired results; _τ_: threshold of column unionable score; Output H: the top-k unionable tables.

## Reducing the number of candidates (Section 4.2)
**Covers:** Section 4.2, findCandidates / LSH / HNSW

Given a column embedding vector, `findCandidates` must find lake tables with unionable columns — a high-dimensional vector similarity search. The chunk states prior table-search work used Locality Sensitivity Hashing (LSH) for joinable, unionable, and related columns in sub-linear time: hash functions map vectors into buckets where co-bucketing probability correlates with similarity.

- The authors build a simHash LSH index to estimate cosine similarity between column embedding vectors.
- Each query column vector _s_ looks up similar column vectors; candidate set C is the union over all _s_ ∈ _S_.
- They also explore HNSW, "a proximity graph with multiple layers where two vertices are linked based on their proximity," supporting fast high-recall nearest-neighbor search.
- Reported effect: "HNSW improves the query time by orders of magnitude and thus allows Starmie to support querying over the WDC corpus with 50M tables."
- Approximation caveat: "Since such index structures return approximate instead of exact results, there might be some false negatives in the top-k results," but "the effectiveness loss caused by the false negatives is within a reasonable range" while "the query time can be reduced by one to three orders of magnitude (details in Section 5.3)."

## Pruning verification with upper and lower bounds (Section 4.3 and Example 4.2)
**Covers:** Section 4.3 through Example 4.2

Once a candidate is found, exact verification is pruned with quickly computed bounds **UB**(_S_,_T_) and **LB**(_S_,_T_).

**Upper bound:** In maximum weighted bipartite matching each column/node in _S_ and _T_ is covered by at most 1 matching edge. Removing that constraint lets nodes appear in multiple edges, so the new optimum is easy to compute and upper-bounds the true _U_(_S_,_T_). Procedure: sort edges by weight descending, greedily add largest-weight edges until all columns in _S_ or _T_ are covered or all edges are used. Complexity: O(|_E_| log |_E_| + _n_), where |_E_| is the number of edges in _G_ — "much cheaper to compute than the real table unionability score."

**Lower bound:** Find a valid matching (each column covered by at most one edge) greedily: sort edges descending, pick largest weights, remove edges incident to already-selected columns; same termination condition. Because the result need not cover all nodes, its weight is a lower bound. Complexity: also O(|_E_| log |_E_| + _n_).

> "_Example 4.2._ We use the example in Figure 7 to illustrate the upper bound computation. Note this example is designed to illustrate the algorithm, not to model the actual distribution of weights in a data lake."

| Bound | Edges visited / selected | Value vs exact 2.15 |
|---|---|---|
| **UB** | Fetch descending: ⟨_s_1,_t_2⟩, ⟨_s_1,_t_1⟩, ⟨_s_2,_t_2⟩, ⟨_s_4,_t_3⟩; stop when {_t_1,_t_2,_t_3} all covered | 0.85 + 0.8 + 0.7 + 0.65 = 3, larger than 2.15 |
| **LB** | Start ⟨_s_1,_t_2⟩, remove all edges on _s_1 and _t_2; next best remaining ⟨_s_4,_t_3⟩, then stop | 0.85 + 0.65 = 1.5, smaller than 2.15 |
