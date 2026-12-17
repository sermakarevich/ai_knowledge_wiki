# Plan — Illusion of Progress: How a Single Bit of Feedback Can Overfit a Fixed Benchmark

- Source: https://arxiv.org/pdf/2612.18423
- Kind: pdf
- Type: Paper
- Research dir: /Users/sergii_makarevych/ai/knowledge/research/IllusionOfProgressSingleBitFeedbackOverfitFixedBenchmark
- Slug: IllusionOfProgressSingleBitFeedbackOverfitFixedBenchmark

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-illusion-of-progress-how-a-single-bit-of-feedbac | 01-illusion-of-progress-and-single-bit-feedback.md | Title, abstract and introduction: one bit of feedback per round overfits a fixed benchmark while independent test accuracy stays near chance. |
| 02-3-methodology | 02-methodology.md | Methodology: train/validation/test roles, fixed vs fresh batches, validation–test gap, and the score-inflation argument. |
| 03-4-how-benchmark-overfitting-develops | 03-how-benchmark-overfitting-develops.md | How benchmark overfitting develops: random-label and BANKING77 searches, direct-fit comparison, and public test scores shown to a code-writing agent. |
| 04-5-stricter-updates-on-a-fixed-benchmark | 04-stricter-updates-on-a-fixed-benchmark.md | Stricter updates on a fixed benchmark: the Ladder paired rule reduces score inflation but accepts fewer model updates. |
| 05-6-refreshing-validation-data | 05-refreshing-validation-data.md | Refreshing validation data: fresh, rotated, and generated batches versus reusing the first batch across text, tabular, and agent tasks. |
| 06-7-discussion | 06-discussion.md | Discussion and conclusions: implications and recommendations such as successive fresh validation batches and drawing the final test set after model choice. |
| 07-a-benchmark-reuse-experiments | 07-benchmark-reuse-experiment-details.md | Appendix A: benchmark-reuse experiment details and settings. |
| 08-b-experiments-with-fresh-validation-batches | 08-fresh-validation-batch-experiments.md | Appendix B: fresh-validation-batch experiment details, including sampling, costs, and subgroup checks. |
| 09-references | 09-references.md | References cited by the paper. |
