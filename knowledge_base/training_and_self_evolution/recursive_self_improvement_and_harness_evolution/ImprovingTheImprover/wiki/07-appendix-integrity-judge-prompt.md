[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A The Integrity Judge Prompt
**In one sentence:** Because the optimizer is rewarded for a higher benchmark score, the paper adds an integrity judge (Figure 3, Appendix A) to check the harness did the work and defines all per-query-averaged benchmark metrics in Table 4 (Appendix B).
## Key points
- The integrity check is motivated by reward hacking: "the harness is edited by an optimizer that is rewarded for a higher benchmark score," so "a correct answer does not by itself show that the harness did the work."
- Figure 3 presents "the integrity judge prompt used in BrowseComp-Plus."
- Table 4 "defines each metric we report for BrowseComp-Plus, WideSearch, and DeepSearchQA, following the official evaluation protocol of each benchmark."
- All metrics "are computed per query and averaged over the queries of a split" with "↑ / ↓" meaning higher/lower is better.
- BrowseComp-Plus reports Accuracy (LLM judge match to ground truth via official grading template; incomplete or unparseable responses count as incorrect), Evidence recall (fraction of human-annotated evidence documents returned by at least one search call), Search calls (search-tool calls per query; `get_document` full-document fetches not counted), and Duration in seconds (wall-clock task start to final answer).
- WideSearch scores an output Markdown table by matching rows to the gold table on primary-key columns with LLM-based key normalization, then scoring each cell by column-specific rule (exact match, numeric or date tolerance, URL match, or LLM judge); it reports Item-F1, Row-F1 (row correct only if every cell is correct), and Success rate (exact table match).
- DeepSearchQA uses an LLM autorater where TP is expected answers found, FN is missed, and FP is extra answers not in the gold set, reporting Precision, Recall, F1, All answers correct ("Fully Correct"), Fully incorrect, and Correct with excess ("Correct with Extraneous Answers").
---
## A The Integrity Judge Prompt
**Covers:** Appendix A – The Integrity Judge Prompt

> "Because the harness is edited by an optimizer that is rewarded for a higher benchmark score, a correct answer does not by itself show that the harness did the work."

> "Figure 3 presents the integrity judge prompt used in BrowseComp-Plus."

![The Integrity Judge Prompt Example](images/source-p18-1.png)

**Figure 3:** The Integrity Judge Prompt Example.

## B Details of Benchmark Metrics
**Covers:** Appendix B – Details of Benchmark Metrics (Table 4)

> "Table 4 defines each metric we report for BrowseComp-Plus, WideSearch, and DeepSearchQA, following the official evaluation protocol of each benchmark."

> "Evaluation metrics used for each benchmark. All metrics are computed per query and averaged over the queries of a split; ↑ / ↓ means higher/lower is better."

| Metric | Definition from chunk |
|---|---|
| **BrowseComp-Plus – Accuracy ↑** | "Fraction of queries whose final answer an LLM judge marks as matching the ground truth answer, using the official BrowseComp-Plus grading template. Incomplete or unparseable responses count as incorrect." |
| **BrowseComp-Plus – Evidence recall ↑** | "Fraction of the query's human-annotated evidence documents that were returned by at least one search call during the trajectory" |
| **BrowseComp-Plus – Search calls ↓** | "Number of calls the agent makes to the search tool per query. Full-document fetches (`get_document`) are not counted." |
| **BrowseComp-Plus – Duration (s) ↓** | "Wall-clock execution time in seconds from task start to final answer submission." |
| **WideSearch – setup** | "The agent outputs a Markdown table. Its rows are matched to the gold table on the task's primary-key columns (with LLM-based key normalization). Each cell is then scored with a column-specific rule (exact match, numeric or date tolerance, URL match, or an LLM judge)." |
| **WideSearch – Item-F1 ↑** | "Cell-level F1. Precision is the number of correct cells divided by the number of predicted cells; recall is the number of correct cells divided by the number of gold cells." |
| **WideSearch – Row-F1 ↑** | "Row-level F1. A row counts as correct only if every cell in it is correct. Precision and recall are computed over predicted and gold rows." |
| **WideSearch – Success rate ↑** | "Fraction of queries whose predicted table matches the gold table exactly (same rows and all cells correct after normalization). Any missing, extra or wrong cell makes the query a failure." |
| **DeepSearchQA – setup** | "An LLM autorater checks each expected answer in the gold answer set and marks whether the response contains it. It also lists any extra answers the response gives that are not in the gold set. TP is the number of expected answers found, FN the number missed, and FP the number of extra answers." |
| **DeepSearchQA – Precision** | "TP / (TP + FP): share of the answers given that are correct." |
| **DeepSearchQA – Recall ↑** | "TP / (TP + FN): share of the expected answers that were found." |
| **DeepSearchQA – F1 ↑** | "Harmonic mean of precision and recall." |
| **DeepSearchQA – All answers correct ↑** | "Fraction of queries where every expected answer is found and no extra answers are given ('Fully Correct')." |
| **DeepSearchQA – Fully incorrect** | "Fraction of queries where none of the expected answers is found." |
| **DeepSearchQA – Correct with excess ↓** | "Fraction of queries where every expected answer is found but at least one extra answer is also given ('Correct with Extraneous Answers')." |
