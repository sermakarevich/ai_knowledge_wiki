> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Do We Still Need Reinforcement Learning When We Can Read the World Model? — Intermediate

## The problem

Reinforcement learning has become the default way to learn sequential decisions, and it has produced strong results in single-agent
control, team coordination, and learning from recorded data. The price is interaction: online methods need extensive trial and error
before behavior becomes reliable, offline methods are limited by how much good data was collected, and even model-based methods, which
learn a world model that predicts what happens next, still use that model mainly to support planning or to generate simulated
experience for further training. When each real environment step is expensive, risky, or slow, that dependence on experience becomes
the bottleneck, and sparse rewards make it worse because the learner gets almost no signal about which of its many random tries was on
the right track.

The paper starts from a simple observation about where environment knowledge already lives. In simulators, software-defined systems,
and digital twins, the rules that govern transitions and rewards are written down as source code, so the dynamics do not have to be
inferred purely from samples. That code is a readable world model: it says exactly how an action changes the state and when reward is
produced. The catch is that knowing the rules is not the same as knowing how to act, because a perfect simulator alone does not tell
you which long-horizon strategy maximizes cumulative return. Traditional answers are planning by search at every step or optimization
by reinforcement learning, both of which bring back the computational or interaction cost.

The central question the authors pose is therefore whether access to a readable world model can make reinforcement learning unnecessary
for effective decision-making. Their hypothesis is that a large language model with strong code understanding, such as Codex, the
OpenAI coding agent, or Claude Code, the Anthropic coding agent, can bridge the gap directly by reading the implementation, reasoning
about how actions propagate into future states and rewards, and writing down explicit decision rules as an executable program.
Interaction is then re-roled from parameter learning to checking and refinement: run the program a few times, see where it decides
poorly, and fix the code. If that works, policies could be built with far less experience and remain inspectable as code rather than
opaque weight matrices.

## Main ideas

1. **Readable source code as an explicit world model.** Instead of learning dynamics from trajectories and then planning or rolling out simulations inside the learned model, the environment
implementation itself is treated as the model. The agent reads transition logic, reward conditions, geometry rules, and termination
conditions straight from the code, so knowledge that RL would have to rediscover by sampling is available up front. This reframes the
world model from a predictive simulator into a direct source of construction material for behavior, with sampled experience kept only
for validation and targeted fixes.

2. **Autonomous coding agent for executable policy synthesis (PS-RWM).** The method, called policy synthesis from readable world models (PS-RWM), hands the whole development loop to an autonomous LLM coding
agent, in the experiments Codex powered by gpt-6-astra, an OpenAI code model run at maximum reasoning effort. The agent explores the
codebase without human help, derives rules aimed at long-term return, translates them into an executable control program that
implements the policy, and then iterates from an initial version through a sequence of candidates to a selected final version. At
execution time the program uses only the same observation and action interface as RL baselines, with no further model calls and no
privileged information.

3. **Online and offline refinement without task-specific RL training.** In the online setting the agent runs a candidate, inspects resulting states and rewards to find situations where decisions were poor,
rewrites the code, and counts every such run in the interaction budget. In the offline setting it works only from a fixed dataset of
previously collected trajectories, optionally with standard statistical tools such as decision trees and regression models, and judges
candidates by agreement with high-return actions and disagreement with low-return ones. The authors are careful to note that this
offline agreement is only diagnostic and does not directly prove expected return, which keeps the claim honest about what static data
can show.

4. **Efficiency, interpretability, and ablation-centered evaluation.** The design isolates what source code contributes by comparing the same agent with and without code access under matched budgets, counts
interaction cost as cumulative development transitions online or dataset size offline, and keeps development feedback strictly separate
from held-out evaluation on unseen random seeds. Alongside win rates and returns, the paper inspects the generated logic itself on
coordination, use of dynamics, sparse rewards, partial observability with restricted views, and generalization to new map sizes and
team sizes, so the argument rests on mechanisms and not only on aggregate scores.

## How it works

Development begins with the agent reading the environment source code to understand how actions influence future states and how
transitions affect rewards, then writing an initial program that maps observations to actions. In multi-agent tasks each copy of the
program acts from its own local observation, and on SMAC, the StarCraft multi-agent combat benchmark, each agent also sees its legal-
action mask and previous action, exactly matching what baselines see. From there the loop is deliberately ordinary software
engineering: execute the candidate to collect trajectories, examine states and rewards to locate bad decisions, revise the decision
logic, and repeat. The candidate with the best assessed performance during development becomes the final policy, and that final policy
is then scored on held-out seeds whose results are hidden from the agent and excluded from the reported development budget.

