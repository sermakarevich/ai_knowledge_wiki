> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Evaluation Details
**In one sentence:** The chunk reports an F1 score of 86.5 (precision 83.0, recall 90.3), shows in Figure 5 that answerability of the diversity-optimized (pruned) question set drops dramatically with fewer questions under the Flan-T5-Small system, and lists dataset licenses.
## Key points
- The reported extraction/evaluation result is an F1 score of 86.5.
- The reported precision is 83.0.
- The reported recall is 90.3.
- Figure 5 presents answerability rates for the optimal and random lines at different recall rates using the Flan-T5-Small system.
- The answerability of the optimal (pruned) question set drops dramatically with fewer questions.
- The optimal set is selected to be as diverse as possible from each other.
- Because diversity is the optimization criterion, obscure (unanswerable) questions from the generated pool are more likely to be selected.
- Dataset licenses stated: SQuAD under CC BY-SA 4.0, BiPaR under CC BY-NC 4.0, and CLAPNQ under Apache-2.0.
---
## Reported scores
| Metric | Value |
|---|---|
| F1 | 86.5 |
| Precision | 83.0 |
| Recall | 90.3 |

> "achieve an F1 score of 86.5 with a precision and recall of 83.0 and 90.3 respectively."

**Covers:** Appendix and evaluation details (F1/extraction tail)
## Answerability vs recall (Figure 5)
Figure 5 presents the answerability rates for the optimal and random lines for the different recall rates using the Flan-T5-Small system.

> "Therefore, Figure 5 presents the answerability rates for the optimal and random lines for the different recall rates using the Flan-T5-Small system."

Key observation verbatim:

> "It is clear that the answerability of the set of questions for the optimal set (referred to here as pruned) drops dramatically with fewer questions."

The chunk explains this as expected because the optimal questions are selected to be as diverse as possible, so diversity-based optimization is more likely to select obscure (unanswerable) questions from the generated pool:

> "This is somewhat expected because the optimal set of questions are selected to be as diverse as possible from each other. Thus, it is more likely that obscure (unanswerable) questions are selected from the pool of generated questions if diversity is the criteria for optimization."

**Covers:** Appendix and evaluation details (F1/extraction tail)
## Dataset licenses
- SQuAD is shared under the attribution-sharealike 4.0 international (CC BY-SA 4.0) license.
- BiPaR is shared under the attribution-noncommercial 4.0 international (CC BY-NC 4.0) license.
- CLAPNQ is shared under the Apache-2.0 license.

**Covers:** Appendix and evaluation details (F1/extraction tail)
