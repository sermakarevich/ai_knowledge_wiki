---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Your AI Product Needs Evals – Hamel’s Blog

### Q1. What does the author say is the common root cause of unsuccessful LLM products, and which three activities decide how fast you can iterate?
> [!tip]- Answer
> Unsuccessful products almost always lack robust evaluation systems. Success depends on iteration speed across evaluating quality (tests), debugging issues (logging and inspecting data), and changing behavior (prompts, fine-tuning, code). Many people focus only on the third. See [[wiki/01-motivation|Motivation]].

### Q2. What symptoms showed that Rechat's Lucy had plateaued with prompt engineering alone?
> [!tip]- Answer
> Fixing one failure caused others to appear (whack-a-mole), there was little visibility beyond vibe checks, and prompts grew long and unwieldy. The fix was a systematic approach centered on evaluation. See [[wiki/01-motivation|Motivation]].

### Q3. Name the three evaluation levels and how often each should run. Why does the cadence differ?
> [!tip]- Answer
> Level 1 is unit tests (every code change), Level 2 is model and human eval (a set cadence), and Level 3 is A/B testing (only after significant product changes). Cost rises from Level 1 to Level 3, so the cheapest runs most often. See [[wiki/01-motivation|Motivation]].

### Q4. How do Level 1 LLM unit tests differ from traditional unit tests, and how are the test inputs produced?
> [!tip]- Answer
> They are fast, cheap assertions (such as a result count or a regex that no UUID is exposed), but a 100% pass rate is not required; the pass rate is a product decision. Inputs can be generated synthetically by an LLM, and a good sign is that the model struggles to pass them. Results run in CI and are tracked over time, for example in Metabase. See [[wiki/01-motivation|Motivation]].

### Q5. Why should you remove all friction from looking at traces, and what did Rechat's custom viewer include?
> [!tip]- Answer
> Lucy's information was spread across the trace log and the CRM, so reading data was painful, and people stop looking at data when it is. The viewer, built in under a day with a framework like Shiny, showed the tool and scenario, synthetic vs real origin, filters, and links to the CRM and trace system. Labeling starts as simple good/bad. See [[wiki/02-logging-traces|Logging Traces]].

### Q6. How do you build trust in an LLM judge, and why is raw agreement a risky metric?
> [!tip]- Answer
> Align the judge with a human by tracking model-human correlation, collecting human critiques, and iterating mainly on the judge's prompt with the most powerful model you can afford. Raw agreement was acceptable only because the data was about 50% failures; with imbalanced classes it misleads, so measure precision and recall separately. See [[wiki/02-logging-traces|Logging Traces]].

### Q7. (Evaluation) A team with a new LLM product has no production data and wants to buy a fancy eval platform and start with A/B tests. Based on the article, what would you recommend instead?
> [!tip]- Answer
> Start with Level 1: write scoped assertions and generate synthetic test inputs, run them in CI, and track results with existing tools. Then log traces, build a simple viewer, label good/bad, and align an LLM judge; leave A/B testing for a mature product. The article says to keep it simple, use what you have, build problem-specific evals, and reuse the same infrastructure for debugging and fine-tuning data. See [[wiki/01-motivation|Motivation]] and [[wiki/02-logging-traces|Logging Traces]].
