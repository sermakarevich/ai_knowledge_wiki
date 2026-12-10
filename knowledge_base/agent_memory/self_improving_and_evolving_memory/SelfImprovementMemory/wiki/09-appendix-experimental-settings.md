[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Experimental Settings (Benchmarks, Splits, and Scoring Protocols)
**In one sentence:** The appendix defines four source→target benchmark pairs, splits each inventory into disjoint evolve and held-out halves with five rollouts per task, and fixes per-domain scoring rules so only evolve scores feed harness optimization.
## Key points
- Four domains are tested: coding (TB2.1 source → TB4 target), text classification (3 source datasets → 8 target datasets), workspace (Harvey LAB source → JobBench/GDPval/APEX-Agents targets), and engineering design (EngDesign source → Frontier-Eng target).
- Every inventory is split uniformly at random into approximately equal evolve and held-out halves without stratification; odd-sized suites give the even count to the evolve half, and nothing is removed from the scoring denominator after splitting.
- Only evolve-set scores and execution trajectories are visible to proposal, selection, SIM updates, and stopping decisions; held-out scores measure starting, final, and per-round diagnostics and are never passed to harness-optimization agents.
- Scoring uses five rollouts per task on both splits, matched across conditions; the overlapping Frontier-Eng component contributes zero under the Appendix B.6 rule.
- Coding reports pass@1 from binary per-rollout verifier outcomes, with infrastructure-failed rollouts kept in the denominator scoring zero.
- Text classification uses the Meta-Harness online environment pooling all examples in a split, where each example has equal weight so a dataset contributes in proportion to its example count.
- Workspace runs fix the judge to Gemini 3.8 Flash across all comparison conditions (unlike RRSI's mixed judges/voting panel), rescale each benchmark to 0–100, then take the equal-weight mean of the three targets.
---
## B.1 Which benchmarks are used
**Covers:** Appendix B.1, Table 4

Source-evolved harnesses must stay executable in the target environment:

| Domain | Source | Target |
|---|---|---|
| Coding | Terminal-Bench 2.1 (TB2.1) | Terminal-Bench 4 (TB4) |
| Text classification | LawBench + Gretel Sympom2Disease adaptation + USPTO-50k | 8 datasets absent from source RSI: AG News, GoEmotions, Banking77, Financial PhraseBank, SciCite, TweetEval-Hate, Amazon Reviews (Amazon5), SciTail |
| Agentic workspace | Harvey LAB | JobBench + GDPval + APEX-Agents (jointly, evolved together) |
| Engineering design | EngDesign | Frontier-Eng |

> "In cross-dataset CRSI, the policy model is fixed while the benchmark changes from the source to the target listed above. In cross-model CRSI, the benchmark and its task split are fixed while the policy changes."

Appendix B.2 defines split and feedback rules; B.3–B.6 detail each domain's scoring; run counts and statistical comparisons are in Appendix C.4.

## B.2 How the splits are used
**Covers:** Appendix B.2

- Tasks (examples for text classification) in Table 4 are "split uniformly at random into approximately equal evolve and held-out halves, without stratification by category, difficulty, or source dataset."
- Odd-sized benchmark: the evolve half takes the even count; the two sets are disjoint.
- "Only evolve-set scores and execution trajectories are available for proposals, selection, SIM updates, and stopping decisions."
- Held-out tasks measure "starting, final, and per-round diagnostic scores (§4.4)" and "are not passed to the harness-optimization agents."
- Primary and paired-coding comparisons use "five rollouts per task on both splits, matched across conditions."

## Benchmark inventory (Table 4)
**Covers:** Table 4 (tasks / rollouts, metric)

| Domain | Benchmark | Total | Evolve tasks/rollouts | Held-out tasks/rollouts | Metric |
|---|---|---|---|---|---|
| Coding | S: TB2.1 | 89 | 44 / 220 | 45 / 225 | pass@1 |
| Coding | T: TB4 | 66 | 33 / 165 | 33 / 165 | pass@1 |
| Text cls. | S: 3 datasets | 412 | 206 / 1,030 | 206 / 1,030 | accuracy |
| Text cls. | T: 8 datasets | 1,000 | 500 / 2,500 | 500 / 2,500 | accuracy |
| Workspace | S: Harvey LAB | 160 | 80 / 400 | 80 / 400 | rubric |
| Workspace | T: JobBench | 65 | 32 / 160 | 33 / 165 | rubric |
| Workspace | T: GDPval | 220 | 110 / 550 | 110 / 550 | win rate |
| Workspace | T: APEX-Agents | 480 | 240 / 1,200 | 240 / 1,200 | pass@1 |
| Workspace | T: merged | 765 | 382 / 1,910 | 383 / 1,915 | mean of 3 |
| Engineering | S: EngDesign | 67 | 34 / 170 | 33 / 165 | pass rate |
| Engineering | T: Frontier-Eng | 47 | 24 / 120 | 23 / 115 | medal |

Table notes: "Split sizes are tasks / rollouts (examples / rollouts for text classification). Each inventory is split uniformly at random into approximately equal halves, with five nominal rollouts per task. Frontier-Eng's overlapping EngDesign component receives no credit but remains in the denominator. The three workspace targets are evolved jointly and reported as their equal-weight mean; the merged row sums their task and rollout counts."

## B.3 Coding scoring (Terminal-Bench 2.1 and 4)
**Covers:** Appendix B.3

- Tasks run in containers with a task description, shell access, and task-specific tests.
- Metric: pass@1 from binary outcome y_ir of each rollout r of task i, with n tasks and five rollouts each (equation 4 in chunk).
- "A rollout that fails for infrastructure reasons stays in the denominator and scores zero."

## B.4 Text classification scoring
**Covers:** Appendix B.4

- Environment follows Meta-Harness: the harness controls example storage, retrieval, and prediction context; Table 4 counts are suite totals, not per-dataset allocations.
- Evaluation memory rule: "The task agent reads only labeled examples supplied in advance from training/evolve data. Held-out labels are used for scoring and are not fed back into its example memory."
- For a fixed harness, "each of the five evaluation repetitions starts from the same initial example-memory state"; that memory is prediction context, "separate from SIM, which supports harness optimization."
- Accuracy pools all examples in a split across the three source or eight target datasets (equation 5 in chunk); "Each example has equal weight, so a dataset contributes in proportion to its example count."

## B.5 Workspace scoring
**Covers:** Appendix B.5 (partial, continues past chunk boundary)

- Scoring adapts "the benchmark-specific scoring interfaces described in RRSI (Xia et al., 2026, Appendix B.3–B.6)."
- Judge fixed: "Gemini 3.8 Flash as the judge for all workspace benchmarks; this differs from RRSI's mixed judge configurations and GDPval voting panel."
- Harvey LAB reports fraction of rubric criteria satisfied; JobBench uses its weighted rubric score; GDPval compares each generated deliverable against the expert deliverable as win rate; APEX-Agents reports pass@1 from single-rollout rubric satisfaction, with repeated rollouts estimating success probability.
- "The judging interface and model are fixed across comparison conditions within each benchmark. We express each benchmark score on a 0–100 scale before taking the equal-weight mean."
