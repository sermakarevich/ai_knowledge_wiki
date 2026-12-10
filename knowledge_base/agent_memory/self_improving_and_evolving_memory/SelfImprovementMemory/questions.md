---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Self-Improvement Memory Enables Continual Recursive Self-Improvement

### Q1. What is Continual Recursive Self-Improvement (CRSI) and what does Self-Improvement Memory (SIM) add to it?

> [!tip]- Answer
> CRSI continues existing harness-optimization methods across compatible benchmarks or policy models instead of re-evolving a harness from scratch. SIM is a memory for the harness optimizer (not the task policy) that groups edits by recurring harness problem and records rationale, predicted and observed outcomes, and evaluation context. Carried with the evolved harness into target RSI, it guides reuse and revision, gaining about 2.36 points on average over harness-only continuation. See [[wiki/01-paper-header-and-crsi-claim|Paper Header and CRSI Claim]].

### Q2. Why can an evolved harness fail after a benchmark or policy-model change?

> [!tip]- Answer
> A fix tuned to one policy can interact differently with another, as when an Opus-evolved harness starts at 68.41 on Gemini below the seed's 73.89, and a new task distribution can expose failures source optimization never saw, as when the FewShotAll harness starts at 72.92 below the seed's 75.72. The harness alone does not record why an edit was proposed, what it was expected to fix, or what happened when tested. Without that history, target optimization may repeat earlier attempts or revise inherited components blindly. See [[wiki/02-adapting-to-new-models-and-data|Adapting to New Models and Data]].

### Q3. How is a SIM entry structured and how do the proposer and selector use it?

> [!tip]- Answer
> Each entry is mi = ci, [(aij, oij, pij)]j, where each attempt stores the modification and rationale, predicted and observed task outcomes, and provenance (domain, benchmark, policy, round). Both proposer and selector read all entries without retrieval or truncation each round, and each proposal cites an existing root cause or names a new one. Only the selected edit and its measured outcome are appended per round, merging entries only on identical root-cause text. See [[wiki/03-sim-method-and-agentic-loop|SIM Method and Agentic Loop]].

### Q4. What are the four target-RSI conditions and the fixed experimental budget?

> [!tip]- Answer
> The four conditions are Cold Start (seed H0, no memory), Harness Transfer (evolved Hs, no memory), Problem-Only Memory (Hs plus root causes only), and Full SIM (Hs plus the complete record, updated on target). Every run uses N = 10 rounds with k = 5 candidates per round, five rollouts per task, frozen policy weights, and 0–100 scoring, with held-out evaluation kept outside the optimization loop. Harness Transfer is the direct control for Full SIM because both start from the same evolved harness. See [[wiki/04-experiment-setup-and-cross-dataset-results|Experiment Setup and Cross-Dataset Results]].

### Q5. What are the headline cross-dataset and cross-model-family results for Full SIM?

> [!tip]- Answer
> Full SIM finishes highest in all six cross-dataset transitions, beating Harness Transfer by 2.43–4.35 points and Problem-Only Memory by 0.20–6.06 points, while root-causes-only memory alone has mixed effects from −1.82 to +2.40. In the Opus-to-Gemini family transfer it finishes highest in all four domains by 3.60–11.33 points over harness-only continuation, including 84.75 versus 73.42 on workspace from a shared 68.41 start. Source gains of 2.75–6.41 points do not guarantee a better target start, since evolved harnesses can start below the seed. See [[wiki/04-experiment-setup-and-cross-dataset-results|Experiment Setup and Cross-Dataset Results]].

### Q6. What does the generation chain show about SIM across Gemini model versions?

> [!tip]- Answer
> On held-out TB2.1, continuation with inherited harness and SIM beats fresh RSI by 3.5 points on 3.5 Flash and 1.6 points on 3.8 Flash, but finishes 0.8 points lower on 4 Argon. This tests transfer only from the second generation onward, since both procedures start from the same seed in the first generation. It shows SIM helps continual improvement across generations but does not win everywhere. See [[wiki/04-experiment-setup-and-cross-dataset-results|Experiment Setup and Cross-Dataset Results]].

### Q7. Can one shared harness serve Grok, Gemini, and Claude, and which construction works best?

> [!tip]- Answer
> Unified synthesis (S2), which pools trajectory feedback from all three models each round, reaches 75.24 held-out, essentially matching per-model harnesses at 75.20 and beating the shared seed at 73.28. Sequential CRSI reaches 74.20, while transferred single-model harnesses average only 66.84–72.24 across evaluation models. The comparison is descriptive of a common harness rather than a test of the full SIM procedure. See [[wiki/05-cross-model-generations-and-shared-harness|Cross-Model Generations and Shared Harness]].

### Q8. What does the ten-pair coding study establish about SIM's consistency?

