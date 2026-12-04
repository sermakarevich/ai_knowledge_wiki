---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Cortex AISQL: A Production SQL Engine for Unstructured Data

### Q1. What production problem does Cortex AISQL address and what three techniques with reported gains does it claim?
> [!tip]- Answer
> Cortex AISQL aims for declarative queries blending relational operations with semantic reasoning over structured and unstructured data, where semantic operators cost far more than SQL and have unknown cost and selectivity at compile time. It addresses this with AI-aware optimization treating LLM cost as a first-class objective for 2–8× speedups, adaptive proxy-oracle cascades for 2–6× speedups at 90–95% of oracle quality, and semantic-join rewriting from quadratic to linear for 15–70× speedups. It is deployed in production at Snowflake across analytics, search, and content understanding. See [[wiki/01-cortex-aisql-production-engine|Cortex AISQL: A Production Engine]].

### Q2. Why do external LLM pipelines motivate native AISQL operators and what workload facts shaped the design?
> [!tip]- Answer
> Enterprises store documents, images, audio, and text beside tables, but warehouses lack native semantic reasoning, forcing export to external systems, custom scripts, and LLM-API pipelines. That movement raises latency and cost, makes orchestration error-prone, and removes end-to-end optimization, while a single AI_FILTER over a million rows can invoke an LLM per row. Production data showing nearly 40% multi-table queries consuming over half of aggregate compute guided the three optimizations. See [[wiki/02-introduction-and-motivation|Introduction and Motivation]].

### Q3. How do AI_COMPLETE and AI_FILTER express map, filter, and join, and what is the naive join cost?
> [!tip]- Answer
> AI_COMPLETE_ρ maps each row to generated text for instruction ρ, with a PROMPT object carrying multimodal inputs such as images, while AI_FILTER_φ maps each row to boolean for a WHERE-clause predicate φ. The same AI_FILTER via PROMPT extends to multi-table arguments in a JOIN ON clause, as in checking whether a transcript complains about a product name. A naive join implementation requires O(MN) AI_FILTER invocations for M and N rows before rewrite optimizations. See [[wiki/03-aisql-operators-map-filter-join|AISQL Operators — The Core Operators]].

### Q4. How does AI_CLASSIFY differ from AI_COMPLETE and how does hierarchical summarization work?
> [!tip]- Answer
> AI_CLASSIFY constrains per-row LLM output to a finite candidate set {c1…ck} for a natural-language instruction, whereas AI_COMPLETE freely generates text, with each classification computed independently for distributed execution and reusable in GROUP BY, FILTER, or AGG. Hierarchical AI_SUMMARIZE_AGG handles columns exceeding context limits by buffering rows in R, emitting LLM.Extract states to S when R exceeds BATCH_SIZE, and recursively LLM.Combine-ing S until one state remains for LLM.Summarize. The three phases are Extract key information, recursively Combine while discarding extraneous detail, and Summarize in user-appropriate style. See [[wiki/04-classify-and-summarize-agg|Classify and Hierarchical Summarize Aggregation]].

### Q5. How do task-directed aggregation and the FILE type enable multimodal AISQL queries?
> [!tip]- Answer
> LLM.Extract, LLM.Combine, and LLM.Summarize accept an optional task instruction ρ, exposed through AI_AGG such as asking for the three most common complaints and recommendations grouped by product_id. For multimodal input AISQL adds a FILE type storing a cloud-storage URI plus metadata like size, mime type, and creation date. Utility FL_IS_IMAGE filters to image files, enabling queries like AI_COMPLETE with claude-3-5-sonnet to identify appliance brands from marketing_content.file_ref. See [[wiki/05-hierarchical-aggregation-phases|Hierarchical Aggregation Phases and Multimodal Support]].

### Q6. Why are AI operators black boxes to the optimizer and what did Plan A versus Plan B show?
> [!tip]- Answer
> Without prior invocations on the same data, selectivity and hardware cost of an AI_FILTER cannot be estimated, while per-row monetary and runtime costs dwarf conventional operators. The papers-join example with a cheap date predicate, a text AI_FILTER on abstracts, and a costlier image AI_FILTER using a multimodal model contrasts Plan A pushing all predicates below the join for 110,000 LLM calls with Plan B pulling the image filter above the join and reordering papers predicates for 330 calls. The AI-cost-aware Plan B gives a 300× improvement in cost and time by minimizing LLM calls rather than join cardinality. See [[wiki/06-ai-aware-query-optimization|AI-Aware Query Optimization]].

### Q7. How does the adaptive cascade route rows transparently and what controls and feedback does it expose?
> [!tip]- Answer
> The cascade narrows an uncertainty region as execution proceeds so fewer rows need oracle evaluation, routing remaining uncertain rows to the oracle when budget permits and falling back to the proxy prediction otherwise. In production users issue standard AI_FILTER queries while the engine automatically activates proxy-oracle routing. Users may set an oracle budget fraction plus precision or recall targets, and the system reports observed delegation rate after each query for iterative tuning. See [[wiki/07-adaptive-model-cascades|Adaptive Model Cascades]].

