> [[index|Wiki]] | [[summary|Summary]]

# Self-Improvement Memory Enables Continual Recursive Self-Improvement — Digest

## 1. [[wiki/01-paper-header-and-crsi-claim|Paper Header and CRSI Claim]]
**In one sentence:** This chunk introduces Continual Recursive Self-Improvement (CRSI) — reusing an evolved harness across compatible benchmarks or policy models — and proposes Self-Improvement Memory (SIM), a harness-optimizer memory that records why edits were made and how they performed, reporting +2.36 points average gain over harness-only continuation.
### Key points
- Harness optimization is usually studied with a fixed policy model and benchmark, so when either changes the optimizer must decide which parts of an evolved harness to reuse or revise.
- The harness alone may not explain why earlier edits were made or how they performed, which motivates keeping extra history.
- Continual Recursive Self-Improvement (CRSI) is defined as continuing existing harness-optimization methods across compatible benchmarks or policy models.
- Self-Improvement Memory (SIM) is for the harness optimizer, not the task-solving policy: it groups edits by recurring harness problem and records rationale, predicted and observed outcomes, and evaluation context.
- New attempts extend this history as optimization continues, and SIM is carried with the evolved harness into target RSI to guide reuse and revision.
- Across four domains, SIM achieves higher final scores than harness-only and root-cause-only continuation in cross-dataset and pairwise cross-model comparisons.
- Across ten independent source runs in coding, paired continuations with SIM improve final scores by an average of 2.36 points over harness-only continuation (p = 0.003).
- Figure 1b example: continuing from the same Opus-evolved harness on Gemini's workspace tasks, held-out score reaches 84.75 with SIM versus 73.42 without SIM, from 68.41 before RSI.

## 2. [[wiki/02-adapting-to-new-models-and-data|Adapting to New Models and Data]]
**In one sentence:** When a harness optimized in one setting is carried to a new policy model or a new task distribution, inherited edits can stop helping or actively hurt, so the optimizer must decide which mechanisms to retain, revise, replace, or remove — which motivates carrying the source improvement experience alongside the harness.
### Key points
- Harness optimization is usually conducted within a fixed setting, but must often continue after a benchmark or policy-model change while preserving a compatible executable interface.
- Model adaptation arises in two settings: multi-model serving (one shared harness supports different policy models) and model evolution (new versions replace earlier ones within a family).
- Modifications suited to one policy can interact differently with another even when the benchmark stays fixed: an Opus-evolved harness starts at 68.41 on Gemini, below the seed harness's 73.89 (Figure 4).
- With the policy fixed, a different task distribution can expose failures source optimization did not address — e.g. a completion gate checking whether commands ran successfully may need to check whether a feasible solution is also optimal.
- A useful source fix may need revision before it helps the target: the source-evolved FewShotAll harness starts on the target suite at 72.92, below the seed's 75.72 (Figure 3).
- The evolved harness alone leaves key questions unanswered: why an edit was proposed, what it was expected to fix, and what happened when tested.
- Without that history, target optimization may repeat earlier attempts or change inherited components without knowing their purpose.

## 3. [[wiki/03-sim-method-and-agentic-loop|SIM Method and Agentic Loop]]
**In one sentence:** The proposer and selector both read the full Self-Improvement Memory record to propose and screen harness edits, and only the selected edit with its measured outcome is appended to memory each round, with four transfer conditions comparing how much of that memory carries into a new benchmark or model.
### Key points
- The outer loop improves a harness on evolve-set tasks: the proposer reads code plus history and proposes k edits, and the selector screens candidates, verifies, and selects, starting from (Hs, Ms).
- Each memory entry is `mi = ci, [(aij, oij, pij)]j` (Eq. 2), where j indexes attempts in order and Mt = {mi} is the current memory.
- Each attempt stores the modification and rationale aij, predicted and observed task outcomes oij, and provenance pij (domain, benchmark, policy, and round).
- Predictions of which tasks an edit will fix are recorded before evaluation and checked afterward, and even regressing or failed selected edits are recorded with measured outcomes.
- Both proposer and selector read all SIM entries without retrieval or truncation: `Ct = P(Ht, Ft, Dt; Mt)` and `Ht+1 = S(Ht, Ft, Ct, FtC; Mt)` (Eq. 3), and each proposal cites an existing root cause or names a new one.
- Memory update is `Mt+1 = U(Mt, et)`, appending only the chosen candidate record to the cited problem or creating a new entry; entries with identical root-cause text are merged without dropping histories, and if no edit is accepted, et = ∅ and U(Mt, ∅) = Mt.
- Continual RSI compares four conditions from the same source harness and matched budgets: Cold Start (H0, ∅), Harness Transfer (Hs, ∅), Problem-Only Memory (Hs, McS) with root causes only, and Full SIM (Hs, Ms).
- Main comparisons use N = 10 rounds with k = 5 candidate proposals per round, five rollouts per task, frozen policy weights, and 0–100 scores to two decimals; held-out evaluation stays outside the loop.

