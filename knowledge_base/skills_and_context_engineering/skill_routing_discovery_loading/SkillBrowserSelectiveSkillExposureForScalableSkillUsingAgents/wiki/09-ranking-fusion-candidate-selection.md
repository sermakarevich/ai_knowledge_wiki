[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ranking Fusion and Candidate Selection
**In one sentence:** Each retrieval path's ranked list is combined with reciprocal rank fusion into an initial candidate pool augmented by explicit capability/type overlaps, then re-scored with compatibility penalties and filtered by threshold/top-k with abstention when no valid skill remains.
## Key points
- Each retrieval path produces a ranked list combining BM25 ranking, sparse-view rankings, and dense-view rankings via reciprocal rank fusion.
- Fusion score is `s_rrf(j) = sum_{l in L} 1 / (60 + rank_l(j))` (19), where `L` contains all available retrieval rankings.
- Highest-ranked skills under `s_rrf` form an initial candidate pool, plus skills that explicitly overlap with requested capabilities or specified input/output types are added so structured requirements are not discarded for low general-retrieval rank.
- Final ranking score is `S(j) = α_lex s̄_lex(j) + α_sp s_sp(j) + α_de s_de(j) + α_rrf s̄_rrf(j) + α_cap s_cap(j) + α_use s_use(j) + α_in s_in(j) + α_out s_out(j) − α_pen (p_contra(j) + p_neg(j) + p_hard(j))` (20).
- Default weights are `α_lex = 0.2, α_sp = 0.1, α_de = 10.0` and `α_rrf = 0.2, α_pen = 1.0` (21), while `α_cap = α_use = α_in = α_out = 0` (22); those structured signals are still used for candidate inclusion, compatibility diagnosis, and hard-mismatch detection.
- Penalties are `p_contra` for query-matched contraindications, `p_neg` for exclusions in retrieval intent, and `p_hard` for explicit conflicts including missing required capabilities, incompatible input types, and violated readability or execution constraints.
- Candidates not exceeding a configurable minimum threshold are removed, remaining candidates are sorted by `S(j)`, and SKILLGREP returns top-k skill cards with identifiers, descriptions, matched capability signals, available sections, and score breakdowns for the subsequent skill-use stage.
- The tool abstains when no valid skill can satisfy an explicit hard requirement: empty repository, all skills violating required input or interaction constraints, all candidates missing required capabilities, or no candidate above threshold.
---
## A.4 Ranking fusion and candidate recall
**Covers:** Appendix A.4 (Eq. 19)

> "Each retrieval path produces a ranked list of skills. We combine the BM25 ranking, sparse-view rankings, and dense-view rankings using reciprocal rank fusion:"

$$s_{rrf}(j) = \sum_{\ell \in L} \frac{1}{60 + rank_{\ell}(j)}, \quad (19)$$

> "where L contains all available retrieval rankings."

> "The highest-ranked skills under s_rrf form an initial candidate pool. In addition, skills that explicitly overlap with requested capabilities or specified input/output types are added to the pool."

> "This design prevents structured requirements from being discarded solely because they are not highly ranked by the general retrieval signals."

## A.5 Compatibility-aware scoring
**Covers:** Appendix A.5 (Eqs. 20–22)

> "For each recalled candidate, SKILLGREP computes a final ranking score that combines retrieval relevance with compatibility penalties:"

$$S(j) = \alpha_{lex} \bar{s}_{lex}(j) + \alpha_{sp} s_{sp}(j) + \alpha_{de} s_{de}(j) + \alpha_{rrf} \bar{s}_{rrf}(j) + \alpha_{cap} s_{cap}(j) + \alpha_{use} s_{use}(j) + \alpha_{in} s_{in}(j) + \alpha_{out} s_{out}(j) - \alpha_{pen} (p_{contra}(j) + p_{neg}(j) + p_{hard}(j)). \quad (20)$$

> "Here, s̄_lex and s̄_rrf are normalized lexical and fusion scores; s_cap and s_use capture explicit overlaps with capability annotations and usage information; and s_in and s_out capture input/output type overlap."

| Parameter | Value |
|---|---|
| α_lex | 0.2 |
| α_sp | 0.1 |
| α_de | 10.0 |
| α_rrf | 0.2 |
| α_pen | 1.0 |
| α_cap | 0 |
| α_use | 0 |
| α_in | 0 |
| α_out | 0 |

> "Under the default configuration in our implementation, the final score uses α_lex = 0.2, α_sp = 0.1, α_de = 10.0, (21) α_rrf = 0.2, α_pen = 1.0, while the direct additive weights for capability, usage, and type overlaps are set to zero: α_cap = α_use = α_in = α_out = 0. (22)"

> "These structured signals are nevertheless used for candidate inclusion, compatibility diagnosis, and hard-mismatch detection."

| Penalty | Trigger |
|---|---|
| p_contra | query matches conditions under which a skill should not be used |
| p_neg | skill matches exclusions expressed in the retrieval intent |
| p_hard | explicit conflicts, including missing required capabilities, incompatible input types, and violated readability or execution constraints |

## A.6 Selection and abstention
**Covers:** Appendix A.6

> "Candidates whose final scores do not exceed a configurable minimum threshold are removed, and the remaining candidates are sorted by S(j)."

> "SKILLGREP returns the top-k ranked skill cards, including their identifiers, descriptions, matched capability signals, available sections, and score breakdowns."

> "The full content associated with a retrieved skill is incorporated in the subsequent skill-use stage."

> "The tool abstains when no valid skill can satisfy an explicit hard requirement."

Abstention is triggered when:
- the repository is empty;
- all skills violate required input or interaction constraints;
- all returned candidates miss required capabilities;
- no candidate remains above the score threshold.

> "This mechanism allows SKILLBROWSER to avoid injecting a retrieved skill when the repository does not contain a suitable capability."
