> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Benchmark Results: LoHoSearch Generalization, Multi-Agent Gains, Efficiency and Data Ablations
**In one sentence:** On held-out long-horizon search MaxSail-35B-A3B reaches 33.3% without context management and 48.3% with VeriMax, multi-agent search adds further gains to 89.2% / 76.0% / 91.7 F1, RL preserves accuracy while cutting interaction rounds by ~37–40%, and MaxSail training data beats OpenSeeker and REDSearcher under matched SFT.
## Key points
- Without context management MaxSail-35B-A3B scores 33.3% on held-out LoHoSearch, within 1.5 points of GPT-5.5 and roughly twice DeepSeek-V4-Pro, Claude-Opus-4.6 and Kimi-K2.6, despite LoHoSearch questions being nearly twice as long as BrowseComp (median 967 versus 544 characters).
- VeriMax raises LoHoSearch accuracy by a further 15.0 points to 48.3%, ahead of every reference model, because checking each candidate against collected evidence before returning it gives the agent further episodes to resolve remaining clues.
- Multi-agent search with the same MaxSail-35B-A3B checkpoint improves on VeriMax on all three benchmarks to 89.2% on BrowseComp, 76.0% on XBench-DS-2510 and 91.7 F1 on DeepSearchQA, with VeriMax contributing 18.1 / 10.3 / 11.3 points over baseline and multi-agent adding a further 2.3 / 9.2 / 1.0 points.
- Post-RL search under the no-VeriMax baseline keeps accuracy within one percentage point while cutting tool-use rounds by 39.6% on BrowseComp and 36.9% on xBench-DS-2510 and total calls by 19.1% and 21.1%, concentrating remaining calls into fewer rounds so the tool-call compression ratio rises.
- MaxSail has the fewest rounds and highest compression ratio among the listed agents on both efficiency benchmarks, but the counts are measured without VeriMax on only BrowseComp and xBench-DS-2510 and do not establish VeriMax cost, wall-clock latency or redundant-call rates.
- From the same mid-trained Qwen3.5-9B-Base checkpoint with fixed SFT configuration and budget, MaxSail data achieves the highest Avg@8 and Pass@8 on BrowseComp-50 (63.0% / 84.0%) and xBench-DS-2510 (58.0% / 84.0%), retaining its lead even after OpenSeeker and REDSearcher queries are strengthened by the Refinement trajectory-production pipeline.
- Refinement substantially improves both open-source baselines (e.g. OpenSeeker BrowseComp-50 Avg@8 34.0% to 58.0%, REDSearcher 49.8% to 59.8%), showing weaker original results do not mean their questions lack training value, while MaxSail training trajectories are longest (64.3 rounds / 267.0 calls) yet produce the lowest downstream ReAct rounds (63.4 and 52.1).
---
## Benchmark table fragment (Table 2 tail)
**Covers:** Table 2 tail rows in chunk (model/score list before §4.2.2)

The chunk preserves only tail rows of the larger search-agent comparison table, in the without-VeriMax / with-VeriMax convention for the MaxSail row:

