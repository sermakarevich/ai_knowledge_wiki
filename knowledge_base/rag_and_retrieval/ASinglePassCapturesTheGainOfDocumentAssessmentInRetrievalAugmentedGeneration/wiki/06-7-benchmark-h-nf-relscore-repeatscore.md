[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Held-Out Benchmarks: H̄, NF, RelScore, RepeatScore
**In one sentence:** An unlabeled 50-question score-entropy pilot with threshold H̄ < 1.1 recommends whether to validate RepeatScore or RelScore first, and on the held-out MuSiQue and AmbigQA benchmarks that recommendation is the most accurate recipe or within a point of it, with repeating the judgment adding no reliable gain.
## Key points
- The pilot rule is: when H̄ < 1.1 and the candidate construction is known to contain entity or evidence ambiguity, validate RepeatScore first; otherwise validate RelScore.
- The 1.1-bit threshold lies just above the one bit of two equally used score levels, and the same threshold applies to every benchmark.
- All three primary benchmarks lie above the threshold, so the rule keeps RelScore, which improves on NF on each of them when pooled over five models.
- On held-out Table 5 (Mistral-7B, 500 questions each): MuSiQue H̄ 1.08, NF 11.6, RelScore 24.0, RepeatScore 25.6; AmbigQA H̄ 1.03, NF 45.4, RelScore 52.8, RepeatScore 52.2.
- Both pilots fall below the threshold and both constructions contain ambiguity, so the pilot recommends RepeatScore for both; mean entropy over all 500 pools (1.00 MuSiQue, 1.09 AmbigQA) gives the same recommendation.
- On MuSiQue the recommended recipe is the most accurate and both assessed recipes roughly double NF accuracy; on AmbigQA the two assessed recipes are nearly tied and the labeled comparison keeps RelScore as slightly more accurate with fewer calls.
- A single quality judgment keeping the recommended recipe's instruction without repeating it reaches 24.4 on MuSiQue and 53.0 on AmbigQA, so repeating the judgment adds no reliable gain on either benchmark.
- The pilot only decides which recipe to validate first; once labels exist, a matched comparison including NF keeps the recipe with the fewest assessment calls whose accuracy is within one point of the best.
---
## Score entropy and the pilot rule
**Covers:** Score-entropy reading (Figure 3) and pilot decision rule

Figure 3 pattern (verbatim essence):

> "CONFLICTS and NQ Open spread their relevance scores over several levels, whereas RAMDocs concentrates them at the two endpoints. As a result, more of its candidates share a score and its mean entropy is lower."

Pilot rule (verbatim essence):

> "When H̄ < 1.1 and the candidate construction is known to contain entity or evidence ambiguity, it recommends validating RepeatScore first, since this is the recipe of the main comparison that scores the candidates with another instruction. Otherwise, it recommends RelScore."

Supporting details:

- H̄ is the mean score entropy of the 50-question pilot.
- "A mean entropy of 1.1 bits lies just above the one bit of two equally used score levels, and the same threshold applies to every benchmark."
- "All three primary benchmarks lie above it, so the rule keeps RelScore, which improves on NF on each of them when pooled over the five models."
- "The recommendation only decides which recipe to validate first. Once labels are available, a matched comparison that includes NF makes the final choice and keeps the recipe with the fewest assessment calls whose accuracy is within one point of the best."
- "Appendix D states the full decision rule."

## Recommendations on held-out benchmarks (Table 5)
**Covers:** Section 6.2 — MuSiQue and AmbigQA held-out test

Table 5 as given in chunk: "Mistral-7B answer-match accuracy (%) on the 500 questions of each held-out benchmark. H̄ is the mean score entropy of the 50-question pilot, and bold marks the most accurate recipe."

| Benchmark | H̄ | NF | RelScore | RepeatScore |
|---|---|---|---|---|
| MuSiQue | 1.08 | 11.6 | 24.0 | 25.6 |
| AmbigQA | 1.03 | 45.4 | 52.8 | 52.2 |

Findings (verbatim essence):

> "Both pilot entropies fall below the threshold and both constructions are known to contain ambiguity. The pilot therefore recommends RepeatScore for both."

> "The mean entropy over all 500 evaluated pools, 1.00 on MuSiQue and 1.09 on AmbigQA, gives the same recommendation."

> "On MuSiQue, the recommended recipe is the most accurate, and both assessed recipes roughly double the accuracy of NF."

> "On AmbigQA, the two assessed recipes are nearly tied, and the labeled comparison keeps RelScore, which is slightly more accurate and needs fewer calls."

> "On both benchmarks, the pilot's recommendation is the most accurate recipe or within a point of it."

No-gain-from-repetition check:

> "a single quality judgment, which keeps the instruction of the recommended recipe without repeating it, reaches 24.4 on MuSiQue and 53.0 on AmbigQA, so repeating the judgment adds no reliable gain on either benchmark."

> "Appendix D adds exact match, token F1, and the paired effects of these comparisons."

Pilot scope note:

> "The pilot characterizes one assessor on one candidate-pool construction, so a new assessor or pool construction needs a new pilot. A new answer generator or context budget leaves the relevance scores unchanged and needs only a new labeled comparison."

## Conclusion and limitations (as present in chunk)
**Covers:** Section 7 Conclusion + Limitations fragment

Conclusion claims present in chunk:

- "We asked how much document assessment a RAG system with a fixed retriever and answer generator needs, and under a matched protocol the answer is a single pass over the candidates."
- "Pooled over five models, one relevance judgment for each document improves on unfiltered retrieval on every benchmark."
- "Further judgments, assessor roles, or answer votes add no reliable gain, and where three quality judgments lead slightly, the lead does not come from repeating the judgment."
- "The gain comes from which documents enter a limited context and tends to be largest when few documents fit, whereas sending the chosen documents in score order is not reliably better than keeping their initial order."
- "For a new retrieval setting, an unlabeled score-entropy pilot can suggest which recipe to validate first, and on two held-out benchmarks it recommends the most accurate recipe or one nearly tied with it."
- "We therefore recommend starting from a single assessment pass and spending further calls only where a matched comparison shows that they change the answers."

Limitations fragment present in chunk:

- "Our comparisons cover English short-answer question answering with open-weight models of up to 70B parameters and with candidate pools of at most twenty passages fixed before assessment."
- "Long-form generation would additionally require measuring how completely the selected evidence covers the answer."
- Costlier recipes isolate "repetition, extra roles, and answer voting within one shared interface, which leaves complete multi-agent systems with debate or iterative retrieval outside the comparison."
- "the same checkpoint assesses and answers in every comparison, and pairing a small assessor with a larger generator" — sentence truncated in chunk.
