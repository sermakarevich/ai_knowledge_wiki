[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Harness Configs: Settings, Contexts, and Single-Step Evaluation
**In one sentence:** The chunk specifies the full proposer/solver configuration (320 contexts per phase, 8 candidates per context, 32×10 multistep runs with best-of-8 commit) and the 80-proposal single-step evaluation protocol with exact seed/mean/oracle scores and the structured revision interface.
## Key points
- Parent harness is Seed (Single-step) versus state of a revision run advanced by the policy (Multistep), with 6 feedback / 64 scoring questions drawn disjointly from a 2,000-question training pool.
- Multistep revision uses 32 runs × depth 10 with commit by best-of-8 scoring exact match, and 320 contexts per phase.
- Proposer training uses base Qwen3-4B with thinking enabled (no SFT), 8 candidates per context (G), 4 contexts per update, learning rate 10−6, 1 update per sampled batch with clip ratio 0.2 and token-mean loss, 80 updates total, KL-to-reference coefficient 10−3 with no entropy bonus, sampling temperature/top-p 1.0/1.0, and prompt/response budgets 10,240/8,192 tokens with reported checkpoint update 80.
- Harness execution uses frozen Qwen3-8B non-thinking solver at temperature 0.6, top-p 0.95, top-k 20, 2,048-token response allowance (16,384-token context), BM25 over 5.23M Wikipedia abstracts, 12 solver calls and 12 retrievals per question, 120 s per solver call and 900 s per scoring run.
- Revision selection commits "the candidate with the highest scoring exact match, even when it scores below its parent," while the Reasoning Gym protocol "retains a candidate only when it improves the development score"; a revision whose code does not parse, does not define run, exceeds 200 lines, or fails its scoring run scores zero.
- Single-step evaluation generates 80 independent proposals per dataset/checkpoint from the seed harness (round-one reports of four revision runs × 20 samples per report), scores by exact match on the held-out test set, and reports Oracle@8 as expected maximum among 8 proposals sampled without replacement and Best-of-80 as maximum over the pool, both selecting on held-out score and not deployable.
- Table 23 scores show RL means above seeds (e.g. HotpotQA seed 0.3900 to 0.4105/0.4131 mean, 0.5399/0.5209 Oracle@8, 0.5800/0.5833 Best-of-80, 71.3%/77.5% >seed; 2Wiki seed 0.2500 to 0.3090/0.2748 mean, 0.4746/0.4374 Oracle@8) with failed-edit rates 0.0–5.0%.
---
## Proposer and harness execution settings
**Covers:** Config appendix: settings, contexts, parent harness, seeds

| Setting | Value |
|---|---|
| Contexts | — |
| Parent harness | Seed (Single-step); state of a revision run advanced by the policy (Multistep) |
| Feedback / scoring questions | 6 / 64, disjoint, from a 2,000-question training pool |
| Revision runs × depth (Multistep) | 32 × 10; commit by best-of-8 scoring exact match |
| Contexts per phase | 320 |
| Proposer sampling and optimization | — |
| Initialization | Base Qwen3-4B, thinking enabled (no SFT) |
| Candidates per context (G) | 8 |
| Contexts per update | 4 |
| Learning rate | 10−6 |
| Updates per sampled batch | 1 (clip ratio 0.2, token-mean loss) |
| Training duration | Single-step: 80 updates; Multistep: 80 updates |
| KL penalty / entropy bonus | KL-to-reference loss, coefficient 10−3 / none |
| Sampling temperature, top-p | 1.0, 1.0 |
| Prompt / response budgets | 10,240 / 8,192 tokens |
| Reported checkpoint | Single-step: update 80; Multistep: update 80 |
| Harness execution | — |
| Solver | Frozen Qwen3-8B, non-thinking |
| Solver temperature, top-p, top-k | 0.6, 0.95, 20 |
| Solver response allowance | 2,048 tokens (16,384-token context) |
| Retrieval | BM25 over 5.23M Wikipedia abstracts |
| Call budgets per question | 12 solver calls, 12 retrievals |
| Timeout | 120 s per solver call; 900 s per scoring run |

## Revision selection and sampling
> "candidate with the highest scoring exact match, even when it scores below its parent. The Reasoning Gym protocol retains a candidate only when it improves the development score (Appendix B.1)."

- Verbatim rule:

> "A revision whose code does not parse, does not define run, exceeds 200 lines, or fails its scoring run scores zero, and a run keeps its harness only if all eight revisions fail."

- Verbatim scoring/reporting:

> "After each round, we score the four current harnesses on the full test set and report their mean."

- Verbatim dashed curves and seeding:

> "Dashed curves in the first three panels of Figure 5 show the highest held-out score reached across all four runs up to each round."

> "Random draws are seeded per round, so every proposer, including Base, sees the same feedback and scoring questions in the same round."

- Verbatim sampling and execution:

> "The proposer samples with temperature 1.0 and thinking enabled, with a response budget of 10,240 tokens."

> "Base is the untrained Qwen3-4B under the same settings."

> "Harnesses execute with the solver settings of Table 22. A scoring run is limited to 600 seconds and a test run to 1,800 seconds. The solver has a budget of 12 calls, and every retrieval returns at most 20 passages."

## Single-step evaluation (D.4)
Verbatim protocol:

> "For each dataset and RL checkpoint, we generate 80 independent proposals from the seed harness, using the round-one reports of the four revision runs and 20 samples per report. The pool size matches the 80 proposals that one revision run consumes in ten rounds."

> "Each proposal receives the seed code and its execution feedback, produces one revised harness, and is scored by exact match on the held-out test set listed in Table 21. Edits that fail to parse or compile receive zero."

> "Identical programs share one execution, and all 80 proposals contribute to the reported statistics."

Verbatim oracle definition:

> "Table 23 reports the unselected mean, the fraction strictly exceeding the seed, and the failed-edit rate. Oracle@8 is the expected maximum held-out score among eight proposals sampled uniformly without replacement from the 80. Best-of-80 is the maximum over the entire pool. Both oracle statistics select candidates by held-out score, so they describe the quality of the generated proposals and do not correspond to a deployable selection rule."

Table 23: Independent single-step QA revision. Each row summarizes 80 proposals. The >seed column gives the fraction of proposals scoring strictly above the seed, and Failed gives the failed-edit rate. Oracle@8 and best-of-80 select on held-out scores.

| Dataset | Training | Seed | Mean | Oracle@8 | Best-of-80 | >seed | Failed |
|---|---|---|---|---|---|---|---|
| HotpotQA | Single-step RL | 0.3900 | 0.4105 | 0.5399 | 0.5800 | 71.3% | 1.3% |
| HotpotQA | Multistep RL | 0.3900 | 0.4131 | 0.5209 | 0.5833 | 77.5% | 1.3% |
| MuSiQue | Single-step RL | 0.1438 | 0.1467 | 0.2126 | 0.2408 | 58.8% | 5.0% |
| MuSiQue | Multistep RL | 0.1438 | 0.1551 | 0.2034 | 0.2408 | 67.5% | 2.5% |
| 2WikiMultihopQA | Single-step RL | 0.2500 | 0.3090 | 0.4746 | 0.5200 | 67.5% | 1.3% |
| 2WikiMultihopQA | Multistep RL | 0.2500 | 0.2748 | 0.4374 | 0.5433 | 58.8% | 0.0% |

Figure 12 (verbatim caption):

> "Figure 12: Seed QA harness and three edits from adopted RL harnesses (abridged). Red outlines mark additions and changes. (a) The seed retrieves twice and answers from solver summaries. (b) The answering call reads both hops' retrieved passages. (c) A third retrieval hop precedes answering. (d) The harness accepts a draft answer only if it appears in the retrieved passages. Otherwise the draft becomes a retrieval query, and the solver answers from the new passages."

Comparison with successive revision (verbatim):

> "Figure 5 compares these scores with the mean final score of four ten-round revision runs, whose selection uses only the scoring questions. Triangles show the highest held-out score reached across all ten rounds and four runs."

> "Each run samples 80 candidates, matching the independent pool's proposal count, while the four-run mean and best-run score use 320 proposals in total. The best-run score is therefore not a matched-budget comparison with the best of 80 independent revisions."

> "The two evaluations also distribute feedback differently. Independent proposals share four seed reports, and successive revision obtains feedback on intermediate harnesses."

> "Seed performance is measured separately for the independent and successive evaluations; horizontal dashed lines in the bar panels show the independent-evaluation baseline."

## Implementation details: structured harness revision (E / E.1)
Verbatim scope:

> "The following schematic excerpt describes the revision interface. It is not the complete production prompt."

Verbatim inputs and instruction:

> "The proposer receives the task family and configuration, the current harness source and development score, and an execution report. It is asked to diagnose observed failures, make a targeted change without hard-coding answers, and preserve the harness entry point."

Revision input and output:

> "Task family and configuration: <TASK_DESCRIPTION>"

> "Current harness and score: <PARENT_HARNESS_AND_DEV_SCORE>"

> "Execution feedback: <REPORT>"

> "Propose a targeted revision as SEARCH/REPLACE edits against the current source."

> "Explain the change and identify the failures it is expected to fix and any likely regressions."

Verbatim validity rule:

> "Edits must match the current source and parse as a revised harness. The response includes a change manifest describing the edits and predicted effects; an unchanged harness must be declared as such. Invalid responses receive parsing or validation feedback and may be retried within the attempt budget in Table 3."
