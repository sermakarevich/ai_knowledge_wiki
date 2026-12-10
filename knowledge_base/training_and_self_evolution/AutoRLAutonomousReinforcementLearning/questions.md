---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: AutoRL: A Multi-Agent System towards Autonomous Reinforcement Learning
### Q1. What is AutoRL's process-level supervision idea, and how does it differ from research organized across successive complete experiments?
> [!tip]- Answer
> AutoRL monitors the evolving training state and revises an ongoing RL run instead of waiting for one experiment to finish before designing the next. This follows a human RL researcher's workflow of inspecting rollouts, repairing graders, or resuming from checkpoints mid-run. It is framed as a step toward recursive self-improvement, where AI systems run the full training pipeline. See [[wiki/01-overview-motivation|Overview and Motivation]].
### Q2. How does AutoRL formalize each research decision, and through which two update paths does the Orchestrator apply an approved change?
> [!tip]- Answer
> Each decision is formalized as `a_k = F(E_k, H_k)`, a function of current evidence and history. Approved changes go through HOT online updates that keep parameters and runtime state, or COLD resumption from a compatible checkpoint with the modified configuration. COLD resumption also repairs and recovers failed runs. See [[wiki/02-framework-task-loop|Framework and Task-Monitoring Loop]].
### Q3. What signals do the four Perceptors watch, and what starts a Proposer deliberation?
> [!tip]- Answer
> The Train, Rollout, Eval, and Efficiency Perceptors cover gradients and numerical stability, training rewards and sample quality, performance and failure modes under the fixed protocol, and throughput plus runtime failures. Their anomaly or stalled-progress signals trigger deliberation by the three Proposers. Ordinary observation cycles without a signal leave training to continue. See [[wiki/03-roles-shared-memory|Roles and Shared Memory]].
### Q4. What were the four experimental settings, supervisory backbones, and fixed evaluation protocols?
> [!tip]- Answer
> Qwen3-1.7B and Qwen3-4B trained on 17,390 DAPO-Math-17K problems, plus LongCat-Flash-Lite on 9,340 private math problems and 700+ repository-level coding tasks. Supervision came from gpt-6.1-sol for Qwen and glm-5.2 for LongCat, with native Codex as the general-agent baseline. Qwen used temperature 0.6 with thinking off and LongCat 1.0, sampling four times per item with fixed protocols while AutoRL adapted recipes. See [[wiki/04-experiment-settings-results|Experiment Settings and Main Results]].
### Q5. How did AutoRL change a degrading flawed recipe into a 17-point advantage, and how did it break the later Qwen3-4B plateau?
> [!tip]- Answer
> From 65.53%, AutoRL reached 73.16% at step 64 while static GRPO fell to 56.05%, using four grader repairs plus KL coefficients of 0.001 at step 22 and 0.01 at step 27. In the plateau study it reached 41.58% at step 180, beating its 29.74% plateau max by staging signal fixes then entropy increases from 0.001 to 0.004 with an anti-loop penalty. All repairs applied inside the running experiment without restarting. See [[wiki/05-recipe-repair|Effectiveness of Recipe Repair]].
### Q6. How did AutoRL sustain the 79-step coding-agent run through 11 crashes, and what was the performance result?
> [!tip]- Answer
> The run hit seven NaN failures, one dtype mismatch, and three worker or communication failures, resuming from a valid checkpoint after each, sometimes reusing checkpoint 22. Stability fixes tightened log-ratio clipping to [−5, 3], capped probability-ratio spikes, cut learning rates to 2 × 10−6, and adjusted MoE precision. Pass@1 rose from 52.29% to a 65.13% peak at step 55 and 63.20% at the end. See [[wiki/06-long-run-failure-recovery|Long-Run Failure Recovery]].
### Q7. Why did GPT-backed AutoRL beat GLM-backed AutoRL and the general agent at a matched 273-step budget, and what structural limit did Table 3 reveal?
> [!tip]- Answer
> GPT AutoRL peaked at 41.58% versus 32.89% for GLM and 32.11% for the restart-based general agent, because the supervising LLM shapes research ideas and 17 of 20 GPT interventions were HOT updates preserving state. But all 20 adopted plans refined the existing recipe (10 grading/data, 9 tuning, 1 reward tweak) with zero learning-rule redesigns adopted. AutoRL is effective for tuning, repair, and local reward work, not fundamental method invention. See [[wiki/07-comparison-general-agent|Comparison vs General Agent]].
### Q8. Which prior-system patterns does AutoRL reuse, and what is its distinctive twist on them?
> [!tip]- Answer
> Like AI Scientist-v2, RSI-Master, ImproveAnyTask, and AutoLLM-Research, AutoRL uses iterative workflows with independent review and low-cost validation before expensive tests. Its twist is applying evidence review plus CPU-only checks inside an ongoing RL run, with Proposers testing logic before the Orchestrator applies and verifies a change. Perceptors then trigger renewed deliberation if problems recur. See [[wiki/08-related-work|Autonomous Research Systems and Related Work]].
### Q9. What reproducibility details does the references tail plus Appendix A.1 opening fix for the training data?
> [!tip]- Answer
> Both Qwen experiments use 17,390 DAPO-Math-17K examples after removing prompts longer than 1,024 tokens. LongCat reasoning uses 9,340 private problems centered on combinatorics and geometry, and coding-agent training uses 700+ repository-level tasks with executable tests. The tail also pins benchmark sources such as AIME 2024–2025, HMMT February 2025, BeyondAIME, MMLU-Pro, GPQA, and LiveCodeBench. See [[wiki/09-references|References and Appendix Opening]].
### Q10. What were the starting recipes and compute layouts before any autonomous intervention?
> [!tip]- Answer
> Qwen and LongCat reasoning start at learning rate 10−6 and the coding agent at 5 × 10−6, all with initial KL coefficient 0 and one optimization epoch per batch. Token budgets differ sharply at 8,192, 131,072, and 261,120 tokens with up to 400 turns for the coding agent. Compute spans 8 time-shared H800 GPUs per Qwen run, 64 GPUs for LongCat reasoning, and 224 GPUs over 28 nodes for the coding agent. See [[wiki/10-appendix-configurations|Initial Training Configurations]].
### Q11. How does a deliberation round produce a recommendation, and what do the discussion 43 and 31 cases illustrate?
> [!tip]- Answer
> Proposers diagnose frozen evidence independently over at most five rounds, then critique, merge, and Borda-vote at most two finalists into a 3:0 or 2:1 recommendation with dissent recorded. CPU workspaces replay candidate logic with PASS/FAIL/INCONCLUSIVE records before Orchestrator approval. Discussion 43 fixed a reward hook that dropped the repetition penalty, and discussion 31 merged entropy and clipping changes while discussion 1's entropy bid was rightly rejected. See [[wiki/11-appendix-deliberation-validation|Deliberation and Low-Cost Validation]].
### Q12. How did proposal breadth and the staged intervention sequences differ between AutoRL and the general agent?
> [!tip]- Answer
> AutoRL made 131 initial proposals across 8 categories, led by answer parsing (54) and reference repair (36), versus 21 across 5 for the general agent. Its 20 applied plans reverted only 20% versus 50% for the general agent, reaching 273 distinct steps with 0 rewinds against 151 with 44.7% repeats. LongCat and Qwen runs staged grader, KL, and entropy fixes while the coding task pool shrank from 700+ to a final 271 executed tasks. See [[wiki/12-appendix-proposal-stats|Proposal Categories and Interventions]].
### Q13. A team wants an agent that invents fundamentally new RL training methods; should they deploy AutoRL for that goal, and what should they use it for instead?
> [!tip]- Answer
> No, they should not choose AutoRL for novel method invention, since all 20 adopted Qwen3-4B plans refined the existing recipe and all 3 learning-rule redesign attempts failed to reach deployment. They should instead deploy it for unattended supervision goals it proved: grader and data repair, hyperparameter tuning, plateau escape, and crash recovery across long runs. Future RSI work must solve expensive validation of genuinely new methods first. See [[wiki/07-comparison-general-agent|Comparison vs General Agent]].
