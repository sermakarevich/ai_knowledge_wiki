[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Edge-Girth-Regular Graphs: Definition and Prior Bounds
**In one sentence:** This chunk defines edge-girth-regular graphs egr(n,k,g,λ) and extremal orders n(k,g,λ), recalls the Moore bound n₀(k,g) and the Drglin–Filipovski–Jajcay–Raiman lower bounds, and outlines the paper's new families and new spectral bounds.
## Key points
- An egr(n,k,g,λ) is a k-regular graph of order n and girth g in which every edge lies in exactly λ distinct g-cycles (girth cycles).
- An egr(n,k,g,λ) is extremal for the triple (k,g,λ) when n is minimal among all such graphs; that minimum is denoted n(k,g,λ), and n₂(k,g,λ) for the bipartite-extremal case.
- The paper assumes simple finite undirected graphs with no loops or multiple edges, and k > 2 throughout, since for k = 2 the (k,g)-cages are just g-cycles.
- The motivation is the cage problem — finding a k-regular graph of girth g of minimal order — because all Moore cages (cages attaining the Moore bound n₀(k,g)) are also edge-girth-regular.
- Theorem 1.2 (Moore bound): any k-regular graph of girth g with k > 2 has order at least n₀(k,g), with separate even-g and odd-g formulas in (k−1) and k−2.
- Theorem 1.3 (Drglin, Filipovski, Jajcay, Raiman): for fixed integers k,g ≥ 3 with λ ≤ (k−1)^{(g−1)/2} if g is odd and λ ≤ (k−1)^{g/2} if g is even, n(k,g,λ) ≥ n₀(k,g) plus a λ-defect term, and likewise for n₂(k,g,λ).
- Remark 1.4 states that Theorem 1.3 gives a Θ(k^{g/2−1})-type lower bound for the order of extremal egr(n,k,g,λ) graphs.
---
## Abstract
**Covers:** Title, author, Abstract

- Paper: "On edge-girth-regular graphs: lower bounds and new families" by István Porupsánszki.
- Verbatim claim: "An edge-girth-regular graph egr(n,k,g,λ) is a k−regular graph of order n, girth g and with the property that each of its edges is contained in exactly λ distinct g−cycles."
- Two contributions announced:
  1. "We present new families of edge-girth regular graphs arising from generalized quadrangles and pencils of elliptic quadrics."
  2. "We give new lower bounds for the order of extremal edge-girth-regular graphs using properties of the eigenvalues of the adjacency matrix of a graph."
- Extremal is defined here as: "An egr(n,k,g,λ) is called extremal for the triple (k,g,λ) if n is the smallest order of any egr(n,k,g,λ)."

## 1 Introduction — setup and definition
**Covers:** Section 1 up to Definition 1.1

- Setting: "simple, finite graphs, i.e., undirected graphs with no loops and no multiple edges."
- Terminology used:
  - "A graph is k−regular if every vertex has exactly k distinct neighbours."
  - "It is of girth g if its smallest cycle consists of g edges."
  - "A g−cycle or girth cycle is a cycle of length g."
  - "The number of vertices is called the order of the graph."
- Extremal-graph-theory framing: fix some graph parameters or properties and deduce the extremal value of another parameter (in many cases, vertices or edges); the present problem is motivated by the cage problem.
- Prior definers: "Jajcay, Kiss, and Miklavič [6] defined a new type of regularity."
- Verbatim Definition 1.1:
  > "An edge-girth-regular graph is a k-regular graph of order n, girth g, and with the property that each of its edges is contained in exactly λ distinct g−cycles. They are denoted by egr(n,k,g,λ)."
  > "An egr(n,k,g,λ) is called extremal for the triple (k,g,λ) if n is the smallest order of any egr(n,k,g,λ). We denote the order of this extremal graph with n(k,g,λ). If G is an extremal bipartite egr(n,k,g,λ), then we denote its order with n₂(k,g,λ)."

## Cage problem and Moore bound
**Covers:** Section 1, Theorem 1.2

- Cage problem: "finding k−regular graph of girth g and minimal order, which we call a (k,g)−cage."
- "For k = 2 the (k,g)−cages are the g−cycles so without loss of generality, we assume that k > 2 throughout this paper."
- Verbatim motivation: "The motivation behind the definition of edge-girth-regularity is the fact that all of the Moore cages are also edge-girth-regular graphs."
- Theorem 1.2 (Moore bound [2]), verbatim statement:
  > "Let G be a k−regular graph of girth g with k > 2. Then the order of G is at least n₀(k,g), where"
  > "n₀(k,g) = [odd-g formula in k(k−1)^{(g−1)/2} divided by k−2, if g is odd; even-g formula in 2(k−1)^{g/2} divided by k−2, if g is even]."
- Note on source text: the chunk's rendering of the two cases of the n₀(k,g) display is garbled by extraction, but it preserves the odd/even split, the powers of (k−1), and the divisor k−2.
- "If a G graph is a (k,g)−cage of order n₀(k,g), then it is called a Moore cage."

## Prior lower bound for edge-girth-regular graphs
**Covers:** Section 1, Theorem 1.3 and Remark 1.4

- Context sentence: "Recently, Drglin, Filipovski, Jajcay, and Raiman in [5] improved the lower bounds of the order of edge-girth-regular graphs."
- Theorem 1.3 (Drglin, Filipovski, Jajcay, Raiman), as rendered in the chunk:
  - Hypotheses: "Let k and g be a fixed pair of integers greater than or equal to 3, and let λ ≤ (k−1)^{(g−1)/2}, if g is odd and λ ≤ (k−1)^{g/2} if g is even."
  - General bound: "n(k,g,λ) ≥ n₀(k,g) + [(k−1)^{(g−1)/2} − λ, if g is odd; 2[(k−1)^{g/2} − λ]/k, if g is even]."
  - Bipartite bound: "n₂(k,g,λ) ≥ n₀(k,g) + 2[(k−1)^{g/2} − λ]/k."
  - Note on source text: the exponents and fractions in the extracted chunk are partially garbled (lines 108–181), so the formulas above follow the chunk's visible symbols and standard layout rather than adding any new case.
- Remark 1.4, verbatim (modulo extraction garbling):
  > "This theorem gives us a Θ(k^{g/2−1}) lower bound for the order of extremal egr(n,k,g,λ) graphs."
- The chunk repeats Remark 1.4 twice with the same Θ-bound content disrupted by extraction artifacts.

## Paper organization
**Covers:** End of Section 1

- "In Section 2, we introduce new families of edge-girthregular graphs arising from generalized quadrangles and pencils of elliptic quadrics."
- "In Section 3, we prove that the second family of edge-girth-regular graphs constructed in Section 2 is extremal."
- "Here we use the properties of the eigenvalues of the adjacency matrix of a graph to give new lower bounds for the order of extremal edge-girth regular graphs of even girth."
- "In Section 4, with a useful lemma, we extend the lower bounds to edge-girth-regular graphs of odd girth."
