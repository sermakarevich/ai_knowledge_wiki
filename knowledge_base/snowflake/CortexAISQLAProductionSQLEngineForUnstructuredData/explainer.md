> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Cortex AISQL: A Production SQL Engine for Unstructured Data — In Plain Language

This is a plain-language guide to Snowflake's Cortex AISQL, a SQL engine that lets you ask questions about messy, human-style data — reviews, transcripts, images, abstracts — right inside the database.

## What is this about?

Cortex AISQL adds talking-to-your-data operators directly into SQL.

Instead of exporting tables to Python scripts and LLM APIs, you write one declarative query that mixes normal SQL with semantic reasoning.

The paper introduces six building blocks that compose with standard SQL:

- AI_COMPLETE: generate text per row, like judging satisfaction from a review.
- AI_FILTER: keep only rows that match a plain-English condition, used in WHERE or JOIN.
- AI_JOIN: match rows across tables by meaning, not just equal IDs.
- AI_CLASSIFY: sort each row into one of a fixed set of labels, like positive / neutral / negative.
- AI_AGG and AI_SUMMARIZE_AGG: boil a whole column of text down to one answer or summary.
- FILE plus helpers like FL_IS_IMAGE: point at images, audio, or documents in cloud storage and query them in SQL.

In short: if your data is words and pictures alongside numbers and dates, you can now filter, join, group, and summarize it without leaving the warehouse.

## Why does it matter?

Because companies already store huge piles of unstructured content next to their tidy tables, but warehouses were built for tidy tables.

Today that gap forces painful workarounds: move data out, stitch together custom pipelines, call LLM APIs row by row, then load results back.

That is slow, expensive, and fragile. The database also loses its superpower — optimizing the whole query end to end.

The core problem AISQL tackles is cost:

- One AI_FILTER over a million rows can mean a million LLM calls.
- AI calls cost orders of magnitude more than a normal filter like `date BETWEEN 2010 AND 2015`.
- Optimizers cannot guess how expensive or selective an English predicate is from column statistics, so old rules like push filters below joins can backfire badly.

Production data from Snowflake shaped the design: multi-table queries are nearly 40% of AISQL workloads and burn over half of total compute time.

Solving the cost problem is what makes semantic SQL practical instead of just a demo.

## How does it work?

Think of AISQL as three ideas stacked: expressive operators, smart planning, and cheap-but-accurate execution.

1. Express what you want in SQL.

You describe the task in English inside a PROMPT, for example checking if a sales transcript shows irritation, or joining transcripts to products a customer complains about.

Each operator runs in parallel across rows, and its output is just another column you can GROUP BY, FILTER, or aggregate.

For big-text aggregation, AISQL cannot fit everything in one model call.

It uses a hierarchical Extract-Combine-Summarize recipe: pull key points from small batches, recursively merge those notes while dropping fluff, then write a final summary in the right tone.

You can steer all three phases with your own instruction, such as find the three most common complaints and suggest fixes.

2. Plan to minimize LLM calls, not just joins.

A classic optimizer tries to shrink joins. An AI-aware optimizer tries to shrink LLM calls.

Example from the paper: find 2010-2015 papers on energy efficiency with a TPC-H figure.

There are three predicates: cheap date filter, medium-cost text AI_FILTER on abstracts, pricey image AI_FILTER needing a multimodal model.

The naive plan pushes everything below the join and does 110,000 LLM calls.

The AI-aware plan runs the cheap date first, runs the text check next, pulls the expensive image check above the join, and does only 330 calls — a 300x saving.

In practice Snowflake does this by ordering expensive predicates last at compile time, then using runtime statistics to reorder again if reality differs.

Tests on NYT articles show up to 7x from ordering alone, and 2-8x overall from AI-aware placement.

The rule of thumb: if a join is selective, check AI after it; if a join explodes rows, check AI before it.

3. Use a cheap model first, escalate only when unsure.

