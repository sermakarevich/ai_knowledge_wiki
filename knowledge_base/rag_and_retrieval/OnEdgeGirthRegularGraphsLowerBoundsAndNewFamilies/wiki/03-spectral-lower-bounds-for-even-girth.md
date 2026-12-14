[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A new lower bound for the order of edge-girth regular graphs of even girth
**In one sentence:** Counting closed walks of lengths 2, 4, and in general 2s via adjacency-matrix eigenvalues and applying the arithmetic–quadratic mean inequality yields explicit lower bounds on the order of extremal edge-girth-regular graphs of even girth, with equality cases that characterize extremal bipartite examples.
## Key points
- The method recalls standard spectral facts: for a simple graph, sums of powers of eigenvalues count closed walks, the largest eigenvalue of a connected k-regular graph is k, and a connected graph with −λₙ = λ₁ (equivalently symmetric spectrum) is bipartite.
- For girth 4, an extremal egr(n,k,4,λ) graph satisfies n(k,4,λ) ≥ (k³ − 2k² + 2k − 1 + λ)/(λ + k − 1), and an extremal bipartite one satisfies twice that bound.
- The girth-4 counting uses Σλᵢ² = nk and Σλᵢ⁴ = nk(λ + 2k − 1), where nkλ counts 4-cycles (k choices per vertex start, λ cycles per edge) and nk² + nk(k − 1) counts cycle-free closed 4-walks forming a 2-edge tree.
- The complete bipartite graph K_{k,k} attains the bipartite girth-4 bound, so it is an extremal bipartite egr(2k,k,4,(k − 1)²) graph.
- The bipartite family constructed in Theorem 2.11 attains its bound and is therefore an extremal bipartite egr(2(q³ + q² + q + 1), q² + q + 1, 4, q³ + q²) graph.
- Equality in the bipartite girth-4 bound forces all intermediate squared eigenvalues to be equal, giving spectrum k⁽¹⁾, −k⁽¹⁾, ±√((nk − 2k²)/(n − 2)) each with multiplicity (n − 2)/2; hence a bipartite girth-4 edge-girth-regular graph with only four distinct eigenvalues is extremal bipartite.
- For general even girth g = 2s, cycle-free closed walks are encoded by polynomials c(ℓ,k) with c(2,k) = k, c(4,k) = 2k² − k, c(6,k) = 5k³ − 6k² + 2k, c(8,k) = 14k⁴ − 28k³ + 20k² − 5k, leading coefficient the Catalan number C_s, and sandwich C_s k(k − 1)ˢ⁻¹ ≤ c(2s,k) ≤ C_s kˢ; the resulting bounds are order k^([g/2]−1) in general and Θ(k^[g/2]) when λ is small, about k times larger than the previously known bound.
---
## Spectral preliminaries
**Covers:** Section 3, Definition 3.1–Theorem 3.4

The chunk recalls adjacency-matrix eigenvalue facts whose proofs are cited to reference [3]:

- **Definition 3.1.** The adjacency matrix A(G) of a simple graph G = (V,E) is the symmetric |V| × |V| matrix with A(G)_{u,v} = 1 if (u,v) ∈ E(G) and 0 otherwise.
- **Proposition 3.2.** Sums of eigenvalue powers count closed walks; in particular the number of closed walks of length 2 equals twice the number of edges, and in general eigenvalue powers count closed walks of that length.
- **Theorem 3.3.** (a) |λₙ| ≤ λ₁. (b) If G is connected and −λₙ = λ₁ then G is bipartite. (c) G is bipartite if and only if its spectrum is symmetric about 0.
- **Theorem 3.4.** If G is k-regular then λ₁ = k with multiplicity equal to the number of components; every eigenvector for k is constant on each component, so multiplicity 1 for connected graphs.

## Girth-4 bound
**Covers:** Section 3, Theorem 3.5

> **Theorem 3.5.** _Let G be an extremal egr(n,k,4,λ) graph. Then n = n(k,4,λ) ≥ (k³ − 2k² + 2k − 1 + λ)/(λ + k − 1). If G is an extremal bipartite egr(n,k,4,λ) graph, then n = n₂(k,4,λ) ≥ 2(k³ − 2k² + 2k − 1 + λ)/(λ + k − 1)._

| Quantity | Value in proof |
|---|---|
| Closed 2-walks Σλᵢ² | nk (from 2\|e(G)\| = nk) |
| Closed 4-walks Σλᵢ⁴ | nk(λ + 2k − 1) |
| 4-cycle contribution | nkλ (start at any vertex, k edges per vertex, λ distinct 4-cycles per edge) |
| Cycle-free 4-walk contribution | nk² + nk(k − 1) (undirected edges form a 2-edge tree; k choices for second vertex, then either return first or repeat second) |
| Residual sums after removing λ₁ = k | Σ_{i=2}^{n} λᵢ² = nk − k²; Σ_{i=2}^{n} λᵢ⁴ = nk(λ + 2k − 1) − k⁴ |
| Bipartite residual sums (λ₁ = k, λₙ = −k) | Σ_{i=2}^{n−1} λᵢ² = nk − 2k²; Σ_{i=2}^{n−1} λᵢ⁴ = nk(λ + 2k − 1) − 2k⁴ |

The bound follows from the arithmetic–quadratic mean inequality applied to {λ₂², …, λₙ²} (respectively {λ₂², …, λₙ₋₁²} in the bipartite case), i.e. (mean)² ≤ mean of squares, followed by the algebraic rearrangement displayed in the chunk ending in n(λ + k − 1) ≥ k³ − 2k² + 2k − 1 + λ.

## Extremal girth-4 examples and equality spectrum
**Covers:** Section 3, Corollary 3.6–Corollary 3.9 and Remark 3.10

- **Corollary 3.6.** _"The complete bipartite graph K_{k,k} is an extremal bipartite egr(2k,k,4,(k − 1)²) graph."_ The proof checks that the Theorem 3.5 lower bound at λ = (k − 1)² equals 2k.
- **Theorem 3.7.** _"The graph constructed in Theorem 2.11 is an extremal bipartite egr(2(q³ + q² + q + 1), q² + q + 1, 4, q³ + q²) graph."_ The proof states the Theorem 3.5 bound at those parameters is exactly 2(q³ + q² + q + 1).
- **Theorem 3.8.** If a bipartite egr(n,k,4,λ) graph attains the Theorem 3.5 inequality with equality, its spectrum is k⁽¹⁾, −k⁽¹⁾, plus +√((nk − 2k²)/(n − 2)) and −√((nk − 2k²)/(n − 2)) each with multiplicity (n − 2)/2. Equality in arithmetic–quadratic means forces λ₂² = ··· = λₙ₋₁², and bipartiteness makes the spectrum symmetric about 0.
- **Corollary 3.9.** The spectrum of the Theorem 2.11 graph is −(q² + q + 1)⁽¹⁾, −q^((q³+q²+q)), q^((q³+q²+q)), (q² + q + 1)⁽¹⁾.
- **Remark 3.10.** Verbatim: _"if the spectrum of a bipartite edge-girth-regular graph of girth 4 consists of four distinct eigenvalues, then the graph is an extremal bipartite edge-girth-regular graph."_

## Cycle-free walk polynomials
**Covers:** Section 3, Definition 3.11–Remark 3.13

- **Definition 3.11.** For an egr(n,k,g,λ) graph, c(ℓ,k) denotes the number of closed walks of length ℓ starting at a vertex v that do not contain cycles (the chunk states it does not depend on the choice of v when ℓ ≤ g + 1).
- **Proposition 3.12.** Let ℓ = 2s be even. If ℓ ≤ g + 1, then c(ℓ,k) is a polynomial of k of degree s whose leading coefficient is the s-th Catalan number C_s = (1/(s+1))·binom(2s,s), with sandwich C_s k(k − 1)ˢ⁻¹ ≤ c(2s,k) ≤ C_s kˢ. The proof classifies each step as distance-increasing (k choices at the start, k − 1 elsewhere) or distance-decreasing (forced back along the previous edge), and identifies valid up/down patterns with monotonic lattice paths not passing above the diagonal.
- **Remark 3.13.** First values:
  - c(2,k) = k
  - c(4,k) = 2k² − k
  - c(6,k) = 5k³ − 6k² + 2k
  - c(8,k) = 14k⁴ − 28k³ + 20k² − 5k

## General even-girth bound
**Covers:** Section 3, Theorem 3.14–Remark 3.15

Write g = 2s. The proof applies the same mean inequality to {λᵢˢ}-type quantities, using nc(s,k) − kˢ (respectively nc(s,k) − 2kˢ bipartite) for the first moment and nc(2s,k) + nkλ − k^{2s} (respectively minus 2k^{2s} bipartite) for the second moment.

- If s is even (g ≡ 0 mod 4):
  - n(k,g,λ) ≥ [c(2s,k) + kλ + k^{2s} − 2c(s,k)kˢ] / [c(2s,k) + kλ − c(s,k)²]
  - n₂(k,g,λ) ≥ 2[c(2s,k) + kλ + k^{2s} − 2c(s,k)kˢ] / [c(2s,k) − c(s,k)² + kλ]
- If s is odd (g ≡ 2 mod 4), then c(s,k) = 0 and (−k)ˢ = −kˢ, so:
  - n(k,g,λ) ≥ [c(g,k) + kλ + k^g] / [c(g,k) + kλ]
  - n₂(k,g,λ) ≥ 2k^g / [c(g,k) + kλ]

> **Remark 3.15.** _"Recall that Theorem 1.3 gives a" Θ(k^([g/2]−1)) "lower bound for the order of extremal egr(n,k,g,λ) graphs. The previous inequalities gives" O(k^[g/2]) "lower bounds for the order of extremal egr(n,k,g,λ) graphs of even girth. On the other hand, if λ = o(k^(g/2−1)), then the inequalities give Θ(k^[g/2]) lower bounds. It means that if λ is small, then we have a lower bound for the order of extremal edge-girth-regular graphs of even girth that is around k-times larger than the previously known lower bound."_