| Model | Scale | Score 1 | Score 2 | Score 3 | Score 4 | Score 5 |
|---|---|---|---|---|---|---|
| Qwen3.5-397B | 397B-17B | 78.6 | 61.0 | 82.1 | 48.3 | 74.0 |
| XYZ-Aquila-pro | 397B-17B | 84.8 | - | 92.5 | 53.3 | 81.2 |
| DeepSeek-V4-Pro | 1.6T-49B | 83.4 | 90.0 | 88.7 | 48.2 | 78.0 |
| Kimi-K3 | 2.8T-104B | 91.2 | - | 95.0 | 56.0 |  |
| SearchArt-27B | 27B | 70.06 | - | - | - | 64.0 |
| Tongyi-DeepResearch-30B | 30B-3B | 58.3 | 55.0 | - | 38.3 | 41.7 |
| FORT-Searcher | 30B-3B | 72.2 | 57.2 | - | - |  |
| QUEST-35B | 35B-3B | 64.6 | - | - | 37.2 | 60.6 |
| Qwen3.5-35B-A3B | 35B-3B | 61.0 | - | 68.5 | 47.4 | 59.1 |
| Qwen3.6-35B-A3B | 35B-3B | 67.9 | - | - | 36.2 | 60.1 |
| Apodex-1.0-mini | 35B-3B | 71.5 | 61.8 | 82.2 | 46.8 |  |
| Agents-A1 | 35B-3B | 75.5 | - | - | 47.6 |  |
| BigBang-V1 | 35B-3B | 76.8 | 64.6 | - | **52.5** |  |
| XYZ-Aquila-mini | 35B-3B | 78.8 | - | 89.5 | 51.1 | **80.8** |
| Nex-N2.5-mini | 35B-3B | 83.4 | - | - | - |  |
| Iris-mini | 35B-3B | 85.9 | - | 89.9 | 52.4 |  |
| MaxSail-35B-A3B | 35B-3B | 68.8 / **86.9** | 56.5 / **66.8** | 79.4 / **90.7** | 36.6 / **52.5** | 73.9 / 77.7 |
| QUEST-4B | 4B | 40.0 | - | - | 36.2 | 55.0 |
| Apodex-1.0-4B | 4B | 48.8 | - | 69.9 | 32.9 |  |
| AREX-Turbo | 4B | 70.7 | 57.0 | 78.5 | 40.6 | 68.5 |
| Marco-DR | 8B | 31.4 | 42.0 | 29.9 | 22.5 |  |
| MiroThinker-v1.0 | 8B | 31.1 | 34.0 | 36.7 | 21.5 |  |
| DeepSearch-World-9B | 9B | 31.2 | - | - | 25.7 |  |
| QUEST-9B | 9B | 45.4 | - | - | 36.9 | 58.5 |

Note: column headers are not preserved in this chunk fragment, so benchmark-to-column mapping is not stated here.

## Advanced benchmark evaluation on held-out LoHoSearch (§4.2.2, Table 3)
**Covers:** §4.2.2 and Table 3 (chunk pp. 18–19)

Beyond the primary benchmarks, held-out LoHoSearch (Zhao et al., 2026) tests generalization to long-horizon search beyond human-constructed benchmark difficulty:

- Each of its 544 English questions describes an obscure entity through a long chain of interlocking clues and asks for a short, verifiable answer.
- LoHoSearch is held out from all training stages.
- MaxSail scores use AVG@8 in the authors' harness; tool backends and inference budgets may differ from reference evaluations.

Results:

> "Without context management, MaxSail-35B-A3B reaches 33.3%, within 1.5 points of GPT-5.5 and roughly twice the accuracy of DeepSeek-V4-Pro, Claude-Opus-4.6, and Kimi-K2.6."

> "Because LoHoSearch is not part of training, this margin indicates that the search behavior learned from our data transfers to unseen questions nearly twice as long as those in BrowseComp (median 967 versus 544 characters)."

> "VeriMax raises the score by a further 15.0 points to 48.3%, ahead of every reference model."

Mechanism given:

> "with a long chain of clues, a single episode can settle on a candidate that satisfies only part of the constraints, and checking each candidate against the collected evidence before returning it gives the agent further episodes to resolve the rest."

**Table 3 |** Accuracy on held-out LoHoSearch tasks (percentages; higher is better; bold is best):

| Model | Accuracy |
|---|---|
| MaxSail-35B-A3B, w/ VeriMax | **48.3** |
| GPT-5.5 | 34.7 |
| MaxSail-35B-A3B | 33.3 |
| DeepSeek-V4-Pro | 16.0 |
| Claude-Opus-4.6 | 15.6 |
| Kimi-K2.6 | 15.5 |
| Gemini-3.1-Pro | 13.3 |
| GLM-5.1 | 12.8 |
| Claude-Opus-4.7 | 10.3 |
| DeepSeek-V4-Flash | 10.0 |
| LongCat-Flash-Thinking-2601 | 9.7 |
| MiniMax-M2.7 | 2.5 |
| MiniMax-M2.5 | 2.3 |

Caveat (verbatim in substance):

> "Since the reference scores come from different evaluation setups, the comparison places MaxSail in the published landscape rather than providing a controlled ranking."

