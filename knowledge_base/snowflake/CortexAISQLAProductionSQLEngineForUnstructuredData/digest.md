> [[index|Wiki]] | [[summary|Summary]]
# Cortex AISQL: A Production SQL Engine for Unstructured Data — Digest

## 1. [[wiki/01-cortex-aisql-production-engine|Cortex AISQL: A Production SQL Engine]]
**In one sentence:** Snowflake's Cortex AISQL is a production query execution engine that integrates AI semantic reasoning into SQL and addresses production-scale cost through AI-aware optimization, adaptive model cascades, and semantic-join rewriting.
## Key points
- Goal is declarative queries blending relational operations with semantic reasoning over structured and unstructured data.
- Core problem is that semantic operations cost more than traditional SQL operations and have different latency/throughput characteristics, making large-scale use prohibitively expensive.
- Current query execution engines are not designed to optimize semantic operations, often leading to suboptimal query plans.
- Cost and selectivity of semantic operations are typically unknown at compilation time, compounding optimization difficulty.
- AI-aware query optimization treats AI inference cost as a first-class optimization objective and reasons about LLM cost during planning for 2–8× speedups.
- Adaptive model cascades route most rows through a fast proxy model and escalate uncertain cases to a powerful oracle model, with 2–6× speedups at 90–95% of oracle model quality.
- Semantic join query rewriting lowers quadratic join time complexity to linear by reformulation as multi-label classification tasks, for 15–70× speedups, often with improved prediction quality.
- AISQL is deployed in production at Snowflake, powering diverse customer workloads across analytics, search, and content understanding.

## 2. [[wiki/02-introduction-and-motivation|Introduction and Motivation]]
**In one sentence:** Cortex AISQL brings LLM-powered semantic operators natively into SQL to eliminate external pipelines for unstructured data, addressing their prohibitive cost and optimizer opacity with AI-aware optimization, adaptive model cascades, and join rewriting shaped by production workload data.
## Key points
- Enterprises store vast unstructured content (documents, images, audio, text) alongside structured tables, but warehouses lack native semantic reasoning, forcing export to external systems, custom scripts, and LLM-API pipelines.
- External pipelines cause friction: data movement increases latency and cost, manual orchestration is error-prone, and the database loses end-to-end optimization ability.
- Cortex AISQL extends SQL with native operators — AI_COMPLETE, AI_FILTER, AI_JOIN, AI_CLASSIFY, AI_AGG, and AI_SUMMARIZE_AGG — that compose with traditional SQL for declarative structured-plus-semantic queries.
- Semantic operators are orders of magnitude more expensive than SQL: a single AI_FILTER on a million-row table can invoke an LLM once per row, and AI operations dominate execution budgets.
- Semantic operators are black boxes: cost and selectivity cannot be inferred from statistics or column distributions, and estimating pass rate or evaluation cost is nearly impossible at compile time, so traditional heuristics (minimize joins, push filters below joins) can yield extremely inefficient plans.
- Production data shows multi-table queries are nearly 40% of AISQL workloads and consume over half of aggregate computation time, guiding query- and operator-level optimization.
- Three strategies address this: (1) AI-aware optimization yielding 2×–8× faster plans, (2) adaptive model cascades yielding 2–6× speedups at 90–95% oracle quality (5.85× on NQ), and (3) join-to-classification rewriting yielding 15–70× speedups (69.52× on CNN, 4.4 hours to 3.8 minutes).

## 3. [[wiki/03-aisql-operators-map-filter-join|AISQL Operators — The Core Operators]]
**In one sentence:** Cortex AISQL extends SQL with natural-language semantic operators whose signatures, behavior, and usage compose with standard SQL while exposing data-parallel execution for rich analytical workflows.
## Key points
- Core operators extend SQL with natural-language semantics to express complex analytical tasks directly within queries.
- Each operator is specified by signature, behavior, and typical usage and composes with standard SQL.
- Operators expose data-parallel execution to support rich analytical workflows.
- `AI_COMPLETE_ρ` implements map/projection: it transforms text expressions via a low-level LLM interface, returning a text response per row for task instruction `ρ`.
- A `PROMPT` object provides a convenience interface for including image or other multimodal data in the operator call.
- `AI_FILTER_φ` is a boolean operator for use in a SQL `WHERE` clause, projecting each row to boolean based on natural-language predicate `φ`.
- `AI_FILTER_φ` extends via the `PROMPT` object to multiple table and column arguments for use in a SQL `JOIN` (`ON AI_FILTER(...)`).
- A naive join implementation applies O(MN) `AI_FILTER` invocations when joining tables with M and N rows, though optimization techniques help reduce this growth rate in practice (see Section 5.3).

