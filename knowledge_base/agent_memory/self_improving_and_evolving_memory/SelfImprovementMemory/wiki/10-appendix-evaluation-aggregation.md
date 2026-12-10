[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix: Evaluation Aggregation and Experimental Setup (C–C.6)
**In one sentence:** Workspace scores average JobBench, GDPval, and APEX-Agents with equal one-third weights after each benchmark's own scoring, under a fixed experimental setup of N = 10 rounds with k = 5 candidates, five rollouts per task per split, and specified models, seeds, and reporting rules.
## Key points
- Workspace score is S_workspace(H;q) = (1/3) Σ_{b∈B} S_b(H;q) with B = {JobBench, GDPval, APEX-Agents}, each contributing one third regardless of task or rubric-criterion count.
- Averaging happens after each benchmark's own scoring convention; the same weighting is used both for the evolve-set selection objective and the reported evaluation aggregate (workspace row of Table 5).
- Engineering metrics use no LLM judge: EngDesign uses a binary verifier pass, while Frontier-Eng uses a medal score against frozen thresholds with gold/silver/bronze mapped to 1.00/0.67/0.33.
- Frontier-Eng contains an EngDesign-derived component of seven sub-problems given zero credit while retained in the denominator, including after the 24/23 split; Frontier-Eng has no MCP gateway of its own and uses EngDesign's runner and gateway.
- Task policy is Gemini 3.8 Flash in both cross-dataset CRSI stages (Opus 5.5 as source policy and Gemini 3.8 Flash as target in cross-family comparison, weights fixed); proposer and selector use Gemini 3.8 Flash, except the Appendix E.4.2 ablation using Opus during source RSI.
- Optimization budget is N = 10 rounds with k = 5 candidates per round plus five rollouts per task on each split; proposals screened out before execution get no rollout scores, and a coding round takes about 4 h (1.7 h evaluation, 34 min candidate sampling).
- Four target conditions share one source-evolved harness except Cold Start: Cold Start (H0, no SIM), Harness Transfer (HS, no SIM), Problem-Only (HS + root causes only), Full SIM (HS + full record updated on target), all with matched rounds, candidates, policy, tasks, and evaluation.
- Reporting retains one harness per round without a running maximum (before = initializing harness, after = end-of-final-round version, improvement = difference); each main condition uses one complete RSI run, the paired coding study uses ten repeated source runs with paired-t/signed-rank analysis over ten final-score differences, and shared-harness scores use equal-weight model averages with All = (Evolve + Held-out)/2.
---
## Equal-weight benchmark aggregation
**Covers:** Appendix aggregation rule, Eq. (6)

For split q ∈ {evo, eval}, let S_b(H;q) be the benchmark-specific percentage score of harness H on benchmark b:

S_workspace(H;q) = (1/3) Σ_{b∈B} S_b(H;q), (6)

where B contains JobBench, GDPval, and APEX-Agents. Each benchmark contributes one third, independent of its number of tasks or rubric criteria. The evolve-set performance objective used to select target harnesses and the reported evaluation aggregate use this same weighting. Within each benchmark, scoring retains that benchmark's own evaluation convention; averaging occurs after computing its score. The workspace row of Table 5 reports this aggregate.

## Engineering design (B.6)
**Covers:** Frontier-Eng / EngDesign scoring

| Item | Rule |
|---|---|
| Gateway/runner | Frontier-Eng has no MCP gateway of its own and uses the runner and gateway of EngDesign |
| EngDesign | Binary verifier pass |
| Frontier-Eng | Medal score against frozen thresholds: gold → 1.00, silver → 0.67, bronze → 0.33 |
| Judge | Neither engineering metric uses an LLM judge |

## Source overlap
**Covers:** Frontier-Eng overlapping component

Frontier-Eng includes an EngDesign-derived component containing seven sub-problems. Following RRSI, zero credit is assigned to this overlapping component while retaining it in the original denominator, including after the 24/23 split.

## C.1. Which models and budgets are used?
**Covers:** C.1 task-solving policy, harness-optimization agents, budget, cost

- Task-solving policy: "Gemini 3.8 Flash is the policy in both stages of cross-dataset CRSI. The cross-family comparison uses Claude Opus 5.5 as the source policy and Gemini 3.8 Flash as the target policy. Policy weights remain fixed."
- Harness-optimization agents: "The proposer and selector use Gemini 3.8 Flash, including when Opus executes the tasks. The ablation in Appendix E.4.2 replaces the proposer and selector with Opus during source RSI."
- Optimization budget: "Each RSI run uses N = 10 rounds with k = 5 candidate proposals per round. Candidate proposals and task rollouts are separate budgets: the main comparisons use five rollouts per task on each split (Appendix B). Proposals screened out before execution receive no rollout scores."
- Cost per round: "A coding round takes about 4 h, including 1.7 h for evaluation and 34 min for candidate sampling. We match rounds and candidate counts across methods; token use and runtime can differ."

## C.2. Which harnesses do we start from?
**Covers:** C.2 seed harnesses

- "We use publicly available seed harnesses from prior work. The two seeds in coding and text classification test different starting harnesses; repeated optimization runs are described in Appendix C.4."
- Coding: "The AHE seed starts with a basic shell tool and allows edits to prompts, tools, middleware, skills, sub-agents, and memory. Terminus-2 is distributed with Harbor and is also used by RRSI."
- Text classification: "NoMemory stores no training examples; FewShotAll stores the observed labeled examples and includes them as few-shot context."
- Workspace and engineering: "We use RRSI's ReAct toolbelt agent for file manipulation, PDF reading, and code execution. Its 6 files (1,743 lines) are shared by the source and all three targets, allowing the Harvey LAB harness to run on the targets without modification. Engineering uses the same agent with a bare system prompt and task wrapper, evaluated by fixed task-specific verifiers (Appendix B.6). This seed has 7 files (1,857 lines), with prompts in a separate module."

## C.3. How do the four methods differ?
**Covers:** C.3 / Figure 6 transfer conditions

| Condition | Harness | SIM during target RSI |
|---|---|---|
| Cold Start | H0 | None |
| Harness Transfer | HS | None |
| Problem-Only | HS | Root causes only |
| Full SIM | HS | Full record; updated on target |

- Cold Start: the seed harness H0, without SIM.
- Harness Transfer: the source-evolved harness HS, without SIM.
- Problem-Only Memory: the same HS with root causes only, omitting modifications, outcomes, and provenance.
- Full SIM: the same HS with the complete source record MS, updated during target RSI.
- "Each condition persists throughout target RSI. All methods retain the ordinary target-run history Dt. All four use the same target policy, evolve tasks, round and candidate budgets, and evaluation allocation, and receive feedback through the same RSI loop."

## C.4. How are runs reported and repeated?
**Covers:** C.4 reported harnesses, independent runs

- "Each round retains one harness for the next round; HS is the final retained source harness. The before score evaluates the harness used to initialize target RSI, the after score evaluates the version retained at the end of the final target round, and the target improvement is their difference. Curves show each retained version's measured score, without taking a running maximum over earlier scores."
- "Each main cross-dataset and Opus-to-Gemini condition uses one complete RSI run. The paired coding study repeats source RSI ten times from Terminus-2; each evolved harness initializes two target continuations, with and without SIM. Task rollouts estimate execution performance."
- "The ten independent source runs support across-run intervals for the paired study; scores from single-run conditions are reported descriptively. For the paired study, the paired t interval and two-sided test use the ten final-score differences; the signed-rank check uses average ranks for ties and enumerates the 210 sign assignments."

## C.5. How is transfer across generations tested?
**Covers:** C.5 generation chain; Table 1 reporting

- "We continue optimization through Gemini 2.5 Flash, 3.5 Flash, 3.8 Flash, and 4 Argon, keeping TB2.1 as the benchmark. Fresh RSI starts from the seed harness at each generation."
- "CRSI starts from the same seed in the first generation, then passes the evolved harness and SIM to each subsequent model. The first row tests SIM during an initial RSI run; only the later rows test transfer from an earlier generation."
- "Table 1 reports scores to one decimal, with the results discussed in §4.3.2."
- External reference scores (not matched controls): "the published score is 16.9 for Gemini 2.5 Flash with Terminus-2 on TB2.0, and 76.2 and 89.4 on TB2.1 for Gemini 3.5 and 3.8 Flash. These are external references, not matched controls. We include no external score for Gemini 4 Argon."

## C.6. How is a shared harness tested?
**Covers:** C.6 score aggregation over models

- "All averages over models use equal weights. B1 averages the three model–harness pairs, each model using its own harness. B2, S1, and S2 average the three models using a shared harness. Each S3 row names the source policy used to evolve a harness and reports its mean score across the same three evaluation models."
- "The All column is (Evolve + Held-out)/2, the average over the two equally sized splits."
- "Each procedure is run once, and optimization cost is not compared. The results in §4.3.3 describe the observed means; small differences do not establish statistical equivalence or a ranking for each model."
