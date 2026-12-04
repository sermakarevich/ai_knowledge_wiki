> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Cortex AISQL: A Production SQL Engine for Unstructured Data
## Claims vs. evidence
- Claim: AI-aware optimization gives 2–8x speedups.
  Evidence: NYT predicate-last gives up to 7x; join placement beats
  Always Pull-up / Push-down across output/input ratios 0.1–2.
  Papers example cuts 110,000 to 330 LLM calls (300x).
  Basis is synthetic queries modeled on customer workloads, not full production A/B.
- Claim: adaptive cascades give 2–6x at 90–95% oracle quality.
  Evidence: mean 975.9s → 336.4s (2.9x, −65.5%) at F1 0.777 vs 0.812
  (−4.3%, 95.7% retained) across 6 HF benchmarks (NQ, BOOLQ, IMDB, SST2, QUORA, FARL).
  Variance is large: NQ 5.85x near-identical F1, QUORA 1.22x, FARL 1.30x, BOOLQ 0.760→0.716.
- Claim: join-to-classification rewrite gives 15–70x, often better quality.
  Evidence: mean 2330.56s → 40.96s (30.7x), F1 0.412→0.596 (+44.7%).
  CNN 500×500: 4.4h → 3.8m (69.52x); NASDAQ F1 0.056→0.788 via comparative reasoning.
  Counter-evidence: recall collapses on EURLEX (0.833→0.21) and BIODEX (0.585→0.20).
- Claim: production deployment validates design.
  Evidence: weak — 40% multi-table / >50% compute, SELECT 85% asserted,
  diverse analytics/search/content workloads claimed without customer counts,
  SLOs, dollar costs, or failure rates.
- Claim: cascade balances proxy-only and oracle-only.
  Evidence: convincing — proxy-only 296.2s (3.3x) but F1 −18.8% to 0.659
  vs cascade −4.3%, justifying oracle fallback and delegation-rate feedback.
## Genuinely new vs. repackaged
- New: per-row LLM inference cost (token-estimated + multimodal premium)
  as first-class optimizer objective inside a distributed production SQL engine.
  Pull-above-join vs push-below-join decided by total LLM cost, not join cardinality.
- New: transparent proxy/oracle routing behind standard AI_FILTER
  with user-set oracle budget fraction, precision/recall targets,
  per-query delegation rate, and online SUPG-IT threshold narrowing.
- New: quadratic O(M×N) semantic join → linear O(|L|) multi-label AI_CLASSIFY rewrite
  that improves precision through side-by-side candidate comparison (NASDAQ case).
- Repackaged: predicate reordering and expensive-UDF placement
  from Hellerstein-Stonebraker 1993, Chaudhuri-Shim 1999, Hellerstein-Naughton 1996.
  Authors admit 20-year-old techniques remain relevant.
- Repackaged: cascades from FrugalGPT, BlazeIt, TASTI, and cheap/expensive model literature.
  Hierarchical Extract–Combine–Summarize is MapReduce-style batching for context limits.
- Repackaged: operator surface (AI_COMPLETE/FILTER/CLASSIFY/AGG, FILE+PROMPT+FL_IS_IMAGE)
  systematizes LOTUS, SUQL, Palimpzest, ThalamusDB, UQE, DocETL ideas into Snowflake SQL syntax.
## Weaknesses and blind spots
- Selectivity estimation unsolved: authors concede join-selectivity accuracy is non-trivial,
  compile-time AI cost/selectivity is nearly impossible to know,
  and minimize-LLM-calls plus runtime reorder will degrade as plans complexify.
- Benchmark scale is toy vs production claim: cascade 3.5k–400k rows,
  joins 50–500 rows/table (max 250k pairs).
  No million-row AI_FILTER, no multi-join, no concurrency, tail-latency, or dollar-cost data.
- Quality risk understated: mean +44.7% F1 hides recall halving on EURLEX/BIODEX;
  cascade −4.3% mean hides BOOLQ drop and QUORA/FARL minimal speedup
  where proxy confidence misaligns with difficulty.
- Missing pieces deferred: no cross-query statistic caching,
  cascades limited to binary AI_FILTER (not AI_CLASSIFY/AGG with per-class confidences),
  no hybrid classify+filter to rescue recall.
- No treatment of nondeterminism, prompt brittleness, data freshness,
  privacy/governance of LLM-over-warehouse data,
  multimodal beyond image filter, or head-to-head runs against LOTUS/Palimpzest/UQE/DocETL.
- Vendor lock-in: numbers tied to Llama3.1-8B proxy / Llama3.3-70B oracle
  and Snowflake runtime; transfer to other models or open engines unproven.
## Applicability
- Use when semantic predicates dominate cost and joins fan out:
  pull expensive AI above selective joins, push below explosive joins;
  always evaluate cheap structured predicates first.
- Cascade pattern ports to any LLM pipeline with cheap judge + expensive judge
  and a measurable confidence signal plus budget/quality knobs.
- Join rewrite fits entity-matching / topic-linking where right-table labels
  fit in one multi-label prompt; avoid where recall is critical or labels exceed context.
- **Relevance to my work**
  - AI/ML engineering: adopt cost-aware predicate ordering and runtime
    cost/selectivity logging; add cascade thresholds with delegation-rate dashboards;
    treat LLM calls as optimizer metric, not fixed cost.
  - Agentic systems: replace N binary LLM checks with AI_CLASSIFY-over-candidates
    for matching/ranking; reuse Extract–Combine–Summarize with task instruction
    ρ for long-context aggregation over agent traces and feedback.
  - Elisity data platform: keep sensitive joins inside SQL instead of export-to-LLM pipelines;
    add FILE-like URI+metadata type for documents/images;
    add cheap pre-filters before semantic operators and cached statistics for recurring workloads.
## What this changes
- Shifts semantic SQL from demo to plausibly economical:
  optimization + cascades + rewriting compound to 10–100x fewer LLM calls,
  making million-row AI_FILTER and large semantic joins discussable in warehouses.
- Reframes optimizer design: minimize LLM invocations first, join cardinality second;
  collect per-predicate runtime cost/selectivity and re-plan adaptively.
- Reframes semantic joins as classification, not pairwise comparison —
  comparative prompting beats isolated binary judgments on precision, at explicit recall cost.
- Sets expectation that production semantic engines must expose budget,
  precision/recall targets, and delegation feedback, not just SQL syntax.
## Verdict
- Strong engineering paper with honest lineage and unusually concrete speedups,
  weakened by small benchmarks, unsolved selectivity,
  and recall caveats the authors themselves flag as future work.
- Do not treat as turnkey system to copy; treat as three transferable patterns
  (cost-aware placement, transparent cascades, join-to-classify) plus a caution on scale.
- Next step: prototype cascade + predicate-reorder logging on one Elisity workload
  and benchmark rewrite precision/recall before any platform commitment.
- **trial**
