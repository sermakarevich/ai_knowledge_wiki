> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Retriever Accuracy and QA
**In one sentence:** Higher retriever accuracy typically leads to better final QA results, letting separately trained DPR retriever-plus-reader pipelines reach new state-of-the-art exact-match scores without extra pretraining or joint training.
## Key points
- In all cases except SQuAD, answers extracted from DPR-retrieved passages are more likely to be correct than those from BM25 passages.
- On large datasets like NQ and TriviaQA, multi-dataset (Multi) training performs comparably to single-dataset (Single) training, while on smaller datasets like WQ and TREC the multi-dataset setting has a clear advantage.
- DPR-based models outperform prior state-of-the-art on four out of five datasets, with 1% to 12% absolute differences in exact match accuracy.
- Unlike ORQA and REALM, DPR uses no additional pretraining tasks and no expensive end-to-end training regime, relying on learning a strong passage retrieval model from question-answer pairs.
- A Natural Questions ablation that jointly trains retriever and reader following Lee et al. (2019) obtains 39.8 EM, below the isolated retriever-plus-reader pipeline approach.
- The reader processes up to 100 passages per question in one batch on a single 32GB GPU with latency almost identical to the single-passage case (around 20ms).
- For NQ, k = 50 passages is optimal, while k = 10 loses only marginally (40.8 vs. 41.5 EM on NQ), roughly comparable to ORQA's 5-passage setup.
---
## Higher retriever accuracy leads to better QA
**Covers:** End-to-end QA results — retriever accuracy vs. final answers

The chunk states:

> "see that higher retriever accuracy typically leads to better final QA results: in all cases except SQuAD, answers extracted from the passages retrieved by DPR are more likely to be correct, compared to those from BM25."

## Multi-dataset vs. single-dataset training and state of the art
**Covers:** End-to-end QA results — Single vs. Multi training and SOTA gains

- For large datasets like NQ and TriviaQA, models trained using multiple datasets (Multi) perform comparably to those trained using the individual training set (Single).
- Conversely, on smaller datasets like WQ and TREC, the multi-dataset setting has a clear advantage.
- Overall, DPR-based models outperform the previous state-of-the-art results on four out of the five datasets, with 1% to 12% absolute differences in exact match accuracy.
- Although DPR results on WQ and TREC in the single-dataset setting are less competitive, adding more question–answer pairs helps boost performance, achieving the new state of the art.

## Contrast with ORQA and REALM
**Covers:** End-to-end QA results — comparison to pretraining-heavy approaches

- ORQA (Lee et al., 2019) and REALM (Guu et al., 2020) both include additional pretraining tasks and employ an expensive end-to-end training regime.
- DPR manages to outperform them on both NQ and TriviaQA simply by focusing on learning a strong passage retrieval model using pairs of questions and answers.
- The additional pretraining tasks are likely more useful only when the target training sets are small.

## Pipeline vs. joint training ablation
**Covers:** Ablation on Natural Questions — isolated training vs. joint learning

- To compare the pipeline training approach with joint learning, the authors run an ablation on Natural Questions where retriever and reader are jointly trained, following Lee et al. (2019).
- This approach obtains a score of 39.8 EM.
- The authors conclude that training a strong retriever and reader in isolation can effectively leverage available supervision while outperforming a comparable joint training approach with a simpler design (details in Appendix D).

## Reader passage count, latency, and throughput
**Covers:** Inference cost — number of passages, latency, and passage length

- The reader considers more passages than ORQA, although it is not completely clear how much more inference time it takes.
- DPR processes up to 100 passages per question, yet the reader fits all of them into one batch on a single 32GB GPU, so latency remains almost identical to the single-passage case (around 20ms).
- Exact throughput impact is harder to measure: ORQA uses 2–3x longer passages than DPR (288 word pieces compared to 100 tokens), and computational complexity is superlinear in passage length.
- The authors found _k_ = 50 to be optimal for NQ, and _k_ = 10 leads to only marginal loss in exact match accuracy (40.8 vs. 41.5 EM on NQ), which should be roughly comparable to ORQA's 5-passage setup.

## Conclusion: dense can replace sparse
**Covers:** Conclusion (Section 8)

The chunk states:

> "In this work, we demonstrated that dense retrieval can outperform and potentially replace the traditional sparse retrieval component in open-domain question answering."

- A simple dual-encoder approach can work surprisingly well, but critical ingredients are needed to train a dense retriever successfully.
- Empirical analysis and ablations indicate that more complex model frameworks or similarity functions do not necessarily provide additional value.
- As a result of improved retrieval performance, the authors obtained new state-of-the-art results on multiple open-domain question answering benchmarks.
