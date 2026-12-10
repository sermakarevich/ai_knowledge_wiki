> [[index|Wiki]] | [[summary|Summary]]
# AutoRL: A Multi-Agent System towards Autonomous Reinforcement Learning — Digest

## 1. [[wiki/01-overview-motivation|Overview and Motivation: AutoRL towards Autonomous RL]]
**In one sentence:** AutoRL is a multi-agent system that automates RL training by monitoring the evolving training state and integrating process-level supervision and research into an ongoing run, as a step toward recursive self-improvement.
## Key points
- AutoRL targets recursive self-improvement (RSI): AI systems undertaking the full training pipeline for iterative improvement, with RL as an essential but hard-to-automate stage.
- Unlike systems that organize research across successive complete experiments, AutoRL supervises and revises an ongoing RL run, following a human RL researcher's workflow.
- AutoRL has three RL-specific agentic roles: Perceptors track dynamics/rollouts/evaluation/efficiency and trigger deliberation; three complementary Proposers diagnose and refine interventions; the Orchestrator approves and applies changes.
- Changes are applied through online hot updates or checkpoint-based resumption.
- On Qwen3-4B, AutoRL outperforms static RL recipes and a general agent across nine benchmarks.
- In a coding-agent experiment, automated supervision sustained 14.7 days of training with 11 runtime failure fixes, raising pass@1 by 12.84% on SWE-related tasks.
- The chunk names three practical challenges for process-level autonomous RL: timely intervention, monitoring vs. research at different rhythms, and expensive validation of hypotheses.

## 2. [[wiki/02-framework-task-loop|AutoRL Framework and Task–Monitoring Loop]]
**In one sentence:** AutoRL splits an expert RL researcher's job into four monitoring Perceptors, three deliberating Proposers (Tuner, Innovator, Reviewer), and an Orchestrator that applies approved changes via HOT online updates or COLD checkpoint resumption, formalized as research decisions `a_k = F(E_k, H_k)`, and this loop yields stronger Qwen3-4B models across nine benchmarks plus recovery from 11 failures in a 14.7-day run while remaining limited to local recipe refinements rather than fundamental breakthroughs.
## Key points
- Four Perceptors maintain complementary views of the running experiment from generated trajectories and evaluation results while tracking execution health, and their anomaly or stalled-progress signals start research by three Proposers.
- Each Proposer first develops an independent diagnosis before reviewing others' proposals: the Tuner adjusts the current recipe, the Innovator investigates alternative mechanisms, and the Reviewer checks implementation correctness and challenges unsupported assumptions.
- Proposers challenge one another's causal explanations with training records and code evidence, run CPU-only checks to resolve concrete uncertainties, then revise, merge, or withdraw candidates before selecting a recommendation.
- The Orchestrator reviews the recommendation against the current state and applies it through a HOT online update when supported, otherwise coordinates a COLD resumption from a compatible checkpoint, which also repairs and recovers failed runs; confirming runtime activation establishes which recipe governs subsequent observations.
- The task loop couples RL training (rollout generation, reward computation, policy updates, periodic evaluation and checkpointing) with alongside supervision, where intervention records inform later perception and deliberation and Perceptors keep observing after each change.
- On Qwen3-4B, AutoRL beats static RL recipes and the native general agent across all nine benchmarks (math through general knowledge and coding); in the coding-agent run, SWE-related pass@1 rises from 52.29% to 65.13% over 14.7 days with continued training after 11 runtime failures via checkpoint-based recovery.
- Compared with the general agent, AutoRL investigates more broadly, reverts fewer interventions, and preserves more training progress when applying or withdrawing a modification so later research builds on accumulated learning; in the GPT-driven Qwen3-4B run, 131 initial candidates yield 20 deployed plans, all refining the existing recipe, while 3 learning-rule redesign attempts never reach deployment.