## 4. [[wiki/04-classify-and-summarize-agg|Classify and Hierarchical Summarize Aggregation]]
**In one sentence:** AI_CLASSIFY constrains per-row LLM output to a finite candidate set for SQL-composable classification, while AI_SUMMARIZE_AGG reduces oversized text columns via hierarchical batched Extract–Combine–Summarize aggregation.
## Key points
- AI_CLASSIFY projects each row into a discrete category selected from a finite candidate set `{c1, ..., ck}` based on natural-language instruction, unlike AI_COMPLETE which freely generates text.
- Each classification is computed independently, supporting distributed execution, and its output column can be used as an ordinary categorical attribute in downstream `GROUP BY`, `FILTER`, or `AGG` clauses.
- The chunk's example classifies product-review sentiment with `AI_CLASSIFY(review,['positive','neutral','negative'],'Classify the sentiment of this product review.') AS sentiment` followed by `COUNT(*) AS review_count ... GROUP BY sentiment`.
- The operator generalizes beyond sentiment to any natural-language classification such as intent detection, topic tagging, severity rating, or customer-status identification while keeping SQL composable semantics.
- AISQL provides two aggregates, AI_SUMMARIZE_AGG and AI_AGG, that reduce a column of text values to a single result, e.g. `AI_SUMMARIZE_AGG(review)` grouped by `product_id` over `ad_feedback`.
- Aggregation uses a hierarchical strategy because tables/columns often exceed a single model's context window: it accumulates rows in buffer `R`, emits intermediate states via `LLM.Extract(R)` when `(R ∪ {t}).size() > BATCH_SIZE`, and recursively combines states in buffer `S` via `LLM.Combine(S)` when `S.size() > BATCH_SIZE`.
- The three phases are (1) Extract key information into intermediate states, (2) recursively combine intermediate states discarding extraneous information while synthesizing similar data, and (3) Summarize the combined state in a style/tone appropriate to user context, ending with `return LLM.Summarize(S[0])` after reducing to `len(S) == 1`.

## 5. [[wiki/05-hierarchical-aggregation-phases|Hierarchical Aggregation Phases and Multimodal Support]]
**In one sentence:** LLM.Extract, LLM.Combine, and LLM.Summarize accept an optional natural-language task instruction for aggregation, and AISQL adds a FILE type with utility functions to query multimodal inputs such as images, audio, or documents.
## Key points
- LLM.Extract, LLM.Combine, and LLM.Summarize support an additional argument for a user-provided natural language task instruction 𝜚.
- Users pass a task-specific instruction to AI_AGG, e.g. `AI_AGG(review, 'Identify the three most common complaints and provide recommendations to improve customer satisfaction.')` grouped by `product_id` over `user_reviews`.
- To support multimodal input such as images, audio, or documents, AISQL added a new data type termed FILE.
- A FILE value stores a URI plus metadata — e.g. size, mime type, creation date, etc. — of a file that lives in cloud storage and is managed by the user.
- AISQL provides utility functions to manage and process FILEs, including the boolean `FL_IS_IMAGE` function that checks if a file is of a known image file type.
- Multimodal filtering plus inference is expressed in SQL, e.g. `SELECT AI_COMPLETE('claude-3-5-sonnet', 'Identify the kitchen appliance brands from the image', marketing_content.file_ref) FROM marketing_content WHERE FL_IS_IMAGE(marketing_content.file_ref);`.

## 6. [[wiki/06-ai-aware-query-optimization|AI-Aware Query Optimization (5.1 Optimizing AI Operators)]]
**In one sentence:** Because AI operators are costly black boxes with unknown selectivity, Cortex AISQL must reorder predicates and place AI operators to minimize LLM calls, turning 110,000 calls in a naive pushed-down plan into 330 calls (300×) in an AI-cost-aware plan.
## Key points
- AI operators are treated as black boxes by the optimizer: without historical data from previous invocations on the same data, selectivity and hardware cost of an AI_FILTER predicate cannot be estimated.
- Per-row monetary and runtime costs of AI operators are orders of magnitude higher than conventional SQL operators, so suboptimal placement has dramatic impact on cost and execution time.
- The problem parallels optimizing UDFs in database engines, and many techniques published 20 years ago remain relevant [4, 9, 11].
- The example AISQL query joins `papers` and `paper_images` to find 2010–2015 papers on energy efficiency with a TPC-H figure, using `AI_SUMMARIZE_AGG(p.abstract)` plus two `AI_FILTER` predicates (text abstract and image).
- The three predicates have different characteristics: `date` is cheap with estimable selectivity; text AI_FILTER invokes an LLM per row with unknown selectivity and cost estimated from average tokens; image AI_FILTER invokes a larger, more expensive multimodal model.
- Plan A ignores predicate cost, pushes all predicates below the join and applies the most selective first, resulting in 110,000 LLM calls.
- Plan B pulls the image AI_FILTER above the join and reorders predicates on `papers`, resulting in only 330 LLM calls — a 300× improvement in both cost and execution time.
- Snowflake applies two optimizations — predicate reordering and optimizing plans for AI inference cost — with compile-time ordering by relative cost (most expensive last) plus runtime statistics to re-decide order, while simply minimizing total AI inference calls works well now but will need dynamic optimization and cached statistics as queries grow complex.

