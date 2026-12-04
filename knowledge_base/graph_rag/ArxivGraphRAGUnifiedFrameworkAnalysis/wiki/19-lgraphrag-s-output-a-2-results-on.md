> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# LGraphRAG's Output and A.2 Results on Abstract QA Tasks

**In one sentence:** This chunk juxtaposes failure cases of LGraphRAG and Raptor on a MultihopQA rugby question with Appendix A.2 additional results on abstract QA tasks covering graph/index token costs, chunk-size effects, and the proposed CheapRAG method.

## Key points
- LGraphRAG's output answers "[OpenAI]" / "[Amazon]" to a rugby-team MultihopQA question whose retrieved summaries are off-topic (cricket, T20, CONCACAF, Davis Cup), illustrating failure case Figure 22.
- Raptor's output answers "[All Blacks]" with the reasoning "Overall, based on the articles, it is clear that France is the team that …", illustrating failure case Figure 20.
- The MultihopQA question asks which rugby team faced home defeats to Ireland, South Africa, and Argentina, aimed to kick for the corner for numerical advantage, and lost to Argentina in Christchurch and Sydney.
- Appendix A.2 Exp.1 reports token costs of graph and index building across all abstract QA datasets in Figures 23 and 24, with conclusions "highly similar" to Exp.2 in Section 7.2.
- Appendix A.2 Exp.2 reports performance under different chunk sizes in Figures 25–27: GGraphRAG stays stable via Map-Reduce synthesis, while FastGraphRAG and VanillaRAG vary because they depend on individual-chunk granularity.
- Regardless of chunk size, RAPTOR and GGraphRAG achieve the best performance, reaffirming that high-level structural information is essential for abstract QA tasks.
- The newly proposed CheapRAG generally outperforms the five baselines across chunk sizes, and under the 600-token setting surpasses GGraphRAG in more cases, attributed to smaller-chunk precision enhancing semantic similarity-based retrieval.

---

## LGraphRAG failure case (Figure 22)

**Covers:** MultihopQA rugby question; retrieved summaries; LGraphRAG output

| Item | Verbatim content from chunk |
|---|---|
| Question | "Which rugby team, featured in articles from 'The Independent - Sports' and 'The Roar Sports Writers Blog', faced home defeats to Ireland, South Africa, and Argentina, aimed to utilize a numerical advantage by kicking for the corner, and has players striving to conclude their careers on a high note, while also having lost to Argentina both in Christchurch and previously in Sydney?" |
| Retrieved summaries (1–7) | "1. Top Scorers of 2023. 2. Australian Davis Cup Team Advances to Final. 3. West Indies vs England T20 International Cricket Match. 4. CONCACAF Nations League Quarterfinal Second Leg. 5. France vs Italy Rugby World Cup Match. 6. England Cricket Team Struggles. 7. Australian Women's Cricket Team." |
| Retrieved detail | "• France defeated Italy 40-0 in a Rugby World Cup match, securing their spot in the quarterfinals." / "• France's top spot in Pool A is secured, and they will face either Ireland, South Africa, or Scotland …" |
| Output | "Output: [OpenAI]" / "Answer: [Amazon]" |
| Caption | "Figure 22: The failure case of LGraphRAG (II)." |

## Raptor failure case (Figure 20)

**Covers:** Raptor output on the same rugby question; loose summary issue

| Item | Verbatim content from chunk |
|---|---|
| Raptor output | "Overall, based on the articles, it is clear that France is the team that …" |
| Answer | "Answer: [All Blacks]" |
| Caption | "Figure 20: The failure case of Raptor." |
| Diagnosis fragment | "similar but not logically unified. For example, the summary "Top Scorers of 2023" in Figure 20 contains some loosely" |

## A.2 Results on abstract QA tasks — Exp.1 and Exp.2

**Covers:** Appendix A.2, Exp.1 token costs and Exp.2 chunk-size effects (Figures 23–28) plus CheapRAG

- Exp.1 verbatim: "Exp.1. Token costs of graph and index building. The token costs of the graph and index building across all abstract QA datasets are shown in Figures 23 and 24, respectively. The conclusions are highly similar to those Exp.2 in Section 7.2."
- Exp.2 verbatim claims:
  - "(1) The performance of GGraphRAG remains stable across different chunk sizes, likely due to its use of the Map-Reduce strategy for final answer synthesis, which mitigates the influence of chunk granularity."
  - "(2) In contrast, methods like FastGraphRAG and VanillaRAG show greater variance across chunk sizes, as their performance relies heavily on the granularity of individual chunks—smaller chunks tend to provide more precise information, directly impacting retrieval and generation quality."
  - "(3) Regardless of chunk size, RAPTOR and GGraphRAG consistently achieve the best performance, reaffirming our earlier conclusion that high-level structural information is essential for abstract QA tasks."
- CheapRAG verbatim: "Additionally, we evaluate our newly proposed method CheapRAG across different chunk sizes. As shown in Figure 28, CheapRAG generally outperforms the five baselines. Notably, under the 600-token setting, CheapRAG surpasses GGraphRAG in more cases. We attribute this to the higher precision of smaller chunks, which enhances the effectiveness of semantic similarity-based retrieval in CheapRAG."
- Figures cited in chunk: "Figures 23 and 24" (token costs); "Figures 25 to 27" (chunk-size performance); "Figure 28" (CheapRAG); "600-token setting".

## Numeric figure artifact in chunk

**Covers:** Trailing garbled numeric/axis fragment (values 105–107 with Tree/TKG/RKG/KG labels)

Verbatim fragment as present in the chunk body:

> "107 107 107 / 106 / 107 / 105 106 106 106 106 / Tree TKG RKG Tree TKG RKG Tree TKG RKG Tree TKG RKG Tree KG TKG / (a) Mix (b) MultihopSum (c) Agriculture (d) CS (e) Legal"

No further claim about these numbers is stated in the chunk text, so no interpretation is added.

**Covers:** Chunk 19 body (LGraphRAG Figure 22 failure case + Raptor Figure 20 failure case + Appendix A.2 Exp.1/Exp.2 abstract-QA results and CheapRAG at 600-token setting).