## 3. [[wiki/03-roles-shared-memory|Roles and Shared Memory: Orchestrator, Perceptors, Proposers]]
**In one sentence:** The Orchestrator manages launch, stopping, resumption and rollback and coordinates approved interventions, while four Perceptors supply continuous diagnosis and three Proposers develop ranked candidates through evidence-based deliberation, all linked by persistent shared records.
## Key points
- The Orchestrator schedules observations and deliberation, evaluates recommendations against current training state, coordinates approved interventions, verifies their actual activation, and records intervention and recovery history.
- Four Perceptors examine complementary signals: Train (gradients, losses, numerical stability), Rollout (training rewards, sample quality, generated behavior), Eval (performance and failure modes under the fixed evaluation protocol), and Efficiency (progress, throughput, runtime failures).
- Three Proposers independently examine the same evidence: the Tuner develops local adjustments to existing mechanisms, the Innovator explores alternative mechanisms within the task, and the Reviewer traces implementation defects and counterexamples.
- A synchronous observation barrier gathers Perceptor reports and freezes their signals and initial evidence into a common discussion batch; an ordinary observation cycle without a signal leaves training to continue.
- Deliberation runs at most five rounds (proposal generation, critique, revision, ranking, voting), aggregates rankings with Borda scoring, advances at most two candidates, and publishes a 3:0 or 2:1 recommendation with dissenting views retained.
- Interventions take three forms — `ak ∈ NONE, HOT(δk), COLD(δk, bk)` — where HOT retains parameters and runtime state and COLD restores them from a compatible complete checkpoint `bk` with the modified configuration.
- Follow-up compares post-intervention evidence against a pre-intervention reference under the unchanged evaluation protocol; persistent failure or regression prompts rollback or renewed deliberation.

## 4. [[wiki/04-experiment-settings-results|Experiment Settings and Main Results]]
**In one sentence:** AutoRL's RL experiments on mathematical reasoning and agentic coding show that sustained automated supervision improves Qwen3-1.7B and Qwen3-4B across nine math, knowledge, and coding benchmarks, beating both static-recipe GRPO and a general Codex agent while transferring math-training gains to out-of-domain tasks.
## Key points
- Four settings are studied: Qwen3-1.7B and Qwen3-4B trained on DAPO-Math-17K (17,390 processed problems), and LongCat-Flash-Lite trained on private collections of 9,340 math problems plus 700+ repository-level software-engineering tasks, with coding-agent evaluation on SWE-related tasks.
- Supervisory backbones are gpt-6.1-sol for both Qwen experiments and glm-5.2 for both LongCat-Flash-Lite experiments; the general-agent baseline is native Codex with all built-in tools enabled, backed by the same gpt-6.1-sol as the Qwen AutoRL runs.
- Initial recipes: both Qwen models start from GRPO with learning rate 10^-6, 8 responses per prompt, up to 8,192 response tokens; LongCat reasoning uses the same learning rate and group size with a 131,072-token response limit; coding-agent training uses fully asynchronous updates, 16 trajectories per task, learning rate 5 x 10^-6, up to 400 turns within 262,144-token context; AutoRL adapts recipes while evaluation protocols stay fixed.
- Evaluation protocol is temperature 0.6 for Qwen (thinking mode disabled) and 1.0 for LongCat, sampling each question or task four times, reporting mean accuracy for reasoning/knowledge tasks and pass@1 for coding; for Qwen a training step is one rollout-and-training iteration and cumulative counts include steps repeated after checkpoint rollback.
- On Qwen3-4B AutoRL beats static-recipe GRPO on all nine benchmarks: AIME 2024 46.67% to 66.67% (+20.00%), AIME 2025 45.00% to 56.67% (+11.67%), HMMT 2025 20.00% to 31.67% (+11.67%), Beyond AIME 26.00% to 32.50% (+6.50%), IMO-AnswerBench 27.00% to 36.75% (+9.75%), plus MMLU-Pro +1.80% to 59.73%, GPQA-Diamond +2.52% to 47.22%, MBPP +1.70% to 65.25%, and LiveCodeBench v6 Hard +1.08% to 6.79%.
- On Qwen3-1.7B the same workflow is size-agnostic: AIME 2024 26.67% to 30.00% (+3.33%), AIME 2025 21.67% to 30.00% (+8.33%), Beyond AIME 11.00% to 12.50%, IMO-AnswerBench 8.63% to 14.63% (+6.00%), HMMT 2025 flat at 18.33%, while leading the static recipe on all four knowledge/coding benchmarks including MBPP 10.95% to 40.05% (+29.10%), MMLU-Pro 34.05% to 44.88% (+10.83%), and GPQA-Diamond 22.60% to 34.34% (+11.74%).
- Against the Codex general agent, AutoRL wins all nine benchmarks at 4B (e.g. AIME 2024 50.00% to 66.67%, IMO-AnswerBench 16.06% to 36.75%, MMLU-Pro gap +22.00%, MBPP gap +33.45%) and leads on seven of nine at 1.7B, trailing only on AIME 2024 (31.67% vs 30.00%, -1.67%) and IMO-AnswerBench (15.00% vs 14.63%, -0.37%).
- The flawed-recipe setup trains LongCat-Flash-Lite on math reasoning with a simple grader and no KL regularization with up to 131,072-token responses, following steps 0-64 with evaluation every two steps (33 measurements) over ~115.5 hours, where six HOT updates (grader choice/multipart, splitting/multi-value, LaTeX/degree notation, KL 0.001, KL 0.01, whitespace/unit normalization) lift AutoRL to a 73.16% peak raw accuracy as the static run deteriorates.

