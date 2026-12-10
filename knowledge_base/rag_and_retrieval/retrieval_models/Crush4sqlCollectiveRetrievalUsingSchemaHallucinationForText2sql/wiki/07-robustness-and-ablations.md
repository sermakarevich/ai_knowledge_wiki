[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Robustness and Ablations
**In one sentence:** CRUSH shows low standard deviation across Recall and EM/EX metrics, minimal sensitivity to LLM temperature, and each collective-retrieval design choice (joint contextual embedding, entropy discounting, edge scores, coverage) contributes measurably to recall.
## Key points
- CRUSH reports low standard deviation across Recall and EM/EX metrics, indicating consistent performance under different conditions.
- A 'Shuffling' prompt variation on the SocialDB dataset provides additional evidence of consistent performance under different conditions.
- LLM schema generation across temperature settings (0, 0.5, 1) has minimal impact on recall on both SpiderUnion and SocialDB (Table 8).
- Jointly embedding each hallucinated element k ∈ K with the question x matters: independently embedding k drops recall significantly (Table 9, e.g. R@3 0.59 → 0.53).
- Removing entropy discounting in Eqn. (2) drops recall at low budgets (R@3 0.59 → 0.54; R@5 0.72 → 0.67).
- Removing edge scores causes a mild drop (R@3 0.59 → 0.57; R@5 0.72 → 0.71), while replacing the soft-max smx() coverage objective with a simple summation hurts recall (R@3 0.59 → 0.54).
- Coverage-encouraging objective is important so selected items d ∈ D are not over-represented by matches to only a few k ∈ K.
---
## Robustness: variation and temperature
**Covers:** Section 5.4 tail – prompt variation, Table 8

The chunk notes "the low standard deviation across Recall, EM/EX metrics" and states:

> "The table also includes Recall results for the SocialDB dataset when applying the 'Shuffling' prompt variation. This offers additional evidence of the model's consistent performance under different conditions."

> "In Table 8, we explore the LLM's schema generation under different temperature settings, finding minimal impact on the results."

Table 8: Effect of temperature changes on recall.

|  | Budget: r@3 | r@5 | r@10 | r@20 | r@30 |
|---|---|---|---|---|---|
| SpiderUnion — Recall at temp = 0 | 0.59 | 0.72 | 0.83 | 0.90 | 0.92 |
| SpiderUnion — Recall at temp = 0.5 | 0.58 | 0.70 | 0.82 | 0.89 | 0.92 |
| SpiderUnion — Recall at temp = 1 | 0.58 | 0.69 | 0.82 | 0.89 | 0.91 |
| SocialDB — Recall at temp = 0 | 0.40 | 0.52 | 0.58 | 0.69 | 0.71 |
| SocialDB — Recall at temp = 0.5 | 0.41 | 0.50 | 0.61 | 0.67 | 0.71 |
| SocialDB — Recall at temp = 1 | 0.36 | 0.47 | 0.56 | 0.63 | 0.70 |

## Ablation on Collective Retriever
**Covers:** Section 5.5, Table 9, Eqn. (2) / Eq 6

> "CRUSH includes a number of careful design choices. In Table 9 we show the impact of each design choice."

- Retrieval embedding:

> "During retrieval, we obtain the embeddings of a k ∈ K jointly with x. In contrast, if we independently embed k, the recall drops significantly."

- Collective selection objective (Eq 6) with three ideas:

> "After retrieval, the overall objective of collective selection (Eq 6) incorporates three key ideas: entropy guided similarity, edge scores, and coverage of hallucinated schema elements."

> "We remove the entropy discounting in Eqn. (2), and observe a drop in recall at low budget levels. When we remove the edge scores, we also see a mild drop."

- Coverage:

> "To study the impact of coverage, we replace the soft-max function smx() with a simple summation so that for each selected d ∈ D, the reward is just the sum of similarity to each k ∈ K. We find that the recall suffers."

> "A coverage encouraging objective is important to make sure that the selected items are not over-represented by matches to a few k ∈ K."

Table 9: Ablation on design choices of CRUSH on the SpiderUnion dataset. Each row after the first, provides CRUSH with one of the key design elements of CRUSH removed.

| Budget | r@3 | r@5 | r@10 | r@20 | r@30 |
|---|---|---|---|---|---|
| CRUSH | 0.59 | 0.72 | 0.83 | 0.90 | 0.92 |
| − x-contextual embedding | 0.53 | 0.66 | 0.77 | 0.86 | 0.90 |
| − Entropy | 0.54 | 0.67 | 0.81 | 0.89 | 0.91 |
| − Edge scores | 0.57 | 0.71 | 0.83 | 0.90 | 0.92 |
| − Coverage | 0.54 | 0.67 | 0.81 | 0.89 | 0.91 |

## Conclusion
**Covers:** Section 6

> "While LLMs incorporate vast world knowledge and corpus statistics, they may be unfamiliar with (possibly private) client DB schemas, which can be very large, rendering impractical or expensive any attempt to upload the full schema in-context along with questions for Text-to-SQL applications."

Workable middle ground per chunk:

> "Remarkably, we find a workable middle ground by allowing the LLM to hallucinate a schema from the question and limited in-context examples with no reference to the client schema. Then we formulate a novel collective optimization to map the hallucinated schema to real DB schema elements."

> "The resulting real schema subset that is retrieved has a small size, yet high recall of the fold subset in our experiments involving two new datasets that we also contribute. This schema subset can be readily uploaded to (L)LM-based Text-to-SQL methods."

> "The reduced space of client DB schema elements also improves the accuracy of generated SQL for state-of-the-art Text-to-SQL implementations."

## Limitations and Acknowledgement
**Covers:** Sections 7–8

Limitations:

> "Removing two limitations in CRUSH may be useful in future work. First, at present, hallucination is almost completely unguided by the client DB schema. It would be of interest to explore if the client DB schema can be compressed into a very small prompt text to give some limited guidance to the LLM schema hallucinator."

> "At present the link weights e(d, d′) between schema elements d, d′ are hardwired; it may be useful to extend the learning optimization to fit these weights."

Acknowledgement (as in chunk): thanks Microsoft for Azure OpenAI API access via Accelerate Foundation Models Academic Research Initiative; Niti Aayog's NDAP team for data schema and query workload; Mayur Datar and Vinayak Borkar for discussions; IBM's AI Horizons grant and IBM/SERB grants supporting Soumen Chakrabarti.

**Covers:** robustness and ablations: prompt types, shot counts, order variations (plan.md); chunk Sections 5.4-tail through 8 plus references/appendix anecdote header.
