> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References
**In one sentence:** This chunk is the paper's bibliography entries [3]–[38], listing prior work on language models, query optimization, learned systems, and semantic/unstructured analytics cited by Cortex AISQL.
## Key points
- The chunk contains 36 bibliography entries numbered [3] through [38], with no body text beyond citation details.
- The earliest cited work is from 1993 ([11] Hellerstein and Stonebraker on predicate migration) and the latest is dated 2026 ([21] Liskowski and Schmaus, arXiv:2604.00660).
- Language-model foundations cited include [3] Brown et al. 2020 "Language models are few-shot learners" (NeurIPS 33, pp. 1877–1901), [33] Touvron et al. 2023 Llama (arXiv:2302.13971), [28] Ouyang et al. 2022 instruction tuning (NeurIPS 35, pp. 27730–27744), and [35] Wei et al. 2022 chain-of-thought prompting (NeurIPS 35, pp. 24824–24837).
- Classic expensive-predicate and caching optimization work cited includes [4] Chaudhuri and Shim 1999 (ACM TODS 24(2), pp. 177–228), [11] Hellerstein and Stonebraker 1993 (SIGMOD '93, pp. 267–276), and [9] Hellerstein and Naughton 1996 (SIGMOD '96, pp. 423–434).
- Learned-system and cardinality work cited includes [7] Ding et al. 2020 ALEX (SIGMOD '20, pp. 969–984), [12] Hilprecht et al. 2020 DeepDB (VLDB 13(7), pp. 992–1005), [17] Kipf et al. 2018 learned cardinalities (arXiv:1809.00677), [18] Kraska et al. 2019 SageDB (CIDR 2019), [19] Kraska et al. 2018 learned index structures (SIGMOD '18, pp. 489–504), and [36] Yang et al. 2019 deep unsupervised cardinality estimation (VLDB 13(3), pp. 279–292).
- Semantic/unstructured and LLM-analytics engines cited include [6] Dai et al. 2025 UQE (NeurIPS '24, Article 938, 32 pages), [13] Jo and Trummer 2024 ThalamusDB (Proc. ACM Manag. Data 2(3), Article 186, 26 pages), [22] Liu et al. 2025 Palimpzest (CIDR 2025), [23] Liu et al. 2024 SUQL (NAACL 2024 Findings, pp. 4535–4555), [29] Patel et al. 2025 LOTUS (VLDB 18(11), pp. 4171–4184), and [31] Shankar et al. 2025 DocETL (VLDB 18(9), pp. 3035–3048).
- Cost/cascade and optimizer references cited include [5] Chen et al. 2023 FrugalGPT (arXiv:2305.05176), [21] Liskowski and Schmaus 2026 streaming model cascades (arXiv:2604.00660), [37] Zellinger and Thomson 2025 rational tuning of LLM cascades (arXiv:2501.09345), [24] Marcus et al. 2022 Bao (SIGMOD Rec. 51(1), pp. 6–13), [25] Marcus et al. 2019 Neo (VLDB 12(11), pp. 1705–1718), and [32] Stillger et al. 2001 LEO (VLDB '01, pp. 19–28).
---
## Foundation language models and prompting
| Ref | Verbatim title / venue as given | Year | Identifier / pages |
|---|---|---|---|
| [3] | "Language models are few-shot learners. Advances in neural information processing systems 33 (2020), 1877–1901" | 2020 | CorpusID:269626470 |
| [28] | "Training language models to follow instructions with human feedback. Advances in neural information processing systems 35 (2022), 27730–27744" | 2022 | — |
| [33] | "Llama: Open and efficient foundation language models. arXiv preprint arXiv:2302.13971 (2023)" | 2023 | arXiv:2302.13971 |
| [35] | "Chain-of-thought prompting elicits reasoning in large language models. Advances in neural information processing systems 35 (2022), 24824–24837" | 2022 | — |

## Classic query optimization with expensive predicates
| Ref | Verbatim title / venue as given | Year | Pages / DOI |
|---|---|---|---|
| [4] | "Optimization of queries with user-defined predicates. ACM Trans. Database Syst. 24, 2 (June 1999), 177–228. doi:10.1145/320248.320249" | 1999 | pp. 177–228 |
| [9] | "Query execution techniques for caching expensive methods. In Proceedings of the 1996 ACM SIGMOD International Conference on Management of Data (Montreal, Quebec, Canada) (SIGMOD '96) ... 423–434. doi:10.1145/233269.233359" | 1996 | pp. 423–434 |
| [11] | "Predicate migration: optimizing queries with expensive predicates. In Proceedings of the 1993 ACM SIGMOD International Conference on Management of Data (Washington, D.C., USA) (SIGMOD '93) ... 267–276. doi:10.1145/170035.170078" | 1993 | pp. 267–276 |
| [10] | "The MADlib analytics library: or MAD skills, the SQL. Proc. VLDB Endow. 5, 12 (Aug. 2012), 1700–1711. doi:10.14778/2367502.2367510" | 2012 | pp. 1700–1711 |
| [8] | "What is BigQuery?. In Proceedings of the 19th International Database Engineering & Applications Symposium (Yokohama, Japan) (IDEAS '15) ... 202–203. doi:10.1145/2790755.2790797" | 2015 | pp. 202–203 |

## Learned systems, cardinality, and self-driving databases
| Ref | Verbatim title / venue as given | Year | Pages / DOI |
|---|---|---|---|
| [7] | "ALEX: An Updatable Adaptive Learned Index. In Proceedings of the 2020 ACM SIGMOD International Conference on Management of Data (Portland, OR, USA) (SIGMOD '20) ... 969–984. doi:10.1145/3318464.3389711" | 2020 | pp. 969–984 |
| [12] | "DeepDB: learn from data, not from queries! Proc. VLDB Endow. 13, 7 (March 2020), 992–1005. doi:10.14778/3384345.3384349" | 2020 | pp. 992–1005 |
| [17] | "Learned cardinalities: Estimating correlated joins with deep learning. arXiv preprint arXiv:1809.00677 (2018)" | 2018 | arXiv:1809.00677 |
| [18] | "SageDB: A Learned Database System. In 9th Biennial Conference on Innovative Data Systems Research, CIDR 2019, Asilomar, CA, USA, January 13-16, 2019" | 2019 | cidr2019/papers/p117-kraska-cidr19.pdf |
| [19] | "The Case for Learned Index Structures. In Proceedings of the 2018 International Conference on Management of Data (Houston, TX, USA) (SIGMOD '18) ... 489–504. doi:10.1145/3183713.3196909" | 2018 | pp. 489–504 |
| [36] | "Deep unsupervised cardinality estimation. Proc. VLDB Endow. 13, 3 (Nov. 2019), 279–292. doi:10.14778/3368289.3368294" | 2019 | pp. 279–292 |
| [30] | "Self-Driving Database Management Systems.. In CIDR, Vol. 4. 1." | 2017 | CIDR Vol. 4 |
| [32] | "LEO - DB2's LEarning Optimizer. In Proceedings of the 27th International Conference on Very Large Data Bases (VLDB '01) ... 19–28" | 2001 | pp. 19–28 |
| [34] | "Automatic Database Management System Tuning Through Large-scale Machine Learning. In Proceedings of the 2017 ACM International Conference on Management of Data (Chicago, Illinois, USA) (SIGMOD '17) ... 1009–1024. doi:10.1145/3035918.3064029" | 2017 | pp. 1009–1024 |
| [38] | "An End-to-End Automatic Cloud Database Tuning System Using Deep Reinforcement Learning. In Proceedings of the 2019 International Conference on Management of Data (Amsterdam, Netherlands) (SIGMOD '19) ... 415–432. doi:10.1145/3299869.3300085" | 2019 | pp. 415–432 |
| [24] | "Bao: Making Learned Query Optimization Practical. SIGMOD Rec. 51, 1 (June 2022), 6–13. doi:10.1145/3542700.3542703" | 2022 | pp. 6–13 |
| [25] | "Neo: a learned query optimizer. Proc. VLDB Endow. 12, 11 (July 2019), 1705–1718. doi:10.14778/3342263.3342644" | 2019 | pp. 1705–1718 |
| [26] | "Deep Reinforcement Learning for Join Order Enumeration. In Proceedings of the First International Workshop on Exploiting Artificial Intelligence Techniques for Data Management (Houston, TX, USA) (aiDM'18) ... Article 3, 4 pages. doi:10.1145/3211954.3211957" | 2018 | Article 3, 4 pages |

## Semantic, video, and document analytics engines
| Ref | Verbatim title / venue as given | Year | Pages / DOI |
|---|---|---|---|
| [6] | "UQE: a query engine for unstructured databases. In Proceedings of the 38th International Conference on Neural Information Processing Systems (Vancouver, BC, Canada) (NIPS '24) ... Article 938, 32 pages" | 2025 | Article 938, 32 pages |
| [13] | "ThalamusDB: Approximate Query Processing on Multi-Modal Data. Proc. ACM Manag. Data 2, 3, Article 186 (May 2024), 26 pages. doi:10.1145/3654989" | 2024 | Article 186, 26 pages |
| [14] | "BlazeIt: optimizing declarative aggregation and limit queries for neural network-based video analytics. Proc. VLDB Endow. 13, 4 (Dec. 2019), 533–546. doi:10.14778/3372716.3372725" | 2019 | pp. 533–546 |
| [15] | "Approximate selection with guarantees using proxies. arXiv preprint arXiv:2004.00827 (2020)" | 2020 | arXiv:2004.00827 |
| [16] | "TASTI: Semantic Indexes for Machine Learning-based Queries over Unstructured Data. In Proceedings of the 2022 International Conference on Management of Data (Philadelphia, PA, USA) (SIGMOD '22) ... 1934–1947. doi:10.1145/3514221.3517897" | 2022 | pp. 1934–1947 |
| [20] | "Towards Accurate and Efficient Document Analytics with Large Language Models. ArXiv abs/2405.04674 (2024)" | 2024 | abs/2405.04674 |
| [22] | "Palimpzest: Optimizing AI-Powered Analytics with Declarative Query Processing. In Proceedings of the Conference on Innovative Database Research (CIDR) (2025)" | 2025 | — |
| [23] | "SUQL: Conversational Search over Structured and Unstructured Data with Large Language Models. In Findings of the Association for Computational Linguistics: NAACL 2024 ... 4535–4555. doi:10.18653/v1/2024.findings-naacl.283" | 2024 | pp. 4535–4555 |
| [29] | "Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS. Proc. VLDB Endow. 18, 11 (Sept. 2025), 4171–4184. doi:10.14778/3749646.3749685" | 2025 | pp. 4171–4184 |
| [31] | "DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing. Proc. VLDB Endow. 18, 9 (Sept. 2025), 3035–3048. doi:10.14778/3746405.3746426" | 2025 | pp. 3035–3048 |

## Cost-aware LLM use, cascades, and commercial AI SQL
| Ref | Verbatim title / venue as given | Year | Identifier |
|---|---|---|---|
| [5] | "FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance. arXiv:2305.05176 [cs.LG]" | 2023 | arXiv:2305.05176 |
| [21] | "Streaming Model Cascades for Semantic SQL. arXiv:2604.00660 [cs.DB]" | 2026 | arXiv:2604.00660 |
| [37] | "Rational Tuning of LLM Cascades via Probabilistic Modeling. arXiv:2501.09345 [cs.LG]" | 2025 | arXiv:2501.09345 |
| [27] | "New T-SQL AI Features are now in Public Preview for Azure SQL and SQL database in Microsoft Fabric. https://devblogs.microsoft.com/azure-sql/ai-functions-public-preview-azure-sql. Accessed: 2025-10-01" | 2025 | Accessed: 2025-10-01 |

**Covers:** References [3]–[38]