## 5. [[wiki/05-recipe-repair|Effectiveness of Recipe Repair]]
**In one sentence:** AutoRL sustains training by repairing a flawed recipe online — fixing grader errors and adding KL regularization to turn a 17.11% deficit into a gain — and by breaking through a later performance plateau with staged reward and exploration interventions.
## Key points
- Starting from 65.53%, AutoRL reaches 73.16% at step 64 (+7.63%) while the static-recipe GRPO run drops to 56.05%, a gap of 17.11%.
- AutoRL first reaches its peak at step 58 and matches it at step 64, showing that an initially workable recipe can become unproductive as learning proceeds.
- Four of the six repair interventions target the training grader: option mapping and multipart-answer handling (step 3), reference splitting and multivalue matching (step 6), LaTeX parsing and degree notation (step 10), and whitespace and unit handling (step 38).
- KL regularization is introduced at coefficient 0.001 at step 22 and raised to 0.01 at step 27, constraining policy drift while grader repairs improve the reward signal.
- Repairs are applied inside the running experiment so model state is preserved, combining complementary grader-signal and policy-constraint fixes, attributed to distinct Proposer roles.
- In the Qwen3-4B plateau study, AutoRL reaches 41.58% at step 180, exceeding its plateau maximum of 29.74% by 11.84% and the best static-recipe result of 31.32% by 10.26%.
- The plateau advantage persists at the common endpoint step 190 (37.89% vs 30.26%), with first post-plateau gain at step 135 (32.89% vs 29.21% at step 130) after the step-129 entropy increase to 0.003.
- Plateau interventions proceed from signal diagnosis (step-101 answer-option binding fix, step-136 reference repairs, step-171 certificate binding fix) to exploration control (entropy 0.001 → 0.002 → 0.003 → 0.004 at steps 108/121/129/153, plus −0.02 anti-loop penalty at step 111).

