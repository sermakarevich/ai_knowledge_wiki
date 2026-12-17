> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work and Conclusion: Local Indexes Sidestep Maintenance and Fit Filtered Search
**In one sentence:** Local per-row-group indexes sidestep the maintenance problem of global vector indexes, and DuckIR's deeply integrated PDX search stays predicate-agnostic while remaining competitive with heavier graph-based indexes.
## Key points
- Prior work on global indexes (e.g., SPFresh [39] and Quake [26]) aims to make them updatable without degrading search quality and adaptive to drift, whereas this paper states: "We fully sidestep the maintenance challenge thanks to local indexes."
- Filtered-search research largely relies on building specialized hybrid indexes [10, 28] or picks strategies by cost model [37].
- In contrast, this paper exploits the host database's vectorized engine to be predicate-agnostic, aligning with [5, 22].
- DuckIR is introduced as a DuckDB extension that creates one local vector index per row group and integrates PDX vector search into the system.
- Local indexes make vector indexing "as cheap as ingestion (thanks to SuperKMeans), resilient to distribution drift and parallelizable."
- The integrated PDX index can "intertwine arbitrary pushed-down SQL predicates inside its pruning mechanism, down to skipping whole row groups via zone maps."
- Local indexes keep search performance competitive with heavier graph-based indexes thanks to the raw speed of PDX, and the local-index pattern is claimed to generalize to file formats, data lakes, and other search modalities.
---
## Related work: updatable global indexes
> "There has been research on making global indexes updatable without degrading search quality and being adaptive to drift (e.g., SPFresh [39], Quake [26]). We fully sidestep the maintenance challenge thanks to local indexes."

| Challenge | Prior approaches cited in the chunk | Contrast claimed for local indexes |
|---|---|---|
| Maintaining a global index under updates and drift | SPFresh [39], Quake [26] — research on making global indexes updatable without degrading search quality and adaptive to drift | Sidestepped entirely thanks to local indexes |

## Related work: filtered search
> "On the other hand, filtered-search research largely relies on building specialized hybrid indexes [10,28] or picks strategies by cost model [37]. In contrast, we exploit the host database vectorized engine to be predicate-agnostic, aligning with [5,22]."

| Filtered-search strategy in prior work | References cited | Contrast claimed in this paper |
|---|---|---|
| Building specialized hybrid indexes | [10, 28] | Exploit the host database vectorized engine |
| Picking strategies by cost model | [37] | Be predicate-agnostic, aligning with [5, 22] |

## 9 Conclusion
> "We argue that vector search does not have to be a foreign body inside a database. We introduce DuckIR, a DuckDB extension that creates one local vector index per row group and integrates PDX vector search into the system."

The conclusion's claims, in order:

- Local indexes make "vector indexing as cheap as ingestion (thanks to SuperKMeans), resilient to distribution drift and parallelizable."
- "the deeply integrated PDX index perfectly fits filtered vector search as it can intertwine arbitrary pushed-down SQL predicates inside its pruning mechanism, down to skipping whole row groups via zone maps."
- "local indexes keep search performance competitive with heavier graph-based indexes thanks to the raw speed of PDX."
- "We think the local-index pattern generalizes to file formats, data lakes, and other search modalities."

## References cited in this chunk's text
The bibliography in this chunk runs from [1] to [41]. The entries cited in the related-work and conclusion text above are listed in the chunk as:

| Ref | Work as listed in the chunk | Venue / pages as listed |
|---|---|---|
| [5] | Yannis Chronis, Helena Caminal, Yannis Papakonstantinou, Fatma Özcan, and Anastasia Ailamaki. 2025. Filtered vector search: State-of-the-art and research opportunities. | _PVLDB_ 18, 12 (2025), 5488–5492 |
| [10] | Siddharth Gollapudi, Neel Karia, Varun Sivashankar, Ravishankar Krishnaswamy, Nikit Begwani, Swapnil Raz, Yiyong Lin, Yin Zhang, Neelam Mahapatro, Premkumar Srinivasan, et al. 2023. Filtered-diskann: Graph algorithms for approximate nearest neighbor search with filters. | In _Proc. ACM Web Conference_. 3406–3416 |
| [22] | Jiayi Liu, Yunan Zhang, Chenzhe Jin, Aditya Gupta, Shige Liu, and Jianguo Wang. 2026. Fast Vector Search in PostgreSQL: A Decoupled Approach. | In _CIDR_ |
| [26] | Jason Mohoney, Devesh Sarda, Mengze Tang, Shihabur Rahman Chowdhury, Anil Pacaci, Ihab F Ilyas, Theodoros Rekatsinas, and Shivaram Venkataraman. 2025. Quake: adaptive indexing for vector search. | In _19th USENIX Symposium on Operating Systems Design and Implementation (OSDI 25)_. 153–169 |
| [28] | Liana Patel, Peter Kraft, Carlos Guestrin, and Matei Zaharia. 2024. Acorn: Performant and predicate-agnostic search over vector embeddings and structured data. | _Proc. SIGMOD_ 2, 3 (2024), 1–27 |
| [37] | Chuangxian Wei, Bin Wu, Sheng Wang, Renjie Lou, Chaoqun Zhan, Feifei Li, and Yuanzhe Cai. 2020. AnalyticDB-V: A Hybrid Analytical Engine Towards Query Fusion for Structured and Unstructured Data. | _PVLDB_ 13, 12 (2020), 3152–3165 |
| [39] | Yuming Xu, Hengyu Liang, Jin Li, Shuotao Xu, Qi Chen, Qianxi Zhang, Cheng Li, Ziyue Yang, Fan Yang, Yuqing Yang, et al. 2023. Spfresh: Incremental in-place update for billion-scale vector search. | In _Proc. SOSP_. 545–561 |

**Covers:** Tail of related work on updatable global indexes and filtered search (SPFresh [39], Quake [26], hybrid indexes [10, 28], cost-model selection [37], predicate-agnostic alignment [5, 22]), Section 9 Conclusion on DuckIR, and References [1]–[41].
