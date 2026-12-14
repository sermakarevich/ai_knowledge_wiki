[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Odd-girth lemma and bound: (g+1)-cycles and a spectral inequality
**In one sentence:** For egr(n,k,g,λ) graphs of odd girth g=2h+1, the authors upper-bound the number of (g+1)-cycles through a vertex (Lemma 4.1) and combine it with eigenvalue closed-walk counting plus Cauchy–Schwarz to get a new lower bound on the order n(k,g,λ) (Proposition 4.3), which makes the Petersen graph extremal as egr(10,3,5,4) but is otherwise weaker than Theorem 1.3.
## Key points
- The section treats only odd girth, written g = 2h+1, and targets an upper bound on (g+1)-cycles through a vertex plus a lower bound on n(k,g,λ).
- Lemma 4.1 states every vertex lies on at most a stated function of (k−1)^h and λ distinct (g+1)-cycles; the chunk OCR is garbled at the exact formula, so the page preserves only the legible form and flags the gap.
- The proof fixes an arbitrary vertex v and defines distance sets D_i(v) as vertices whose shortest v-path has length i.
- An edge inside D_h(v) together with the two unique h-paths to v forms a g-cycle, giving a bijection used to count g-cycles through v as kλ/2 and edges inside D_h(v) as kλ/2.
- The count of vertices in D_h(v) is k(k−1)^{h−1}, and the chunk gives the number of edges between D_h(v) and D_{h+1}(v) as involving k(k−1)^h − λ terms (exact OCR garbled).
- There are two types of (g+1)-cycles through v: those reaching D_{h+1}(v) with two (h+1)-paths meeting at the same vertex, and those joining two h-paths in D_h(v) with a 2-path; each is bounded by a "choose-2" count C(m,2) where m is the number of neighbours in the relevant layer.
- The maximization uses m ≤ k, covering all cross-edges with vertices in D_{h+1}(v), and the degree-sum/square-sum bound with 0 ≤ d_i ≤ k−1 and the inequality x^2+y^2 ≤ (x+1)^2+(y−1)^2 to push as many d_i to k−1 as possible.
- Remark 4.2 states the Lemma 4.1 bound is sharp for the Petersen and Hoffman–Singleton graphs.
- Proposition 4.3 gives a rational lower bound for n(k,g,λ) in terms of c(g−1,k), c(g+1,k), k, g and λ; for g=5 it specializes to a stated rational function, yielding n(3,5,4) ≥ 9.78 and hence extremality of the Petersen graph, while Remark 4.5 admits this bound is weaker than Theorem 1.3.
---
## Lemma 4.1 — upper bound on (g+1)-cycles through a vertex
**Covers:** Section 4, Lemma 4.1 and proof (pp. 10–11 in chunk)

> "Let G be an egr(n,k,g,λ) graph, where g = 2h+1 is an odd number. Then every vertex is contained in at most ... distinct (g+1)−cycles."

Note on source quality: the chunk body is OCR-garbled at the exact bound. Legible fragments are:

- `(k−1)_[h] − ...`
- `... − kλ ... / 2 ...`
- final combined form appearing as `(k−1)_[h] − λ / ... (2k−1 or k−1)` plus a `C(k,2)`-type term.

No exact closed form is reproduced here beyond what the chunk legibly supports; the mechanism below is fully present in the chunk.

| Step in proof | Claim as stated in chunk |
|---|---|
| Distance layers | Choose arbitrary vertex v; define D_i(v) = {u: shortest uv-path has length i}. |
| Edges in D_h(v) ↔ g-cycles through v | "Suppose that there is an edge ab ∈ E in D_h(v). Then ab, and the unique h−paths av and bv form a g−cycle. Since G has girth g, this is a bijection between the edges in D_h(v) and the g−cycles through v." |
| Number of g-cycles through v | "The graph is k−regular, hence v lies on exactly k edges and every edge is contained in exactly λ distinct g−cycles, but in this way, every g−cycle through v is counted twice. Therefore the number of g−cycles through v is [kλ]/2 [hence the] number of edges in [D_h(v)] is [kλ]/2." |
| Size of D_h(v) | "There are k(k−1)^{[h]−1} vertices in D_h(v)." (brackets/OCR; exponent is h−1 in context) |
| Edges between D_h(v) and D_{h+1}(v) | Chunk gives total stubs minus internal edges and the D_{h−1}–D_h edges; legible core is `k(k−1)^h − λ`-type numerator over 2, but the exact line is garbled and is not reconstructed here. |

Two-type classification (verbatim in substance):

> "There are two types of (g+1)−cycles through v: the ones that reach D_{h+1}(v) with two (h+1)−paths at the same vertex, and the ones that join two h−paths in D_h(v) with a 2−path."

Bounding mechanism:

- If w ∈ D_{h+1}(v) has m neighbours in D_h(v), then v and w can be joined by two distinct (h+1)-paths in C(m,2) ways, "therefore the number of (g+1)−cycles through v and w is C(m,2)."
- "Thus there is a quadratic increase in the number of (g+1)−cycles through v but m ≤ k because the graph is k−regular."
- Maximization idea: "we have to choose some vertices in D_{h+1}(v) that cover all the edges between D_h(v) and D_{h+1}(v) and have no other edges."
- Similarly, if w′ ∈ D_h(v) has m neighbours in D_h(v), then v and w′ can be connected with two (h+1)-paths in C(m,2) ways; take the graph induced by D_h(v) with every degree at most k−1 and number of edges [kλ]/2.
- For the degree sequence, the chunk instructs to bound a sum of C(d_i,2)-type terms and notes: "To do that we need to maximize the sum of squares such that the sum of degrees is constant, and 0 ≤ d_i ≤ k−1", using "x^2+y^2 ≤ (x+1)^2+(y−1)^2 for any x ≤ y", so "we obtain an upper bound if we set as many d_i to k−1 as possible while the rest is 0."

The lemma proof ends by adding the two upper bounds; the chunk's combining equation is garbled and is not reproduced as an exact formula.

## Remark 4.2 — sharpness
**Covers:** Section 4, Remark 4.2

> "The upper bound of the previous lemma is sharp for the Petersen and Hoffman-Singleton graphs."

## Proposition 4.3 — spectral lower bound for odd girth
**Covers:** Section 4, Proposition 4.3 and proof (p. 11 in chunk)

Statement (structure preserved; exact rational-function layout garbled in OCR):

> "Let G be an egr(n,k,g,λ) graph of odd girth. Then n(k,g,λ) ≥ [k^{g+1} c(g−1,k) + k^{g−1} ... c(g+1,k) + k(k−1)^{...} − ...] / [denominator involving c(g−1,k), c(g+1,k), k(k−1)^{...}, λk, k^2λ^2 terms]."

Proof ingredients present in chunk:

| Ingredient | Chunk statement |
|---|---|
| Eigenvalues | "Let k = λ_1 ≥ ... ≥ λ_n be the eigenvalues of the adjacency matrix of G." |
| Closed-walk counts | Σ λ_i^{g−1} = n c(g−1,k); Σ λ_i^g = nkλ; Σ λ_i^{g+1} = n c(g+1,k) + (directed (g+1)-cycles term summed over v∈G). |
| Removing λ_1 = k | Σ_{i=2}^n λ_i^{g−1} = n c(g−1,k) − k^{g−1}; Σ_{i=2}^n λ_i^g = nkλ − k^g; Σ_{i=2}^n λ_i^{g+1} bounded above using n c(g+1,k) plus the Lemma 4.1 (g+1)-cycle upper bound minus k^{g+1}. |
| Cauchy–Schwarz | With g = 2h+1, apply Cauchy–Schwarz to relate Σ_{i≥2} λ_i^{g−1}, λ_i^g, λ_i^{g+1} (chunk displays the squared-sum inequality), yielding a quadratic inequality in n. |
| Conclusion | "We have a quadratic inequality in n. After simplifying the inequality we get the lower bound for the order of G" as displayed in the proposition. |

## Corollary 4.4 — Petersen extremality
**Covers:** Section 4, Corollary 4.4

> "The Petersen graph is an extremal egr(10,3,5,4) graph."

Proof data (exact numbers as in chunk):

| Item | Value |
|---|---|
| Specialized g=5 bound numerator (as printed) | `3k^6 + k^5 − 3k^4 + k^3 − 2k^4λ − k^3λ` (chunk line; layout/OCR preserved as printed) |
| Specialized g=5 bound denominator (as printed) | `2k^4 + 3k^3 − 8k^2 + 5k − 1 − λ^2 − 2kλ + λ` (chunk line; trailing punctuation garbled) |
| Evaluated bound | `n(3,5,4) ≥ 9.78` |
| Conclusion | "so the order of the Petersen graph is extremal." (Petersen order 10 vs 9.78 lower bound) |

## Remark 4.5 — comparison with Theorem 1.3
**Covers:** Section 4, Remark 4.5

> "Unfortunately, the lower bound presented in Proposition 4.3 is weaker than the lower bound in Theorem 1.3. However, the inequality in Lemma 4.1 may be useful for further improvements for the lower bound of the order of edge-girth-regular graphs of odd girth."