Reference scores are published LoHoSearch results (Zhao et al., 2026).

## Multi-agent search results (§4.2.3, Figure 9)
**Covers:** §4.2.3 and Figure 9 (chunk pp. 19–20)

Setup:

- MaxSail-35B-A3B in every agent role on BrowseComp, XBench-DS-2510 and DeepSearchQA, using the metrics of Table 2 (F1 for DeepSearchQA).
- Compared with the baseline and VeriMax scores of the same checkpoint in that table; Figure 9 shows the three configurations side by side.

![MaxSail-35B-A3B under baseline, VeriMax and multi-agent search on three benchmarks](images/source-p20-1.png)

Figure caption (verbatim):

> "**Figure 9 |** MaxSail-35B-A3B on BrowseComp, XBench-DS-2510, and DeepSearchQA (F1) under three harness configurations: the baseline, a single episode without context management; VeriMax (Section 3.3.4); and multi-agent search (Section 3.3.5). The policy checkpoint is unchanged across configurations."

Findings:

- Multi-agent search improves on VeriMax on all three benchmarks, reaching 89.2% on BrowseComp, 76.0% on XBench-DS-2510 and 91.7 F1 on DeepSearchQA, above every small-scale reference model in Table 2.
- Relative to the baseline, VeriMax contributes 18.1, 10.3 and 11.3 points, and multi-agent search a further 2.3, 9.2 and 1.0 points.
- The largest further gain is on XBench-DS-2510, where VeriMax leaves the widest margin; on DeepSearchQA, where VeriMax already reaches 90.7 F1, the additional gain is smallest.

Interpretation (verbatim in substance):

> "These results indicate that the two mechanisms are complementary: VeriMax deepens a single line of investigation, whereas multi-agent search widens the set of candidates and closes their open clues before one is chosen."

## Search efficiency (§4.2.4, Table 4)
**Covers:** §4.2.4 and Table 4 (chunk pp. 19–20)

Measurement:

- Average number of tool-use rounds and individual tool calls per question on BrowseComp and xBench-DS-2510.
- Tool-call compression ratio CR = C-bar / R-bar, where C-bar and R-bar are average tool-call count and round count per question; higher CR means more tool calls concentrated into each interaction round.
- In the efficiency panel bold and underlining mark the highest and second-highest CR; rounds and calls are reported without ranking marks.
- Performance panel compares SFT and post-RL scores using the five benchmarks and the without-VeriMax / with-VeriMax convention of Table 2; its Δ row reports RL minus SFT in score points.
- Tool-use statistics are measured without VeriMax.

**Table 4 — tool-use efficiency panel** (as preserved in chunk):

| Model | BrowseComp Rounds | BrowseComp Calls | BrowseComp CR | xBench-DS-2510 Rounds | xBench-DS-2510 Calls | xBench-DS-2510 CR |
|---|---|---|---|---|---|---|
| Agents-A1 | 88.9 | 96.7 | 1.09 | 35.7 | 35.7 | 1.00 |
| XYZ-Aquila-mini | 144.8 | 147.1 | 1.02 | 85.2 | 86.6 | 1.02 |
| AREX-Turbo | 48.4 | 87.0 | 1.80 | 34.8 | 42.5 | 1.22 |
| Nex-N2.5-mini | 96.1 | 195.4 | 2.03 | 57.1 | 185.9 | 3.26 |
| Iris-mini | 39.3 | 155.6 | 3.96 | 29.5 | 112.5 | 3.81 |

The Table 4 performance panel (MaxSail-35B-A3B across HLE w/ Tools, WideSearch, xBench-DS-2510 F1, BrowseComp, DeepSearchQA F1 by SFT stage and VeriMax setting) and its Δ row are garbled in the chunk text and are not reproduced with column-to-value mapping here.

Stated efficiency conclusions:

