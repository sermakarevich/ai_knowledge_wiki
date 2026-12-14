> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# New families of edge-girth-regular graphs
**In one sentence:** This section builds bipartite edge-girth-regular graphs from type-2 biaffine planes, from a point-pencil deletion in a generalized quadrangle of order (q,q), from ovoid-plus-spread deletion, and from a pencil of q+1 disjoint elliptic quadrics covering PG(3,q), giving exact parameters egr(n,k,g,λ) and their excess over the Theorem 1.3 lower bound.
## Key points
- The incidence graph B_q of a type-1 biaffine plane of order q is an extremal egr(2q^2, q, 6, (q-1)^2(q-2)) graph (Theorem 2.2, Araujo-Pardo and Leemans).
- The incidence graph B_q of a type-2 biaffine plane of order q is an extremal egr(2q^2 − 2, q, 6, (q-1)(q^2 − 3q + 3)) graph, whose order exactly meets the Theorem 1.3 bound 2(q^2 − q + 1) + 2(q − 2) = 2q^2 − 2 (Theorem 2.3).
- Deleting point P, all points on the q+1 lines through P, and all lines incident with a point of e_0 from a generalized quadrangle of order (q,q) yields C_q, a q-regular graph of order 2q^3 and girth at least 8 (Lemma 2.4).
- When a generalized quadrangle of order (q,q) exists — in particular for every prime power q — C_q is an egr(2q^3, q, 8, (q-1)^2((q-2)^2 + 1)) graph, obtained as (q-1)^2((q-2)^2 + q − 1) gross 8-cycles minus (q-1)^2(q-2) cycles using a deleted line u_7 (Theorem 2.5, Corollary 2.6).
- The ovoid-plus-spread Levi graph of a generalized quadrangle of order q admitting both is an egr(2q(q^2 + 1), q, 8, (q-1)^2(q-2)^2) graph with excess 2(6q − 8), slightly better than the Lemma 2.4 excess 2(6q − 10), but only known for W(q) with q even (Theorem 2.8, Remarks 2.7 and 2.9).
- The points of PG(3,q) are covered by q+1 pairwise disjoint elliptic quadrics forming a pencil (Theorem 2.10), and joining two copies P, P′ of the point set by (p, r′) ∈ E iff r ∈ S_p, where S_p is the unique tangent plane in p's ovoid, gives a bipartite egr(2(q^3 + q^2 + q + 1), q^2 + q + 1, 4, q^3 + q^2) graph whose λ = (q^2 + q)q counts (q^2 + q) choices for p′_4 and q choices for p_3 (Theorem 2.11).
---
## Biaffine planes of type 1 and type 2
**Covers:** Section 2, Definition 2.1–Theorem 2.3

Quoted definition:

> "Definition 2.1. Let Π be a finite projective plane of order q. A biaffine plane is obtained from Π by choosing a point-line pair (P, l) and deleting P, ℓ, all the lines incident with P and all the points belonging to ℓ. If the point-line pair is incident in Π, then we call the biaffine plane type 1, otherwise, type 2."

Parameters:

| Family | Order n | Degree k | Girth g | λ |
|---|---|---|---|---|
| Type-1 biaffine incidence graph B_q (Thm 2.2) | 2q^2 | q | 6 | (q-1)^2(q-2) |
| Type-2 biaffine incidence graph B_q (Thm 2.3) | 2q^2 − 2 | q | 6 | (q-1)(q^2 − 3q + 3) |

The chunk states Theorem 2.2 (Araujo-Pardo, Leemans) gives the type-1 extremal bipartite egr graph, and Theorem 2.3 (Kiss, Miklavič, Szőnyi construction; extremality shown here) gives the type-2 graph.

Proof of extremality for type 2 quoted in the chunk's notation:

> "n_2(q, 6, (q − 1)(q^2 − 3q + 3)) ≥ 2(q^2 − q + 1) + 2 − ((q − 1)^3 − (q − 1)(q^2 − 3q + 3)) / q = 2(q^2 − q + 1) + 2(q − 2) = 2q^2 − 2."

Since "The order of B_q is exactly 2q^2 − 2", it is extremal bipartite edge-girth-regular.

## Generalized-quadrangle deletion: Lemma 2.4 and Theorem 2.5
**Covers:** Section 2, Lemma 2.4–Corollary 2.6

Quoted construction:

> "Lemma 2.4. Let Q_q be a generalized quadrangle of order (q,q), P a point and {e_0, e_1, . . ., e_q} the set of lines incident with P. Consider the incidence graph C_q that is obtained from the generalized quadrangle by deleting P, all the points belonging to the set of lines {e_0, e_1, . . ., e_q}, and all the lines that are incident with a point belonging to e_0. Then Q_q is a q−regular graph of order 2q^3 and girth 8."

