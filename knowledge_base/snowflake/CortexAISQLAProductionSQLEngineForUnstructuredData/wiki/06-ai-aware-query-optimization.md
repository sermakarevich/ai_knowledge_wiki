> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AI-Aware Query Optimization (5.1 Optimizing AI Operators)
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
---
## Example query with two AI_FILTERs
**Covers:** Section 5.1, Listing 1 example

The chunk poses a user searching `papers` (title, authors) joined to `paper_images` (extracted images/graphs, both with FILE columns) for papers that (a) were published 2010–2015, (b) discuss "energy efficiency in database systems", and (c) include a figure with TPC-H results, then summarizing abstracts:

```sql
SELECT AI_SUMMARIZE_AGG(p.abstract)
FROM papers p JOIN paper_images i ON p.id = i.id
WHERE p.date between 2010 and 2015 AND
  AI_FILTER(PROMPT('Abstract {0} discusses energy efficiency in database systems', p.abstract))
  AND AI_FILTER(PROMPT('Image {0} shows energy consumption of different systems using the TPC-H workload', i.image_file));
```

> "Listing 1: Example AISQL query with two AI functions, AI_FILTER and AI_SUMMARIZE_AGG."

| Predicate | Input | Cost / selectivity knowledge |
|---|---|---|
| `p.date between 2010 and 2015` | date column | Relatively "cheap" to evaluate; most engines can reasonably estimate selectivity |
| `AI_FILTER` on `p.abstract` (VARCHAR) | text | More expensive as it invokes an LLM for each row; selectivity unknown at compile time; execution cost estimated from average number of tokens in column values |
| `AI_FILTER` on `i.image_file` | image | Applied to images, invokes a multimodal model; multimodal models are "generally larger and more expensive than models operating only on text input" |

Verbatim:

> "One of the key challenges in optimizing AISQL queries is that AI operators are treated as black boxes by the optimizer."
> "the per-row monetary and runtime costs of AI operators are orders of magnitude higher than those of conventional SQL operators and functions."

## Plan A vs Plan B: optimizing for join cost vs LLM cost
**Covers:** Section 5.1, Figure 7

| Plan | Strategy | LLM calls |
|---|---|---|
| Plan A | Ignores cost of each predicate; pushes all predicates below the join on assumption join is expensive and rows to it should be minimized; most selective predicate (AI_FILTER) applied first on `papers` scan; numbers in parentheses indicate output cardinality of each operator | 110,000 LLM calls |
| Plan B | Takes into account cost of AI predicates to minimize number of LLM calls; pulls image AI_FILTER above the join; changes order predicates are applied on `papers` rows | 330 LLM calls, a 300× improvement in both cost and execution time |

> "Figure 7: Different execution plans. Plan A optimizes for join cost. Plan B considers the cost of AI operators and optimizes for LLM cost."

## Predicate reordering and AI-inference-cost optimization
**Covers:** Section 5.1, optimizations a–b

The example highlights two optimizations applied by the Snowflake execution engine (experimental evaluation in Section 6): a) predicate reordering, b) optimizing query plans for AI inference cost.

- During compilation, predicate evaluation order is determined based on relative cost — i.e., the most expensive predicates are evaluated last.
- During execution, runtime statistics are collected on cost and selectivity of predicates and used to determine at runtime whether a different evaluation order is more effective.
- Runtime example: if an AISQL query evaluates two AI_FILTER predicates on text columns from the same input, runtime can determine which one is more selective and change the order so the more selective AI_FILTER is applied first.
- Broader criterion rethink: as discussed in Section 4, AISQL queries spend a significant fraction of execution time in AI operators, requiring rethinking compiler optimization criteria.
- Initial focus was placement of AI_FILTER predicates with respect to joins and aggregations because it appeared in numerous customer workloads; although selectivity is unknown at compile time, simply optimizing total number of AI inference calls produces good results in many cases.
- Limit and direction: as AISQL queries become more complex and compiler estimations less reliable, such optimizations become less effective; under consideration are dynamic optimization techniques, caching runtime statistics, and methods to generalize AI function placement in complex plans.

**Covers:** Section 5.1 Optimizing AI Operators (Figure 7 / Listing 1; tail of chunk overlaps start of Section 5.2 Adaptive Model Cascades, covered in 07-adaptive-model-cascades.md)