This is the adaptive cascade. A small fast proxy model, like Llama 3.1-8B, handles most rows.

A big powerful oracle model, like Llama 3.3-70B, handles only the uncertain cases.

The system learns its confidence thresholds on the fly, narrows the uncertainty region as it sees more rows, and falls back to the proxy if the oracle budget runs out.

Users just write normal AI_FILTER. Behind the scenes the engine routes, and afterwards it reports the delegation rate so you can tune budget and precision or recall targets.

Result across six benchmarks: mean time falls from 975.9 to 336.4 seconds, a 2.9x speedup and 65.5% saving, while F1 stays at 95.7% of oracle quality. Best case NQ hits 5.85x with almost no quality loss.

4. Rewrite quadratic joins as linear classification.

A naive semantic join compares every left row to every right row: 500 x 500 means 250,000 LLM yes-or-no questions.

AISQL rewrites many such joins into one multi-label AI_CLASSIFY per left row: here are all your candidates, pick the matches.

That drops calls from O(L x R) to O(L), from 250,000 to about 1,000 on the CNN test, cutting 4.4 hours to 3.8 minutes — a 69.52x speedup.

Across eight join benchmarks the mean is 30.7x faster, from 2330.56 to 40.96 seconds, and mean quality actually rises 44.7% because seeing all options at once helps comparative reasoning.

The trade-off: recall can drop when the model gets conservative, as on EURLEX and BIODEX.

## Where can this be used?

Anywhere structured facts and unstructured meaning live side by side:

- Support and sales analytics: filter transcripts for frustration, join to catalog items mentioned, classify severity, summarize by product.
- Research and document search: find papers by topic plus figure content, then summarize abstracts.
- Marketing and content understanding: scan image files for brands, filter by topic, tag intent or sentiment.
- Catalog matching: link product descriptions across sites, news articles to topics, biomedical concepts across tables.
- Feedback roll-ups: group reviews by product, extract complaints, combine across batches, produce executive summaries.

The common pattern is filter by meaning, connect by meaning, categorize, then condense — all in one query the warehouse can optimize.

## Conclusions & takeaways

Cortex AISQL is already running in production at Snowflake for analytics, search, and content understanding.

Its message is simple: make LLM cost a first-class citizen in query planning, and semantic SQL stops being prohibitively expensive.

Three workload-driven fixes do the heavy lifting: AI-aware ordering and placement for 2-8x, proxy-oracle cascades for about 2.9x at 95.7% quality, and join-to-classification rewrites for about 30.7x on joins.

What sets it apart from earlier tools is not just row-wise LLM calls, but cross-row savings that cut calls by orders of magnitude.

Open directions are practical: reuse runtime stats across repeat queries, extend cascades beyond binary filters to multi-class, and blend classification with filtering to recover recall.

If you remember one idea, remember this: ask in English, let the optimizer count LLM calls, use the cheap model first, and never compare every pair when you can classify once.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Semantic operator | A SQL function that understands English, like filter by topic instead of filter by exact value. |
| AI_FILTER | Keeps rows that satisfy an English yes-or-no question. |
| AI_CLASSIFY | Puts each row into one bucket from a list you give, like sentiment or topic. |
| AI_AGG / AI_SUMMARIZE_AGG | Squeezes many text values into one answer or summary. |
| Proxy vs oracle model | Small cheap model that tries first, versus big expensive model called only when unsure. |
| Delegation rate | Share of rows sent to the big model; higher means costlier but often more accurate. |
| Predicate reordering | Choosing which filter to run first so cheap selective checks remove rows before pricey AI checks. |
| AI-aware placement | Deciding whether to run AI before or after a join to minimize total LLM calls. |
| Quadratic to linear rewrite | Turning every-pair comparisons into one pick-from-list per row to slash work. |
| Selectivity | Fraction of rows that pass a filter; hard to guess in advance for English predicates. |