The evaluation protocol is designed so the comparison with RL is fair and the numbers mean something. Online interaction efficiency is
the cumulative number of environment transitions used during development, including failed attempts and earlier versions, while offline
budget is simply the size of the fixed dataset. Targets are fixed per task: an 80 percent win rate on SMAC maps and 80 percent success
on MiniGrid, the grid-world navigation suite, and for MPE, the continuous multi-agent coordination suite, and Box2D, the continuous
single-agent control suite with LunarLander and BipedalWalker, the target is the lowest final-test mean return among three model-free
RL runs. Every configuration is run three times with different seeds, online baselines get about 2 million steps for QMIX, the multi-
agent value-factorization baseline, and MBVD, its model-based counterpart on SMAC, and a 10-million-step budget for most other online
baselines including MAPPO, the multi-agent policy-gradient baseline, DQN, the value-based baseline for MiniGrid, PPO, the policy-
gradient baseline for Box2D, DreamerV3, the latent imagination model-based baseline, and SeqWM, the sequence world-model baseline for
MPE. Offline, three policies are built per D4RL task, the standard fixed-dataset control benchmark, and each is evaluated over 100
episodes, while BabyAI, the grid instruction-following benchmark, is tested on 100 held-out seeds at demonstration budgets of 0, 64,
and 256 episodes.

Two concrete traces show what refinement looks like in practice. In BipedalWalker, the bipedal locomotion task, the initial policy
scored only 66.86 and fell with its torso hitting the ground, which the agent diagnosed as the torso moving ahead of the support foot
before the next step. The fix was to raise the support-knee target faster at lower speeds and switch legs earlier by lowering a speed
threshold from 0.29 to 0.22 in both the support-phase accumulation and the push-off switch condition, after which the walker alternated
support legs cleanly and reached the time limit with 265.07 points. In maze2d-umaze-v1, a point-mass navigation task, the same kind of
offline revision changed a cautious brake-and-wait turn into a combined brake-and-turn-left when the corridor allowed it, cutting steps
to goal from 167 to 99 and lifting return from 134 to 202 from the same recorded state with upward speed 2.70.

## Evidence & results

Across 16 online scenarios the synthesized programs outperformed the corresponding model-free baselines in 15 cases and were broadly
competitive with model-based baselines. On SMAC the method reached at least 99.3 percent mean win rates on three of four maps, with
QMIX and MBVD ahead only on 8m_vs_9m; on MPE it beat MAPPO on all four tasks and beat SeqWM on three, losing only on the Speaker-
Listener communication task; on MiniGrid it achieved 100 percent success on all four tasks in every independent run; and on Box2D it
beat PPO everywhere and beat DreamerV3 on both LunarLander variants while trailing DreamerV3 on the harder BipedalWalker tasks.
Offline, it took the highest average normalized scores on the D4RL Maze2D navigation, AntMaze navigation with a locomoting ant, and
Kitchen manipulation groups, with especially clear sweeps on every Maze2D and Kitchen task, while staying less competitive on MuJoCo
locomotion and Adroit dexterous manipulation where precise continuous control matters most. On BabyAI it averaged 99.28 percent success
with demonstrations and kept 100 percent across all six tasks even with zero demonstrations, slipping only slightly to 98.83 percent at
256 demonstrations.

The efficiency gaps are large and measured under the strict counting rules above. MiniGrid DoorKey needed only 1,789 steps versus
400,000 for DreamerV3, more than a 200-fold reduction, with similar stories on FourRooms at 3,651 versus 3,100,000 and Dynamic
Obstacles at 1,643 versus 533,333 for DQN and millions for DreamerV3, while the Memory task was solved in 1,221 steps where neither
baseline reached target at all. Multi-agent tasks show the same pattern on a smaller scale, for example Spread with three agents at
2,500 steps versus 2,900,000 for MAPPO and 166,667 for SeqWM. Even the closest control race favors synthesis: BipedalWalker reached
target after 529,773 steps versus 633,333 for PPO, and BipedalWalker Hardcore after 59,193 versus 666,667 for PPO and 566,667 for
DreamerV3. Offline data efficiency is similarly striking: from only 1 percent of the halfcheetah-medium dataset, 10 trajectories or
10,000 transitions, the agent built a Matern kernel ridge regression policy predicting actions from states that scored 41.03
normalized, essentially matching the 40.886 average of the demonstrations themselves without any new interaction or task-specific RL
training.

The programs also expose inspectable mechanisms rather than just good averages. On SMAC the synthesized teams averaged a 34.80 percent
allied death rate versus 84.45 percent for QMIX and produced zero-death episodes 20.08 percent of the time versus 3.42 percent, with
74.67 percent zero-death episodes on 3s_vs_5z against 13.67 percent for QMIX. Concretely, Stalkers kite by retreating when the nearest
visible Zealot closes within 2.8 map units, extended to 5.7 units just after attacking, while Zealots focus fire by independently
picking the same visible enemy Stalker by distance, health, and shields, which is why all five Zealots attack one target from steps 16
to 25 and then switch together. In maze2d-large the controller opposes current velocity in 99.87 percent of goal-region states where
the point mass drifts outward, versus only 28.64 percent in the dataset actions, which keeps it inside the rewarding region instead of
coasting out on momentum.