## 4. [[wiki/04-experiment-setup-and-cross-dataset-results|Experiment Setup and Cross-Dataset Results]]
**In one sentence:** With one RSI run per condition and five rollouts per task, full SIM finishes highest in all six cross-dataset transitions and all four cross-model-family domains, beating harness-only continuation by 2.43–4.35 and 3.60–11.33 points respectively.
### Key points
- Each condition is one complete RSI run, and its five rollouts per task estimate execution performance rather than optimization variance.
- Individual settings are reported descriptively; variation across independent source runs is assessed with the ten-pair coding study (§4.4).
- In all six dataset transitions, full SIM finishes highest, exceeding Harness Transfer by 2.43–4.35 points and Problem-Only Memory by 0.20–6.06 points.
- Problem-Only Memory has mixed effects, ranging from 1.82 points below Harness Transfer to 2.40 points above it, so keeping edit history and evaluation evidence helps beyond retaining the diagnosis alone.
- Source improvement does not ensure a better target start: source RSI raises held-out source scores by 2.75–6.41 points in all six settings, yet the FewShotAll harness starts target RSI at 72.92 versus 75.72 for the seed.
- On FewShotAll target RSI, harness-only continuation reaches 74.12 and stays below Cold Start at 75.92, while Full SIM reaches 77.92; on NoMemory, Cold Start gains more (3.40 vs 2.20 points) but finishes lower (72.00 vs 73.60).
- When the Opus-evolved harness is first run with Gemini, it scores below Gemini's seed harness in every domain, with deficits from 0.60 points in text classification to 5.48 in workspace, and Harness Transfer still finishes below Cold Start in three domains.
- In the Gemini generation chain on TB2.1, continuation with inherited harness and SIM beats fresh RSI by 3.5 points on 3.5 Flash and 1.6 points on 3.8 Flash, but finishes 0.8 points lower on 4 Argon.

## 5. [[wiki/05-cross-model-generations-and-shared-harness|Cross-Model Generations and Shared Harness]]
**In one sentence:** One shared harness built by unified synthesis matches separately evolved per-model harnesses on held-out text classification (75.24 vs 75.20), and continuing from the same evolved coding harness with SIM beats continuing without SIM by a mean of +2.36 points across ten independent paired runs.
### Key points
- Unified synthesis (S2) using feedback from all three models reaches 78.92 evolve / 75.24 held-out / 77.08 all, essentially matching per-model harnesses (B1: 77.40 / 75.20 / 76.30) on held-out.
- The shared seed (B2) scores 72.36 evolve / 73.28 held-out / 72.82 all, below both unified synthesis and sequential CRSI on held-out.
- Sequential CRSI (S1) reaches 76.72 evolve / 74.20 held-out / 75.46 all, below unified synthesis on held-out.
- Transferred single-model harnesses (S3) average 66.84–72.24 on held-out across evaluation models: Gemini 3.8 Flash 71.24, Grok 4.20 Reasoning 66.84, Claude Opus 5.5 72.24.
- Ten paired Terminus-2 → TB4 continuations start from a shared mean held-out TB4 score of 18.36 and finish at mean 21.70 with SIM vs 19.33 without SIM.
- SIM finishes higher in 9 of 10 pairs; the one loss is by 0.61 points (run 8: 19.39 SIM vs 20.00 No SIM).
- The mean paired advantage (SIM minus No SIM) is +2.36 points, 95% CI [1.05, 3.68], two-sided paired t(9) = 4.06, p = 0.003; signed-rank p = 0.006; dz = 1.28.
- With SIM, the proposer reuses the inherited Terminus-2 completion gate rationale to retain completion verification while adding target checks (feasibility versus optimality); without SIM the run tightens the gate, twice repairs completion deadlocks, and misattributes the inherited gate to its own first round.