## 6. [[wiki/06-long-run-failure-recovery|Long-Run Failure Recovery: Crash Fix and Resume in Coding-Agent Training]]
**In one sentence:** AutoRL sustains a 79-step LongCat-Flash-Lite coding-agent run through 11 crashes by resuming from valid checkpoints and revising numerical settings, lifting SWE-task pass@1 from 52.29% to a 65.13% peak at step 55.
## Key points
- The run hits 11 distinct failures — seven NaN failures, one dtype mismatch, and three worker or communication failures — and resumes from a valid checkpoint after each to reach step 79.
- Across 15 evaluations through step 75, pass@1 rises from 52.29% to a peak of 65.13% at step 55 and finishes at 63.20%, a final gain of 10.91% and a peak gain of 12.84% over the starting model.
- First stability repair tightens log-ratio clipping from [−13, 5] to [−5, 3], sets the probability-ratio spike limit to 5, lowers learning rate and minimum learning rate from 5 × 10−6 to 2 × 10−6, and enables FP32 accumulation in MoE components.
- Enabling FP32 residuals introduces a new dtype-mismatch failure, so AutoRL disables that option while retaining the reduced learning rate, MoE precision setting, and update constraints, then resumes from checkpoint 22.
- Checkpoint 22 is reused several times, explaining repeated step labels in Figure 5, and a later NaN failure near step 43 is likewise followed by resumption from a saved checkpoint.
- At a matched budget of 273 completed training steps on Qwen3-4B, AutoRL reaches 41.58% accuracy versus 32.11% for the general agent (Codex with gpt-6.1-sol backend), a +9.47% gap, peaking at step 180 versus step 100.
- AutoRL generates 131 initial candidates across eight categories versus 21 proposals across five categories, applies 20 and reverts 4 (20% reverted) versus 6 applied and 3 reverted (50% reverted).
- The general agent uses 4 checkpoint rewinds, reaching 151 distinct step indices with 122 repeated steps (44.7%), while AutoRL reaches 273 distinct indices with 0 rewinds, reverting 4 changes via online HOT control.

## 7. [[wiki/07-comparison-general-agent|Comparison vs General Agent: LLM Backbones, Online Updates, and Research Scope]]
**In one sentence:** On the same Qwen3-4B task within 273 cumulative steps, GPT-backed AutoRL (41.58% peak / 39.37% late mean, 273 distinct steps, 17/20 HOT updates) beats both GLM-backed AutoRL (32.89% / 30.68%, 193 steps, 8/9 HOT) and the restart-based general agent (32.11% / 29.16%, 151 steps, 8/8 restarts), because the supervising LLM determines research ideas while online updates preserve progress — yet Table 3 shows adopted gains come only from tuning, grading/data repair, and one reward tweak, with zero learning-rule redesigns adopted.
## Key points
- GPT AutoRL peaks at 41.58% vs 32.89% for GLM AutoRL (gap 8.69%), and both exceed the GPT general agent's 32.11%; late-run means are 39.37% (GPT), 30.68% (GLM), 29.16% (general agent).
- Research focus differs by backbone: GPT investigates parsing, reward verification, and reference correctness, while GLM concentrates on optimization and reward shaping.
- 17 of GPT AutoRL's 20 interventions and 8 of GLM AutoRL's 9 are HOT updates; the general agent implements all 8 changes via training restarts.
- Shared entropy-regularization example: GPT applies 8 entropy changes online and GLM 6 online, while the general agent implements its 3 via restarts, retaining model and optimizer state only in AutoRL.
- Within 273 cumulative steps, distinct step indices reached are 273 (GPT AutoRL), 193 (GLM AutoRL), 151 (general agent); GLM thus spends 42 fewer steps revisiting earlier indices.
- Of 131 first-round candidates in the GPT Qwen3-4B run, 110 (84.0%) are grading/data refinement; adopted plans are 10 grading/data + 9 parameter tuning + 1 reward extension, 0 learning-rule redesigns.
- Learning-rule proposals fail for concrete reasons: covariance-based selection is sensitive to sequence packing and inactive with constant advantages; positive-advantage / high-entropy reweighting loses to less-disruptive entropy adjustments over restarting for a new loss.

