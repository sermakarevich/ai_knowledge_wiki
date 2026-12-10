> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Evidence-Graph Construction — Connected Constraints
**In one sentence:** The evidence graph joins the answer entity, intermediate entities, their relations, and descriptive attributes with shared-entity coupling and hidden intermediate names, and it is accepted only when the full assignment is unique in knowledge snapshot K, with redundant clues pruned while preserving that uniqueness.
## Key points
- The graph combines an answer entity, intermediate entities, their relations, and descriptive attributes as one connected structure.
- Shared entities couple different branches, so clues must be resolved jointly rather than as unrelated lookups.
- Intermediate names can remain hidden while their relational roles are preserved (Figure 3).
- Structural screening favors sufficiently connected evidence, but topology alone is not treated as proof of question difficulty.
- Graph-level acceptance requires `|SK(G)| = 1` (Eq. 1), where `SK(G)` is the complete entity assignments satisfying graph G in snapshot K — covering intermediates, not only the final answer.
- Unverified graphs are not accepted as unique; budget exhaustion is unverified, not a pass.
- Redundancy is reduced under `G ← G′ only if |SK(G′)| = 1` (Eq. 2), cutting direct-lookup shortcuts without claiming global minimality, conditional on the checked snapshot and base graph rather than the open web.
---
## Connected constraints
**Covers:** Section 2.2.2 (chunk body lines 1–13)

The chunk states:

> "The graph combines an answer entity, intermediate entities, their relations, and descriptive attributes. Shared entities couple different branches, requiring clues to be resolved jointly rather than as unrelated lookups. Intermediate names can remain hidden while their relational roles are preserved (Figure 3). Structural screening favors sufficiently connected evidence, but topology alone is not treated as proof of question difficulty."

Defining examples (Figure 3): "authors share an unnamed institution (left); a film expands through several relation branches (right). Dashed boxes denote attribute types. These schematic fragments do not establish uniqueness."

![Data synthesis pipeline: graph construction and verification, question generation and auditing, then rollout and trajectory filtering](images/source-p5-1.png)

**Figure 2 |** "Data synthesis pipeline: graph construction and verification, question generation and auditing, then rollout and trajectory filtering. Alternative-answer review diagnoses ambiguity rather than proving open-web uniqueness."

![Evidence-graph examples, part 1](images/source-p5-2.png)

![Evidence-graph examples, part 2](images/source-p5-3.png)

**Figure 3 |** "Evidence-graph examples: authors share an unnamed institution (left); a film expands through several relation branches (right). Dashed boxes denote attribute types. These schematic fragments do not establish uniqueness."

## Uniqueness and irreducibility
**Covers:** Section 2.2.2 (chunk body lines 54–68)

Let SK(G) denote the complete entity assignments satisfying graph G in knowledge snapshot K. The graph-level acceptance condition is:

> "|SK(G)| = 1. (1)"

The chunk stresses: "This concerns the full assignment, including intermediate entities, not only the final answer (Figure 4)" and "Unverified graphs are not accepted as unique."

Redundant identifying clues are reduced while preserving this condition:

> "G ← G′ only if |SK(G′)| = 1. (2)"

Per the chunk: "Pruning reduces direct-lookup shortcuts without claiming global minimality. The guarantee is conditional on the checked snapshot and base graph, not the open web."

![Uniqueness verification over a fictional snapshot](images/source-p6-1.png)

**Figure 4 |** "Uniqueness verification over a fictional snapshot. Candidate propagation and backtracking must exclude every alternative assignment; another eligible cofounder invalidates uniqueness even if the company answer is unchanged. Budget exhaustion is unverified, not a pass."

**Covers:** Section 2.2.2 Evidence-Graph Construction (chunk file also contains spillover text from 2.2.3–3.2.2, which is out of scope for this page and not covered here)
