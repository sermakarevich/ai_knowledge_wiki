> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Recall misjudges retrieval quality
**In one sentence:** Recall@10 misjudges retrieval quality in both directions — in theory by construction and, on these sets, in measurement — because recall counts how many exact neighbours a list keeps while retrieval quality depends only on where the relevant documents land.
## Key points
- Recall@10 is the share of the exact top-10 vectors among a system's top-10 retained vectors, while retrieval quality depends only on where the relevant documents land, so the two measures count different things and can disagree in both directions (Figure 1).
- Proposition 2 constructs, for every query, top-k lists with recall@k = 1/k that meet f and lists with recall@k = (k − 1)/k that miss f, so any gate g with 1/k < g ≤ (k − 1)/k rejects a configuration that meets f and accepts one that misses it.
- With k = 10, every recall gate from just above 0.1 up to 0.9 can fail in both directions.
- On the code sets (exploratory), 9 of the authors' 22 distinct operating points have recall@10 between 0.78 and 0.9 yet all 9 keep at least 99% of exact retrieval quality on held-out queries by the point estimate, and a recall@10 gate at 0.9 would have rejected every one of them.
- Across the 58 distinct frozen points of the authors and of the dev-fastest libraries, 14 have recall@10 below 0.9 and keep 99%, while 6 — all of libraries — have recall@10 of at least 0.9 and miss 99% on held-out queries; in the headline cells, minimum/median recall@10 is 0.78/0.92 for the authors' points and 0.81/0.93 for the libraries' points.
- On the fresh replication sets (post hoc; 240 dev configurations computed on each of CQADupStack and MS MARCO), none of the configurations meeting f = 0.99 by the bound (157 and 133 respectively) has recall@10 below 0.9 — lowest 0.90 and 0.92 — so the large code-set recall gaps do not replicate there.
- A recall gate still misjudges quality both ways on the fresh sets: a gate at 0.9 admits 32 configurations on CQADupStack and 60 on MS MARCO that miss the quality target, and a gate at 0.95 rejects 31 and 26 configurations that meet it.
---
## Recall and retrieval quality count different things

In the main study and on each replication set, recall@10 and retrieval quality disagree in both directions (Figure 1). Some configurations with low recall keep the retrieval quality, and some with high recall lose it.

Recall@10 here is the share of the exact top-10 vectors among a system's top-10 retained vectors.

The two measures count different things. Recall counts how many exact neighbours a list keeps, and retrieval quality depends only on where the relevant documents land. Proposition 2 shows that this alone is enough for a recall gate to fail in both directions. Kuffo et al. [21] report the first direction on their sets: recall charges a list for missing exact neighbours that are not relevant.

## Proposition 2: recall does not decide the quality target

> **Proposition 2** (Recall does not decide the quality target). Let each document have one vector, let each query have a single relevant document, and let exact search rank that document first. Let k ≥ 2, let the collection hold at least 2k vectors, and let 0 < f ≤ 1. Then there are top-k lists with recall@k = 1/k on every query that meet f, and top-k lists with recall@k = (k − 1)/k on every query that miss f. Hence, for every gate g with 1/k < g ≤ (k − 1)/k, the rule "recall@k ≥ g" rejects a configuration that meets f and accepts one that misses it.

_Proof, in brief._ Let E_q be the exact top-k vectors of q, with the relevant vector r_q first.

- **First list (low recall, meets f):** keep r_q in first place and fill the other k − 1 places with vectors outside E_q. Its recall@k is 1/k, and Q_sys,q = Q_exact,q = 1 for MRR@10 and nDCG@10.
- **Second list (high recall, misses f):** take the k − 1 vectors of E_q other than r_q and one vector outside E_q. Its recall@k is (k − 1)/k, and Q_sys,q = 0.

In both cases d_q is the same for every query, so every bootstrap resample has the same mean and L(d̄) = d̄. The first list gives d̄ = 1 − f ≥ 0 and meets f; the second gives d̄ = −f < 0 and misses it. A gate g in the stated range rejects the first list because 1/k < g, and accepts the second because (k − 1)/k ≥ g.

With k = 10, every gate from just above 0.1 up to 0.9 can fail in both directions. The proposition says only what is possible; the measurements below show what happens on our sets.

## Code sets: low recall, full quality (exploratory)

The authors' result lists are byte-identical on every CPU, so the 73 CPU–set–model cells of the main study hold 22 distinct operating points of theirs. Of these, 9 have recall@10 between 0.78 and 0.9, and all 9 keep at least 99% of exact retrieval quality on held-out queries by the point estimate. A recall@10 gate at 0.9 would have rejected every one of them. All of them are code-set points, so this result inherits the exploratory status of the code sets (Section 8.1).

Document-level recall@10, which compares the top-10 documents instead of the top-10 vectors, gives the same picture: 9 of 22 points fall below 0.9, the lowest at 0.78 (Appendix H).

| Code-set measurement | Numbers |
|---|---|
| Main-study cells → distinct operating points (authors) | 73 cells → 22 distinct points |
| Points with recall@10 in [0.78, 0.9] keeping ≥99% quality | 9 of 22 (all 9) |
| Document-level recall@10 below 0.9 | 9 of 22; lowest 0.78 |
| Frozen points (authors + dev-fastest libraries) with recall@10 < 0.9 keeping 99% | 14 of 58 |
| Frozen points with recall@10 ≥ 0.9 missing 99% | 6 of 58, all libraries |
| Headline cells, min / median recall@10 — authors | 0.78 / 0.92 |
| Headline cells, min / median recall@10 — libraries | 0.81 / 0.93 |

## Fresh sets: the gap is smaller but runs both ways (post hoc)

The replication sets have one vector per document and BEIR labels. Recall@10 was computed for every dev configuration of every system on them: 240 on CQADupStack and 240 on MS MARCO.

| Fresh-set measurement | CQADupStack | MS MARCO |
|---|---|---|
| Dev configurations computed | 240 | 240 |
| Configurations meeting f = 0.99 by the bound | 157 | 133 |
| Lowest recall@10 among those meeting f = 0.99 | 0.90 | 0.92 |
| Gate 0.9 admits configurations that miss the target | 32 | 60 |
| Gate 0.95 rejects configurations that meet the target | 31 | 26 |

None of the configurations meeting f = 0.99 has recall@10 below 0.9, so the large recall gaps of the code sets do not replicate on these two sets. A recall gate still misjudges quality in both directions, as the table shows.

## Consequence

A recall target is not a reliable stand-in for a retrieval-quality target on these sets, in either direction. Proposition 2 shows that the disagreement is possible by construction; the authors did not measure which mechanism produces it on our sets, and state no cause. The protocol of Section 3 therefore selects every system at a share of exact retrieval quality, which the rest of the paper uses.

**Covers:** Section 4, "Recall misjudges retrieval quality" — Proposition 2 and proof, code-set evidence (exploratory), and fresh replication sets CQADupStack and MS MARCO (post hoc).