## 8. [[wiki/08-related-work|Autonomous Research Systems and Related Work]]
**In one sentence:** Autonomous research systems organize literature, hypotheses, implementation, and experimental feedback into iterative workflows with review and low-cost validation, and AutoRL applies this pattern with evidence review, CPU-only checks, and role-based multi-agent collaboration to supervise RL training.
## Key points
- Autonomous research systems organize literature, hypotheses, implementation, and experimental feedback into iterative workflows, with benchmarks assessing experimental design, execution, and iterative improvement across ML tasks.
- AI Scientist-v2 combines tree search with stage management for feasibility checks, tuning, and ablation studies.
- RSI-Master records experimental actions and evidence in a persistent experiment graph and organizes exploration through a research DAG of Workers and Reviewers, with Reviewers independently checking evidence.
- ImproveAnyTask checks execution using small samples of real data and short training runs before full post-training, while retaining validated strategies and scripts; AutoLLM-Research learns to select expensive configurations from low-fidelity experiments.
- AutoRL integrates evidence review and CPU-only checks into proposal deliberation: Proposers inspect claims and test candidate logic before the Orchestrator applies an approved change and verifies its activation, with Perceptors triggering renewed deliberation when problems arise.
- Multi-agent frameworks organize tool use and collaboration through roles, conversation protocols, and standard operating procedures; memory systems support experience reuse through structured notes, linked retrieval, and incremental consolidation.
- For collective research, Agora stores findings, hypotheses, and verification records as an append-only DAG in Git for separate sessions to retrieve and build on, while AutoRL links local histories and shared records to concrete runs, steps, interventions, and parent checkpoints.
- AutoRL organizes proposal generation, cross-examination, revision, ranking, and voting around a frozen initial observation context, recording and sharing evidence and CPU checks; its conclusion reports recipe repair, gains after plateaus, and recovery from failures, including outperforming static recipes on Qwen3-4B across nine benchmarks.

## 9. [[wiki/09-references|References (tail) and Appendix opening]]
**In one sentence:** This chunk is the tail of the AutoRL reference list (pages 16–17) plus the opening of Appendix A.1, listing cited works and the first training-data reproducibility details.
## Key points
- The chunk opens mid-citation with Hong Liu, Jiaqi Zhang, Chao Wang, et al., "Scaling embeddings outperforms scaling experts in language models," arXiv:2601.21204 (2026).
- It cites Qiying Yu et al., "DAPO: An open-source LLM reinforcement learning system at scale," arXiv:2503.14476 (2025).
- Math evaluation sources listed include the MAA American Invitational Mathematics Examination (2024–2025, accessed November 8, 2026), the MathArena HMMT February 2025 dataset, and the ByteDance Seed BeyondAIME dataset (2025, accessed November 8, 2026).
- Language and code benchmarks cited include MMLU-Pro (arXiv:2406.01574, 2024), GPQA (arXiv:2311.12022, 2023), program synthesis with LLMs (arXiv:2108.07732, 2021), and LiveCodeBench (arXiv:2403.07974, 2024).
- Model and tooling references include OpenAI GPT-6.1 Sol model docs (2026a, accessed November 9, 2026), Z.ai GLM-5.2 docs (2026, accessed November 9, 2026), and OpenAI Codex CLI repository (2026b, accessed November 9, 2026).
- Autonomous-research and multi-agent related citations include Agent Laboratory (arXiv:2501.04227, 2025), R&D-Agent (arXiv:2505.14738, 2025b), AI-Researcher (arXiv:2505.18705, 2025a), MLGym (arXiv:2502.14499, 2025), AIRS-Bench (arXiv:2602.06855, 2026), AI Scientist-v2 (arXiv:2504.08066, 2025), ImproveAnyTask (arXiv:2610.06347, 2026), AutoLLMResearch (arXiv:2605.11518, 2026), AutoGen (arXiv:2308.08155, 2023), and MetaGPT (arXiv:2308.00352, 2023).
- Appendix A.1 ("Task Configurations and Reproducibility") states Table 4 lists detailed initial recipes and training-dataset sizes: both Qwen experiments use 17,390 DAPO-Math-17K examples after removing prompts longer than 1,024 tokens; 9,340 private LongCat-Flash-Lite mathematical reasoning problems (mainly combinatorics and geometry, plus number theory, analysis, probability); and a coding-agent training dataset of 700+ repository-level tasks with executable tests.