## 7. [[wiki/07-adaptive-model-cascades|Adaptive Model Cascades]]
**In one sentence:** The cascade narrows the uncertainty region so fewer rows need oracle evaluation, routing only the remaining uncertain rows to the oracle when budget permits (otherwise using the proxy prediction), operating transparently behind standard AI_FILTER queries with user-set budget and precision/recall targets plus per-query delegation-rate feedback.
## Key points
- Uncertainty region narrows as operation proceeds, so fewer rows require oracle evaluation.
- Rows remaining in the uncertainty region are routed to the oracle if budget permits; otherwise the proxy prediction serves as a fallback.
- In production the cascade operates transparently: users issue standard AI_FILTER queries and the engine automatically activates proxy-oracle routing.
- Users can optionally specify an oracle budget fraction and precision or recall targets to control the cost-quality tradeoff.
- After each query the system reports the observed delegation rate so users can adjust these parameters iteratively.
- Section 6.2 evaluates the cascade's speed-quality tradeoff across six benchmarks in Snowflake's production environment.
- Detailed treatment of SUPG-IT and a complementary calibration-based cascade algorithm, including formal guarantees and convergence analysis, is presented in [21].

## 8. [[wiki/08-semantic-join-rewrite|Predicate Ordering, AI-Aware Join Placement, and Adaptive Cascades]]
**In one sentence:** Evaluating AI_FILTER last after cheap predicates and placing AI predicates relative to joins by total LLM cost yields up to 7× speedup, while adaptive proxy/oracle cascades cut mean time 65.5% (2.9×) with a 4.3% mean F1 drop.
## Key points
- Reordering evaluation so `AI_FILTER` on NYT article titles runs last after the `IN` predicate yields up to a 7× speedup when `IN` selectivity is varied between 0.1 and 1.0.
- Actual predicate-reordering speedup depends on the relative costs of the different predicates and their selectivities.
- For the `NYT_ARTICLES_V1 JOIN NYT_ARTICLES_V2 ON l.id = r.id` query with an `AI_FILTER`, total-LLM-cost-aware placement beats both Always Pull-up and Always Push-down across output/input ratios from 0.1 to 2.
- When output/input ratio is < 1 (selective join), Always Pull-up (AI above joins) wins; when ratio is > 1 (explosive joins), Always Push-down (Snowflake default, AI below joins) wins.
- AI-aware optimization effectiveness relies on accurately estimating join selectivity, which is non-trivial in complex multi-join queries, motivating future adaptive optimization using sample-data runtime statistics.
- Adaptive cascades route predictions between proxy `Llama3.1-8B` and oracle `Llama3.3-70B` via adaptive threshold learning across six HuggingFace benchmarks (NQ, BOOLQ, IMDB, SST2, QUORA, FARL, ~3,500–400,000 rows).
- Cascade mean execution time falls 65.5% from 975.9 to 336.4 seconds (2.9× speedup) over the oracle-only baseline, with per-dataset speedups of 1.22–5.85× and mean F1 decreasing by 4.3%.

