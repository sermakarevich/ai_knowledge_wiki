# Plan: jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates

Source: https://arxiv.org/pdf/2612.23866
Type: Paper
Research dir: /Users/sergii_makarevych/ai/knowledge/research/JinaDecisionV1

| Chunk slug | Planned wiki page | Covers |
|---|---|---|
| 01-jina-decision-v1-efficient-decisions-from-a-toke | 01-introduction-and-decision-model.md | Title, abstract, introduction, task definition, Gemma 4 backbone, separate marker embedding/head architecture, prompt/readout and inference without generating an answer. |
| 02-0 | 02-training-nested-lora-and-evaluation.md | Nested LoRA arms and checkpoint averaging (chunk title points to the theta-averaging formula), training objective, stages and data, evaluation protocol, and training-stage/LoRA ablation results. |
| 03-external-comparison-the-remaining-rows-are | 03-external-comparison-and-limitations.md | External comparison, Decision Index and security benchmark breakdowns, combining domain adaptations, related work, limitations, conclusion, and Tables 3-5. |
| 04-decision-index-contributors-decision-index-publi | 04-references-and-training-appendices.md | References and Appendices A-B: training schedules and mixture, and failure-mode data construction. |
| 05-temperature-fitting-the-calibration-dataset-cons | 05-evaluation-details-and-prompt-format.md | Appendix C evaluation details including temperature fitting, and Appendix D prompt format with the example choice user turn. |