## 10. [[wiki/10-appendix-configurations|Appendix: Initial Training Configurations]]
**In one sentence:** The appendix's Table 4 fixes the starting RL recipes for Qwen3-1.7B/4B, LongCat reasoning, and the LongCat coding agent (batch sizes, token budgets, clipping, GPU layouts, and evaluation protocols) before any autonomous intervention.
## Key points
- Three recipes are specified: Qwen3-1.7B/4B (17,390 training items), LongCat reasoning (9,340), and LongCat coding agent (700+ tasks).
- Rollout/optimizer batches are 128 prompts × group 8 → 256 optimizer batch for Qwen and LongCat reasoning, and 96 tasks × group 16 → 384 optimizer batch for the coding agent, all with 1 optimization epoch per batch.
- Initial learning rates are 10−6 for Qwen and LongCat reasoning and 5 × 10−6 for the coding agent; policy-ratio clipping is [0.8, 1.2], [0.8, 1.28], and [0.8, 1.26] respectively, with initial KL coefficient 0 for all three.
- Token budgets differ sharply: generation/interaction budgets of 8,192 (Qwen), 131,072 (LongCat reasoning), and 261,120 (coding agent), with max interaction turns 1, 1, and 400.
- Qwen uses group-normalized advantages with a token-mean policy objective while LongCat recipes use the Dr. GRPO estimator; all use AdamW with gradient clipping at 1.0 (Qwen β1=0.9, β2=0.999, decay 0.1; LongCat β1=0.9, β2=0.95, decay 0.01).
- Reasoning monitoring uses 190 problems (30 each AIME 2024, AIME 2025, HMMT 2025, plus 100 Beyond AIME), sampled twice for 380 responses; coding-agent evaluation samples one trajectory per SWE task.
- Compute layouts are 8 time-shared H800 GPUs per Qwen run, 64 GPUs for LongCat reasoning (32 optimization / 16 train-gen / 16 eval-gen), and 224 GPUs over 28 nodes for the coding agent (64 / 128 / 32); Qwen evaluates every 10 steps (5 for the 4B AutoRL trajectory), LongCat reasoning every 2 steps, coding agent every 5 steps with per-step checkpoints.

## 11. [[wiki/11-appendix-deliberation-validation|A.3 Deliberation and Low-Cost Validation]]
**In one sentence:** AutoRL turns independent Proposer diagnoses into a joint recommendation through at most five discussion rounds with Borda voting, CPU check records, and Orchestrator approval, illustrated by a corrected reward-hook fallback and a merged entropy-plus-clipping change.
## Key points
- Each discussion has at most five rounds: Proposers first diagnose the same frozen evidence independently, then critique, combine, and revise or withdraw candidates, with combining requiring agreement from the candidate authors.
- In round 4, Borda scores select at most two finalists; round 5 produces a majority or unanimous recommendation and records dissent, though discussion can end early if all three Proposers explicitly select the same eligible candidate.
- Leaving the recipe unchanged is a valid recommendation, and every candidate must describe observed problem, mechanism, concrete modification, expected effects, implementation conditions, and rollback procedure.
- The Orchestrator approves, rejects, defers, or requests further evidence; an evidence request opens a targeted observation cycle that preserves the original discussion record while the next decision uses newly collected facts.
- Proposers test candidates in CPU workspaces with copies of required source files and authorized training inputs, recording candidate revision, inputs, command, tested behavior, and outputs, with PASS/FAIL/INCONCLUSIVE results and reasons for inapplicable checks.
- In discussion 43 of the GLM-driven Qwen3-4B run, a reward-hook revision removed the truncation penalty but accidentally bypassed the repetition penalty on helper-lookup failure; the fix calls the baseline grader first and undoes only the truncation penalty, taking effect at local training step 154.
- A four-fixture CPU replay from score 1.0 with mock repetition penalty 0.7 shows the revised hook returns 0.3 in both repetition cases versus 1.0 for the original fallback, while non-repetition cases return 1.0 under both hooks.
- Discussion 31 merges two compatible adjustments — Tuner entropy coefficient 0.001 and Innovator upper clipping 0.20 to 0.28 — into one plan effective at local step 141, while the Orchestrator rejects discussion 1's unanimous entropy recommendation because evaluation and early training signals are still improving.