Regularity mechanism in the chunk: deleting 1 + (q+1)q points and q+1 + q^2 lines leaves 2(q^3 + q^2 + q + 1) − 2(q^2 + q + 1) = 2q^3 vertices; for every non-incident point-line pair (P,l) there is a unique P I l′ I P′ I l, so every surviving point loses exactly one deleted line and every surviving line loses exactly one deleted point, reducing the (q+1)-regular incidence graph of Q_q to q-regular; containment in the incidence graph of Q_q forces girth at least 8.

Theorem 2.5:

> "Suppose a generalized quadrangle of order (q,q) exists. Then there exists an egr(2q^3, q, 8, (q − 1)^2((q − 2)^2 + 1)) graph."

Counting mechanism for edge (u_1,u_2) with u_1 a line and u_2 a point in an 8-cycle C = (u_1,…,u_8): (q-1) choices each for neighbours u_3 ≠ u_1 and u_4 ≠ u_2; then two kinds of u_5 give (q-1)^2((q-2)^2 + q − 1) gross 8-cycles, with u_6 and u_1 uniquely determining u_7 and u_8.

![8-cycle counting diagram for C_q](images/source-p3-1.png)

Cycles using the deleted line as u_7 must be subtracted: (q-1) choices for u_3 ≠ u_1 and u_8 ≠ u_2, a unique deleted line u_7 through u_8, (q-2) choices for u_6, with u_3 and u_6 then fixing u_4, u_5 — i.e. (q-1)^2(q-2) cycles.

![Deleted-line correction diagram](images/source-p4-1.png)

Hence per-edge count:

| Gross 8-cycles | Subtracted (u_7 deleted) | Net λ |
|---|---|---|
| (q-1)^2((q-2)^2 + q − 1) | (q-1)^2(q-2) | (q-1)^2((q-2)^2 + 1) |

Corollary 2.6: if q is a prime power, a generalized quadrangle of order (q,q) exists, so the above egr graph exists. Remark 2.7: Theorem 1.3 gives n_2(q, 8, (q-1)^2((q-2)^2 + 1)) ≥ 2(q^3 − 6q + 10), so the excess is 2(6q − 10).

## Ovoid-and-spread Levi graph
**Covers:** Section 2, Theorem 2.8–Remark 2.9

Quoted theorem:

> "Theorem 2.8 (Kiss, Miklavič, Szőnyi [7]). Let G = (P, L, I) be a generalized quadrangle of order q which admits both an ovoid O (a set of q^2 + 1 points, no two of which are collinear) and a spread S (a set of q^2 + 1 line, no two of which intersect). Delete the points of O and the lines of S. Then the Levi graph of (P \ O, L \ S, I) is an egr(2q(q^2 + 1), q, 8, (q − 1)^2(q − 2)^2)."

Remark 2.9 numbers: Theorem 1.3 gives n_2(q, 8, (q-1)^2(q-2)^2) ≥ 2(q^3 − 5q + 8); the excess is 2(6q − 8), "slightly better than the previous construction." Limitation quoted: "the only known generalized quadrangles admitting both an ovoid and a spread are the generalized quadrangles W(q) for q even," whereas "The construction in Lemma 2.4 works for any generalized quadrangle of order (q,q)."

## Pencil of elliptic quadrics and girth-4 family
**Covers:** Section 2, Theorem 2.10–Remark 2.12

Quoted covering theorem:

> "Theorem 2.10. The points of PG(3, q) can be covered by the union of q + 1 pairwise disjoint elliptic quadrics. The elements of the covering form a pencil of quadrics."

The chunk notes elliptic quadrics are ovoids, "so they do not have three collinear points."

Theorem 2.11:

> "Let q be a prime power. Then there exists a bipartite egr(2(q^3 + q^2 + q + 1), q^2 + q + 1, 4, q^3 + q^2) graph."

Edge rule: make two copies P and P′ of the points of PG(3,q); every point P lies in exactly one ovoid with unique tangent plane S_p; put (p, r′) ∈ E iff r ∈ S_p. The chunk proves planes and points are in bijection: S_p meets the other q ovoids in at most q+1 points each, and 1 + q(q+1) = q^2 + q + 1 equals |S_p|.

Degree/girth/λ accounting:

| Quantity | Value and reason in chunk |
|---|---|
| Order | 2(q^3 + q^2 + q + 1), two copies of PG(3,q) |
| Valency | q^2 + q + 1, with (p, p′) ∈ E |
| Girth | 4 (bipartite; suffices to count 4-cycles per edge) |
| λ | (q^2 + q)q = q^3 + q^2: for edge p_1p′_2 (p_2 ∈ S_{p_1}), q^2 + q choices for p′_4 ∈ S_{p_1} \ {p′_2}, then q + 1 planes contain p_2, p_4 of which one is the tangent bijection, leaving q + 1 − 1 = q choices for p_3 |

Remark 2.12 numbers: Theorem 1.3 gives n_2(q^2 + q + 1, 4, q^3 + q^2) ≥ 4q^2 + 2q + 2, "much lower than the orders of the previously constructed graphs." The chunk adds: "In the next section, we prove that this graph is an extremal bipartite edge-girth regular graph," with "parameter λ relatively small compared to the previously seen graphs."
