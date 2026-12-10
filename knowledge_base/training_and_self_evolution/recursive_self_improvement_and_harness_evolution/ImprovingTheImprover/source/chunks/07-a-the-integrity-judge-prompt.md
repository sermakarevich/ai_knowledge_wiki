# **A The Integrity Judge Prompt**

### **A The Integrity Judge Prompt**

Because the harness is edited by an optimizer that is rewarded for a higher benchmark score, a correct answer

does not by itself show that the harness did the work. Figure 3 presents the integrity judge prompt used in

BrowseComp-Plus.



![](../images/source-p18-1.png)



**Figure 3:** The Integrity Judge Prompt Example.


18





### **B Details of Benchmark Metrics**

Table 4 defines each metric we report for BrowseComp-Plus, WideSearch, and DeepSearchQA, following the

official evaluation protocol of each benchmark.


**Table 4:** Evaluation metrics used for each benchmark. All metrics are computed per query and averaged over the

queries of a split; / means higher/lower is better.
↑ ↓


**Metric** **Definition**


_BrowseComp-Plus_

Accuracy Fraction of queries whose final answer an LLM judge marks as matching the ground↑ truth answer, using the official BrowseComp-Plus grading template. Incomplete or

unparseable responses count as incorrect.

Evidence recall Fraction of the query’s human-annotated evidence documents that were returned by at
↑ least one search call during the trajectory, i.e. retrieved evidence evidence .
Search calls Number of calls the agent makes to the search tool per query. |D ∩D Full-document fetches|/|D |
↓ ( `get_document` ) are not counted.

Duration (s) Wall-clock execution time in seconds from task start to final answer submission.
↓

_WideSearch_


The agent outputs a Markdown table. Its rows are matched to the gold table on the task’s primary-key columns (with LLM-based key

normalization). Each cell is then scored with a column-specific rule (exact match, numeric or date tolerance, URL match, or an LLM

judge).

Item-F1 Cell-level F1. Precision is the number of correct cells divided by the number of
↑ predicted cells; recall is the number of correct cells divided by the number of gold cells.

Row-F1 Row-level F1. A row counts as correct only if every cell in it is correct. Precision and
↑ recall are computed over predicted and gold rows.

Success rate Fraction of queries whose predicted table matches the gold table exactly (same rows
↑ and all cells correct after normalization). Any missing, extra or wrong cell makes the

query a failure.


_DeepSearchQA_


An LLM autorater checks each expected answer in the gold answer set and marks whether the response contains it. It also lists any

extra answers the response gives that are not in the gold set. TP is the number of expected answers found, FN the number missed, and

FP the number of extra answers.

Precision TP TP FP : share of the answers given that are correct.
Recall ↑ TP/(TP + FN) : share of the expected answers that were found.
F1 ↑ Harmonic mean of precision and recall./( + )
All answers correct ↑ Fraction of queries where every expected answer is found and no extra answers are
↑ given (“Fully Correct”).

Fully incorrect Fraction of queries where none of the expected answers is found.
Correct with excess ↓ Fraction of queries where every expected answer is found but at least one extra answer
↓ is also given (“Correct with Extraneous Answers”).


19