## 12. [[wiki/12-appendix-proposal-stats|Appendix: Proposal Categories, Interventions, Failures, and Data Adaptation]]
**In one sentence:** AutoRL proposed far more changes than the general agent (131 vs 21 total, covering 8 vs 5 categories), mostly around answer parsing and reference repair, while its LongCat and Qwen runs used staged grader/KL/entropy interventions, recovered from 11 failures by checkpoint resumption plus targeted repairs, and reshaped the coding-agent task pool across epochs.
## Key points
- AutoRL made 131 initial proposals covering 8 categories versus 21 proposals covering 5 categories for the general agent, with counts including proposed changes that were not executed.
- The largest AutoRL proposal counts were answer parsing (54), reference repair (36), and reward verification (15), where the general agent had 0, 1, and 0 respectively.
- Optimization proposals favored AutoRL 12 to 7, reward shaping 5 to 0, and data and sampling 5 to 2, while systems favored the general agent 7 to 1 and gradient design 4 to 3.
- Six selected LongCat reasoning interventions repaired the training grader (steps 3, 6, 10, 38) and adjusted KL regularization (steps 22, 27), with the model continuing training through all six without restarting.
- Around the Qwen3-4B plateau, controls stayed unchanged through step 100, then answer-option binding was repaired (step 101), entropy was raised stepwise (steps 108–153), a looping penalty and reference repairs were applied, with the step-129 entropy change preceding the first above-plateau evaluation at step 135.
- The 352.5-hour LongCat coding-agent campaign had 11 failures (mostly NaN plus dtype mismatch, worker exit, and communication issues) recovered by checkpoint resumption with targeted repairs, with recovery latency spanning error timestamp to re-entry into the learning loop.
- The coding-agent task pool changed from 700+ tasks initially to 656 in epoch 2, 453 in epoch 3, 456 in epoch 4 (restoring 58 and removing 55), with a final executed selection of 271 tasks and no new training objective.

## The argument in five moves
1. Automating RL must move inside the run: AutoRL supervises the evolving training state with process-level research instead of waiting for complete experiments, to serve recursive self-improvement.
2. Division of labor makes this tractable: four Perceptors watch continuously, three Proposers debate evidence with CPU checks and Borda voting, and the Orchestrator applies HOT online or COLD checkpoint changes with verified activation.
3. The loop pays off empirically: Qwen3-4B beats static GRPO and the Codex general agent on all nine benchmarks with transfer from math to knowledge and coding, and the same workflow lifts Qwen3-1.7B.
4. Mechanism studies show how: online grader repairs plus KL restore a degrading recipe, staged reward and entropy steps break a long plateau, and checkpoint resumption with numerical fixes sustains a 14.7-day coding run through 11 failures while preserving progress.
5. Limits remain structural: broader search and online updates beat restarts, the supervising LLM shapes ideas, but all 20 adopted plans refine the existing recipe and learning-rule redesigns fail — effective for tuning, repair, and local reward work, not yet fundamental method invention.