## 6. [[wiki/06-paired-runs-and-reuse-revision-cases|Paired Runs and Reuse/Revision Cases]]
**In one sentence:** This chunk is largely a references segment with only a fragment on source-run cases plus Limitations and Ethics Statement, stating that memory history helps the proposer and selector reuse earlier reasoning when revising fixes.
### Key points
- The only case-analysis claim present in the chunk is that stored history helps the proposer and selector reuse earlier reasoning while revising fixes for new requirements.
- SIM is evaluated as a complete procedure combining inherited memory with updates made during target optimization, not as either part alone.
- Within the authors' compute budget, independent RSI repetitions focus on coding, while the other domains are evaluated with one run per condition.
- The study settings keep compatible harness interfaces and keep the optimizer's planning and search procedures fixed.
- Future work named in the chunk is more repeated runs, longer transition sequences, and adaptation of planning, token allocation, and tool interfaces.
- Optimization agents rewrite harness code that runs inside benchmark execution environments with policy weights fixed and scores from frozen verifiers or a fixed judging procedure.
- The authors keep held-out feedback away from optimization agents, identify each benchmark's verifier or judge, and include an accepted edit that failed to repair its target tasks (Appendix F.2).
- Workspace scores may reflect biases of the LLM judge, and the experiments use existing publicly available benchmarks and datasets.

## 7. [[wiki/07-references-and-related-work|References and Related Work]]
**In one sentence:** This chunk is a bibliography segment (pages 12–13) listing cited related work on agent-harness self-evolution, recursive self-improvement, benchmarks, and supporting methods, with no main-text argument.
### Key points
- The segment lists harness self-evolution papers from 2026, including J. Lin et al. "Agentic Harness Engineering" (arXiv:2604.25850) and Z. Liu et al. "Adaptive Auto-Harness" (arXiv:2606.01770).
- It lists X. Luo et al. "HarnessBank" (arXiv:2607.13683), S. Shao et al. "Harness-R1" (arXiv:2608.02276), and Y. Shi et al. "Plug-inRSI" (arXiv:2609.32423).
- It lists T. Wei et al. "Evo-Harness" (EMNLP 2026, pages 22343–22358), S. Wu et al. "ModularRSI" (arXiv:2609.14857), and P. Xia et al. "RRSI" (arXiv:2609.24972).
- It lists Y. Xiao et al. "Recurrent Harness for Agentic Continual Learning" (arXiv:2610.12668), Q. Xu "Self-Evolving Harness on Multiple Tasks" (arXiv:2609.38372), and R. Xu et al. "Harness2" (arXiv:2610.14224).
- It lists evaluation/benchmark entries, including M. A. Merrill et al. "Terminal-Bench" (ICLR 2026), Terminal-Bench Team 2.1 (May 2026a) and 4.0 (August 2026b), and T. Patwardhan et al. "GDPval" (ICLR 2026).
- It lists experience/memory and reasoning baselines, including N. Shinn et al. "Reflexion" (NeurIPS vol. 36, pages 8634–8652, 2023), S. Yao et al. "ReAct" (ICLR 2023), S. Ouyang et al. "ReasoningBank" (ICLR 2026), and A. Zhao et al. "ExpeL" (AAAI 2024).
- It lists supporting/domain references with exact venues, including P. Malo et al. (JASIST 65(4):782–796, 2014), N. Schneider et al. (JCIM 56(12):2336–2346, 2016), and X. Zhang et al. (NeurIPS vol. 28, pages 649–657, 2015).

## 8. [[wiki/08-discussion-and-conclusion|Appendix A Extended Related Work and Appendix B Start — Guide, Harness Improvement, Transfer, and Memory]]
**In one sentence:** This chunk gives the guide to Appendices A–F and expands related work on how agent harnesses are improved, how optimization continues after transfer, and what improvement memory stores and who uses it, ending with the start of the benchmarks and evaluation protocol.
### Key points
- Appendices B–D cover evaluation, experimental setup, and SIM implementation, while Appendix E gives extra numbers and ablations and Appendix F gives case studies explaining the edits.
- The appendix frames related work around three questions: how harnesses are improved, how optimization continues after a change of setting, and what role memory plays.
- Harness RSI optimizes prompts, tools, control flow, memory, and context management around a policy model, with examples GEPA, Meta-Harness, AHE, and MLToolBench.
- Transfer work includes AHE from Terminal-Bench to SWE-bench Verified without re-evolving, Meta-Harness and PluginRSI transfer across solver models, plus ModularRSI, RRSI, and Harmony Harness methods to improve transfer.
- Fair continuation is judged with held-out evaluation, matched feedback and inference budgets, tracking validation, transfer, replay, and cost, plus before-and-after target RSI scores and source retention in one coding transition.
- Improvement-history precedents include Meta-Harness artifacts, RRSI hypotheses/diffs/scores/costs/decisions including rejected edits, Causal Improvement Graph, SkillHone, Turbo Harness playbook, and HarnessBank grouping by component and failure.
- SIM differs by giving proposer and selector a record organized by harness problem that links selected modifications to rationale, predicted and observed outcomes, and evaluation context, carried across benchmark or model transitions and extended during target RSI.