### Q8. According to the NYT experiments, when did evaluating AI_FILTER last and when did pull-up versus push-down win?
> [!tip]- Answer
> Reordering so the AI_FILTER on article titles ran last after the IN predicate gave up to 7× speedup as IN selectivity varied from 0.1 to 1.0, with exact gain depending on relative predicate costs and selectivities. For the NYT_ARTICLES_V1 JOIN NYT_ARTICLES_V2 query, total-LLM-cost-aware placement beat both fixed strategies across output/input ratios 0.1 to 2. Always Pull-up won when the ratio was below 1 for selective joins, while Always Push-down, the Snowflake default, won above 1 for explosive joins. See [[wiki/08-semantic-join-rewrite|Predicate Ordering, AI-Aware Join Placement, and Adaptive Cascades]].

### Q9. What mean cascade trade-off was reported and how did it vary across the six benchmarks?
> [!tip]- Answer
> The cascade combining proxy Llama3.1-8B and oracle Llama3.3-70B via adaptive threshold learning cut mean time from 975.9s to 336.4s, a 65.5% reduction or 2.9× speedup, with mean F1 falling 4.3% from 0.812 to 0.777 and precision/recall 0.784/0.794. Proxy-only ran in 296.2s for 3.3× speedup but F1 dropped 18.8% to 0.659, confirming the oracle is needed for uncertain rows. Per-dataset speedups ranged from 5.85× on NQ with near-identical F1 down to 1.22× on QUORA and 1.30× on FARL where proxy confidence was weaker. See [[wiki/09-evaluation-results|Evaluation Results: Mean Performance Comparison]].

### Q10. How does the AI_CLASSIFY rewrite change semantic-join complexity, scale, and quality?
> [!tip]- Answer
> The rewrite replaces O(|L|×|R|) binary AI_FILTER calls with O(|L|) multi-label AI_CLASSIFY calls, yielding mean 2330.56s to 40.96s for 30.7× speedup and mean F1 0.412 to 0.596 for +44.7%, with gains growing on larger Cartesian products. On CNN 500×500 it cut 250,000 binary decisions to 1,000 classifications, from 4.4 hours to 3.8 minutes at 69.52×, while NASDAQ precision rose from 0.029 to 0.851 via simultaneous comparative reasoning and EURLEX and BIODEX recall fell under conservative selection. This continues AI4DB, learned-component, and expensive-predicate work that the bibliography traces through LEO, learned indexes, and cascade systems. See [[wiki/10-related-work|Classify Rewrite Time, Quality Trade-offs, and Related Work]].

### Q11. How does AISQL distinguish itself from prior semantic systems and what does it conclude?
> [!tip]- Answer
> Unlike LOTUS for Pandas-like frames and ThalamusDB for approximate multimodal queries, AISQL runs in a production distributed SQL engine co-optimizing plans with LLM inference cost, going beyond row-wise SUQL, template-bound ZenDB, basic-cost Palimpzest, and best-effort UQE via cross-row cascades and join rewriting. It extends classic expensive-predicate work on reordering, caching, and cost-based UDF integration to LLM operators with far higher per-row costs and unknown selectivity. The conclusion restates the three workload-driven fixes and lists caching runtime statistics, multi-class cascades with per-class confidences, and hybrid classification-plus-filtering joins as future work. See [[wiki/11-discussion-and-limitations|Discussion, Limitations, and Conclusions]].

### Q12. What does the bibliography covering entries [3] through [38] document?
> [!tip]- Answer
> The page lists 36 entries from 1993 Hellerstein and Stonebraker predicate migration [11] to the 2026 Liskowski and Schmaus streaming cascades [21], with no body text beyond citations. It groups LLM foundations like Brown 2020, Llama, instruction tuning, and chain-of-thought alongside classic expensive-predicate work [4][9][11] and learned systems such as ALEX, DeepDB, SageDB, Bao, and LEO. Semantic and cost-aware engines cited include UQE, ThalamusDB, Palimpzest, SUQL, LOTUS, DocETL, FrugalGPT, and rational cascade tuning. See [[wiki/12-references|References]].

### Q13. For a workload with selective multimodal filters, explosive joins, and a tight oracle budget, which combination of the three techniques would you recommend deploying first and why?
> [!tip]- Answer
> I would recommend AI-aware predicate ordering and join placement first, because pulling the expensive image filter above selective joins avoids the 110,000-call failure mode at no model-quality risk. Next I would add join-to-classification rewriting where recall loss is tolerable, since its 15–70× linear scaling dominates the 2–6× cascade gain on large Cartesian products. I would reserve tight-budget cascades with strict precision targets and delegation-rate monitoring for remaining high-volume AI_FILTERs after the plan shape is already efficient. See [[wiki/11-discussion-and-limitations|Discussion, Limitations, and Conclusions]].
