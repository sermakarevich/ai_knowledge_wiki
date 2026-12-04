[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Policy Synthesis Method: Autonomous Coding Agent That Reads the World Model
**In one sentence:** An autonomous LLM coding agent reads the environment source code to write and iteratively refine an executable control program, using live environment runs in the online setting or a fixed dataset in the offline setting, and is evaluated with held-out seeds under matched experience budgets against RL baselines.
## Key points
- The agent (such as Codex or Claude Code) reads the environment source code CE to learn how actions change states and how transitions affect rewards, then writes decision rules as an executable program c implementing policy πc, with no human help.
- Synthesis is iterative, not one-shot: starting from c(0) it produces a sequence {c(k)}, and the best-scoring version seen during development becomes the final policy c*.
- In the online setting the agent runs a candidate policy to collect trajectories, finds where it decides badly from states and rewards, and rewrites the code; every such run counts toward the development interaction cost.
- In the offline setting the agent uses only the fixed dataset Doff, optionally with statistical ML tools such as decision trees or regression models, and judges candidates by agreement with high-return actions and disagreement with low-return actions, which does not directly prove expected return.
- Development feedback and final scoring are kept separate: selected programs are tested on held-out random seeds with the same protocol as RL baselines, those scores are hidden from the agent, and scoring runs are excluded from the development budget; at test time programs use only the normal observation-action interface with no extra LLM calls.
- Interaction efficiency is counted as cumulative environment transitions used during online development (or the size of Doff offline), and the source-code benefit is isolated by comparing the same agent with and without code access under similar budgets.
- Experiments use Codex powered by gpt-6-astra (called PS-RWM) with 3 independent runs per configuration, online budgets of ~2 million steps for QMIX/MBVD on SMAC and 10 million steps for other online baselines (SeqWM on Spread with 5 agents compared at 8 million), and offline checks of 100 episodes on D4RL plus BabyAI budgets of 0, 64, and 256 episodes.
---
## Autonomous coding agent
**Covers:** Method — autonomous LLM-based coding agent and program representation

> "We consider an autonomous LLM-based coding agent, such as Codex or Claude Code, that independently manages the entire policy development process."

- Given environment source code CE, the agent explores the implementation to understand mechanisms governing behavior, in particular how actions influence future states and how transitions affect rewards.
- From that understanding it derives decision rules aimed at maximizing long-term returns.
- Rules are translated into an executable program c that implements the control policy πc.
- The whole process, including later policy refinement, runs without human intervention.

## Iterative refinement and final selection
**Covers:** Method — from c(0) to c* via feedback

> "Policy synthesis is NOT necessarily completed in a single attempt."

- Starts from an initial program c(0) and iteratively revises decision logic based on available feedback.
- This produces candidate programs {c(k)}.
- The candidate with the best assessed performance during development is selected as the final policy c*.

## Online refinement
**Covers:** Method — online setting

- The agent executes a candidate policy to collect interaction trajectories.
- By examining resulting states and rewards, it finds situations where the current policy decides poorly.
- Those observations guide code changes for progressive improvement.
- Each execution contributes to the interaction cost, which is explicitly counted in evaluation.

## Offline refinement
**Covers:** Method — offline setting with fixed dataset Doff

- The agent relies on fixed dataset Doff of previously collected trajectories, with no new environment interaction.
- It can also build policies with statistical ML methods, "such as decision trees [56] or regression models [57]".
- To judge a candidate, it compares predicted actions with dataset actions: agreement with high-return trajectories may reveal useful patterns, while disagreement with low-return trajectories may highlight alternatives.
- Such comparisons are diagnostic only: "they do not directly establish the expected return of the generated policy."

## Separation of development and evaluation
**Covers:** Method — independent evaluation protocol

- Selected intermediate versions c(k) and final c* are evaluated with the same protocol as RL baselines, using held-out random seeds.
- Evaluation results are withheld from the coding agent and do not influence later revisions.
- Those evaluation interactions are excluded from the development interaction budget.
- During evaluation each program uses the prescribed observation-action interface with no further LLM inference or policy updates.

## 3.3 Evaluation Protocol
**Covers:** Section 3.3 — performance and interaction efficiency

- Two views: policy performance and interaction efficiency.
- Policy performance uses each benchmark's standard metrics, "such as episode return or task success rate"; at checkpoints c(k) is tested on held-out seeds with the same protocol as RL baselines to track quality over time.
- Online interaction efficiency is the cumulative number of environment transitions used during development, including all feedback visible to the agent; independent evaluation runs are excluded.
- Offline experience budget is the size of Doff, with no extra interaction; synthesized policies are compared with RL baselines under matched budgets to see how much experience is needed for similar performance.
- Beyond totals, the authors inspect decision logic in generated programs, compare synthesis with and without source-code access (same agent, similar budgets, only code availability differs), and run extra specialized-scenario analyses.

## 4.1 Experimental Setup — benchmarks
**Covers:** Section 4.1 — benchmarks and Table 1

- Online: SMAC and MPE for multi-agent coordination; MiniGrid and Box2D for single-agent decision-making and control.
- Offline: D4RL for fixed-dataset control; BabyAI for instruction-following under different demonstration budgets.
- Table 1 (from chunk) summarizes configurations:

| Setting | Benchmark | Action | Task | Metric |
|---|---|---|---|---|
| Online | SMAC | Discrete | Multi-agent combat | Win (%) |
| Online | MPE | Continuous | Multi-agent coordination | Return |
| Online | MiniGrid | Discrete | Single-agent navigation | Success (%) |
| Online | Box2D | Continuous | Single-agent control | Return |
| Offline | D4RL | Continuous | Offline control | Return |
| Offline | BabyAI | Discrete | Instruction following | Success (%) |

## 4.1 Policy Synthesis Setup and baselines
**Covers:** Section 4.1 — PS-RWM setup, baselines, budgets

- "All policy synthesis experiments employ Codex powered by gpt-6-astra with max reasoning effort" and the method is called PS-RWM.
- Each configuration uses three independent runs with different seeds, online and offline; the agent examines the implementation, builds executable policies, and refines them with development feedback.
- At execution and independent evaluation, policies get the SAME observations as RL baselines with no privileged info; in multi-agent settings each agent acts from its own observation, and on SMAC each agent also gets its legal-action mask and previous action, matching baselines.
- Online baselines: model-free QMIX (SMAC), MAPPO (MPE), DQN (MiniGrid), PPO (Box2D); model-based MBVD (SMAC), SeqWM (MPE), DreamerV3 (MiniGrid and Box2D).
- Budgets: QMIX and MBVD about 2 million environment steps; remaining online baselines 10-million-step budget, with SeqWM on Spread (5 agents) compared using the first 8 million steps.
- Offline baselines: CQL, IQL, BEAR, TD3+BC; plus Behavior Cloning (BC) and Decision Transformer (DT) for imitation and sequence modeling; core baseline details and schedules are in Appendix A.1.2.

## 4.1 Evaluation settings and policy selection
**Covers:** Section 4.1 — selection criterion and offline evaluation

- Online final PS-RWM policy: highest score in a complete 100-episode development validation within the first 1,600 attempted episodes, covering preliminary tests, failed attempts, and validation episodes.
- Offline: construction uses previously collected data WITHOUT additional environment interaction.
- On D4RL, three policies are built per task and each evaluated over 100 episodes with normalized scores.
- On BabyAI, demonstration budgets of 0, 64, and 256 episodes are used with no extra interaction; policies are tested on 100 held-out random seeds with success rate.
- Independent evaluation feedback stays hidden from the agent throughout offline development; results are reported as mean and standard deviation across runs where applicable.
- The chunk ends at the heading "4.2 Overall Policy Performance" with no results included here.