## How to apply it

The pattern fits best wherever environment code is accessible and trustworthy, such as programmable simulators, software-defined
networks or warehouses, and digital twins of physical processes. Start by giving a capable coding agent the implementation plus the
public observation and action interface, and ask for an initial executable policy with explicit handling of the core trade-offs you
already know matter: approach versus retreat in combat, exploration versus map inference in navigation, or braking versus turning under
momentum. Keep the RL discipline of separate development and evaluation budgets from the start: count every rollout used for debugging
toward your sample budget, validate on one set of seeds, and report final numbers on held-out seeds the agent never saw. That
separation is what makes the efficiency claim credible and stops the agent from overfitting to the evaluation seeds.

Use refinement deliberately rather than hoping the first draft is enough. For online work, run the candidate, look at states and
rewards around failures, and prompt the agent with those slices so fixes target real mistakes, as in the BipedalWalker knee-timing
change or the maze turn revision. For offline work, combine code reading with the data you have: let the agent fit simple statistical
models such as trees or kernel regression where dynamics are smooth, and use completion rules from the code to label ambiguous data,
the way Kitchen demonstrations with identical step-60 rewards were separated by which object, the bottom burner or the kettle, would
next reach its reference configuration. Treat the synthesized program as an inspectable starting point that RL can later polish when
fine continuous control is needed, and keep the explicit memory structures the paper found useful under partial observability, such as
relative maps from history, remembered object locations and past actions, and inference of unseen walls from doorway rules.

Expect the biggest wins where rewards are sparse, views are narrow, or data are thin. Because the agent reads the reward conditions
instead of waiting to stumble onto them, it keeps near-perfect landing success on LunarLander and unchanged SMAC and MiniGrid win rates
under sparse rewards where QMIX and DQN fail entirely and PPO drops sharply. Because it writes memory into code, it sustains strong
BabyAI performance across 7-by-7, 5-by-5, and 3-by-3 views with mainly longer episodes, for example GoToSeq staying at 100 percent
while mean length grows from about 60 to about 136 steps. And because one source-guided revision without new interaction can restore 98
to 100 percent MiniGrid success after an observation-size change or 100 percent on new maze layouts, budget for a cheap adaptation pass
before collecting fresh data when the task shifts.

## Limitations & open questions

Precise continuous control remains the clearest boundary. Even with full source access the method trails DreamerV3 on the harder
BipedalWalker variants, stays less competitive on MuJoCo and Adroit tasks that demand fine torque-level precision, and shows its
largest online advantage disappearing into a narrower race on BipedalWalker at 529,773 versus 633,333 steps. The agent can reason about
contact dynamics and thresholds, but turning that understanding into smooth high-frequency control is harder than writing a correct
doorway rule or focus-fire priority. Relatedly, the computational cost of the coding agent itself, running a frontier model at maximum
reasoning effort over multiple revisions, has to be weighed against saved environment steps, especially when simulation is cheap and
model inference is not.

Generalization works when the explicit assumptions in the code still hold and degrades when they break at larger scales. A single
interaction-free revision adapted a Dynamic Obstacles policy to new maze sizes and random layouts at 100 percent success and adapted an
SMAC team to a similarly scaled battle at 94.33 percent on 10m_vs_11m, which shows that readable rules can be retargeted without new
rollouts. But the same one-round SMAC revision managed only 13.67 percent on 5m_vs_6m and 0 percent on 27m_vs_30m where force ratios
and battle scale changed substantially, and changing observation formats can prevent direct execution entirely, as happened moving from
8m_vs_9m to larger battles. That task dependence means generated policies should be read as structured hypotheses with assumptions to
check, not as universal controllers.

Open questions center on how far the readable-model assumption stretches. Real deployments rarely offer complete and accurate source:
models may be partial, uncertain, or mismatched with reality, and the paper flags that such model-versus-reality gaps directly affect
reliability. Future work points toward handling incomplete world models, using interaction feedback more systematically to harden
behavior near contacts, under restricted visibility, and across larger task shifts, and clarifying when to stop revising code and hand
a strong synthesized initialization to RL for final polishing. Until those pieces mature, the practical takeaway is narrower but still
useful: when readable environment code exists, direct synthesis is a strong default that often removes the need for task-specific RL,
while RL remains the right tool for fine control, large distribution shifts, and settings where no trustworthy model can be read.