## 9. [[wiki/09-evaluation-results|Evaluation Results: Mean Performance Comparison]]
**In one sentence:** The AI_FILTER cascade achieves 2.9× speedup (336.4s vs 975.9s) while retaining 95.7% of baseline F1 (0.777 vs 0.812, -4.3%), and the AI_CLASSIFY rewrite achieves a mean 30.7× speedup on semantic joins by reducing LLM calls from O(|L| × |R|) to O(|L|).
## Key points
- Cascade mean time is 336.4s (2.9× speedup over llama3.3-70B baseline at 975.9s) with F1 0.777 (-4.3% delta) and Prec./Rec. 0.784 / 0.794.
- Proxy-only (llama3.1-8B) mean time is 296.2s (3.3× speedup) but F1 drops 18.8% to 0.659 with Prec./Rec. 0.704 / 0.686.
- Baseline (llama3.3-70B) mean is 975.9s with F1 0.812 and Prec./Rec. 0.813 / 0.829, the highest F1 at 2.9× higher computational cost than cascade.
- Speedup varies by dataset: NQ achieves highest at 5.85×, while QUORA (1.22×) and FARL (1.30×) show moderate improvements, reflecting how threshold learning partitions data and proxy confidence routes more rows to proxy on easier workloads.
- Quality varies by dataset: NQ maintains near-identical F1 (0.845 → 0.840), BOOLQ experiences largest drop (0.760 → 0.716), with IMDB, SST2, and QUORA between extremes.
- Cascade gain stems from routing majority of predictions through lightweight proxy model and reserving oracle model only for uncertain cases where proxy confidence is unreliable.
- Semantic-join query rewriting achieves large speedups across all eight benchmarks, ranging from 15.24× (ARXIV) to 69.52× (CNN) with mean 30.7×, plus Figure 12 reports 15.2–69.5× with mean F1 improving by 44.7%.

## 10. [[wiki/10-related-work|Classify Rewrite Time, Quality Trade-offs, and Related Work]]
**In one sentence:** The AI_CLASSIFY rewrite replaces quadratic binary AI_FILTER calls with linear multi-label calls, cutting mean time from 2330.56s to 40.96s (30.7x speedup) and raising mean F1 by 44.7% (0.412 to 0.596) via comparative reasoning, at the cost of recall drops on some datasets, continuing prior AI4DB, learned-component, and expensive-predicate work.
## Key points
- Mean result across datasets: Cross Join takes 2330.56s with F1 0.412 and Prec./Rec. 0.388 / 0.761, while Classify Rewrite takes 40.96s with 30.7x speedup, Score 0.596 (+44.7%) and Prec./Rec. 0.745 / 0.540.
- For the CNN dataset with 500 rows per table, the rewrite reduces 250,000 binary classifications to just 1,000 multi-label classifications, cutting execution time from 4.4 hours to 3.8 minutes.
- Speedup magnitude correlates strongly with dataset scale; larger Cartesian products yield proportionally greater benefits, ranging from 15.24x (ARXIV) to 69.52x (CNN 500x500) in Table 4.
- On ABTBUY both approaches achieve near-identical F1 scores (≈0.97), demonstrating that the rewrite preserves quality when matches are unambiguous.
- On NASDAQ the baseline precision of 0.029 yields F1 0.056, while the rewrite achieves precision 0.851 and F1 0.788, attributed to presenting all candidate labels simultaneously enabling better comparative reasoning than isolated binary decisions in AI_FILTER.
- Mean precision increases from 0.388 to 0.745 alongside the mean F1 gain from 0.412 to 0.596.
- Recall degrades on EURLEX (0.833 → 0.21) and BIODEX (0.585 → 0.2) despite improved precision, occurring when the model conservatively selects matches from the full set of candidates.

## 11. [[wiki/11-discussion-and-limitations|Discussion, Limitations, and Conclusions]]
**In one sentence:** AISQL distinguishes itself from prior semantic-data systems by operating in a production distributed SQL engine with cross-row LLM cost optimizations, and concludes that AI-aware optimization, adaptive cascades, and join rewriting make semantic reasoning a first-class database capability with three stated directions for future work.
## Key points
- Unlike LOTUS (semantic operators for Pandas-like dataframes) and ThalamusDB (approximate multimodal queries with zero-shot models over visual, audio, and textual content), AISQL operates within a production distributed SQL engine and co-optimizes query planning with LLM inference cost.
- Prior LLM-SQL systems are characterized as row-wise or limited: SUQL focuses on row-wise LLM operations for question answering, ZenDB targets predictable templates for semi-structured documents, Palimpzest provides map-like operations with only basic cost-based optimizations, and UQE provides best-effort performance without accuracy guarantees.
- AISQL claims to go beyond row-level processing with cross-row optimizations — cascades and join rewriting — that reduce inference calls by orders of magnitude.
- Non-SQL frameworks (Aryn with Spark-like API and PDF extraction, DocETL with agent-driven pipeline optimization, EVAPORATE with code synthesis for tables) are described as lacking formal cost models and providing limited performance guarantees.
- AISQL extends classic expensive-predicate/UDF optimization — predicate reordering, result caching, and integration into cost-based frameworks — to LLM operators where per-row costs are orders of magnitude higher and selectivities are unknown at compile time.
- The concluded solution comprises three workload-driven techniques: AI-aware optimization treating LLM inference cost as a first-class objective, adaptive cascades routing between lightweight proxy and powerful oracle models, and join rewriting transforming quadratic-complexity joins into linear multi-label classification tasks with improved prediction quality.
- Three future directions remain: caching runtime statistics across queries for recurring workloads, generalizing cascades beyond AI_FILTER to multi-class operators with per-class confidence distributions, and hybrid join strategies combining classification rewriting with filtering to improve recall where rewriting alone sacrifices coverage.