> [!tip]- Answer
> From a shared mean start of 18.36, ten paired Terminus-2 to TB4 continuations finish at mean 21.70 with SIM versus 19.33 without, a mean advantage of +2.36 points with 95% CI [1.05, 3.68], paired t(9) = 4.06, p = 0.003, and signed-rank p = 0.006. SIM finishes higher in 9 of 10 pairs, with the one loss by 0.61 points. With SIM the proposer reuses the inherited completion-gate rationale and adds feasibility-versus-optimality checks, while without it the run tightens the gate, repairs deadlocks twice, and misattributes the inherited gate to its own first round. See [[wiki/05-cross-model-generations-and-shared-harness|Cross-Model Generations and Shared Harness]].

### Q9. What are the paper's stated limitations and ethics safeguards?

> [!tip]- Answer
> Independent repeated runs focus on coding within the authors' compute budget, while other domains use one run per condition, with compatible harness interfaces and fixed planning and search procedures. Future work names more repeats, longer transition sequences, and adaptation of planning, token allocation, and tool interfaces. Safeguards include frozen policy weights and verifiers, held-out feedback kept from optimizers, an accepted edit that failed its target tasks, and a note that workspace scores may reflect LLM-judge bias. See [[wiki/06-paired-runs-and-reuse-revision-cases|Paired Runs and Reuse/Revision Cases]].

### Q10. Which harness-evolution and memory papers does the bibliography list as related work?

> [!tip]- Answer
> The bibliography lists 2026 harness self-evolution papers including Agentic Harness Engineering, Adaptive Auto-Harness, HarnessBank, Harness-R1, Plug-inRSI, Evo-Harness, ModularRSI, RRSI, and Recurrent Harness for Agentic Continual Learning. It lists experience and reasoning baselines such as Reflexion, ReAct, ReasoningBank, and ExpeL, plus benchmark entries including Terminal-Bench, Terminal-Bench 2.1 and 4.0, and GDPval. The segment is a reference list with no main-text argument of its own. See [[wiki/07-references-and-related-work|References and Related Work]].

### Q11. How does the appendix position SIM against prior work on improving harnesses, transfer, and memory?

> [!tip]- Answer
> Harness RSI optimizes prompts, tools, control flow, memory, and context around a fixed policy, with transfer studied by AHE, Meta-Harness, PluginRSI, ModularRSI, RRSI, and Harmony Harness. SIM differs by giving proposer and selector a record organized by harness problem that links selected modifications to rationale, predicted and observed outcomes, and evaluation context, carried across transitions and extended during target RSI. Fair continuation is judged with held-out evaluation, matched budgets, before-and-after scores, and source retention in one coding transition. See [[wiki/08-discussion-and-conclusion|Appendix A Extended Related Work and Appendix B Start — Guide, Harness Improvement, Transfer, and Memory]].

### Q12. Which benchmarks, splits, and scoring rules define the four CRSI settings?

> [!tip]- Answer
> The four pairs are coding TB2.1 to TB4, text classification from 3 source to 8 target datasets, workspace Harvey LAB to JobBench plus GDPval plus APEX-Agents, and EngDesign to Frontier-Eng. Every inventory is split uniformly at random into approximately equal evolve and held-out halves, and only evolve scores and trajectories may guide proposals, selection, SIM updates, and stopping. Scoring uses five rollouts per task on both splits, with coding pass@1, pooled text accuracy, rescaled workspace means, and verifier or medal engineering scores. See [[wiki/09-appendix-experimental-settings|Appendix: Experimental Settings (Benchmarks, Splits, and Scoring Protocols)]].

### Q13. How are workspace and engineering scores aggregated and what budget and reporting rules apply?

> [!tip]- Answer
> The workspace score is the equal-weight mean of JobBench, GDPval, and APEX-Agents after each benchmark's own scoring, while engineering uses binary verifier pass for EngDesign and frozen-threshold medal scores for Frontier-Eng with no LLM judge. Every RSI run uses N = 10 rounds with k = 5 candidates plus five rollouts per task per split, with a coding round costing about 4 hours, and each round retains one harness without a running maximum. Main conditions use one complete run each while the paired coding study uses ten repeated source runs with paired-t and signed-rank analysis. See [[wiki/10-appendix-evaluation-aggregation|Appendix: Evaluation Aggregation and Experimental Setup (C–C.6)]].

### Q14. How is SIM stored and what guidance do the proposer and selector follow?

> [!tip]- Answer
> Each run stores SIM in one JSON file with next_id, carried_from, aliases for merged entries, and a problems list whose attempts record round, sample, acceptance, prediction, fix, miss, and pass totals. Entry matching is decided by the proposer itself with no separate similarity model, saved in the round's manifest before evaluation and merged only on identical root-cause text. The eight guidance rules include treating entries as flexible prior experience, checking domain and model provenance, reusing rationales across changes, and weighting task-specific evidence less when both benchmark and model change. See [[wiki/11-appendix-shared-harness-across-models|Shared Harness Across Models and SIM Implementation Details]].