- **Comparable performance with lower interaction cost:** under the baseline setting without VeriMax, accuracy changes by less than one percentage point on each of the two efficiency benchmarks, while tool-use rounds fall by 39.6% on BrowseComp and 36.9% on xBench-DS-2510 and total calls fall by 19.1% and 21.1%.
- **Higher CR reflects more concentrated tool use:** CR increases on both benchmarks because the reduction in rounds is proportionally larger than the reduction in calls; a higher CR alone could also arise from making more calls, whereas the post-RL model uses fewer calls overall.
- Cross-model comparison is consistent with this: MaxSail has the fewest rounds and highest CR among the listed agents on both benchmarks.
- Practical benefit stated: completing search with fewer sequential interactions and fewer calls, rather than relying on longer exploration to sustain accuracy.

Interpretation limits (verbatim in substance):

> "The efficiency measurements are collected without VeriMax and are therefore interpreted alongside the baseline scores, not the higher scores obtained with VeriMax."

> "tool-use counts are available only for BrowseComp and xBench-DS-2510. These count-based results describe interaction efficiency on the two measured benchmarks, not measured wall-clock latency or redundant-call rates."

## Ablation studies: post-training data (§4.3, Tables 5–6)
**Covers:** §4.3 through Table 6 (chunk p. 21; text truncated mid-sentence)

Design:

- Post-training data is assessed by its contribution to downstream search, rather than by training trajectory length alone.
- All SFT variants start from the same mid-trained Qwen3.5-9B-Base checkpoint with fixed SFT training configuration and optimization budget, varying only the training data: OpenSeeker, REDSearcher or MaxSail.
- Evaluation is on BrowseComp-50 and xBench-DS-2510 using Avg@8 and Pass@8 in the ReAct tool-use setting.
- A Refinement control is included for OpenSeeker and REDSearcher: Refinement is the trajectory-production pipeline in Section 2.2.4, including rollout collection and verification; the original open-source queries are retained and the pipeline produces updated tool-using trajectories for them rather than replacing their questions with MaxSail-generated tasks.

**Table 5 |** Post-training data comparison from the same mid-trained Qwen3.5-9B-Base checkpoint (percentages; bold first place, underlining second place; ties share a rank):

| Model | BrowseComp-50 Avg@8 | BrowseComp-50 Pass@8 | xBench-DS-2510 Avg@8 | xBench-DS-2510 Pass@8 |
|---|---|---|---|---|
| OpenSeeker | 34.0 | 64.0 | 39.5 | 70.0 |
| OpenSeeker + Refinement | 58.0 | 80.0 | 56.4 | 82.0 |
| REDSearcher | 49.8 | 70.0 | 45.1 | 68.0 |
| REDSearcher + Refinement | 59.8 | 80.0 | 56.3 | 82.0 |
| MaxSail | **63.0** | **84.0** | **58.0** | **84.0** |

**Table 6 |** Trajectory length and tool use in the training data and on downstream ReAct benchmarks (bold is lowest downstream rounds; CR is avg. tool calls divided by avg. rounds for training trajectories):

| SFT data | Avg. rounds | Avg. tool calls | CR |
|---|---|---|---|
| OpenSeeker | 39.5 | 189.6 | 4.80 |
| REDSearcher | 42.0 | 195.0 | 4.64 |
| MaxSail | 64.3 | 267.0 | 4.15 |

| Model | BrowseComp-50 Rounds | BrowseComp-50 Calls | xBench-DS-2510 Rounds | xBench-DS-2510 Calls |
|---|---|---|---|---|
| OpenSeeker | 70.7 | 254.7 | 56.5 | 201.9 |
| REDSearcher | 77.7 | 226.4 | 57.7 | 164.0 |
| MaxSail | **63.4** | 255.3 | **52.1** | 193.4 |

Stated conclusions present in chunk:

- MaxSail achieves the highest Avg@8 and Pass@8 on both benchmarks among original and refined variants, with the same initialization, SFT configuration and optimization budget making this a comparison of training data rather than model scale or training stage.
- The consistent Avg@8 advantage across both downstream benchmarks is particularly relevant: the benefit is not confined to one evaluation.
- Applying the trajectory-production pipeline substantially improves both open-source baselines while retaining their queries, highlighting the importance of trajectory supervision; weaker original-version results should therefore not be interpreted as showing the underlying questions lack training value.
- MaxSail nevertheless retains its advantage on both metrics against the refined controls, observed even after the open-source demonstrations have been strengthened.
