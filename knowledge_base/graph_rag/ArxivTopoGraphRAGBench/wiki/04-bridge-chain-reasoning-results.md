[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Bridge-Chain Reasoning Results
**In one sentence:** Text-only GraphRAG step coverage collapses on visual-only bridge paths while page-level visual retrieval does not recover bridge dependencies and multimodal GraphRAG preserves cross-modal dependencies better but still varies by ordered path.
## Key points
- LightRAG step coverage falls from 84.6% on text-only bridge paths to 65.1% on mixed paths and 44.9% on visual-only paths.
- HippoRAG declines more sharply from 65.4% on text-only paths to 44.5% on mixed paths and 23.9% on visual-only paths.
- Microsoft GraphRAG step coverage is 75.2% text-only, 57.2% mixed, and 40.1% visual-only, showing the same degradation is not limited to final-answer accuracy.
- VisRAG step coverage remains below 50% on mixed (49.8%) and visual-only (49.4%) bridge families, with ordered-path accuracy of 32.9% on figure→figure, 26.6% on table→table, 9.3% on figure→table, and 18.3% on table→figure.
- RAG-Anything and MegaRAG reach 51.8% accuracy on figure→table, and MegaRAG reaches 65.0% on table→figure, with MegaRAG step coverage of 85.2% text-only, 79.9% mixed, and 83.0% visual-only.
- On synthesis by evidence composition, LightRAG drops from 46.6% text-only to 27.4% cross-modal and HippoRAG drops from 44.4% to 18.4%, while RAG-Anything achieves 43.2% and MegaRAG 42.7% on cross-modal synthesis.
- MegaRAG achieves 83.0% step coverage on visual-only bridge paths compared with 44.9% for LightRAG and 49.4% for VisRAG, yet remaining variation across ordered paths shows modality alignment remains a central bottleneck.
---
## Step coverage by bridge evidence family
**Covers:** Figure 4 table: Step Coverage (%) by Family

| Family | LightRAG | HippoRAG | Microsoft GraphRAG | VisRAG | RAG-Anything | MegaRAG |
|---|---|---|---|---|---|---|
| Text-only | 84.6 | 65.4 | 75.2 | 59.8 | 87.8 | 85.2 |
| Mixed | 65.1 | 44.5 | 57.2 | 49.8 | 72.6 | 79.9 |
| Visual-only | 44.9 | 23.9 | 40.1 | 49.4 | 72.1 | 83.0 |

> "The summary tables show that this degradation is not limited to final-answer accuracy. On text→text paths, LightRAG obtains 84.6% step coverage, but drops to 44.9% on visual-only paths. HippoRAG declines more sharply, from 65.4% to 23.9%."
> "This indicates that text-only GraphRAG systems often fail to recover or express the required hop structure when the bridge dependency is grounded in figures or tables."

Figure 4 context from chunk:

> "Figure 4: Bridge-chain reasoning across ordered evidence paths and metric families. The radar plot shows path-level answer accuracy. The tables summarize answer accuracy, faithfulness, and step coverage by bridge evidence family. Faithfulness for VisRAG is omitted because its retrieved context is represented as page-level visual input rather than textual evidence strings."

## Ordered bridge-path results
**Covers:** Figure 4 discussion: figure→figure, table→table, figure→table, table→figure

- VisRAG: "reaches 32.9% accuracy on figure→figure and 26.6% on table→table, but only 9.3% on figure→table and 18.3% on table→figure."
- VisRAG interpretation: "VisRAG improves access to visual page content, but does not solve bridge dependency recovery."
- VisRAG mechanism: "page-level visual retrieval can expose relevant visual evidence, but does not reliably identify the specific layout unit linked by the bridge entity."
- Multimodal systems: "Multimodal GraphRAG systems are more robust. RAG-Anything and MegaRAG reach 51.8% accuracy on figure→table, and MegaRAG reaches 65.0% on table→figure."
- Family-level comparison: "MegaRAG achieves 83.0% step coverage on visual-only bridge paths, compared with 44.9% for LightRAG and 49.4% for VisRAG."
- Mechanism claimed: "These gains indicate that multimodal graph structures help preserve dependencies between heterogeneous evidence units."
- Caveat: "However, the remaining variation across ordered paths shows that modality alignment remains a central bottleneck for bridge-chain reasoning."
- Pointer: "Complete path-level accuracy and step-coverage results are reported in Appendix C."

## Multi-source synthesis by evidence composition
**Covers:** Section 5.5 Multi-Source Synthesis, Table 3

| Composition | LightRAG | HippoRAG | Microsoft GraphRAG | VisRAG | RAG-Anything | MegaRAG |
|---|---|---|---|---|---|---|
| Text-only | 46.6 | 44.4 | 45.9 | 34.1 | 54.5 | 51.0 |
| Figure-only | 36.3 | 29.2 | 31.9 | 30.3 | 46.2 | 46.7 |
| Table-only | 30.1 | 22.8 | 27.5 | 22.1 | 34.4 | 38.4 |
| Cross-modal | 27.4 | 18.4 | 27.2 | 22.7 | 43.2 | 42.7 |

Table caption in chunk: "Table 3: Answer accuracy on synthesis questions by evidence composition."

> "Synthesis questions supported only by textual evidence are consistently easier than those requiring visual, tabular, or cross-modal evidence."
> "For example, LightRAG reaches 46.6% accuracy on text-only synthesis but drops to 27.4% on cross-modal synthesis, while HippoRAG drops from 44.4% to 18.4%."
> "This shows that synthesis difficulty is not only a function of aggregating multiple facts; it also depends on whether those facts are grounded in heterogeneous document units."

VisRAG synthesis:

> "VisRAG does not close this gap despite direct access to page-level visual inputs. It obtains 30.3% accuracy on figure-only synthesis, 22.1% on table-only synthesis, and 22.7% on cross-modal synthesis, suggesting that page-level visual retrieval is insufficient for aggregating multiple fine-grained evidence points."

Multimodal synthesis:

> "Multimodal GraphRAG systems are more robust across evidence compositions: RAG-Anything achieves 43.2% accuracy on cross-modal synthesis, while MegaRAG reaches 38.4% on table-only and 42.7% on cross-modal synthesis."
> "However, both systems still trail their text-only synthesis performance, indicating that heterogeneous evidence aggregation remains a central challenge."
> "A complementary breakdown by synthesis pattern is provided in Appendix C."

## Conclusion included in chunk
**Covers:** Section 6 Conclusion

> "In this paper, we presented a layout-grounded benchmark for evaluating multimodal evidence reasoning in GraphRAG. The benchmark contains 2,024 QA pairs across 201 long and layout-rich documents, with evidence grounded in text, figures, tables, and document layouts."
> "It covers three controlled evidence topologies: single-hop retrieval, bridge-chain reasoning, and multi-source synthesis."
> "Through a bottom-up construction pipeline and counterfactual validation, the benchmark is designed to test whether systems can recover and use the intended evidence structure rather than rely on shortcut retrieval or single-source evidence."
> "Multimodal GraphRAG systems achieve the strongest overall performance, but their gains are conditional on correctly grounding visual and tabular evidence, aligning evidence across modalities, and composing multiple evidence units into complete reasoning steps."
> "Text-only GraphRAG remains limited when key dependencies are grounded outside text, while VisRAG-style page retrieval does not reliably recover fine-grained evidence topology."
