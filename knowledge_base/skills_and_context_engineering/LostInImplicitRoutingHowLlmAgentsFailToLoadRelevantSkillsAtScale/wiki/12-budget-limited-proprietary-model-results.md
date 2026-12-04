[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Budget-Limited Proprietary Model Results
**In one sentence:** On a smaller 37-task validation subset, stronger proprietary frontier models show the same qualitative implicit-routing pressure as open-weight models — more stable Pass@3 but steeply falling loaded-skill recall as irrelevant skills grow to 1,000.
## Key points
- The main experiments use open-weight models to keep evaluation cost manageable; this appendix checks whether the same implicit-routing pressure is visible for stronger proprietary frontier models.
- Because proprietary runs are substantially more expensive, only a smaller 37-task subset is evaluated and the result is treated as a qualitative consistency check rather than a second full benchmark.
- Table 20 lists the exact 37-task proprietary-validation subset, including tasks such as 3d-scan-calc, azure-bgp-oscillation-route-leak, citation-check, earthquake-phase-association, econ-detrending-correlation, energy-ac-optimal-power-flow, and fix-erlang-ssh-cve.
- Table 21 reports Pass@3 (%) at 0/10/100/1k added irrelevant skills: Claude Opus 4.6† holds at 64.9 / 62.2 / 59.5 / 62.2, Gemini 3.1 Pro† falls 59.5 to 51.4, and GPT-5.4† falls 54.1 to 43.2, generally more stable than the open-weight comparison rows on the same subset.
- Claude Opus 4.6 "remains near 60 Pass@3 even at 1,000 irrelevant skills," illustrating that final task success degrades less sharply for proprietary models on this subset.
- Table 22 loaded-skill recall (%) — golden skills whose full instructions are accessed during execution — drops steeply: Claude Opus 4.6 81.3 to 30.9, Gemini 3.1 Pro 77.4 to 43.0, and GPT-5.4 76.2 to 49.3 from 0 to 1,000 irrelevant skills.
- The decline is "sometimes slower than in the open-weight main study, especially for Gemini and GPT, but the direction is the same," supporting the conclusion that "stronger final task performance does not imply that implicit routing remains healthy."
---
## Motivation and budget-limited design
**Covers:** Appendix E intro (budget-limited proprietary-model check)

The main experiments use open-weight models to "keep evaluation cost manageable." This appendix "asks whether the same implicit-routing pressure is visible for stronger proprietary frontier models." Because "these runs are substantially more expensive, we evaluate a smaller 37-task subset and treat the result as a qualitative consistency check rather than a second full benchmark."

## Validation subset (Table 20)
**Covers:** Table 20 — tasks used in the proprietary-model validation subset

| Task | Task |
|---|---|
| 3d-scan-calc | flink-query |
| adaptive-cruise-control | flood-risk-analysis |
| azure-bgp-oscillation-route-leak | gh-repo-analytics |
| citation-check | glm-lake-mendota |
| dynamic-object-aware-egomotion | gravitational-wave-detection |
| earthquake-phase-association | grid-dispatch-operator |
| earthquake-plate-calculation | hvac-control |
| econ-detrending-correlation | invoice-fraud-detection |
| energy-ac-optimal-power-flow | jax-computing-basics |
| energy-market-pricing | jpg-ocr-stat |
| enterprise-information-search | lab-unit-harmonization |
| exceltable-in-ppt | lake-warming-attribution |
| exoplanet-detection-period | latex-formula-extraction |
| financial-modeling-qa | lean4-proof |
| find-topk-similiar-chemicals | manufacturing-codebook-normalization |
| fix-build-agentops | manufacturing-equipment-maintenance |
| fix-build-google-auto | manufacturing-fjsp-optimization |
| fix-druid-loophole-cve | mario-coin-counting |
| fix-erlang-ssh-cve |  |

## Pass@3 on the shared subset (Table 21)
**Covers:** Table 21 — Pass@3 (%) with 0 / 10 / 100 / 1k added irrelevant skills

Table 21 reports Pass@3 on the shared subset "for three proprietary models and, for comparison, the three open-weight models evaluated on the same tasks." Numeric columns give "the number of added irrelevant skills on top of each task's golden skills"; models marked † are proprietary.

| Model | 0 | 10 | 100 | 1k |
|---|---:|---:|---:|---:|
| Claude Opus 4.6† | 64.9 | 62.2 | 59.5 | 62.2 |
| Gemini 3.1 Pro† | 59.5 | 51.4 | 48.6 | 51.4 |
| GPT-5.4† | 54.1 | 56.8 | 43.2 | 43.2 |
| GLM-5 | 54.1 | 62.2 | 54.1 | 35.1 |
| Kimi K2.5 | 48.6 | 58.3 | 50.0 | 45.9 |
| MiniMax M2.5 | 35.1 | 45.9 | 37.8 | 21.6 |

"The proprietary models show the same qualitative pressure from larger skill libraries. Their task success is generally more stable than the open-weight models on this subset: Claude Opus 4.6 remains near 60 Pass@3 even at 1,000 irrelevant skills."

## Loaded-skill recall (Table 22)
**Covers:** Table 22 — loaded-skill recall (%) on the 37-task subset

Table 22 reports loaded-skill recall for the proprietary models. "The statistic counts golden skills whose full instructions are accessed during execution."

| Model | 0 | 10 | 100 | 1k |
|---|---:|---:|---:|---:|
| Claude Opus 4.6† | 81.3 | 77.7 | 43.3 | 30.9 |
| Gemini 3.1 Pro† | 77.4 | 70.4 | 57.9 | 43.0 |
| GPT-5.4† | 76.2 | 62.9 | 51.8 | 49.3 |

"However, Table 22 makes the routing degradation clearer. Claude Opus 4.6 drops from 81.3 loaded-skill recall with no irrelevant skills to 30.9 at 1,000; Gemini 3.1 Pro drops from 77.4 to 43.0; and GPT-5.4 drops from 76.2 to 49.3."

## Interpretation
**Covers:** Appendix E conclusion

"The decline is sometimes slower than in the open-weight main study, especially for Gemini and GPT, but the direction is the same. Relevant skills remain installed, yet implicit execution-time routing becomes less reliable as the library grows. This supports the conclusion of the main experiment: stronger final task performance does not imply that implicit routing remains healthy."