### Q15. What do Tables 5–7 and Figure 8 show about ablations, source retention, and the harness agent?

> [!tip]- Answer
> Tables 5 and 6 report held-out Before/After scores in which Full SIM finishes highest in every row, such as coding AHE 18.18 to 24.85 cross-dataset and workspace 68.41 to 84.75 cross-model. Figure 8 tracks held-out source TB2.1 during target RSI from 90.22, with Full SIM ending at 88.89 versus 87.56 for Harness Transfer. Replacing the Gemini proposer/selector with Opus during source RSI raises After scores, by 1.06 held-out points on AHE but only 0.05 on Terminus-2. See [[wiki/12-appendix-ablation-conditions|Appendix: Ablation Conditions (Cold Start, Harness Transfer, Problem-Only Memory)]].

### Q16. What do the F.1 source-harness repairs and the F.2 git-server case demonstrate?

> [!tip]- Answer
> The adaptive-rejection-sampler fix splits long shell input into chunks of at most 2,048 characters, raising successful rollouts from 1 to 5 of 5, while the gpt2-codegolf fix adds a recovery path for unescaped quotes in tool-call JSON with no reported success rate. The git-server source task requires composing a bare repo, hook, user account, and HTTP service, and the failing rollout declared completion after local success without creating the user account. Source RSI answers with a cross-turn execution-gating interlock built over three accepted rounds and grown to 275 lines. See [[wiki/13-appendix-memory-update-rules|Harness Repairs Without Benchmark Change and Completion-Control Adaptation]].

### Q17. Why did the inherited P5 execution gate fail on the photonic-waveguide-routing target, and how did target RSI respond?

> [!tip]- Answer
> The source P5 interlock blocks completion when commands did not run or errors appeared, but on the routing task the agent produced a feasible yet unoptimized routing that passed check_routing.py with no rejection condition firing. Target RSI therefore opened a separate P8 entry for feasible-but-suboptimal completion, expanding the component from 275 to 437 lines with a feasibility-not-optimality detector and checklist clause. The final harness keeps the four source rejection paths while warning about suboptimality, with P5 realizing 4 of 6 predictions and P8 realizing 0 of 4. See [[wiki/14-appendix-workspace-engineering-details|Inherited Execution Gate (P5) vs Feasible-but-Suboptimal Completion (P8)]].

### Q18. How does SIM-guided continuation differ from continuation without SIM on the same inherited gate?

> [!tip]- Answer
> With SIM the proposer reads the P5 diagnosis of premature completion without execution verification, keeps the gate, and adds target checks such as feasible-versus-optimal comparison, specification audits, and lifecycle-state checks. Without SIM the same gate is edited four times including two deadlock repairs, and its round-3 rationale misattributes the inherited gate to round 1. Rounds 5 and 6 extend P3 under one diagnosis while the round-4 P8 block is later changed, and Table 8 maps which mechanisms transfer directly, with adaptation, or remain setting-dependent. See [[wiki/15-appendix-memory-preservation|Memory preserves history as harness state]].

### Q19. What does SIM entry P3 show about accumulating evidence under one diagnosis?

> [!tip]- Answer
> The source TB2.1 round-4 attempt adds system-prompt verification guidelines and fixes 1 of 4 predicted tasks, with three unresolved. Target RSI appends a round-5 schema-deliverables and test-audit extension fixing 0 of 2 and a round-6 defensive-contract detector fixing 1 of 2, all retained under the same root-cause hypothesis with full provenance. Core execution handling carries over to TB4 while paste-buffer and completion checks are recalibrated, parser repairs stay model-specific, and text-classification retrieval survives with re-tuned constants. See [[wiki/16-appendix-sim-record-schema|SIM Record Schema: Stage, Selected Modification, Recorded Outcome, Source (Entry P3)]].

### Q20. Evaluation: A team adopting SIM for a new agent stack asks whether to invest in full SIM records or just log root-cause diagnoses — what should you recommend?

> [!tip]- Answer
> Recommend full SIM records because root-causes-only memory has mixed effects, ranging 1.82 points below to 2.40 above harness-only continuation, while Full SIM finishes highest in all ten cross-dataset and cross-model settings. Cases show why: SIM preserves rationale and outcomes so target RSI can keep and extend inherited gates and accumulate evidence under one diagnosis, whereas without it runs re-edit the same gate and misattribute inherited work. First verify they can afford the record-keeping and matched-budget evaluation, and that their harness interfaces stay compatible across the planned benchmark or model transition. See [[wiki/17-appendix-tool-credits|Appendix: Engineering Design Transfer and Four Roles of SIM]].