## 9. [[wiki/09-appendix-experimental-settings|Appendix: Experimental Settings (Benchmarks, Splits, and Scoring Protocols)]]
**In one sentence:** The appendix defines four source→target benchmark pairs, splits each inventory into disjoint evolve and held-out halves with five rollouts per task, and fixes per-domain scoring rules so only evolve scores feed harness optimization.
### Key points
- Four domains are tested: coding (TB2.1 source → TB4 target), text classification (3 source datasets → 8 target datasets), workspace (Harvey LAB source → JobBench/GDPval/APEX-Agents targets), and engineering design (EngDesign source → Frontier-Eng target).
- Every inventory is split uniformly at random into approximately equal evolve and held-out halves without stratification; odd-sized suites give the even count to the evolve half, and nothing is removed from the scoring denominator after splitting.
- Only evolve-set scores and execution trajectories are visible to proposal, selection, SIM updates, and stopping decisions; held-out scores measure starting, final, and per-round diagnostics and are never passed to harness-optimization agents.
- Scoring uses five rollouts per task on both splits, matched across conditions; the overlapping Frontier-Eng component contributes zero under the Appendix B.6 rule.
- Coding reports pass@1 from binary per-rollout verifier outcomes, with infrastructure-failed rollouts kept in the denominator scoring zero.
- Text classification uses the Meta-Harness online environment pooling all examples in a split, where each example has equal weight so a dataset contributes in proportion to its example count.
- Workspace runs fix the judge to Gemini 3.8 Flash across all comparison conditions (unlike RRSI's mixed judges/voting panel), rescale each benchmark to 0–100, then take the equal-weight mean of the three targets.

## 10. [[wiki/10-appendix-evaluation-aggregation|Appendix: Evaluation Aggregation and Experimental Setup (C–C.6)]]
**In one sentence:** Workspace scores average JobBench, GDPval, and APEX-Agents with equal one-third weights after each benchmark's own scoring, under a fixed experimental setup of N = 10 rounds with k = 5 candidates, five rollouts per task per split, and specified models, seeds, and reporting rules.
### Key points
- Workspace score is S_workspace(H;q) = (1/3) Σ_{b∈B} S_b(H;q) with B = {JobBench, GDPval, APEX-Agents}, each contributing one third regardless of task or rubric-criterion count.
- Averaging happens after each benchmark's own scoring convention; the same weighting is used both for the evolve-set selection objective and the reported evaluation aggregate (workspace row of Table 5).
- Engineering metrics use no LLM judge: EngDesign uses a binary verifier pass, while Frontier-Eng uses a medal score against frozen thresholds with gold/silver/bronze mapped to 1.00/0.67/0.33.
- Frontier-Eng contains an EngDesign-derived component of seven sub-problems given zero credit while retained in the denominator, including after the 24/23 split; Frontier-Eng has no MCP gateway of its own and uses EngDesign's runner and gateway.
- Task policy is Gemini 3.8 Flash in both cross-dataset CRSI stages (Opus 5.5 as source policy and Gemini 3.8 Flash as target in cross-family comparison, weights fixed); proposer and selector use Gemini 3.8 Flash, except the Appendix E.4.2 ablation using Opus during source RSI.
- Optimization budget is N = 10 rounds with k = 5 candidates per round plus five rollouts per task on each split; proposals screened out before execution get no rollout scores, and a coding round takes about 4 h (1.7 h evaluation, 34 min candidate sampling).
- Four target conditions share one source-evolved harness except Cold Start: Cold Start (H0, no SIM), Harness Transfer (HS, no SIM), Problem-Only (HS + root causes only), Full SIM (HS + full record updated on target), all with matched rounds, candidates, policy, tasks, and evaluation.
- Reporting retains one harness per round without a running maximum (before = initializing harness, after = end-of-final-round version, improvement = difference); each main condition uses one complete RSI run, the paired coding study uses ten repeated source runs with paired-t/signed-rank analysis over ten final-score differences, and shared-harness scores use equal-weight model averages with All = (Evolve + Held-out)/2.

## 11. [[wiki/11-appendix-shared-harness-across-models|Shared Harness Across Models and SIM Implementation Details]]
**In one sentence:** The chunk tests a single text-classification harness shared by Grok 4.20 Reasoning, Claude Opus 5.5 and Gemini 3.8 Flash under five construction schemes, and documents SIM entry-matching, proposer/selector guidance, the JSON record format, and source-RSI/retention results.
### Key points
- The shared-harness test uses Grok 4.20 Reasoning, Claude Opus 5.5, and Gemini 3.8 Flash on the text-classification target suite, with 500 examples and five rollouts per example (2,500 rollouts) in each of the evolve and held-out splits.
- Five harness constructions are compared: B1 per-model harnesses, B2 shared unevolved seed, S1 sequential CRSI in weaker-to-stronger order (Grok 4.20 Reasoning → Gemini 3.8 Flash → Claude Opus 5.5), S2 unified synthesis pooling trajectory feedback each round, and S3 single-agent transfer evaluated cross-model.
- SIM entry matching is decided by the proposer itself with no separate similarity model, saved in the round's change manifest before evaluation, and merged deterministically only when root-cause text is identical while preserving all attempts.
- The proposer/selector guidance has eight rules, including treating entries as flexible prior experience, checking domain/benchmark/model, reusing rationales across changes, revising on new evidence, creating a new entry when no diagnosis fits, and weighting task-specific evidence less when both benchmark and model change.
- Each run stores SIM in one JSON file with `next_id`, `carried_from`, `aliases` (e.g. `"P6": "P5"`), and `problems`; each entry has `{id, name, opened_round, attempts[]}` and each attempt has `{round, sample, accepted, backfilled, what, files, predicted, fixed, missed, passed, total, domain}`.
- Source RSI with Gemini 3.8 Flash improves the held-out source score in all six settings by 2.75–6.41 points, with held-out gain exceeding evolve-set gain in five of six settings except FewShotAll (6.41 held-out vs 6.60 evolve-set).
- In the source-retention trace from a common start of 90.22, Full SIM ends at 88.89 and Problem-Only Memory at 88.44 with a lowest score of 88.44 (1.78-point drop), versus Harness Transfer falling to 86.67 in round 2 and ending at 87.56 and Cold Start going from 85.78 to 85.33.

## 12. [[wiki/12-appendix-ablation-conditions|Appendix: Ablation Conditions (Cold Start, Harness Transfer, Problem-Only Memory)]]
**In one sentence:** The chunk reports held-out Before/After target-RSI scores for four conditions — Cold Start, Harness Transfer, Problem-Only Memory, and Full SIM — across domains/seeds (Tables 5–6, Figure 8), plus a harness-agent comparison of Gemini 3.8 Flash vs Claude Opus 5.5 (Table 7) and the framing for case studies (§F).
### Key points
- Four conditions are compared throughout target RSI: Cold Start, Harness Transfer, Problem-Only Memory, and Full SIM (ours), with Before/After held-out target scores per domain/seed.
- Cross-dataset CRSI (Table 5): Full SIM finishes highest in each row shown — e.g. Coding/AHE 18.18→24.85, Coding/Terminus-2 19.39→21.82, Text cls./FewShotAll 72.92→77.92, Workspace/ReAct 74.93→87.89, Engineering/ReAct 39.13→46.96.
- Cross-model CRSI from Claude Opus 5.5 to Gemini 3.8 Flash (Table 6): the three transfer conditions share the Opus-evolved starting harness; Full SIM again has the highest final score in each row — e.g. Coding/AHE 13.94→21.82, Text cls./FewShotAll 77.72→83.80, Workspace/ReAct 68.41→84.75, Engineering/ReAct 34.78→50.43.
- Figure 8 tracks source scores during target RSI (coding, TB2.1→TB4, Gemini 3.8 Flash): held-out TB2.1 score (45 tasks, 225 rollouts; one rollout is 0.44 points) of the harness retained after each target round from the AHE seed, one run per condition; the three transfer conditions start from the source-evolved harness while Cold Start begins from the seed.
- Ablation §E.4.1 asks "Is Recording Only Root Causes Enough?": from the same evolved harness, "Full SIM finishes above both no-memory and root-cause-" continuation, testing each memory condition throughout target RSI including inherited information and target-stage updates.
- Harness-agent comparison (Table 7, §E.4.2): replacing Gemini 3.8 Flash with Claude Opus 5.5 as proposer/selector during TB2.1 source RSI gives higher After scores — "Opus scores higher, with a smaller held-out margin on Terminus-2"; e.g. Evolve/AHE After 90.45 (Gemini) vs 91.23 (Opus), Evolve/Terminus-2 89.09 vs 92.21; held-out TB2.1 score is "1.06 points higher with Opus for AHE and 0.05 points higher for Terminus-2."
- Case-study framing (§F): distinguishes "improvements within a fixed setting from continued optimization after transfer"; source-RSI cases cover command transport and parsing (§F.1), CRSI cases follow completion control TB2.1→TB4 (§F.2), compare continuations with/without SIM (§F.3), trace new evidence appended to P3 (§F.4); detailed coding cases use Terminus-2 and Gemini 3.8 Flash.

## 13. [[wiki/13-appendix-memory-update-rules|Harness Repairs Without Benchmark Change and Completion-Control Adaptation]]
**In one sentence:** This chunk documents two same-benchmark harness fixes — chunked command transport (1→5/5 on adaptive-rejection-sampler) and JSON quote repair for tool-call parsing (with no reported success rate) — and opens the F.2 case on execution-verified completion control with its git-server task and cross-turn interlock design.
### Key points
- F.1.1 adaptive-rejection-sampler failed because the agent wrote a ~22.8 KB single shell command exceeding the ~16 KB command-transport limit, so the file was never created and the verifier reported "No ars.R file found".
- The F.1.1 fix splits literal `run_shell_command` input into chunks of at most 2,048 characters (`MAX_KEY_CHUNK_SIZE = 2048`), sends special keys such as Enter as separate key events, and raises an error on send failure instead of failing silently.
- F.1.1 outcome: successful rollouts increased from 1 to 5 out of 5 on this task, and the chunk notes this case includes a measured task outcome.
- F.1.2 gpt2-codegolf failed because C code with unescaped quotation marks inside the `keystrokes` field (e.g. `"keystrokes": "...FILE *f = fopen("model.bin", "rb");..."`) made `json.loads` fail and the command was rejected on Terminus-2.
- The F.1.2 fix is a repair step run only after normal parsing fails: it locates the real closing quote of each string field as the one followed by the next expected key (for keystrokes, `"duration"` or the closing brace) and escapes every quote before it.
- F.1.2 outcome: the change only adds a recovery path for malformed calls and no post-edit task success rate is reported; its dependence on model output format is discussed in §F.5.1 and the P3 record in §F.4 concerns a separate prompt intervention.
- F.2 frames completion-control adaptation across a benchmark change with fixed policy: source RSI builds an execution check on TB2.1, target RSI inherits it and adds solution-quality checks on TB4, with P5 (premature completion) and P8 (solution-quality diagnosis) as separate entries with no explicit parent/refinement link.
- F.2.1 source task requires four composing parts — bare repo at `/git/server`, post-receive hook deploying to web root, SSH-reachable account `user`, HTTP service on port 8080 — verified externally via `git clone user@server:/git/server`, push, and `curl http://server:8080/hello.html` showing 'hello world'; the failing rollout used the pre-existing `ubuntu` account, declared `task_complete: true` after local success, then failed on SSH/push with a 404.

## 14. [[wiki/14-appendix-workspace-engineering-details|Inherited Execution Gate (P5) vs Feasible-but-Suboptimal Completion (P8)]]
**In one sentence:** The same source P5 intervention that raised circuit-fibsqrt from 1 to 5 out of 5 did not fix the target's photonic-waveguide-routing failure, where the agent completed with a feasible but unoptimized routing, so target RSI opened a separate P8 entry for solution quality.
### Key points
- The same source P5 intervention raised circuit-fibsqrt from 1 to 5 out of 5, where the task tests Fibonacci and square-root circuits with /app/sim.c including large-integer inputs and the agent had stopped after failed commands.
- P5 holds all three source attempts together (Figure 9); two target proposals cited P5 but neither was selected, so no target attempt was appended to that entry.
- The target task (F.2.2) routes nine photonic waveguides per /app/layout_spec.json to /app/routing_result_1.json with 90-degree bends of radius 50 µm, valid s-bends, board/obstacle/self-intersection/separation constraints, scored by negative weighted route cost summed over all nets.
- The task ships check_routing.py as a feasibility checker while the reward is a cost function, so a solution can pass every check and still score poorly.
- On the target task the evolved harness kept the source interlock intact but allowed completion because none of the four rejection conditions fired: commands ran, no parse error, nothing discarded, and no visible terminal failure was detected.
- Target RSI expanded the component from 275 to 437 lines, adding a detector (accepted in target round 2) that turns a constraint-only check printing a score into a FEASIBILITY-NOT-OPTIMALITY notice, plus a checklist clause about the suboptimality gap.
- The final harness retains the source body of check_completion_attempt with its four rejection paths, expands Case-0 error patterns to catch self-reported infeasibility (e.g. "route_feasible": false), and therefore blocks reported infeasibility while only warning about possible suboptimality.
- The P5-vs-P8 comparison separates the inherited execution problem (3 of 3 accepted on source, 4 of 6 realized predictions) from the new solution-quality problem (2 of 2 accepted on target, 0 of 4 realized predictions), with both P8 attempts on photonic-waveguide-routing and production-planning fixing neither.

## 15. [[wiki/15-appendix-memory-preservation|Memory preserves history as harness state]]
**In one sentence:** SIM preserves the rationale and outcomes behind harness edits (not just the final code) so target RSI can keep inherited gates, read source diagnoses like P5, and extend them instead of re-editing the same gate blindly.
### Key points
- Memory preserves the history as the harness state: P5 records why the source interlock was introduced and P8 records target attempts to assess solution quality, retaining rationale and outcomes beyond the final harness edits.
- Without SIM, the comparison run edits the same gate four times, twice to repair completion deadlocks, and its round-3 rationale misattributes the gate and deadlocks to round 1 although the gate was inherited from source RSI.
- In round 2, the proposer with SIM reads the gate's source entry P5 — which diagnoses premature completion without execution verification — keeps the gate, and adds a "feasible ≠ optimal" check comparing the score against theoretical bounds before declaring completion.
- Later SIM-guided edits add checks of specification parameters and lifecycle state, while the round-4 feasibility-score block (P8) was later changed per §F.2, and rounds 5 and 6 extend P3 per Figure 12.
- SIM entry P3 retains one diagnosis while accumulating evidence from different interventions and settings: source RSI diagnoses internally-correct deliverables violating the external verifier contract, the round-4 source edit adds system-prompt guidance and fixes one of four predicted tasks, and target RSI appends round-5 (schema-deliverables and test-audit extension, zero of two fixed) and round-6 (defensive-contract detector, one of two fixed) attempts under the same diagnosis.
- Figure 11 compares six cross-dataset target gains from the same inherited harness (Figure 3 baseline) and lists selected target rounds 1–9 edits from Terminus-2 (TB2.1→TB4), where "Gate +" adds a check and — marks no selected edit.
- Table 8 summarizes which mechanisms are reused directly, reused with adaptation, inherited and extended, or setting-dependent across coding, text classification, workspace, and engineering domains, noting a retained mechanism can remain inactive.

## 16. [[wiki/16-appendix-sim-record-schema|SIM Record Schema: Stage, Selected Modification, Recorded Outcome, Source (Entry P3)]]
**In one sentence:** SIM entry P3 shows how one root-cause hypothesis retains its stage, selected modification, recorded outcome, and source across source and target RSI — realizing 1 of 4 fixes on the source and 0 of 2 then 1 of 2 on the target — including unresolved predictions with full provenance.
### Key points
- Source attempt (TB2.1, round 4) modified the system prompt "Execution and Verification Guidelines" to require deliverable integrity, schema conformance, defensive API compatibility, evaluation hygiene, and invariant checks instead of silent suppression.
- Source outcome was 1 of 4 fixed: gpt2-codegolf fixed, while protein-assembly, torch-pipeline-parallelism, and train-fasttext remained unresolved.
- First target attempt (TB4, round 5, appended) added a schema-deliverables clause to the completion interlock and prompt templates, extending the checklist to programmatic assertions and a test-suite audit, with 0 of 2 fixed (neither atrx-vep-crispr nor intrastat-meldung fixed).
- Second target attempt (TB4, round 6, appended) added a defensive-contract detector to the completion checklist, with 1 of 2 fixed: embedding-drift-monitor fixed, biped-contact-dynamics unresolved.
- All attempts retain their outcomes and provenance under the same root-cause hypothesis, including unresolved predictions.
- Core execution handling is retained on TB4 (shared container and terminal interfaces carried over) but the recorded cold-start run does not rediscover the tool-layer changes within eight rounds, and after ten rounds has a larger parser without outperforming the inherited harness.
- Completion control retains counts of executed commands, discarded blocks, and consecutive rejections while recalibrating checks, adding target criteria such as format constraints, step-by-step guidance, and checks against simulated execution and premature completion.

## 17. [[wiki/17-appendix-tool-credits|Appendix: Engineering Design Transfer and Four Roles of SIM]]
**In one sentence:** This chunk argues that stable interfaces let prompt guidance, deliverable trackers, and completion gates transfer across models and benchmarks, while output repairs and intervention thresholds must be re-checked per setting, giving SIM four roles: retaining prior rationale, re-implementing transferable rationale, accumulating evidence behind diagnoses, and preserving replaced-edit history.
### Key points
- Source engineering-design RSI adds guidance on analytical calculations, self-contained deliverables, tool-failure recovery, and re-reading written files before completion, plus an unused syntax-parser and tool-registry import.
- The Harness Transfer target reuses the unused tool-registry import as the entry point for centralized output truncation at the registry call, and three target runs independently raise shared context constants (output-token caps, head/tail lengths, summarization triggers).
- The Full SIM target converts the source one-time post-generation check into a checkpoint protocol that writes intermediate artifacts exceeding the baseline score to disk against unannounced timeouts.
- Deliverable checks transfer unchanged across models (tracker independent of model output; block on `final_answer` when a modified deliverable was not re-executed), but budget-prompt triggers differ: every 600 s up to three times in Opus vs step-budget ratios 0.8 and 0.75 in Gemini, with zero-score rates 0.09% (Opus) vs 4.49% (Gemini).
- Opus source adds editable system-prompt guidelines and a six-level severity taxonomy with counterexamples without changing control flow or tool execution; Gemini cold-start adds a notice at 80% of step budget to fill pending fields, with seven later rounds adding no improvement in this trace.
- SIM retains source guidelines throughout in Full SIM, while Harness Transfer reverts them to the seed prompt in the first round despite similar code structures.
- F.6 states four SIM roles: retain earlier rationale for relevance judgments, re-implement transferable rationale for new evidence rules, attach new outcomes to an existing diagnosis (P3), and keep replaced attempts with unresolved predictions (P8).

## The argument in five moves
1. Harnesses evolved in one setting must often be reused after a benchmark or policy-model change, but inherited edits can stop helping or hurt, and the harness code alone does not record why each edit was made or how it performed.
2. SIM fixes this by giving the harness optimizer (proposer and selector) a memory organized by recurring harness problem, where each entry links the selected modification and its rationale to predicted and observed outcomes plus evaluation provenance, read in full each round and extended with each accepted edit.
3. Tested with matched budgets (N = 10 rounds, k = 5 candidates, five rollouts per task, frozen weights, held-out scoring outside the loop) across four domains, Full SIM finishes highest in all six cross-dataset transitions and all four Opus-to-Gemini family transfers, beating harness-only continuation by 2.43–4.35 and 3.60–11.33 points, while root-causes-only memory has mixed effects.
4. The effect replicates across independent source runs and extends across generations and shared harnesses: 9 of 10 paired Terminus-2 → TB4 continuations favor SIM (mean +2.36, p = 0.003), the generation chain beats fresh RSI on two of three later models, and unified synthesis matches per-model harnesses on held-out text classification.
5. Case traces show why: SIM lets target RSI keep inherited gates and extend them (P5 execution interlock → P8 feasibility-vs-optimality; P3 verifier-contract diagnosis accumulating 1/4 then 0/2 then 1/2 fixes), while without SIM the run re-edits the same gate, repairs its own deadlocks, and misattributes inherited work — so the paper's four SIM roles are retaining rationale, re-implementing it under new evidence rules, accumulating evidence per diagnosis, and preserving replaced attempts with their unresolved predictions.