## 12. [[wiki/12-references|References]]
**In one sentence:** This chunk is the paper's bibliography entries [3]–[38], listing prior work on language models, query optimization, learned systems, and semantic/unstructured analytics cited by Cortex AISQL.
## Key points
- The chunk contains 36 bibliography entries numbered [3] through [38], with no body text beyond citation details.
- The earliest cited work is from 1993 ([11] Hellerstein and Stonebraker on predicate migration) and the latest is dated 2026 ([21] Liskowski and Schmaus, arXiv:2604.00660).
- Language-model foundations cited include [3] Brown et al. 2020 "Language models are few-shot learners" (NeurIPS 33, pp. 1877–1901), [33] Touvron et al. 2023 Llama (arXiv:2302.13971), [28] Ouyang et al. 2022 instruction tuning (NeurIPS 35, pp. 27730–27744), and [35] Wei et al. 2022 chain-of-thought prompting (NeurIPS 35, pp. 24824–24837).
- Classic expensive-predicate and caching optimization work cited includes [4] Chaudhuri and Shim 1999 (ACM TODS 24(2), pp. 177–228), [11] Hellerstein and Stonebraker 1993 (SIGMOD '93, pp. 267–276), and [9] Hellerstein and Naughton 1996 (SIGMOD '96, pp. 423–434).
- Learned-system and cardinality work cited includes [7] Ding et al. 2020 ALEX (SIGMOD '20, pp. 969–984), [12] Hilprecht et al. 2020 DeepDB (VLDB 13(7), pp. 992–1005), [17] Kipf et al. 2018 learned cardinalities (arXiv:1809.00677), [18] Kraska et al. 2019 SageDB (CIDR 2019), [19] Kraska et al. 2018 learned index structures (SIGMOD '18, pp. 489–504), and [36] Yang et al. 2019 deep unsupervised cardinality estimation (VLDB 13(3), pp. 279–292).
- Semantic/unstructured and LLM-analytics engines cited include [6] Dai et al. 2025 UQE (NeurIPS '24, Article 938, 32 pages), [13] Jo and Trummer 2024 ThalamusDB (Proc. ACM Manag. Data 2(3), Article 186, 26 pages), [22] Liu et al. 2025 Palimpzest (CIDR 2025), [23] Liu et al. 2024 SUQL (NAACL 2024 Findings, pp. 4535–4555), [29] Patel et al. 2025 LOTUS (VLDB 18(11), pp. 4171–4184), and [31] Shankar et al. 2025 DocETL (VLDB 18(9), pp. 3035–3048).
- Cost/cascade and optimizer references cited include [5] Chen et al. 2023 FrugalGPT (arXiv:2305.05176), [21] Liskowski and Schmaus 2026 streaming model cascades (arXiv:2604.00660), [37] Zellinger and Thomson 2025 rational tuning of LLM cascades (arXiv:2501.09345), [24] Marcus et al. 2022 Bao (SIGMOD Rec. 51(1), pp. 6–13), [25] Marcus et al. 2019 Neo (VLDB 12(11), pp. 1705–1718), and [32] Stillger et al. 2001 LEO (VLDB '01, pp. 19–28).

## The argument in five moves
1. Native semantic SQL is needed because unstructured data lives beside tables but warehouses force costly, error-prone external LLM pipelines.
2. Six composable operators (AI_COMPLETE, AI_FILTER/JOIN, AI_CLASSIFY, AI_AGG/SUMMARIZE_AGG, plus FILE for multimodal) plus hierarchical Extract–Combine–Summarize make that declarative vision executable.
3. The blocker is cost opacity: per-row LLM calls dominate budgets while black-box selectivity breaks classic push-down and join-minimizing heuristics.
4. Three production-driven fixes restore efficiency: AI-cost-aware predicate ordering and join placement, transparent proxy/oracle cascades with budget and delegation feedback, and quadratic-to-linear join-to-classification rewriting.
5. Measured at production scale, these yield 2–8× from optimization, ~2.9× at 95.7% F1 from cascades, and ~30.7× (up to 69.5×) with +44.7% F1 from rewriting, positioning AISQL beyond row-wise predecessors and pointing to cached statistics, multi-class cascades, and hybrid joins.
