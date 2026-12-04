# Do We Still Need Reinforcement Learning When We Can Read the World Model?
Source: https://arxiv.org/pdf/2611.34656
PDF: https://arxiv.org/pdf/2611.34656 (original source.pdf, ~3.2 MB, not copied: exceeds 2 MB limit)
Kind: pdf
Fetched: 2026-12-04T05:47:33.156940+00:00
Tool: pdftotext

                                                      D O W E S TILL N EED R EINFORCEMENT L EARNING
                                                         W HEN W E C AN R EAD THE W ORLD M ODEL ?


                                             Mingchao Zhang1,∗ Miduo Cui1,∗ Kangze He1,∗ Yuanjun Li1,∗ Dapeng Li3,4 Ce Zhang2 Chuanchen Luo1
                                                        Xue Yan5 Mingzhe Xing6 Zhumin Chen1 Hangyu Mao6 Bin Zhang2 Zhiwei Xu1,†
                                                            1                              2
                                                                Shandong University Institute of Automation, Chinese Academy of Sciences




arXiv:2611.34656v1 [cs.LG] 25 Nov 2026
                                                                                     3
                                                                                Li Auto Inc. 4 Tsinghua University
                                                  5
                                                    Nanyang Technological University 6 Institute of Microelectronics, Chinese Academy of Sciences
                                                                 ∗                             †
                                                                     Equal contribution.           Corresponding author: zhiwei_xu@sdu.edu.cn



                                                                                                     A BSTRACT
                                                  Reinforcement learning has achieved remarkable success in sequential decision-making, but learn-
                                                  ing effective policies often requires substantial interaction experience. Model-based reinforcement
                                                  learning alleviates this dependence by leveraging world models, which are typically used to support
                                                  planning or policy optimization. In this paper, we investigate an alternative paradigm in which
                                                  autonomous LLM-based coding agents directly synthesize control policies by reasoning over read-
                                                  able world models. By examining environment source code, these agents translate environmental
                                                  knowledge into executable decision rules and iteratively refine their policies using online feedback or
                                                  offline data, without task-specific RL training. Experiments across diverse decision-making bench-
                                                  marks show that synthesized policies match or outperform conventional RL methods while requiring
                                                  substantially less experience. Further analyses reveal interpretable decision rules and how they evolve
                                                  through feedback-driven refinement. Comparisons with policies generated without source code access
                                                  and experiments under challenging conditions further demonstrate the benefits of readable world
                                                  models. These findings suggest that direct policy synthesis can reduce reliance on trial and error,
                                                  challenging the necessity of task-specific RL training.
                                                                                                                        The great end of life is not knowledge, but action.
                                                                                                                                                 — Thomas Henry Huxley


                                         1    Introduction
                                         Reinforcement learning (RL) [1] has emerged as a
                                                                                                           Conventional RL                    Policy Synthesis from
                                         powerful framework for sequential decision-making.                                                  a Readable World Model
                                         It has demonstrated remarkable capabilities in single-
                                                                                                                     Action                           Action
                                         agent control [2] and multi-agent coordination [3, 4].                                                                   Policy
                                                                                                 RL Policy
                                         Offline RL has further extended its applicability by                                                                      Code

                                         enabling policy learning from previously collected                   Trial-and-Error
                                                                                                                                                 Environment
                                         experience [5]. Despite these advances, the effective-                                 Environment          Code
                                                                                                                               (World Model)
                                         ness of RL remains heavily dependent on interaction
                                         data. Online RL often requires extensive trial and       Policy          Trajectories                                    Coding
                                                                                                  Update            Rewards                        Feedback       Agent
                                         error to acquire sufficient experience. In contrast,
                                         offline RL avoids additional environment interaction Figure 1: Comparison of conventional RL and policy synthesis
                                         but remains constrained by the quality and coverage from readable world models.
                                         of existing data. To improve data efficiency, model-
                                         based RL [6] leverages world models [7] to predict how environments respond to actions. By supporting planning or
                                         generating simulated experience, these models can reduce the need for real environment interactions [8, 9]. However,
                                         prediction-based planning and policy optimization are not the only ways to exploit knowledge of the environment.
Do We Still Need Reinforcement Learning When We Can Read the World Model?


When the environment implementation is accessible, its source code provides an explicit description of the underlying
dynamics and reward mechanisms. Such knowledge opens up an alternative possibility: directly constructing executable
control policies from a readable world model, without task-specific RL training. This raises a fundamental question:
Can access to a readable world model make reinforcement learning unnecessary for effective decision-making?
Answering this question requires bridging the gap between understanding an environment and deriving an effective
control policy. Although a known world model can support planning, it does not directly specify how an agent should
act to maximize cumulative rewards. Traditional approaches typically address this problem through explicit planning
or task-specific optimization [10, 11]. Recent advances in large language models (LLMs) [12], particularly their
code understanding [13] and reasoning capabilities [14], offer a different possibility. By examining the environment
implementation, LLMs can reason about how actions influence future states. They can further use this knowledge to
identify effective decision rules and translate them into executable control policies. Unlike conventional RL methods,
this process does not necessarily require learning policy parameters through repeated interaction. Instead, environment
interactions can primarily serve to evaluate and refine the generated policies. This suggests a different paradigm for
sequential decision-making, in which control policies are directly synthesized from world models rather than acquired
through task-specific RL training.
To investigate this possibility, we study whether autonomous LLM-based coding agents, such as Codex (OpenAI) [15]
and Claude Code (Anthropic) [16], can synthesize effective control policies directly from environment source code.
In this setting, the agent is given access to the environment implementation, which serves as an explicit and readable
world model. By analyzing this implementation, the agent seeks to understand the underlying environment mechanisms
and derive suitable decision rules. These rules are then translated into executable programs that directly determine the
agent’s actions. The generated policies can be evaluated through environment interaction and iteratively refined based on
execution feedback, as shown in Figure 1. Importantly, this process does not require task-specific RL training, as policies
are constructed through code reasoning rather than conventional policy optimization. We conduct extensive experiments
across diverse sequential decision-making benchmarks to examine the effectiveness of this approach. Our evaluation
focuses on both the performance of the synthesized policies and the environment interactions required to obtain them.
Experimental results demonstrate that policies synthesized from readable world models achieve performance comparable
to or even surpassing that of established RL methods across diverse sequential decision-making tasks. More importantly,
they attain such performance with substantially fewer environment interactions than conventional RL training. In
some tasks, effective policies can be synthesized directly from readable world models without any trial and error.
In others, a small number of feedback-driven refinements can further improve policy performance. Beyond these
aggregate results, we further investigate how the synthesized policies make decisions by examining their underlying
code. This analysis provides insights into the structure and interpretability of the generated strategies, revealing how
environmental knowledge is translated into concrete decision rules. To understand the contribution of readable world
models, we further compare these strategies with code-based policies generated without access to environment source
code. This comparison allows us to assess how explicit environmental knowledge influences policy performance and
interaction efficiency. These analyses suggest that access to a readable world model can fundamentally change the role
of environment interaction. Rather than learning policies primarily from interaction experience, agents can construct
effective strategies by reasoning over explicit environmental knowledge. Subsequent refinement can be guided by
execution feedback in online settings or by existing datasets in offline settings. Taken together, these experimental results
and further analyses suggest that direct policy synthesis from readable world models offers a promising alternative to
task-specific RL training.


2     Related Work

2.1   World Models for Decision-Making

World models provide representations of environment dynamics that can support planning and control. When the
environment dynamics are known, optimal decision-making can be formulated through dynamic programming or
planning over Markov decision processes [17, 18]. Early model-based RL methods, such as Dyna [19], integrated
model learning with planning to improve policy learning from experience. AlphaZero [20] further demonstrated
the effectiveness of planning with known game rules, while still relying on reinforcement learning to optimize its
policy. Subsequent research has focused on learning world models when the environment dynamics are unknown.
PILCO [21] and PETS [22] employ probabilistic dynamics models to enable sample-efficient control. PlaNet [23]
extends model-based planning to visual environments by learning compact latent dynamics. Similarly, TD-MPC [24]
and TD-MPC2 [25] leverage learned latent models for efficient trajectory optimization. Another line of research
exploits world models to generate simulated experience for policy learning. Early work on recurrent world models [26]
demonstrated that policies could be trained within learned simulated environments. SimPLe [27] and the Dreamer


                                                             2
Do We Still Need Reinforcement Learning When We Can Read the World Model?


family [28, 29, 30] further advanced this direction by enabling policy learning from imagined trajectories. MBPO [31]
incorporates short model-generated rollouts into policy optimization, while MOReL [32], MOPO [33], and COMBO [34]
extend model-based learning to offline settings. Meanwhile, MuZero [35] and EfficientZero [36] combine learned
models with search to improve decision-making.
Beyond neural representations, recent research has explored explicit and executable world models. WorldCoder [37],
for example, employs language models to construct programmatic world models from interaction experience and
subsequently performs planning over them. These advances highlight the potential of representing environmental
knowledge in a form that supports explicit reasoning. However, when the environment implementation itself is
accessible, the underlying dynamics need not be inferred solely from interaction data. Instead of using a world model
primarily for simulation or policy optimization, an agent may directly reason over its source code to construct executable
control policies. This perspective motivates our investigation into whether readable world models can support effective
decision-making without task-specific RL training.

2.2   LLMs for Decision-Making

Large language models (LLMs) have increasingly been explored as a means of solving sequential decision-making
problems through reasoning and planning. Early studies demonstrated that pretrained language models could generate
actionable plans from task descriptions [38] or select feasible actions by leveraging pretrained skills [39]. Subsequent
approaches, such as ReAct [40] and AdaPlanner [41], incorporated environmental feedback to support adaptive decision-
making. Reflexion [42] further demonstrated that language agents could improve their behavior through verbal feedback
without updating model parameters. Other studies combined LLMs with symbolic planning, either by translating
task descriptions into formal planning problems [43] or by constructing explicit domain models [44]. Together, these
advances establish the potential of LLMs to support decision-making without task-specific policy training.
Beyond generating action sequences, recent research has explored the use of LLMs to synthesize executable decision pro-
grams. Code as Policies [45] and ProgPrompt [46] demonstrated how generated programs could represent robot control
policies and task plans. VoxPoser [47] further leveraged code generation to construct spatial value maps for model-based
control. Similarly, Voyager [48] developed reusable executable skills through iterative interaction with the environment.
In symbolic planning, LLM-generated programs have also been shown to generalize across different task instances [49].
These studies suggest that executable code can provide a reusable representation of decision-making strategies.
Another line of research has employed LLMs to automate components of conventional RL policy optimization.
Language to Rewards [50] and Text2Reward [51] used LLMs to generate reward functions that guide subsequent control
optimization. Eureka [52] and DrEureka [53] further explored automated reward design, while retaining reinforcement
learning as the primary mechanism for acquiring control policies. More closely related to direct policy synthesis, Code
to Control [54] generated executable controllers whose parameters were optimized using environment feedback. Recent
work on generalized task and motion planning [55] also demonstrated that coding agents could synthesize reusable
decision programs and investigated the benefits of environment source code access.
Building on these advances, our work investigates whether readable world models can substantially reduce the need for
task-specific RL training across diverse sequential decision-making benchmarks. Rather than focusing on a particular
policy synthesis algorithm, we systematically examine the performance and interaction efficiency of generated control
programs. We further analyze their underlying decision logic and investigate how access to environment source code
contributes to effective policy synthesis.


3     Policy Synthesis from Readable World Models

This section introduces the setting for synthesizing control policies from readable world models. The sequential decision-
making problem is first formulated, with environment source code serving as an explicit representation of the world
model. The policy development process is then described, focusing on how autonomous coding agents construct and iter-
atively refine executable policies. Finally, we present the evaluation protocol for assessing policy performance and inter-
action efficiency. Appendices A.3 and B.1 provide details on environment access and online task prompts, respectively.

3.1   Problem Formulation

We consider a sequential decision-making environment E involving N agents, where N = 1 corresponds to the
single-agent setting. At each time step t, the environment has an underlying state st , from which each agent i receives
an observation oit . In partially observable settings, the observation oit may not fully reveal the underlying state st . Each
agent selects an action ait based on its interaction history hit . The environment then transitions to the next state st+1


                                                              3
Do We Still Need Reinforcement Learning When We Can Read the World Model?



                                          Policy Synthesis from Readable World Models

       Readable           Coding Agent        Policy Code                  Policy Refinement                Selected Policy
      World Model
                                                                                    Online
                                             def policy(s):                                                def policy(s):
                                               if ...:                                                       ...
                                                 return a1
                                                                                               ...           return a
      def step(s, a):
                                               else:
       s_next = ...
                                                 return a2
       r = ...
       return s_next, r                                                                                       Evaluation
                                                                                                              & Analysis
                                                Rule-Based            Environment
                                                                                                           Partial Observability


                                                                                    Offline


                                Write
                                                Classical ML            Dataset                              Sparse Reward
                                                                                                                            ...
                                Debug
                                                                                                              Generalization
                                                                          ...
                                Refine


Figure 2: Overview of policy synthesis from readable world models. An autonomous coding agent constructs executable
policies by reasoning over environment source code. The policies are iteratively refined using online feedback or offline
data. The resulting policies are then independently evaluated and further analyzed under various settings.


and provides a reward rt . The objective is to find a joint policy π = {πi }N
                                                                            i=1 that maximizes the expected cumulative
                               PT −1 t
reward, defined as JE (π) = E[ t=0 γ rt ], where γ denotes the discount factor and T is the episode horizon.
Conventional RL methods acquire policies by optimizing them using interaction experience, either collected online or
provided through offline datasets. In contrast, we consider a setting where environmental mechanisms can be directly
accessed and understood through readable representations. Motivated by this perspective, we formally define the
concept of a readable world model as follows.
Definition 1 (Readable World Model). A readable world model is an accessible and interpretable representation
of an environment’s underlying mechanisms that can be directly examined and reasoned over by coding agents. In
this work, the environment source code CE serves as a readable world model. It encodes the state transition dynamics
PE (st+1 | st , at ) and the reward function RE (st , at , st+1 ), where at = (a1t , . . . , aN
                                                                                              t ) denotes the joint action. The
implementation also specifies the observation and termination mechanisms.
Given the readable world model CE , the goal is to synthesize an executable program c that implements a control
policy π c . A pretrained coding agent constructs this program by reasoning over the environment implementation. The
generated policy can be evaluated and iteratively refined through environment interaction. Unlike conventional RL
training, this process does not require task-specific policy parameter optimization. Our objective is to investigate whether
such synthesized policies can achieve competitive performance with substantially fewer environment interactions.

3.2      Policy Construction and Refinement

We consider an autonomous LLM-based coding agent, such as Codex or Claude Code, that independently manages the
entire policy development process. Given the environment source code CE , the agent first explores the implementation
to understand the mechanisms governing environment behavior. In particular, it examines how actions influence future
states and how the resulting transitions affect rewards. Based on this understanding, the agent derives decision rules
aimed at maximizing long-term returns. These rules are then translated into an executable program c that implements the
control policy π c . Importantly, the entire process is driven by the coding agent without human intervention, including
subsequent policy refinement.
Policy synthesis is NOT necessarily completed in a single attempt. Starting from an initial program c(0) , the agent
can iteratively revise its decision logic based on available feedback. This process produces a sequence of candidate
programs {c(k) }Kk=0 , where each revision aims to address weaknesses identified in earlier versions. The candidate with
the best assessed performance during development is selected as the final policy c∗ . The feedback available for policy
refinement depends on whether the agent operates in an online or offline setting:


                                                               4
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Online. In online settings, the agent can execute a candidate policy in the environment to collect interaction trajectories.
By examining the resulting states and rewards, it can identify situations where the current policy makes ineffective
decisions. These observations then guide modifications to the policy code, allowing the agent to progressively improve
its behavior. Each execution contributes to the interaction cost of policy development, which is explicitly accounted for
in our evaluation.
Offline. In offline settings, the agent instead relies on a fixed dataset Doff containing previously collected interaction
trajectories. The availability of such data also allows the agent to construct policies using statistical machine learning
(ML) methods, such as decision trees [56] or regression models [57]. To assess a candidate policy, the agent can
compare its predicted actions with those recorded in the dataset. For example, agreement with actions from high-return
trajectories may reveal useful behavioral patterns, while disagreement with actions from low-return trajectories may
highlight alternative decisions. Such comparisons provide useful diagnostic signals, although they do not directly
establish the expected return of the generated policy. Based on these observations, the agent can identify potential
weaknesses and refine its decision logic without collecting additional environment interactions.
To track the performance of synthesized policies, we independently evaluate selected intermediate versions c(k) and the
final version c∗ . These evaluations follow the same protocol as the RL baselines, using held-out random seeds to estimate
policy performance. Unlike the feedback used for policy refinement, the evaluation results are withheld from the
coding agent and do not influence subsequent code revisions. Consequently, the corresponding evaluation interactions
are excluded from the policy development interaction budget. During evaluation, each synthesized program operates
through the prescribed observation-action interface without further LLM inference or policy updates. This separation
ensures that evaluation measures policy performance without providing additional information for policy development.

3.3   Evaluation Protocol

We evaluate the effectiveness of synthesized policies from two primary perspectives: policy performance and interaction
efficiency. For each benchmark, policy performance is measured using its standard evaluation metrics, such as episode
return or task success rate. At selected development checkpoints, the synthesized program c(k) is independently
evaluated using held-out random seeds. The same evaluation protocol is applied to conventional RL baselines to ensure
consistent performance comparisons. These evaluations allow us to track how policy quality evolves throughout the
development process.
Interaction efficiency measures the amount of experience required to obtain a policy with a given level of performance.
For online policy synthesis, interaction efficiency is measured by the cumulative number of environment transitions
consumed during policy development. This includes all interactions whose feedback is accessible to the coding agent,
regardless of whether they lead to successful policy improvements. Independent evaluation interactions are excluded, as
their results are not available for policy refinement. For offline policy synthesis, the experience budget is determined by
the size of the provided dataset Doff , without additional environment interaction during development. We compare
synthesized policies with RL baselines under matched experience budgets and examine the amount of experience
needed to achieve comparable performance.
Beyond aggregate performance, we analyze the decision logic embedded in the generated programs. By examining
representative policies and their revisions, we investigate how environmental knowledge is translated into executable
decision rules. To assess the contribution of readable world models, we further compare policies synthesized with and
without access to environment source code. Both settings employ the same coding agent and comparable development
budgets, while differing in the availability of the environment implementation. This comparison helps isolate the
benefits of explicit environmental knowledge from the general policy synthesis capabilities of coding agents. Finally,
we conduct additional analyses under specialized scenarios and experimental settings to gain a broader understanding
of the capabilities and limitations of this policy synthesis paradigm.

4     Policy Performance and Sample Efficiency
4.1   Experimental Setup

Benchmarks. We first evaluate the overall effectiveness of policy synthesis from readable world models across
diverse sequential decision-making benchmarks. The online experiments include the StarCraft Multi-Agent Challenge
(SMAC) [58] and Multi-Agent Particle Environments (MPE) [4] for multi-agent coordination, along with MiniGrid [59]
and Box2D [60] for single-agent decision-making and control. The offline experiments employ Datasets for Deep
Data-Driven Reinforcement Learning (D4RL) [61] to investigate policy synthesis from fixed experience datasets.
BabyAI [62] is further included to examine instruction-following tasks under different demonstration budgets. Table 1
summarizes the benchmark configurations and evaluation metrics.


                                                             5
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Policy Synthesis Setup. All policy synthesis experiments employ Codex powered by gpt-6-astra with max reasoning
effort. For clarity, we refer to Policy Synthesis with Readable World Models as PS-RWM throughout the experiments.
Each experimental configuration is evaluated through three independent runs with different random seeds, covering
both online and offline settings. In each run, the coding agent autonomously examines the environment implementa-
tion, constructs executable control policies, and refines them using available development feedback. During policy
construction and refinement, PS-RWM can leverage additional environmental knowledge obtained from the readable
world model. However, during policy execution and independent evaluation, synthesized policies receive the SAME
observations as the corresponding RL baselines, without access to privileged environment information. In multi-agent
environments, each agent receives its own observation and selects its action independently. For SMAC, each agent
additionally receives its legal-action mask and previous action, consistent with the corresponding RL baselines. This
ensures that the comparison focuses on differences in policy development rather than differences in the information
available during decision-making.
Baselines. For online benchmarks, we compare PS-
RWM with representative model-free and model-                 Table 1: Summary of evaluation benchmarks.
based RL methods. The model-free baselines in-
clude QMIX [63] for SMAC, MAPPO [64] for Setting Benchmark Action                  Task                     Metric
MPE, DQN [65] for MiniGrid, and PPO [66]                     SMAC       Discrete   Multi-agent combat       Win (%)
for Box2D. The model-based baselines include                 MPE        Continuous Multi-agent coordination Return
MBVD [67] for SMAC, SeqWM [68] for MPE, Online MiniGrid                 Discrete   Single-agent navigation Success (%)
and DreamerV3 [30] for both MiniGrid and Box2D.              Box2D      Continuous Single-agent control     Return
QMIX and MBVD have a training budget of approx-
                                                             D4RL       Continuous Offline control          Return
imately 2 million environment steps. The remaining Offline
                                                             BabyAI     Discrete   Instruction following    Success (%)
online baselines use a 10-million-step training bud-
get, with comparisons for SeqWM on Spread (5
agents) using the first 8 million steps. For offline benchmarks, we consider Conservative Q-Learning (CQL) [69],
Implicit Q-Learning (IQL) [70], Bootstrapping Error Accumulation Reduction (BEAR) [71], and TD3+BC [72] as
representative offline RL baselines. Behavior Cloning (BC) and Decision Transformer (DT) [73] are further included to
represent imitation learning and sequence modeling approaches, respectively. Implementation details and evaluation
schedules for the core online baselines are provided in Appendix A.1.2.
Evaluation Settings. Policy selection and performance evaluation follow different protocols depending on the
experimental setting. In online benchmarks, the final PS-RWM policy is selected based on the highest score achieved
in a complete 100-episode development validation within the first 1,600 attempted episodes. This budget covers
preliminary tests, failed attempts, and validation episodes. Offline experiments adopt a different procedure, where
policy construction relies on previously collected data WITHOUT additional environment interaction. On D4RL, three
policies are independently constructed for each task and subsequently evaluated over 100 episodes using normalized
scores. Policy synthesis is further evaluated on BabyAI using demonstration budgets of 0, 64, and 256 episodes, without
additional environment interaction during development. The resulting policies are evaluated on 100 held-out random
seeds, with success rate as the performance metric. Throughout offline policy development, independent evaluation
feedback remains inaccessible to the coding agent. All results are summarized using the mean and standard deviation
across independent runs where applicable.


4.2   Overall Policy Performance

We first investigate whether policies synthesized from readable world models can achieve competitive performance
without task-specific RL training. Figure 3 presents the performance of PS-RWM alongside the learning curves of
conventional RL methods. PS-RWM outperforms the corresponding model-free RL baselines in 15 of the 16 online
scenarios. In SMAC, it achieves mean win rates of at least 99.3% on three maps, while QMIX and MBVD achieve
higher scores on 8m_vs_9m. In MPE, PS-RWM outperforms MAPPO across all four tasks and surpasses SeqWM in
three, with SeqWM achieving a higher return on Speaker–Listener. In single-agent benchmarks, PS-RWM achieves
100% success across all four MiniGrid tasks in each independent run. It also outperforms PPO across all Box2D
tasks and surpasses DreamerV3 on both LunarLander variants. However, DreamerV3 maintains an advantage on the
more challenging BipedalWalker tasks. Overall, these results demonstrate the strong competitiveness of synthesized
policies across diverse online decision-making environments.
The offline experiments further examine whether effective policies can be constructed directly from fixed experience
datasets. As shown in Table 2, PS-RWM achieves the highest average normalized scores on Maze2D, AntMaze, and
Kitchen. The advantages are particularly pronounced in Maze2D and Kitchen, where PS-RWM outperforms all reported
baselines across every evaluated task. On AntMaze, the generated policies also demonstrate competitive performance,


                                                          6
Do We Still Need Reinforcement Learning When We Can Read the World Model?


                                             QMIX                     MAPPO                DQN                     PPO               MBVD                   SeqWM                        DreamerV3                 PS-RWM (ours)
                                               3s_vs_5z                                           8m_vs_9m                                            3s5z_vs_3s6z                                           corridor
                             100                                                   100                                               100                                                   100


         SMAC
                              75                                                    75                                                75                                                    75

                              50                                                    50                                                50                                                    50


     Mean win rate (%)
                              25                                                    25                                                25                                                    25

                               0                                                     0                                                 0                                                     0
                               0.0     0.5          1.0         1.5        2.0       0.0    0.5        1.0         1.5        2.0      0.0      0.5         1.0         1.5        2.0       0.0      0.5         1.0         1.5        2.0
                                                    Steps                 ×106                         Steps                 ×106                           Steps                 ×106                            Steps                 ×106
                                           Spread (3 agents)                                      Reference                                     Speaker–Listener                                         Spread (5 agents)
                             −45                                                                                                                                                           −80


       MPE
                                                                                   −8                                                −8
                             −60                                                  −16
                                                                                                                                     −16                                                  −120
                             −75                                                  −24
                                                                                                                                     −24                                                  −160

 Mean episode return
                             −90                                                  −32
                                                                                                                                     −32                                                  −200
                         −105                                                     −40
                             0         2        4           6         8      10      0     2       4           6         8      10     0       2        4           6         8      10      0       2        4           6         8      10
                                                    Steps                 ×106                         Steps                 ×106                           Steps                 ×106                            Steps                 ×106
                                            DoorKey (8×8)                                         FourRooms                                  Dynamic Obstacles (8×8)                               Memory (S17, random)


          MiniGrid
                             100                                                   100                                               100                                                   100

                              75                                                    75                                                75                                                    75

                              50                                                    50                                                50                                                    50


     Mean success rate (%)
                              25                                                    25                                                25                                                    25

                               0                                                     0                                                 0                                                     0
                                0      2        4           6         8      10       0    2       4           6         8      10      0      2        4           6         8      10       0      2        4           6         8      10
                                                    Steps                 ×106                         Steps                 ×106                           Steps                 ×106                            Steps                 ×106
                                     LunarLander (no wind)                                 LunarLander (wind)                                      BipedalWalker                                   BipedalWalker Hardcore
                             300                                                   300                                               400


      Box2D
                                                                                                                                                                                           300
                                                                                                                                     300
                             150                                                   150                                                                                                     200
                                                                                                                                     200
                                                                                                                                                                                           100
                               0                                                     0                                               100

 Mean episode return
                                                                                                                                                                                             0
                                                                                                                                       0
                         −150                                                     −150
                                                                                                                                 −100                                                     −100
                               0       2        4           6         8      10      0     2       4           6         8    10     0         2        4           6         8      10      0       2        4           6         8      10
                                                    Steps                 ×106                         Steps               ×10 6                            Steps                 ×106                            Steps                 ×106

Figure 3: Performance comparison between PS-RWM and RL baselines across 16 online tasks. Solid curves show RL
performance, with shading indicating standard deviation across three runs. Box2D curves report training returns.


although the advantages vary across datasets. In contrast, PS-RWM remains less competitive on MuJoCo locomotion
and Adroit manipulation, particularly in tasks requiring precise continuous control. These results indicate that direct
policy synthesis can achieve strong performance in various offline decision-making problems, although its effectiveness
remains task-dependent.
Beyond D4RL, BabyAI extends the offline evaluation to instruction-following tasks under varying demonstration
budgets. As reported in Table 3(a), PS-RWM achieves an average success rate of 99.28%, substantially outperforming
all six learning-based baselines. Remarkably, PS-RWM maintains a 100% success rate across all six tasks even without
access to demonstration data, as shown in Table 3(b). Comparable performance is observed with 64 demonstrations,
while the average success rate decreases slightly to 98.83% with 256 demonstrations. These findings suggest that
readable world models can provide sufficient environmental knowledge to construct highly effective policies even when
interaction experience is limited or unavailable during development.

4.3                     Sample Efficiency

We further investigate how much experience is required to construct effective control policies in both online and offline
settings. In online settings, a performance target is defined for each task to enable a consistent comparison of the
environment steps required by different methods. Specifically, the targets are set to an 80% win rate for SMAC and
an 80% success rate for MiniGrid. For MPE and Box2D, the target is the lowest final-test mean return among the
three model-free RL runs. The interaction cost of PS-RWM includes all development steps up to the first 100-episode
validation that reaches the target, including unsuccessful attempts and earlier policy versions. For online RL baselines,
the required steps are determined by the earliest periodic or final checkpoint evaluation that reaches the target. Since
Box2D reports training returns, smoothed training returns are used instead to determine target attainment. RL evaluation
interactions and model-generated rollouts are accounted for separately. In offline settings, data efficiency is assessed
by varying the amount of previously collected experience available for policy construction. The performance of the


                                                                                                                              7
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Table 2: Performance comparison on D4RL benchmarks. Higher normalized scores indicate better performance.
PS-RWM results are reported as mean ± sample standard deviation over three independent policy-construction runs.

                    Scenarios                   CQL IQL BEAR TD3+BC                 BC            DT         PS-RWM
                maze2d-umaze                    94.7   42.1       65.7   14.8    16.4 ± 4.7    60.3 ± 7.7 154.0 ± 7.6
                maze2d-medium                   41.8   34.9       25.0   62.1    20.1 ± 8.4    37.0 ± 8.3 157.5 ± 18.3
     Maze2D
                maze2d-large                    49.6   61.7       81.0   88.6    10.3 ± 8.6    25.4 ± 4.9 219.2 ± 21.4
                Average (3 tasks)               62.0   46.2       57.2   55.2       15.6         40.9       176.9 ↑114.9
                antmaze-umaze                   74.0   87.5       73.0   78.6    82.3 ± 3.2    67.0 ± 1.7   83.0 ± 15.6
                antmaze-umaze-diverse           84.0   62.2       61.0   71.4    81.7 ± 9.5    63.0 ± 4.6    88.7 ± 9.9
                antmaze-medium-play             61.2   71.2       0.0    10.6    0.0 ± 0.0     0.0 ± 0.0    77.0 ± 11.3
    AntMaze     antmaze-medium-diverse          53.7   70.0        8.0    3.0     2.0 ± 1.0     2.7 ± 1.2   51.0 ± 23.3
                antmaze-large-play              15.8   39.6       0.0    0.2     0.0 ± 0.0     0.0 ± 0.0    54.0 ± 37.7
                antmaze-large-diverse           14.9   47.5        0.0    0.0     0.0 ± 0.0     1.0 ± 1.0   76.3 ± 27.2
                Average (6 tasks)               50.6   63.0       23.7   27.3       27.7         22.3        71.7 ↑8.7
                kitchen-complete                43.8   62.5       0.0     0.0     48.3 ± 3.8 40.3 ± 5.3     84.25 ± 8.1
     Kitchen    kitchen-partial                 49.8   46.3       13.1    0.0    52.5 ± 12.5 59.9 ± 4.2      96.2 ± 2.8
                Average (2 tasks)               46.8   54.4       6.6     0.0       50.4         50.1        90.2 ↑35.8
              halfcheetah-medium         49.2 47.4                41.7    48.4   40.5 ± 0.1 40.0 ± 0.1       42.4 ± 0.3
              halfcheetah-medium-replay 45.5 44.2                 38.6   44.6     35.8 ± 0.7 35.0 ± 1.0      36.1 ± 4.0
              halfcheetah-medium-expert 91.6 86.7                 53.4   90.7     86.2 ± 9.4 91.7 ± 0.3      80.3 ± 6.2
              hopper-medium              69.4 66.3                52.1    59.3    59.9 ± 1.5 63.6 ± 2.6      54.3 ± 1.9
    MuJoCo hopper-medium-replay          95.0 94.7                33.7    60.9   48.0 ± 28.2 78.7 ± 0.3     25.5 ± 17.8
   Locomotion hopper-medium-expert      105.4 91.5                96.3    98.0   67.5 ± 13.1 109.8 ± 0.5    105.6 ± 2.4
              walker2d-medium            83.0 78.3                59.1   83.7     78.8 ± 1.1 78.1 ± 1.5      70.5 ± 1.9
              walker2d-medium-replay    77.2 73.9                 19.2    81.8    57.5 ± 3.3 71.5 ± 1.7     17.4 ± 17.6
              walker2d-medium-expert    108.8 109.6               40.1   110.1   108.7 ± 0.3 108.9 ± 0.1    107.1 ± 0.5
                Average (9 tasks)               80.6   77.0       48.2   75.3       64.8         75.3        59.9 ↓20.7
                pen-human                       37.5   71.5       −1.0   −3.9    109.9 ± 7.6   83.6 ± 7.2    70.5 ± 9.0
                hammer-human                    4.4    1.4         0.3    1.0     2.5 ± 0.8    3.0 ± 0.8      0.9 ± 0.4
                door-human                       9.9   4.3        −0.3   −0.3    14.5 ± 1.9    22.7 ± 4.4     0.8 ± 0.7
     Adroit     pen-cloned                      39.2   37.3       26.5    5.1    77.8 ± 12.3   60.3 ± 8.7    30.0 ± 3.3
                hammer-cloned                   2.1    2.1         0.3    0.3     2.6 ± 2.4     1.6 ± 0.4     1.1 ± 0.6
                door-cloned                     0.4     1.6       −0.1   −0.3     1.6 ± 1.0    14.3 ± 1.7     0.9 ± 1.0
                Average (6 tasks)               15.6   19.7       4.3     0.3       34.8         30.9        17.4 ↓17.4

resulting policies is then evaluated under different data budgets, without collecting additional environment interactions
during development.
Online. Table 4 summarizes the online sample efficiency results under the predefined performance targets. PS-RWM
successfully reaches the target in all three independent runs on 15 of the 16 scenarios. The advantage is particularly
pronounced in MiniGrid, where PS-RWM requires only 1,789 environment steps on DoorKey, compared with 400,000
steps for DreamerV3. This represents a reduction of more than 200 times in environment interactions. Similar
improvements are observed in other tasks, although their magnitude varies. For instance, PS-RWM reaches the target
on BipedalWalker after 529,773 steps, compared with 633,333 steps for PPO. Overall, these results suggest that
reasoning over readable world models can substantially reduce the experience required to obtain competitive policies.
Offline. The offline analysis further examines the data efficiency of PS-RWM using four nested subsets of
halfcheetah-medium-v2, ranging from 1% to 100% of the original dataset. As shown in Table 5, PS-RWM
can construct an effective controller using only 1% of the data, corresponding to 10 trajectories and 10,000 transitions.
With this limited experience, the coding agent constructs a policy based on Matérn kernel ridge regression to predict
control actions from observed states. The resulting policy achieves a D4RL normalized score of 41.03, comparable
to the average score of 40.886 obtained by the demonstration trajectories. Notably, this policy is constructed without
additional environment interaction or task-specific RL training. These results suggest that PS-RWM can extract useful
control strategies from limited offline experience by combining readable world models with conventional statistical
learning methods.


                                                              8
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Table 3: Performance comparison and demonstration efficiency on BabyAI. Success rates are reported in percentages.
M denotes the number of complete demonstration episodes available to PS-RWM during policy construction.

                                    (a) Full Dataset                                      (b) PS-RWM Data Efficiency
      Task             IQL    CQL BEAR TD3+BC              BC    DT      PS-RWM         M = 0 M = 64 M = 256
      GoToRedBall     93.00 96.33    90.33     91.67      94.33 98.67     100.00         100.00    100.00     100.00
      GoToLocal       74.00 76.33    73.00     75.67      73.67 80.33     100.00         100.00    100.00     100.00
      GoToSeq         53.33 55.00    56.67     41.00      52.00 70.33     100.00         100.00    100.00     95.00
      PutNextLocal     9.33 19.00    14.33     13.67      11.67 12.67     100.00         100.00    100.00     100.00
      UnlockLocalDist 58.00 50.67    35.00     38.33      53.67 84.67     100.00         100.00    100.00     100.00
      BossLevel       32.33 23.33    23.33     30.67      30.67 45.33     95.67          100.00    100.00     98.00
      Average         53.33 53.44 48.78        48.50      52.67 65.33 99.28 ↑33.95       100.00    100.00     98.83


Table 4: Environment steps required to reach predefined performance targets. Results indicate the mean steps to first
attainment among successful runs. Parentheses report the number of successful runs out of three. Bold indicates the
fewest steps, while a dash indicates that the target was never reached.

       Benchmark   Scenario                             Target   Model-Free RL     Model-Based RL           PS-RWM
                                                                      QMIX              MBVD
                   3s_vs_5z                                 80   1,617,569 (3/3)     1,821,847 (3/3)    19,409 (3/3)
       SMAC
                   8m_vs_9m                                 80     490,910 (3/3)       320,452 (3/3)    27,413 (2/3)
                   3s5z_vs_3s6z                             80          — (0/3)        972,874 (1/3)    70,711 (3/3)
                   corridor                                 80          — (0/3)      2,002,383 (1/3)    47,744 (3/3)
                                                                    MAPPO               SeqWM
                   Spread (3 agents)                    −81.78   2,900,000 (3/3)      166,667 (3/3)      2,500 (3/3)
       MPE
                   Reference                            −10.34   6,066,667 (3/3)   10,000,000 (3/3)      2,583 (3/3)
                   Speaker–Listener                      −8.53   2,533,333 (3/3)      533,333 (3/3)      9,667 (3/3)
                   Spread (5 agents)                   −188.63   3,066,667 (3/3)    2,433,333 (3/3)      3,158 (3/3)
                                                                        DQN           DreamerV3
                   DoorKey (8 × 8)                          80         — (0/3)         400,000 (3/3)     1,789 (3/3)
       MiniGrid
                   FourRooms                                80         — (0/3)       3,100,000 (3/3)     3,651 (3/3)
                   Dynamic Obstacles (8 × 8)                80    533,333 (3/3)      3,500,000 (1/3)     1,643 (3/3)
                   Memory (S17, random)                     80         — (0/3)              — (0/3)      1,221 (3/3)
                                                                        PPO           DreamerV3
                   LunarLander (no wind)               210.72    2,133,333 (3/3)     1,100,000 (3/3)    20,316 (3/3)
       Box2D
                   LunarLander (wind)                  120.27    2,566,667 (3/3)       700,000 (3/3)    50,630 (3/3)
                   BipedalWalker                       170.72      633,333 (3/3)     2,166,667 (3/3)   529,773 (3/3)
                   BipedalWalker Hardcore              −99.03      666,667 (3/3)       566,667 (3/3)    59,193 (3/3)



The above results demonstrate that readable world models can substantially reduce the experience required for effective
policy development. PS-RWM achieves competitive performance with fewer environment interactions in online settings
and constructs effective policies from limited data in offline settings. To better understand these findings, we next
examine the decision-making mechanisms and evolution of the synthesized policies.


5      Understanding Synthesized Policies

5.1     Decision-Making Mechanisms

While the preceding results demonstrate the effectiveness of PS-RWM, aggregate performance metrics provide limited
insight into how the synthesized policies make decisions. Understanding their decision-making behavior is essential
for revealing the strategies underlying their performance. To this end, we examine representative policy behaviors in


                                                             9
Do We Still Need Reinforcement Learning When We Can Read the World Model?


      Table 5: Offline data efficiency on                                                      1% data          10% data     100% data
      halfcheetah-medium-v2.
                                                                                    100.0%    100.0%     100.0%     100.0%   100.0%   100.0%      100.0%
                 Offline Dataset Fraction                                            99.5%     99.0%      97.3%      99.1%    95.1%   98.3%        99.5%




                                                         Relative score (%)
                                                                              100
      Method      1% 10% 30% 100%                                                                                                                 96.0%
                                                                                                                             83.3%       87.7%
                                                                               75
      BC         25.5   42.1   42.5   42.5
                                                                               50                                   60.0%
      TD3+BC     24.9   47.9   48.3   48.4                                                    51.4%      53.4%
                                                                                    43.7%
      IQL        25.3   46.1   47.0   47.4                                     25
      CQL        40.9   46.7   48.8   49.1                                      0
      BEAR       18.7   42.6   42.9   42.8                                          BEAR     TD3+BC       IQL        BC      CQL         DT      PS-RWM
      DT         37.1   41.6   42.1   42.3
                                                        Figure 4: Performance trends under different offline dataset
      PS-RWM 41.0       42.5   41.9   42.7              fractions on halfcheetah-medium-v2.



both online and offline settings. The analysis focuses on coordination among agents in multi-agent tasks and the use of
environment dynamics in continuous control.
Online. To examine multi-agent decision-making behavior, we compare Table 6: Allied death rates and zero-death
PS-RWM with QMIX across four SMAC scenarios. Table 6 reports the allied episode rates on SMAC (%).
death rate and the proportion of episodes without allied casualties. Across
the four scenarios, PS-RWM achieves a substantially lower average death rate Scenario            QMIX        PS-RWM
than QMIX (34.80% vs. 84.45%). It also achieves higher zero-death episode
rates in every scenario. The largest difference occurs on 3s_vs_5z, where Allied Death Rate (↓)
74.67% of PS-RWM episodes end without allied casualties, compared with 3s_vs_5z                   51.78           8.56
only 13.67% for QMIX. These results indicate that synthesized policies are     8m_vs_9m           86.29          53.83
more effective at preserving allied units during combat.                       3s5z_vs_3s6z       99.79          39.08
                                                                                                         corridor                99.94               37.72
To further understand this behavior, Figure 5 compares the action sequences of
both policies on 3s5z_vs_3s6z. PS-RWM exhibits two coordinated combat Average                        84.45          34.80
strategies: kiting and focus fire. The allied Stalkers repeatedly retreat between Zero-Death Episode Rate (↑)
attacks, while all five Zealots concentrate their attacks on enemy Stalker E8 3s_vs_5z               13.67          74.67
during steps 16-25 before switching together to E7. In contrast, QMIX shows 8m_vs_9m                  0.00           1.67
less coordinated behavior in the illustrated episode, with limited retreating and 3s5z_vs_3s6z        0.00           0.67
more dispersed target selection. Figure 6 further visualizes these strategies corridor                0.00           3.33
in action, showing the Stalkers retreating while the Zealots jointly attack
the same target. These observations illustrate how the synthesized policy Average                     3.42          20.08
coordinates individual actions to improve team-level behavior. The underlying
decision rules are further examined in Section 5.2.
Offline. The offline analysis further examines how synthesized policies account for environment dynamics in
continuous control. We consider maze2d-large, where a point mass is controlled through acceleration and receives
rewards for remaining inside a goal region. Since the episode continues after reaching the goal, excessive momentum
may cause the agent to leave the rewarding region. An effective policy therefore needs to regulate its velocity to remain
near the goal. To examine this behavior, we evaluate PS-RWM on recorded observations where the agent is inside the
goal region but moving away from its center. PS-RWM selects actions that oppose the current velocity in 99.87% of
these states, compared with only 28.64% of the recorded dataset actions. This difference suggests that the synthesized
policy accounts for momentum and favors actions that help maintain the agent within the rewarding region.
These findings reveal that synthesized policies can exhibit meaningful decision-making behaviors across different
environments. The coordinated combat strategies in SMAC and momentum-aware control in Maze2D suggest that
PS-RWM can translate environmental knowledge into effective actions. The following subsections further examine how
these behaviors are reflected in the generated policy code.


5.2   Interpretability of Synthesized Policies

Unlike neural policies, the executable policies synthesized by PS-RWM expose explicit decision rules that can be
directly inspected. We examine representative policies from both online and offline tasks to understand how these rules
produce effective behaviors.


                                                                      10
Do We Still Need Reinforcement Learning When We Can Read the World Model?



                              Action        Attack         Retreat          Other Move          Stop           Dead(No Operation)
                            Attack Target        E0        E1         E2        E3        E4         E5         E6             E7     E8

                        (a) PS-RWM
                   A0
   Stalkers        A1
                   A2
                   A3
                   A4
    Zealots        A5
                   A6
                   A7
                        0        10         20        30        40         50        60        70         80         90         100    110    120
                        (b) QMIX
                   A0
   Stalkers        A1
                   A2
                   A3
                   A4
    Zealots        A5
                   A6
                   A7
                        0        10         20        30        40         50        60        70         80         90         100    110    120

                                                                           Environment step

Figure 5: Joint action traces on 3s5z_vs_3s6z from representative episodes of (a) PS-RWM and (b) QMIX. Rows
represent allied units, and columns represent environment steps. Cell colors indicate actions, while colored outlines
identify attack targets. Retreat refers to movement away from the nearest living enemy.

       PS-RWM in-game replay on 3s5z_vs_3s6z                                                              Allied units          Enemy units

                            Step 16 Three Stalkers retreat                      Step 22 Five Zealots focus fire on E8

                   A1                                                                                                     E8
                                                                                                          A5

                                                                 E8                                 A4

                                                                                                                           A6


                                                                                          A3
                                                                                                                          A7
              A2


                               A0



Figure 6: Illustration of PS-RWM’s coordinated behavior on 3s5z_vs_3s6z. At step 16 (left), three allied Stalkers re-
treat, as indicated by the orange arrows. At step 22 (right), all five allied Zealots (A3–A7) focus fire on enemy Stalker E8.


Online. Listing 1 presents the policy rules for Stalker kiting and Zealot focus fire in 3s5z_vs_3s6z. Each allied unit
selects its action based on its local observation, legal-action mask, and previous action. The listing is abridged, with the
complete policy and additional examples provided in Appendix E.2.
For Stalkers, the policy triggers retreat when the nearest visible enemy Zealot is within 2.8 map units. This threshold
increases to 5.7 units for fewer than four steps after the last recorded attack. During retreat, the unit moves away from
visible enemies, with closer enemies receiving greater weight in determining the escape direction. When retreat is
no longer necessary, the Stalker resumes attacking if a target is within range. These rules enable Stalkers to alternate
between attacking and retreating based on enemy proximity and recent actions. For Zealots, the policy prioritizes
visible enemy Stalkers based on their distance, health, and shields. Each Zealot attacks its preferred target when in
range and moves toward it otherwise. This shared targeting rule allows multiple Zealots to independently converge on
the same enemy, producing the focus-fire behavior observed in Figure 5(a).
Offline. Listing 2 illustrates how the synthesized controller approaches the final waypoint in the offline maze2d-large
task. The controller first computes a desired velocity toward the goal center from the displacement (dx, dy). It then


                                                                       11
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Listing 1 Local decision rules for Stalker kiting and Zealot focus fire in 3s5z_vs_3s6z.
def make_policy(agent_id): # ... Initialize this unit’s memory.
    def act(context):
        obs = context[’observation’]
        avail = context[’avail_actions’]
        # ... Update the local step counter and read visible unit features.
        # ... Handle opening moves and search when no enemy is visible.
        if stalker:
            if size == 136: # Local observation size on this map.
                melee = [r for _,r in enemies if r[6] > .5] # Enemy Zealots.
                danger = min((r[1]*9 for r in melee), default=9.)
                kite = danger < 2.8 or (tick-last_shot < 4 and danger < 5.7)
            if kite:
                vx = vy = 0.
                for _, r in enemies:
                    w = 1./max(.1, r[1]*9)**2 # Weight nearby enemies more.
                    vx -= r[2]*9*w # Steer away from the enemy’s x offset.
                    vy -= r[3]*9*w # Steer away from its y offset.
                return move(vx, vy - (.35 if tick < 25 else 0), True)
        if size == 136 and not stalker: # Allied Zealot.
            ranged = [(i,r) for i,r in enemies if r[7] > .5] # Enemy Stalkers.
            if ranged:
                # Rank by health fraction, shield fraction, and distance.
                enemy = min(ranged, key=lambda e:e[1][4]*.2+e[1][5]*.1+e[1][1]*2)
                if avail[6+enemy[0]]:return 6+enemy[0] # Attack if in range.
                return move(enemy[1][2]*9, enemy[1][3]*9) # Approach otherwise.
        # ... Handle early movement and score other legal targets.
        if targets:
            target = min(targets,key=target_score)[0]
            if stalker and tick-last_shot >= 4:
                last_shot = tick # Update this Stalker’s attack timer.
            return 6+target
        return move(nearest[2],nearest[3])
    return act


Listing 2 Velocity feedback at the final waypoint in maze2d-large.
speed = min(cfg["max_speed"], cfg["goal_position_gain"] * d)
s = speed / max(d, 1e-12)
vd = (dx * s, dy * s)
gain = cfg["velocity_gain"]
actions = [clip(gain * (vd[j] - v[j]) + cfg["drag_compensation"] * v[j]) for j in range(2)]



determines a bounded action based on the difference between this desired velocity and the current velocity v. When
the agent overshoots the goal center, the desired velocity reverses direction, causing the controller to brake rather than
continue moving away. This feedback mechanism explains the goal-region behavior observed in Section 5.1.
These examples show that PS-RWM synthesizes interpretable decision rules rather than opaque action mappings. The
resulting policies exhibit distinct mechanisms for multi-agent coordination and continuous control, which can be directly
traced to their executable implementations.

5.3   Policy Evolution through Feedback

In this subsection, we examine how PS-RWM uses feedback during development to revise the decision rules of
synthesized policies. By comparing initial and revised policy versions, we investigate how these revisions affect
decision-making behavior in both online and offline tasks.
Online. We analyze successive policy versions synthesized by PS-RWM for BipedalWalker-v3. In this Box2D
environment, a two-legged robot controls its hip and knee joints to walk forward without falling. Figure 8 illustrates
how feedback from early failures leads to revised control rules and improved walking behavior. In the initial rollout,
the torso moves ahead of the support foot before the next step, eventually causing the robot to fall. After examining
these failures, PS-RWM reduces the forward-speed threshold (s[2]) from 0.29 to 0.22 in two decision rules. During


                                                           12
Do We Still Need Reinforcement Learning When We Can Read the World Model?




                                                       Session 1         Session 2         Session 3           100-episode validation      Small / partial test
                                         3s_vs_5z                              8m_vs_9m                              3s5z_vs_3s6z                            corridor
                         100                                       100                                  100                                  100




    SMAC
                           0                                         0                                    0                                    0
                         100                                       100                                  100                                  100




Mean win rate (%)
                           0                                         0                                    0                                    0
                         100                                       100                                  100                                  100



                           0                                         0                                    0                                    0
                                 1            2          3                      15         30                          8         16                           15             30



                                     Spread (3 agents)                         Reference                           Speaker–Listener                     Spread (5 agents)
                        −47.5                                      −8
                                                                                                       −7.5
                                                                                                                                             −80
                        −50.0                                      −10                                 −10.0


      MPE
                                                                                                                                             −90
                        −47.5                                      −8
                                                                                                       −7.5
                                                                                                                                             −80
                        −50.0                                      −10


Mean episode return
                                                                                                       −10.0
                                                                                                                                             −90
                        −47.5                                      −8
                                                                                                       −7.5
                                                                                                                                             −80
                        −50.0                                      −10                                 −10.0
                                                                                                                                             −90
                                        10        20                           10          20                         10         20                          10         20



                                      DoorKey (8×8)                            FourRooms                       Dynamic Obstacles (8×8)              Memory (S17, random)
                         100                                       100                                  100                                  100



     MiniGrid
                           0                                         0                                    0                                    0
                         100                                       100                                  100                                  100




Mean success rate (%)
                           0                                         0                                    0                                    0
                         100                                       100                                  100                                  100


                           0                                         0                                    0                                    0
                                             1                             1                2                                1                                    1



                                LunarLander (no wind)                    LunarLander (wind)                         BipedalWalker                  BipedalWalker Hardcore
                                                                                                        300                                    0
                         280
                                                                   200
                                                                                                          0                                  −80
                         240


     Box2D
                                                                   100
                                                                                                        300                                    0
                         280
                                                                   200
                                                                                                                                             −80

Mean episode return
                                                                                                          0
                         240                                       100
                                                                                                        300                                    0
                         280
                                                                   200
                                                                                                          0                                  −80
                         240                                       100
                                             15              30                10      20                               15            30                      15             30

                                                                                                Policy version


Figure 7: Policy development across 16 online scenarios. For each scenario, the three vertically stacked panels represent
independent development sessions. The horizontal axis indicates the policy version, while the vertical axis shows the
mean evaluation performance. Filled markers connected by lines indicate evaluations over 100 episodes, while hollow
markers represent smaller or partial tests conducted during development.




                                                                                                13
Do We Still Need Reinforcement Learning When We Can Read the World Model?


single-leg support, this change allows the support-knee target angle to increase more rapidly at lower speeds. During
push-off, it also permits an earlier leg switch when the transition is triggered by forward speed. With these revised rules,
the walker alternates support legs and remains upright until the 1,600-step time limit in the illustrated rollout. Figure 7
provides additional evaluations of frozen policy versions across all four environment families, with three development
sessions per family.

   1   BipedalWalker                                       2    Initial policy                                  3    Early fall
                                                           if phase == 0: # Single-leg support
                                                               # Raise knee target faster above cutoff
                                                               support_knee = min(
                                                                   0.1, support_knee + 0.03
                                                                   + (0.03 if s[2] > 0.29 else 0.0))

                                                           if phase == 2: # Push-off
                                                               # ... set knee targets
                                                               # Switch on knee extension or speed
                                                               if s[sb + 2] > 0.88 or s[2] > 1.2 * 0.29:
                                                                   phase = 0
        Initial pose on standard terrain                           moving = support
                                                                                                               Torso contacts the ground          Score 66.86

                                                                       Rollout feedback

   4   PS-RWM analyzes the rollout                         5    Revised policy                                  6    Sustained walking
          Diagnosis                                        if phase == 0: # Single-leg support
                                                               # Raise knee target faster above cutoff
          The torso moves ahead of the                                                                                             Alternate
                                                               support_knee = min(
          support foot before the next step.                       0.1, support_knee + 0.03                                       support legs
                                                                   + (0.03 if s[2] > 0.22 else 0.0))

          Revision                                         if phase == 2: # Push-off
          Increase the support-knee target                     # ... set knee targets
          angle faster at lower speeds.                        # Switch on knee extension or speed
                                                                                                                     Step 819                      Step 849
                                                               if s[sb + 2] > 0.88 or s[2] > 1.2 * 0.22:
          Lower the speed threshold                                phase = 0
          so the legs switch earlier.                              moving = support
                                                                                                               Reaches the time limit            Score 265.07


                                        Figure 8: Feedback-driven policy refinement on BipedalWalker.

Offline. Unlike online refinement, offline refinement relies on recorded trajectories rather than feedback from
executing candidate policies. For example, in maze2d-umaze-v1, PS-RWM examines recorded positions and velocities
to refine how the controller negotiates a sharp turn.
Figure 9 compares the initial and revised policies at the same recorded state. As shown in the left panel, the agent
is at the upper-right corner of the maze, moving upward with a vertical velocity of 2.70. The initial policy applies
vertical braking (ay = −1.00) and delays turning until the vertical speed falls below 1.10. The revised policy instead
considers whether the agent has reached the turn and whether its estimated stopping interval remains within the corridor
boundaries. It then initiates a leftward command (ax = −1.00) while continuing to brake vertically. In the subsequent
evaluation from this state, the revised policy reaches the goal region in 99 steps, compared with 167 for the initial policy.
The corresponding returns increase from 134 to 202.

   1    Maze2D U-Maze                                  2        Initial policy                             3        Revised policy
                                                                 Upward speed 2.70                                    Upward speed 2.70
                                                                                                                                aₓ = -1.00
                                        Point


                                                                                           aᵧ = -1.00                                            aᵧ = -1.00

           Goal




       Turn at the upper-right corner                          Brake and wait before turning                        Brake and turn left together

Figure 9: Offline policy refinement at the upper-right turn in maze2d-umaze-v1. All three panels show the same
recorded state. Dashed arrows indicate upward velocity, and solid arrows show braking and turning commands.

These analyses show how PS-RWM’s synthesized policies make decisions and improve through feedback. Their
decision-making behaviors can be traced to explicit policy rules, providing insight into multi-agent coordination and
continuous control. The evolution of these rules further reveals how PS-RWM incorporates feedback from online
rollouts or offline trajectories to refine its policies.


                                                                               14
Do We Still Need Reinforcement Learning When We Can Read the World Model?


6     The Role of Readable World Models

The preceding experiments demonstrate the performance of PS-RWM when readable world models are available. This
section investigates how access to environment implementations affects policy synthesis. We compare PS-RWM with
and without such access under matched experimental conditions, covering both online and offline tasks.

6.1   With vs. Without Readable World Models
Online. We first compare policy synthesis with and without access to readable world models across 16 online
scenarios. Both conditions use the same underlying model, reasoning effort, task instructions, and environment versions.
With readable world models, PS-RWM can inspect the environment implementation during development. Without such
access, it relies on task descriptions and public interface documentation. Both conditions use the same observation and
action interfaces and can refine policies through environment feedback. Both conditions follow the evaluation protocol
in Section 4.1.
Table 7 shows that access to readable world models improves the mean development-validation score in eight scenarios,
while the condition without access performs better in three and ties in five. Both conditions achieve 100% success
rates on all four MiniGrid tasks and 3s_vs_5z. Access to readable world models provides higher scores on the
remaining three SMAC scenarios, while differences across MPE tasks remain below 0.50. For Box2D, the condition
without access performs slightly better on both LunarLander variants, whereas access improves performance on both
BipedalWalker variants. The largest difference occurs on BipedalWalker-v3. The condition without access also
exhibits greater variation across development sessions.

Table 7: Performance comparison with and without access to readable world models across 16 online scenarios. Results
are reported as mean ± sample standard deviation over three runs.

                                                                                     PS-RWM
          Benchmark Scenario                           Model-Free RL
                                                                          Without RWM            With RWM
                        3s_vs_5z                         69.79 ± 28.36   100.00 ± 0.00       100.00 ± 0.00
                        8m_vs_9m                        94.79 ± 6.51       79.00 ± 7.00        85.33 ± 18.18
          SMAC          3s5z_vs_3s6z                       6.25 ± 5.41     93.00 ± 8.19      100.00 ± 0.00
                        corridor                           0.00 ± 0.00     94.00 ± 7.94       99.33 ± 1.15
                        Average                           42.71 ± 5.32      91.50 ± 4.18      96.17 ± 4.47
                        Spread (3 agents)               −74.10 ± 7.43 −47.26 ± 0.47          −47.52 ± 0.21
                        Reference                        −9.94 ± 0.35   −8.58 ± 0.09         −8.40 ± 0.19
          MPE           Speaker–Listener                 −8.28 ± 0.24   −7.58 ± 0.11         −7.48 ± 0.23
                        Spread (5 agents)              −186.36 ± 2.39  −83.21 ± 0.68        −82.71 ± 0.67
                        Average                         −69.67 ± 1.21      −36.66 ± 0.33    −36.53 ± 0.11
                        DoorKey (8 × 8)                    0.00 ± 0.00   100.00 ± 0.00       100.00 ± 0.00
                        FourRooms                          1.33 ± 1.15   100.00 ± 0.00       100.00 ± 0.00
          MiniGrid      Dynamic Obstacles (8 × 8)         90.67 ± 4.16   100.00 ± 0.00       100.00 ± 0.00
                        Memory (S17, random)             22.00 ± 19.08   100.00 ± 0.00       100.00 ± 0.00
                        Average                           28.50 ± 4.27   100.00 ± 0.00       100.00 ± 0.00
                        LunarLander (no wind)           228.44 ± 15.70   291.38 ± 2.19     289.60 ± 1.29
                        LunarLander (wind)              148.37 ± 29.76   280.83 ± 2.30     277.57 ± 3.74
          Box2D         BipedalWalker                   208.81 ± 62.35    236.03 ± 79.24 295.62 ± 7.63
                        BipedalWalker Hardcore          −95.94 ± 5.13    −28.22 ± 28.59 −13.38 ± 19.17
                        Average                         122.42 ± 17.62    195.01 ± 23.64     212.35 ± 5.71


Offline. We further examine the role of readable world models on the offline Kitchen benchmark. Both conditions
receive the same full offline dataset, four task goals, and public policy interface. With readable world models, PS-RWM
additionally accesses the environment implementation and implementation notes, including object coordinates and task
completion thresholds. Without such access, policy synthesis relies only on the provided dataset and task information.
Three non-neural policies are constructed under each condition without environment interaction. Each frozen policy is


                                                          15
Do We Still Need Reinforcement Learning When We Can Read the World Model?


evaluated on the same 100 seeds using public observations and within-episode history. We report the D4RL normalized
score and full completion rate, which measure the average percentage of completed tasks and the percentage of episodes
completing all four tasks, respectively.

Table 8: Performance comparison with and without access to readable world models on offline Kitchen tasks. Results
are reported as mean ± sample standard deviation over three independently constructed policies. Full completion
denotes the percentage of episodes in which all four tasks are completed.

                                                 D4RL Normalized Score                       Full Completion (%)
                 Dataset                    Without RWM              With RWM         Without RWM                With RWM
                 kitchen-complete            60.75 ± 31.95       84.25 ± 8.11           41.00 ± 37.99       63.33 ± 17.04
                 kitchen-partial             40.92 ± 12.88       96.17 ± 2.84             3.00 ± 5.20        92.33 ± 5.69


As shown in Table 8, access to readable world models substantially improves both normalized scores and full completion
rates on offline Kitchen tasks. The improvement is particularly pronounced on kitchen-partial, where successful
demonstrations are relatively scarce. These results suggest that readable world models can provide valuable guidance
for policy synthesis when offline data offer limited examples of successful task completion. Dataset sizes are provided
in Appendix A.2.1.
Overall, the results from both online and offline tasks demonstrate the value of readable world models for policy
synthesis, although their benefits vary across scenarios. The improvements are particularly evident in challenging control
tasks and offline settings with limited successful demonstrations, highlighting the value of environment knowledge
beyond task descriptions and interaction data.


6.2    How World Model Access Changes Policy Synthesis

Beyond performance comparisons, we further in-                          FourRooms: interpreting the same local observation
vestigate how access to readable world models                                                      (a) With RWM: infer walls
influences the policy synthesis process. Two rep-                                                  With source access during development

resentative examples illustrate how explicit envi-                                                 One opening per wall segment.
ronmental knowledge can guide decision-making                                                      Infer unseen walls above the observed opening.

and improve the utilization of offline experience.                                                  1 if point == gaps[segment] else 2
                                                                                                    Cell codes: 1 = free, 2 = wall

Online. In MiniGrid FourRooms, PS-RWM in-
corporates the environment geometry and doorway                                                    (b) Without RWM: explore
                                                                                                   Without source access during development
rules into its decision logic. As illustrated in Fig-
                                                                                                   Keep the orange cells unknown.
ure 10, knowing that each internal wall contains                                                   Explore the nearest reachable frontier.
a single opening allows the policy to infer walls                                                    return min(frontiers, key=len)[0]
that have not yet been observed. In contrast, poli-
cies synthesized without readable world model            Current view and observed opening           Four unobserved wall cells
access construct their maps from observations and Figure 10: FourRooms navigation with and without readable world model
explore unknown regions. Although both settings access. PS-RWM infers unobserved walls from environment rules, while
achieve 100% success, PS-RWM requires only policies without source access retain them as unknown.
28.4 actions per episode on average, compared
with 34.4 without source access. This suggests that readable world models can improve decision efficiency by providing
structural knowledge beyond immediate observations. Further details are provided in Appendix D.4.
Offline. A different benefit emerges in Kitchen, where readable world models help extract task-specific information
from offline trajectories. Although recorded rewards indicate task progress, they do not directly identify which objects
have reached their target states. By examining the task completion rules, PS-RWM can distinguish the outcomes of
different action sequences and organize the data accordingly. In two recorded segments with the same reward at step 60,
the next objects to reach their reference configurations are the bottom burner and the kettle, respectively. PS-RWM uses
these events to label action sequences by object, keeping actions associated with the unscored burner out of the kettle’s
reference set. Additional details are provided in Appendix D.5.
These examples demonstrate how readable world models provide useful knowledge beyond direct interaction experience.
Such knowledge supports inference about unobserved environmental structure and enables more informative use of
offline data.


                                                                      16
Do We Still Need Reinforcement Learning When We Can Read the World Model?


7     Policy Synthesis under Challenging Conditions

Readable world models provide explicit knowledge of environmental mechanisms, which may offer advantages under
challenging decision-making conditions. Sparse rewards provide limited feedback for discovering effective behaviors.
Partial observability restricts the information available during policy execution. Task generalization further requires
synthesized policies to remain effective under changing task configurations. This section investigates whether PS-RWM
can address these challenges by leveraging environmental knowledge rather than relying primarily on trial and error.


7.1   Sparse-Reward Environments

Sparse rewards pose a major challenge to RL, as infrequent feedback makes effective behaviors difficult to discover
through trial and error [74, 75]. To examine whether readable world models can alleviate this challenge, we investigate
policy synthesis under sparse rewards in both online and offline settings. For a fair comparison, the source code provided
to the coding agent contains only the sparse-reward implementation, with all dense-reward shaping terms removed.
Online. We compare PS-RWM with conventional RL methods under dense and sparse reward settings across SMAC,
MiniGrid, and Box2D, as reported in Table 9. For each reward setting, RL baselines are trained separately, while
PS-RWM independently constructs policies from the corresponding readable world models. A dense-reward variant
is additionally introduced for DoorKey, which originally provides only terminal rewards. The results show that
conventional RL methods suffer substantial performance degradation under sparse rewards. In particular, QMIX and
DQN fail to achieve successful episodes, while PPO exhibits a significant decline in landing performance. In contrast,
PS-RWM maintains strong performance across these benchmarks, with nearly unchanged success or win rates on
SMAC and MiniGrid. Similar results are observed in Box2D, where PS-RWM achieves nearly perfect landing success
despite the removal of intermediate rewards. Notably, the lower numerical returns under sparse rewards primarily reflect
the removal of reward shaping rather than degraded control performance.


Table 9: Performance under dense and sparse rewards across SMAC (win rate, %), MiniGrid (success rate, %), and
Box2D (episode return), reported as mean ± standard deviation over three seeds. RL baselines are QMIX (SMAC),
DQN (MiniGrid), and PPO (Box2D). Both RL baselines and PS-RWM are trained or synthesized separately for each
reward setting. Bold indicates the higher score between RL and PS-RWM within each reward setting.
                                                         RL baseline                           PS-RWM
      Benchmark Scenario
                                                   Dense            Sparse             Dense            Sparse
                   3s5z_vs_3s6z                   6.25 ± 5.41       0.00 ± 0.00 100.00 ± 0.00 100.00 ± 0.00
                   3s_vs_5z                     69.79 ± 28.36       0.00 ± 0.00 100.00 ± 0.00 100.00 ± 0.00
      SMAC
                   8m_vs_9m                    94.79 ± 6.51         0.00 ± 0.00   85.33 ± 18.18 55.67 ± 1.53
                   corridor                       0.00 ± 0.00       0.00 ± 0.00 99.33 ± 1.15 100.00 ± 0.00
      MiniGrid     DoorKey (8 × 8)               11.67 ± 5.77       0.00 ± 0.00 100.00 ± 0.00 100.00 ± 0.00
                   LunarLander (no wind) 228.44 ± 15.70 −11.33 ± 16.29 289.60 ± 1.29 100.00 ± 0.00
      Box2D
                   LunarLander (wind)    148.37 ± 29.76 −18.67 ± 11.02 277.57 ± 3.74 97.33 ± 1.15


Offline. The offline analysis further examines whether useful control strategies can be derived from datasets containing
limited reward information. As shown in Table 2, PS-RWM outperforms the reported baselines across all three Maze2D
layouts, where rewards are obtained only within the goal region. In maze2d-large, positive rewards account for
less than 1% of recorded transitions in a representative construction. Nevertheless, the agent can exploit the recorded
movements and environment dynamics to construct navigation and velocity-control strategies. A similar phenomenon
appears in AntMaze, where trajectories without positive returns can still provide useful information about locomotion.
Such experience allows the coding agent to derive gait-related control rules, although performance remains less
consistent across different AntMaze datasets.
These results demonstrate that readable world models can substantially reduce the dependence of policy synthesis on
dense reward feedback. Across both online and offline settings, PS-RWM can construct effective policies by reasoning
over environmental mechanisms and extracting useful information from experience, even when rewards are sparse.
This highlights the potential of direct policy synthesis for decision-making problems where reward-driven learning is
particularly challenging.


                                                           17
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Table 10: Performance comparison under different observation settings on MiniGrid and SMAC. Results are reported
as mean ± standard deviation over three seeds. PS-RWM policies synthesized under the default observation settings are
directly reused, with one-round interaction-free revisions evaluated under altered settings.

                                                                                               PS-RWM
   Benchmark Scenario                            Observation       RL Baseline
                                                                                 Original Policy One-Round Revision
                                                     Full          0.00 ± 0.00    0.00 ± 0.00           100.00 ± 0.00
                 DoorKey (8 × 8)                     7×7           0.00 ± 0.00 100.00 ± 0.00                       —
                                                     5×5           0.00 ± 0.00    0.00 ± 0.00           100.00 ± 0.00
                                                     Full          2.67 ± 2.31   11.33 ± 0.58           100.00 ± 0.00
                 FourRooms                           7×7           1.33 ± 1.15 100.00 ± 0.00                       —
                                                     5×5           3.33 ± 3.06    1.00 ± 1.00            98.67 ± 1.53
   MiniGrid
                                                     Full          4.67 ± 8.08    1.33 ± 2.31           100.00 ± 0.00
                 Dynamic Obstacles (8 × 8)           7×7          90.67 ± 4.16 100.00 ± 0.00                       —
                                                     5×5          87.33 ± 3.06    0.00 ± 0.00           100.00 ± 0.00
                                                     Full        40.00 ± 24.25    0.00 ± 0.00           100.00 ± 0.00
                 Memory (S17, random)                7×7         22.00 ± 19.08 100.00 ± 0.00                       —
                                                     5×5          49.33 ± 5.03    0.00 ± 0.00           100.00 ± 0.00
                                                     15s         66.00 ± 43.35 100.00 ± 0.00            100.00 ± 0.00
                 3s_vs_5z                            9s          69.79 ± 28.36 100.00 ± 0.00                       —
                                                     5s          83.67 ± 25.70   93.33 ± 0.58            96.33 ± 1.53
                                                     15s          96.67 ± 2.52    97.67 ± 1.15             71.33 ± 3.51
   SMAC          8m_vs_9m                            9s          94.79 ± 6.51      85.33 ± 18.18                     —
                                                     5s          95.33 ± 1.53        4.00 ± 1.73            1.67 ± 1.15
                                                     15s         21.67 ± 36.67 100.00 ± 0.00            100.00 ± 0.00
                 3s5z_vs_3s6z                        9s            6.25 ± 5.41 100.00 ± 0.00                       —
                                                     5s          31.00 ± 53.69    5.67 ± 1.53            34.00 ± 6.08



7.2   Partial Observability

Partial observability poses a fundamental challenge to sequential decision-making, as individual observations may
not fully reveal the underlying environment state [76]. This challenge becomes more pronounced in multi-agent
environments, where agents must coordinate their actions based on limited local information [77]. To investigate this
issue, we examine the performance of PS-RWM under varying observation scopes in both online and offline settings.
Online. Table 10 compares PS-RWM with conventional RL methods under different observation settings in MiniGrid
and SMAC. The results show that broader observations do not necessarily lead to better RL performance. DQN
struggles on several MiniGrid tasks requiring historical information, while QMIX exhibits considerable performance
variations across different sight radii. In contrast, PS-RWM achieves perfect success across all four MiniGrid tasks
under the original 7 × 7 observation setting. The generated policies explicitly incorporate memory and state inference
to compensate for incomplete observations. For example, the Memory policy retains previously observed cues, while
the FourRooms policy infers unobserved map structures from accumulated information. Directly transferring these
policies to different observation dimensions leads to substantial degradation due to mismatches in observation handling.
However, a single source-guided revision without additional environment interaction restores nearly perfect success
under both full and 5 × 5 observations. This demonstrates the ability of coding agents to adapt existing policies to new
observation formats through code reasoning.
The SMAC experiments further examine policy adaptation under changing local visibility. Unlike MiniGrid, changing
the sight radius preserves the observation vector format, allowing direct execution of the original policies. With
expanded visibility, PS-RWM maintains strong performance and outperforms QMIX across the evaluated scenarios.
Under restricted visibility, however, the results become more task-dependent. Some policies remain competitive,
while others suffer substantial degradation because their decision rules rely on information about nearby units. A
single interaction-free revision improves performance in certain scenarios but can also weaken previously effective
strategies. These results suggest that explicit decision rules can support adaptation to changing visibility, although their
effectiveness depends on the information available during execution.


                                                            18
Do We Still Need Reinforcement Learning When We Can Read the World Model?



      Table 11: Offline BabyAI success rates (%) and mean episode lengths (steps) under different view sizes.
                                                  7×7                     5×5                     3×3
         Task                 Method
                                          Success (%)   Length    Success (%)    Length    Success (%)   Length
                              PS-RWM            100.0       5.4         100.0        6.0        100.0        9.0
                              BC                 94.3       9.3          94.7       10.6         89.7       17.1
                              TD3+BC             91.7      11.0          92.7       11.0         91.3       15.9
         GoToRedBall          IQL                93.0      10.3          92.7       11.8         87.0       19.1
                              CQL                96.3       8.5          95.3        9.5         97.0       13.7
                              BEAR               90.3      11.8          89.7       12.8         85.3       20.2
                              DT                 98.7       8.4          99.0        9.7         98.0       13.7
                              PS-RWM            100.0       4.9         100.0        5.5        100.0        8.3
                              BC                 73.7      30.9          74.3       30.6         75.0       31.0
                              TD3+BC             75.7      29.5          73.3       29.4         73.7       30.8
         GoToLocal            IQL                74.0      30.2          73.3       31.1         71.7       32.4
                              CQL                76.3      29.4          75.0       29.2         69.7       32.1
                              BEAR               73.0      29.5          70.0       30.8         71.0       31.5
                              DT                 80.3      26.2          79.0       26.8         82.7       28.3
                              PS-RWM            100.0      60.2          98.3     134.3         100.0     135.8
                              BC                 52.0     668.4          50.3      685.6         41.7      781.3
                              TD3+BC             41.0     735.0          40.3      764.2         34.3      814.1
         GoToSeq              IQL                53.3     662.4          51.7      668.7         47.0      735.8
                              CQL                55.0     640.2          49.7      687.0         42.3      785.2
                              BEAR               56.7     642.3          34.7      830.7         26.0      891.3
                              DT                 70.3     577.1          71.3      577.7         73.3      558.2
                              PS-RWM            100.0      12.2         100.0      12.8         100.0       18.3
                              BC                 11.7     121.1          12.7     119.5          11.0      120.6
                              TD3+BC             13.7     119.6          10.0     120.9          14.3      118.8
         PutNextLocal         IQL                 9.3     121.3          14.3     116.6          14.3      119.2
                              CQL                19.0     116.2          15.3     117.9          18.7      116.3
                              BEAR               14.3     117.6          16.7     116.6          14.3      120.2
                              DT                 12.7     119.1          13.0     118.2          15.7      116.8
                              PS-RWM            100.0      16.1         100.0      19.0         100.0       26.8
                              BC                 53.7     294.1          62.0     269.9          49.0      338.7
                              TD3+BC             38.3     364.6          36.7     376.3          47.3      340.0
         UnlockLocalDist      IQL                58.0     276.1          50.0     316.3          61.3      308.1
                              CQL                50.7     297.1          47.7     316.2          47.3      334.4
                              BEAR               35.0     397.2          27.3     430.4          40.3      379.7
                              DT                 84.7     165.5          83.7     193.8          80.0      217.8
                              PS-RWM             95.7    158.6           91.0    248.5            95.3   232.9
                              BC                 30.7    1072.2          30.7    1074.7           28.0   1097.3
                              TD3+BC             30.7    1078.4          29.3    1069.4           30.0   1080.9
         BossLevel            IQL                32.3    1055.7          31.0    1073.8           26.0   1110.5
                              CQL                23.3    1142.3          21.0    1150.7           19.7   1165.4
                              BEAR               23.3    1135.7          19.0    1156.8           16.0   1205.2
                              DT                 45.3    1003.8          39.3    1027.8           41.3   1011.6




Offline. The offline experiments extend this investigation to six BabyAI instruction-following tasks with 7 × 7, 5 × 5,
and 3 × 3 local observations. The same offline trajectories are provided across different observation settings, with
smaller views obtained through consistent spatial cropping. Each synthesized policy is independently constructed
and evaluated on the same 100 environment seeds. As shown in Table 11, PS-RWM maintains strong success rates
even under severely restricted observations. Reduced visibility primarily increases the number of actions required to
complete tasks. For example, the GoToSeq policy maintains 100% success under both 7 × 7 and 3 × 3 observations,
although its average episode length increases substantially. In contrast, several offline learning baselines exhibit lower
success rates and longer episodes as visibility decreases. Analysis of the generated programs reveals that PS-RWM
explicitly maintains memory to compensate for missing information. For instance, the GoToRedBall policy constructs
a relative map from historical observations, while the PutNextLocal policy remembers object locations and previously
executed actions to guide object placement.


                                                           19
Do We Still Need Reinforcement Learning When We Can Read the World Model?


These findings demonstrate that readable world models can support effective decision-making under partial observability
by enabling explicit memory and state inference. Furthermore, coding agents can adapt existing policies to changes in
observation conditions without additional RL training. Nevertheless, successful adaptation depends on the compatibility
between the generated decision logic and the information available during execution.

7.3   Generalization to Environment Variations

Generalizing policies across environment variations remains challenging in RL and MARL, as changes in task configu-
rations may invalidate previously learned decision strategies. To investigate this issue, we evaluate the transferability of
PS-RWM policies across related SMAC and MiniGrid scenarios, as shown in Table 12. Two settings are considered:
direct execution of the original policy and a single source-guided revision. The revision uses only the original policy,
target task description, and environment source code, without additional environment interaction or execution feedback.
In SMAC, changes in agent counts alter the observation structure, preventing the original policy from executing directly
on the target scenarios. A single revision restores executability across all three variants and achieves a high win rate on
the similarly scaled 10m_vs_11m. However, performance remains limited under larger changes in force ratios and battle
scale. In contrast, the observation interface remains compatible across MiniGrid variants, allowing direct execution of
the original policy. Although performance declines on randomized layouts, a single interaction-free revision restores
100% success across all three target configurations. These results demonstrate that coding agents can adapt existing
policies to new task configurations by revising their decision logic, although the effectiveness of such adaptation varies
with task complexity.
The findings highlight both the potential and limitations of transferring synthesized policies across environment
variations. While direct transfer can be limited by task-specific assumptions, the explicit structure of generated
programs enables targeted modifications based on readable world models. This offers a promising alternative to
retraining policies from scratch, particularly when adapting to closely related environments.

Table 12: Generalization and one-round adaptation results across environment variations in SMAC (win rate, %) and
MiniGrid (success rate, %). PS-RWM Default Policy directly executes the policies synthesized for 8m_vs_9m and
Dynamic Obstacles (8 × 8) on target scenarios without modification. PS-RWM One-Round Revision applies a
single interaction-free code revision using only the source policy, target scenario description, and environment code. All
policies are evaluated over 100 episodes per seed across three seeds (mean ± standard deviation). × indicates execution
failure due to observation-format incompatibility.
                                                                        PS-RWM              PS-RWM
              Benchmark     Scenario
                                                                       Default Policy   One-Round Revision
                            8m_vs_9m                                   85.33 ± 18.18              —
                            10m_vs_11m                                       ×              94.33 ± 3.21
              SMAC
                            5m_vs_6m                                         ×              13.67 ± 3.79
                            27m_vs_30m                                       ×               0.00 ± 0.00
                            Dynamic Obstacles (8 × 8)                  100.00 ± 0.00            —
                            Dynamic Obstacles (16 × 16)                83.67 ± 1.00        100.00 ± 0.00
              MiniGrid
                            Dynamic Obstacles (6 × 6, Random)           15.33 ± 2.52       100.00 ± 0.00
                            Dynamic Obstacles (5 × 5, Random)           18.67 ± 2.31       100.00 ± 0.00



8     Discussion and Conclusion
This work investigates whether autonomous coding agents can synthesize effective control policies directly from readable
world models without task-specific RL training. Across diverse online and offline benchmarks, PS-RWM achieves
competitive performance against established RL methods. More importantly, these policies often require substantially
fewer environment interactions or can be constructed from limited offline data. Further analyses reveal how the
synthesized programs implement effective decision rules, while comparisons with source-free policy synthesis highlight
the benefits of readable world models. Additional experiments under challenging conditions further demonstrate the
potential and limitations of this approach.
These findings suggest that world models can play a broader role in sequential decision-making. In conventional model-
based RL, world models are primarily used to predict future transitions and support planning or policy optimization.
However, when a world model is available as readable source code, it can also serve as a direct source of knowledge for


                                                            20
Do We Still Need Reinforcement Learning When We Can Read the World Model?


policy construction. Autonomous coding agents can interpret the underlying environmental mechanisms and translate
this knowledge into executable control policies. These policies may incorporate explicit decision rules or statistical
models constructed from available experience. The key distinction therefore lies not in whether a world model is used,
but in how its knowledge is converted into effective actions. This perspective highlights an alternative use of world
models, where general-purpose coding agents can construct control policies without relying on task-specific RL training.
Importantly, access to readable world models represents a practical information setting rather than an assumption of
universally perfect environmental knowledge. Although coding agents can inspect additional environmental mechanisms
during policy development, the synthesized policies follow the same observation constraints as RL baselines during
execution. The distinction therefore lies in how environmental knowledge is acquired and utilized, rather than in
privileged information available during decision-making. Such a setting is particularly relevant to programmable
simulators and software-defined systems, where environment implementations are directly accessible. Moreover, the
growing development of digital twins creates further opportunities for applying this paradigm to real-world decision-
making problems. These examples suggest that readable world models can serve as a valuable foundation for policy
synthesis beyond conventional RL benchmarks.
These findings raise an important question about the necessity of task-specific RL training. When readable world models
are available, effective policies can often be constructed directly without learning them through conventional RL algo-
rithms. This suggests that RL training need not always be the default approach to sequential decision-making. However,
this does not imply that RL is universally unnecessary. Some complex control tasks may still benefit from interaction-
driven policy optimization, even when environmental mechanisms are accessible. Rather than completely replacing
RL, direct policy synthesis offers an alternative that may also complement conventional learning methods. For example,
synthesized policies could provide effective initial strategies that are subsequently improved through RL when necessary.
Despite these opportunities, several challenges remain for broader applications of readable world models. While
executable environment models are available in many simulation-based and software-defined systems, their accessibility
and accuracy may vary across applications. In particular, discrepancies between available models and actual environment
dynamics can affect the reliability of synthesized policies. Even with source code access, constructing effective strategies
remains challenging for tasks requiring precise continuous control. Moreover, generated policies may rely on task-
specific assumptions and require revision when environment configurations change. Although PS-RWM substantially
reduces environment interactions, the computational cost of coding agents should also be considered. Future research
could extend policy synthesis to incomplete or uncertain world models and investigate how interaction feedback can
improve the reliability of generated policies.
Effective control policies do not always need to be acquired through task-specific reinforcement learning. Our findings
demonstrate that autonomous coding agents can translate readable world models into competitive control policies with
substantially less reliance on interaction experience. As executable world models become increasingly accessible,
direct policy synthesis offers a promising path toward decision-making driven by environmental knowledge rather than
extensive trial and error.

References
 [1] Richard S. Sutton and Andrew G. Barto. Reinforcement learning: An introduction. IEEE Trans. Neural Networks,
     9(5):1054–1054, 1998.
 [2] Hado van Hasselt, Arthur Guez, and David Silver. Deep reinforcement learning with double q-learning. In
     Dale Schuurmans and Michael P. Wellman, editors, Proceedings of the Thirtieth AAAI Conference on Artificial
     Intelligence, February 12-17, 2016, Phoenix, Arizona, USA, pages 2094–2100. AAAI Press, 2016.
 [3] Peter Sunehag, Guy Lever, Audrunas Gruslys, Wojciech Marian Czarnecki, Vinicius Zambaldi, Max Jaderberg,
     Marc Lanctot, Nicolas Sonnerat, Joel Z Leibo, Karl Tuyls, et al. Value-decomposition networks for cooperative
     multi-agent learning. arXiv preprint arXiv:1706.05296, 2017.
 [4] Ryan Lowe, Yi I Wu, Aviv Tamar, Jean Harb, OpenAI Pieter Abbeel, and Igor Mordatch. Multi-agent actor-critic
     for mixed cooperative-competitive environments. Advances in neural information processing systems, 30, 2017.
 [5] Sergey Levine, Aviral Kumar, George Tucker, and Justin Fu. Offline reinforcement learning: Tutorial, review, and
     perspectives on open problems. arXiv preprint arXiv:2005.01643, 2020.
 [6] Thomas M. Moerland, Joost Broekens, Aske Plaat, and Catholijn M. Jonker. Model-based reinforcement learning:
     A survey. Foundations and Trends in Machine Learning, 16(1):1–118, 2023.
 [7] David Ha and Jürgen Schmidhuber. World models. arXiv preprint arXiv:1803.10122, 2(3):440, 2018.
 [8] Richard S Sutton. Dyna, an integrated architecture for learning, planning, and reacting. ACM Sigart Bulletin,
     2(4):160–163, 1991.


                                                            21
Do We Still Need Reinforcement Learning When We Can Read the World Model?


 [9] Vladimir Feinberg, Alvin Wan, Ion Stoica, Michael I Jordan, Joseph E Gonzalez, and Sergey Levine. Model-based
     value estimation for efficient model-free reinforcement learning. arXiv preprint arXiv:1803.00101, 2018.
[10] Junhyuk Oh, Satinder Singh, and Honglak Lee. Value prediction network. Advances in neural information
     processing systems, 30, 2017.
[11] Julian Schrittwieser, Ioannis Antonoglou, Thomas Hubert, Karen Simonyan, Laurent Sifre, Simon Schmitt, Arthur
     Guez, Edward Lockhart, Demis Hassabis, Thore Graepel, et al. Mastering atari, go, chess and shogi by planning
     with a learned model. Nature, 588(7839):604–609, 2020.
[12] Shervin Minaee, Tomas Mikolov, Narjes Nikzad, Meysam Chenaghlu, Richard Socher, Xavier Amatriain, and
     Jianfeng Gao. Large language models: A survey. arXiv preprint arXiv:2402.06196, 2024.
[13] Juyong Jiang, Fan Wang, Jiasi Shen, Sungju Kim, and Sunghun Kim. A survey on large language models for code
     generation. ACM Transactions on Software Engineering and Methodology, 35(2):1–72, 2026.
[14] Jie Huang and Kevin Chen-Chuan Chang. Towards reasoning in large language models: A survey. In Findings of
     the association for computational linguistics: ACL 2023, pages 1049–1065, 2023.
[15] OpenAI. Introducing codex. https://openai.com/index/introducing-codex/, May 2025.
[16] Anthropic. Claude 3.7 sonnet and claude code. https://www.anthropic.com/news/claude-3-7-sonnet,
     February 2025.
[17] Andrzej Marek Brandt, Wojciech Dzieniszewski, Stefan Jendo, Wojciech Marks, Stefan Owczarek, and Zbigniew
     Wasiutyński. Dynamic programming. Journal of the Operational Research Society, 44:526–527, 2018.
[18] A. Feinberg. Markov decision processes: Discrete stochastic dynamic programming (martin l. puterman). SIAM
     Rev., 38(4):689, 1996.
[19] Richard S. Sutton. Integrated architectures for learning, planning, and reacting based on approximating dynamic
     programming. In ML Workshop, 1990.
[20] David Silver, Thomas Hubert, Julian Schrittwieser, Ioannis Antonoglou, Matthew Lai, Arthur Guez, Marc Lanctot,
     L. Sifre, Dharshan Kumaran, Thore Graepel, Timothy P. Lillicrap, Karén Simonyan, and Demis Hassabis. A
     general reinforcement learning algorithm that masters chess, shogi, and go through self-play. Science, 362:1140 –
     1144, 2018.
[21] Marc Peter Deisenroth and Carl Edward Rasmussen. Pilco: A model-based and data-efficient approach to policy
     search. In International Conference on Machine Learning, 2011.
[22] Kurtland Chua, Roberto Calandra, Rowan McAllister, and Sergey Levine. Deep reinforcement learning in a
     handful of trials using probabilistic dynamics models. In Samy Bengio, Hanna M. Wallach, Hugo Larochelle,
     Kristen Grauman, Nicolò Cesa-Bianchi, and Roman Garnett, editors, Advances in Neural Information Processing
     Systems 31: Annual Conference on Neural Information Processing Systems 2018, NeurIPS 2018, December 3-8,
     2018, Montréal, Canada, pages 4759–4770, 2018.
[23] Danijar Hafner, Timothy P. Lillicrap, Ian Fischer, Ruben Villegas, David Ha, Honglak Lee, and James Davidson.
     Learning latent dynamics for planning from pixels. In Kamalika Chaudhuri and Ruslan Salakhutdinov, editors,
     Proceedings of the 36th International Conference on Machine Learning, ICML 2019, 9-15 June 2019, Long Beach,
     California, USA, volume 97 of Proceedings of Machine Learning Research, pages 2555–2565. PMLR, 2019.
[24] Nicklas Hansen, Hao Su, and Xiaolong Wang. Temporal difference learning for model predictive control.
     In Kamalika Chaudhuri, Stefanie Jegelka, Le Song, Csaba Szepesvári, Gang Niu, and Sivan Sabato, editors,
     International Conference on Machine Learning, ICML 2022, 17-23 July 2022, Baltimore, Maryland, USA, volume
     162 of Proceedings of Machine Learning Research, pages 8387–8406. PMLR, 2022.
[25] Nicklas Hansen, Hao Su, and Xiaolong Wang. TD-MPC2: scalable, robust world models for continuous control.
     In The Twelfth International Conference on Learning Representations, ICLR 2024, Vienna, Austria, May 7-11,
     2024. OpenReview.net, 2024.
[26] David Ha and Jürgen Schmidhuber. Recurrent world models facilitate policy evolution. In Samy Bengio, Hanna M.
     Wallach, Hugo Larochelle, Kristen Grauman, Nicolò Cesa-Bianchi, and Roman Garnett, editors, Advances in
     Neural Information Processing Systems 31: Annual Conference on Neural Information Processing Systems 2018,
     NeurIPS 2018, December 3-8, 2018, Montréal, Canada, pages 2455–2467, 2018.
[27] Lukasz Kaiser, Mohammad Babaeizadeh, Piotr Milos, Blazej Osinski, Roy H. Campbell, Konrad Czechowski,
     Dumitru Erhan, Chelsea Finn, Piotr Kozakowski, Sergey Levine, Afroz Mohiuddin, Ryan Sepassi, George Tucker,
     and Henryk Michalewski. Model based reinforcement learning for atari. In 8th International Conference on
     Learning Representations, ICLR 2020, Addis Ababa, Ethiopia, April 26-30, 2020. OpenReview.net, 2020.


                                                         22
Do We Still Need Reinforcement Learning When We Can Read the World Model?


[28] Danijar Hafner, Timothy P. Lillicrap, Jimmy Ba, and Mohammad Norouzi. Dream to control: Learning behaviors
     by latent imagination. In 8th International Conference on Learning Representations, ICLR 2020, Addis Ababa,
     Ethiopia, April 26-30, 2020. OpenReview.net, 2020.
[29] Danijar Hafner, Timothy P. Lillicrap, Mohammad Norouzi, and Jimmy Ba. Mastering atari with discrete world
     models. In 9th International Conference on Learning Representations, ICLR 2021, Virtual Event, Austria, May
     3-7, 2021. OpenReview.net, 2021.
[30] Danijar Hafner, Jurgis Pasukonis, Jimmy Ba, and Timothy P. Lillicrap. Mastering diverse control tasks through
     world models. Nat., 640(8059):647–653, 2025.
[31] Michael Janner, Justin Fu, Marvin Zhang, and Sergey Levine. When to trust your model: Model-based policy
     optimization. In Hanna M. Wallach, Hugo Larochelle, Alina Beygelzimer, Florence d’Alché-Buc, Emily B. Fox,
     and Roman Garnett, editors, Advances in Neural Information Processing Systems 32: Annual Conference on
     Neural Information Processing Systems 2019, NeurIPS 2019, December 8-14, 2019, Vancouver, BC, Canada,
     pages 12498–12509, 2019.
[32] Rahul Kidambi, Aravind Rajeswaran, Praneeth Netrapalli, and Thorsten Joachims. Morel: Model-based offline
     reinforcement learning. In Hugo Larochelle, Marc’Aurelio Ranzato, Raia Hadsell, Maria-Florina Balcan, and
     Hsuan-Tien Lin, editors, Advances in Neural Information Processing Systems 33: Annual Conference on Neural
     Information Processing Systems 2020, NeurIPS 2020, December 6-12, 2020, virtual, 2020.
[33] Tianhe Yu, Garrett Thomas, Lantao Yu, Stefano Ermon, James Y. Zou, Sergey Levine, Chelsea Finn, and Tengyu
     Ma. MOPO: model-based offline policy optimization. In Hugo Larochelle, Marc’Aurelio Ranzato, Raia Hadsell,
     Maria-Florina Balcan, and Hsuan-Tien Lin, editors, Advances in Neural Information Processing Systems 33:
     Annual Conference on Neural Information Processing Systems 2020, NeurIPS 2020, December 6-12, 2020, virtual,
     2020.
[34] Tianhe Yu, Aviral Kumar, Rafael Rafailov, Aravind Rajeswaran, Sergey Levine, and Chelsea Finn. COMBO:
     conservative offline model-based policy optimization. In Marc’Aurelio Ranzato, Alina Beygelzimer, Yann N.
     Dauphin, Percy Liang, and Jennifer Wortman Vaughan, editors, Advances in Neural Information Processing
     Systems 34: Annual Conference on Neural Information Processing Systems 2021, NeurIPS 2021, December 6-14,
     2021, virtual, pages 28954–28967, 2021.
[35] Julian Schrittwieser, Ioannis Antonoglou, Thomas Hubert, Karen Simonyan, Laurent Sifre, Simon Schmitt, Arthur
     Guez, Edward Lockhart, Demis Hassabis, Thore Graepel, Timothy P. Lillicrap, and David Silver. Mastering atari,
     go, chess and shogi by planning with a learned model. Nat., 588(7839):604–609, 2020.
[36] Weirui Ye, Shaohuai Liu, Thanard Kurutach, Pieter Abbeel, and Yang Gao. Mastering atari games with limited data.
     In Marc’Aurelio Ranzato, Alina Beygelzimer, Yann N. Dauphin, Percy Liang, and Jennifer Wortman Vaughan,
     editors, Advances in Neural Information Processing Systems 34: Annual Conference on Neural Information
     Processing Systems 2021, NeurIPS 2021, December 6-14, 2021, virtual, pages 25476–25488, 2021.
[37] Hao Tang, Darren Key, and Kevin Ellis. Worldcoder, a model-based LLM agent: Building world models by
     writing code and interacting with the environment. In Amir Globersons, Lester Mackey, Danielle Belgrave, Angela
     Fan, Ulrich Paquet, Jakub M. Tomczak, and Cheng Zhang, editors, Advances in Neural Information Processing
     Systems 37: Annual Conference on Neural Information Processing Systems 2024, NeurIPS 2024, Vancouver, BC,
     Canada, December 10 - 15, 2024, 2024.
[38] Wenlong Huang, Pieter Abbeel, Deepak Pathak, and Igor Mordatch. Language models as zero-shot planners:
     Extracting actionable knowledge for embodied agents. In Kamalika Chaudhuri, Stefanie Jegelka, Le Song, Csaba
     Szepesvári, Gang Niu, and Sivan Sabato, editors, International Conference on Machine Learning, ICML 2022,
     17-23 July 2022, Baltimore, Maryland, USA, volume 162 of Proceedings of Machine Learning Research, pages
     9118–9147. PMLR, 2022.
[39] Brian Ichter, Anthony Brohan, Yevgen Chebotar, Chelsea Finn, Karol Hausman, Alexander Herzog, Daniel Ho,
     Julian Ibarz, Alex Irpan, Eric Jang, Ryan Julian, Dmitry Kalashnikov, Sergey Levine, Yao Lu, Carolina Parada,
     Kanishka Rao, Pierre Sermanet, Alexander Toshev, Vincent Vanhoucke, Fei Xia, Ted Xiao, Peng Xu, Mengyuan
     Yan, Noah Brown, Michael Ahn, Omar Cortes, Nicolas Sievers, Clayton Tan, Sichun Xu, Diego Reyes, Jarek
     Rettinghouse, Jornell Quiambao, Peter Pastor, Linda Luu, Kuang-Huei Lee, Yuheng Kuang, Sally Jesmonth,
     Nikhil J. Joshi, Kyle Jeffrey, Rosario Jauregui Ruano, Jasmine Hsu, Keerthana Gopalakrishnan, Byron David,
     Andy Zeng, and Chuyuan Kelly Fu. Do as I can, not as I say: Grounding language in robotic affordances. In Karen
     Liu, Dana Kulic, and Jeffrey Ichnowski, editors, Conference on Robot Learning, CoRL 2022, 14-18 December
     2022, Auckland, New Zealand, volume 205 of Proceedings of Machine Learning Research, pages 287–318. PMLR,
     2022.


                                                         23
Do We Still Need Reinforcement Learning When We Can Read the World Model?


[40] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R. Narasimhan, and Yuan Cao. React:
     Synergizing reasoning and acting in language models. In The Eleventh International Conference on Learning
     Representations, ICLR 2023, Kigali, Rwanda, May 1-5, 2023. OpenReview.net, 2023.
[41] Haotian Sun, Yuchen Zhuang, Lingkai Kong, Bo Dai, and Chao Zhang. Adaplanner: Adaptive planning from
     feedback with language models. In Alice Oh, Tristan Naumann, Amir Globerson, Kate Saenko, Moritz Hardt, and
     Sergey Levine, editors, Advances in Neural Information Processing Systems 36: Annual Conference on Neural
     Information Processing Systems 2023, NeurIPS 2023, New Orleans, LA, USA, December 10 - 16, 2023, 2023.
[42] Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion: language
     agents with verbal reinforcement learning. In Alice Oh, Tristan Naumann, Amir Globerson, Kate Saenko, Moritz
     Hardt, and Sergey Levine, editors, Advances in Neural Information Processing Systems 36: Annual Conference on
     Neural Information Processing Systems 2023, NeurIPS 2023, New Orleans, LA, USA, December 10 - 16, 2023,
     2023.
[43] Bo Liu, Yuqian Jiang, Xiaohan Zhang, Qiang Liu, Shiqi Zhang, Joydeep Biswas, and Peter Stone. LLM+P:
     empowering large language models with optimal planning proficiency. CoRR, abs/2304.11477, 2023.
[44] Lin Guan, Karthik Valmeekam, Sarath Sreedharan, and Subbarao Kambhampati. Leveraging pre-trained large
     language models to construct and utilize world models for model-based task planning. In Alice Oh, Tristan Nau-
     mann, Amir Globerson, Kate Saenko, Moritz Hardt, and Sergey Levine, editors, Advances in Neural Information
     Processing Systems 36: Annual Conference on Neural Information Processing Systems 2023, NeurIPS 2023, New
     Orleans, LA, USA, December 10 - 16, 2023, 2023.
[45] Jacky Liang, Wen-Long Huang, F. Xia, Peng Xu, Karol Hausman, Brian Ichter, Peter R. Florence, and Andy
     Zeng. Code as policies: Language model programs for embodied control. 2023 IEEE International Conference
     on Robotics and Automation (ICRA), pages 9493–9500, 2022.
[46] Ishika Singh, Valts Blukis, Arsalan Mousavian, Ankit Goyal, Dan-Fei Xu, Jonathan Tremblay, Dieter Fox, Jesse
     Thomason, and Animesh Garg. Progprompt: Generating situated robot task plans using large language models.
     2023 IEEE International Conference on Robotics and Automation (ICRA), pages 11523–11530, 2022.
[47] Wenlong Huang, Chen Wang, Ruohan Zhang, Yunzhu Li, Jiajun Wu, and Li Fei-Fei. Voxposer: Composable 3d
     value maps for robotic manipulation with language models. In Jie Tan, Marc Toussaint, and Kourosh Darvish,
     editors, Conference on Robot Learning, CoRL 2023, 6-9 November 2023, Atlanta, GA, USA, volume 229 of
     Proceedings of Machine Learning Research, pages 540–562. PMLR, 2023.
[48] Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima
     Anandkumar. Voyager: An open-ended embodied agent with large language models. Trans. Mach. Learn. Res.,
     2024, 2024.
[49] Tom Silver, Soham Dan, Kavitha Srinivas, Joshua B. Tenenbaum, Leslie Pack Kaelbling, and Michael Katz.
     Generalized planning in pddl domains with pretrained large language models. In AAAI Conference on Artificial
     Intelligence, 2023.
[50] Wenhao Yu, Nimrod Gileadi, Chuyuan Fu, Sean Kirmani, Kuang-Huei Lee, Montserrat Gonzalez Arenas, Hao-
     Tien Lewis Chiang, Tom Erez, Leonard Hasenclever, Jan Humplik, Brian Ichter, Ted Xiao, Peng Xu, Andy Zeng,
     Tingnan Zhang, Nicolas Heess, Dorsa Sadigh, Jie Tan, Yuval Tassa, and Fei Xia. Language to rewards for robotic
     skill synthesis. In Jie Tan, Marc Toussaint, and Kourosh Darvish, editors, Conference on Robot Learning, CoRL
     2023, 6-9 November 2023, Atlanta, GA, USA, volume 229 of Proceedings of Machine Learning Research, pages
     374–404. PMLR, 2023.
[51] Tianbao Xie, Siheng Zhao, Chen Henry Wu, Yitao Liu, Qian Luo, Victor Zhong, Yanchao Yang, and Tao Yu.
     Text2reward: Reward shaping with language models for reinforcement learning. In The Twelfth International
     Conference on Learning Representations, ICLR 2024, Vienna, Austria, May 7-11, 2024. OpenReview.net, 2024.
[52] Yecheng Jason Ma, William Liang, Guanzhi Wang, De-An Huang, Osbert Bastani, Dinesh Jayaraman, Yuke Zhu,
     Linxi Fan, and Anima Anandkumar. Eureka: Human-level reward design via coding large language models. In
     The Twelfth International Conference on Learning Representations, ICLR 2024, Vienna, Austria, May 7-11, 2024.
     OpenReview.net, 2024.
[53] Yecheng Jason Ma, William Liang, Hung-Ju Wang, Yuke Zhu, Linxi Fan, Osbert Bastani, and Dinesh Jayaraman.
     Dreureka: Language model guided sim-to-real transfer. In Dana Kulic, Gentiane Venture, Kostas E. Bekris, and
     Enrique Coronado, editors, Robotics: Science and Systems XX, Delft, The Netherlands, July 15-19, 2024, 2024.
[54] Zergham Ahmed, Joshua B. Tenenbaum, Christopher Bates, and Samuel J. Gershman. Code to control: Synthesiz-
     ing parameterized reactive controllers. CoRR, abs/2609.38733, 2026.


                                                        24
Do We Still Need Reinforcement Learning When We Can Read the World Model?


[55] Matteo Merler, Bowen Li, Josh Roy, Yichao Liang, Qianwei Wang, Yixuan Huang, and Tom Silver. Coding agents
     for generalized task and motion planning problems. CoRR, abs/2609.30233, 2026.
[56] Guolin Ke, Qi Meng, Thomas Finley, Tai-Feng Wang, Wei Chen, Weidong Ma, Qiwei Ye, and Tie-Yan Liu.
     Lightgbm: A highly efficient gradient boosting decision tree. In Neural Information Processing Systems, 2017.
[57] Robert Tibshirani. Regression shrinkage and selection via the lasso. Journal of the royal statistical society series
     b-methodological, 58:267–288, 1996.
[58] Mikayel Samvelyan, Tabish Rashid, Christian Schröder de Witt, Gregory Farquhar, Nantas Nardelli, Tim G. J.
     Rudner, Chia-Man Hung, Philip H. S. Torr, Jakob N. Foerster, and Shimon Whiteson. The starcraft multi-agent
     challenge. In Edith Elkind, Manuela Veloso, Noa Agmon, and Matthew E. Taylor, editors, Proceedings of the 18th
     International Conference on Autonomous Agents and MultiAgent Systems, AAMAS ’19, Montreal, QC, Canada,
     May 13-17, 2019, pages 2186–2188. International Foundation for Autonomous Agents and Multiagent Systems,
     2019.
[59] Maxime Chevalier-Boisvert, Bolun Dai, Mark Towers, Rodrigo Perez-Vicente, Lucas Willems, Salem Lahlou,
     Suman Pal, Pablo Samuel Castro, and Jordan Terry. Minigrid & miniworld: Modular & customizable reinforcement
     learning environments for goal-oriented tasks. In Advances in Neural Information Processing Systems 36, New
     Orleans, LA, USA, December 2023.
[60] Ian Parberry. Introduction to game physics with box2d. 2013.
[61] Justin Fu, Aviral Kumar, Ofir Nachum, G. Tucker, and Sergey Levine. D4rl: Datasets for deep data-driven
     reinforcement learning. ArXiv, abs/2004.07219, 2020.
[62] Maxime Chevalier-Boisvert, Dzmitry Bahdanau, Salem Lahlou, Lucas Willems, Chitwan Saharia, Thien Huu
     Nguyen, and Yoshua Bengio. Babyai: A platform to study the sample efficiency of grounded language learning.
     arXiv preprint arXiv:1810.08272, 2018.
[63] Tabish Rashid, Mikayel Samvelyan, Christian Schröder de Witt, Gregory Farquhar, Jakob N. Foerster, and
     Shimon Whiteson. QMIX: monotonic value function factorisation for deep multi-agent reinforcement learning.
     In Jennifer G. Dy and Andreas Krause, editors, Proceedings of the 35th International Conference on Machine
     Learning, ICML 2018, Stockholmsmässan, Stockholm, Sweden, July 10-15, 2018, volume 80 of Proceedings of
     Machine Learning Research, pages 4292–4301. PMLR, 2018.
[64] Chao Yu, Akash Velu, Eugene Vinitsky, Jiaxuan Gao, Yu Wang, Alexandre M. Bayen, and Yi Wu. The surprising
     effectiveness of PPO in cooperative multi-agent games. In Sanmi Koyejo, S. Mohamed, A. Agarwal, Danielle
     Belgrave, K. Cho, and A. Oh, editors, Advances in Neural Information Processing Systems 35: Annual Conference
     on Neural Information Processing Systems 2022, NeurIPS 2022, New Orleans, LA, USA, November 28 - December
     9, 2022, 2022.
[65] Ionel-Alexandru Hosu and Traian Rebedea. Playing atari games with deep reinforcement learning and human
     checkpoint replay. CoRR, abs/1607.05077, 2016.
[66] John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. Proximal policy optimization
     algorithms. CoRR, abs/1707.06347, 2017.
[67] Zhiwei Xu, Dapeng Li, Bin Zhang, Yuan Zhan, Yunpeng Bai, and Guoliang Fan. Mingling foresight with
     imagination: Model-based cooperative multi-agent reinforcement learning. In Advances in Neural Information
     Processing Systems, volume 35, pages 11327–11340, 2022.
[68] Zijie Zhao, Honglei Guo, Shengqian Chen, Kaixuan Xu, Bo Jiang, Yuanheng Zhu, and Dongbin Zhao. Empowering
     multi-robot cooperation via sequential world models. In International Conference on Learning Representations,
     2026.
[69] Aviral Kumar, Aurick Zhou, George Tucker, and Sergey Levine. Conservative q-learning for offline reinforcement
     learning. In Hugo Larochelle, Marc’Aurelio Ranzato, Raia Hadsell, Maria-Florina Balcan, and Hsuan-Tien Lin,
     editors, Advances in Neural Information Processing Systems 33: Annual Conference on Neural Information
     Processing Systems 2020, NeurIPS 2020, December 6-12, 2020, virtual, 2020.
[70] Ilya Kostrikov, Ashvin Nair, and Sergey Levine. Offline reinforcement learning with implicit q-learning. In
     The Tenth International Conference on Learning Representations, ICLR 2022, Virtual Event, April 25-29, 2022.
     OpenReview.net, 2022.
[71] Aviral Kumar, Justin Fu, Matthew Soh, George Tucker, and Sergey Levine. Stabilizing off-policy q-learning via
     bootstrapping error reduction. In Hanna M. Wallach, Hugo Larochelle, Alina Beygelzimer, Florence d’Alché-Buc,
     Emily B. Fox, and Roman Garnett, editors, Advances in Neural Information Processing Systems 32: Annual
     Conference on Neural Information Processing Systems 2019, NeurIPS 2019, December 8-14, 2019, Vancouver,
     BC, Canada, pages 11761–11771, 2019.


                                                          25
Do We Still Need Reinforcement Learning When We Can Read the World Model?


[72] Scott Fujimoto and Shixiang Shane Gu. A minimalist approach to offline reinforcement learning. In Marc’Aurelio
     Ranzato, Alina Beygelzimer, Yann N. Dauphin, Percy Liang, and Jennifer Wortman Vaughan, editors, Advances
     in Neural Information Processing Systems 34: Annual Conference on Neural Information Processing Systems
     2021, NeurIPS 2021, December 6-14, 2021, virtual, pages 20132–20145, 2021.
[73] Lili Chen, Kevin Lu, Aravind Rajeswaran, Kimin Lee, Aditya Grover, Michael Laskin, Pieter Abbeel, Ar-
     avind Srinivas, and Igor Mordatch. Decision transformer: Reinforcement learning via sequence modeling. In
     Marc’Aurelio Ranzato, Alina Beygelzimer, Yann N. Dauphin, Percy Liang, and Jennifer Wortman Vaughan,
     editors, Advances in Neural Information Processing Systems 34: Annual Conference on Neural Information
     Processing Systems 2021, NeurIPS 2021, December 6-14, 2021, virtual, pages 15084–15097, 2021.
[74] Marcin Andrychowicz, Dwight Crow, Alex Ray, Jonas Schneider, Rachel Fong, Peter Welinder, Bob McGrew,
     Josh Tobin, Pieter Abbeel, and Wojciech Zaremba. Hindsight experience replay. In Isabelle Guyon, Ulrike von
     Luxburg, Samy Bengio, Hanna M. Wallach, Rob Fergus, S. V. N. Vishwanathan, and Roman Garnett, editors,
     Advances in Neural Information Processing Systems 30: Annual Conference on Neural Information Processing
     Systems 2017, December 4-9, 2017, Long Beach, CA, USA, pages 5048–5058, 2017.
[75] Adrien Ecoffet, Joost Huizinga, Joel Lehman, Kenneth O. Stanley, and Jeff Clune. First return, then explore. Nat.,
     590(7847):580–586, 2021.
[76] Leslie Pack Kaelbling, Michael L. Littman, and Anthony R. Cassandra. Planning and acting in partially observable
     stochastic domains. Artif. Intell., 101(1-2):99–134, 1998.
[77] Frans A. Oliehoek, Matthijs T. J. Spaan, and Nikos Vlassis. Optimal and approximate q-value functions for
     decentralized pomdps. CoRR, abs/1111.0062, 2011.
[78] Shengchao Hu, Ziqing Fan, Chaoqin Huang, Li Shen, Ya Zhang, Yanfeng Wang, and Dacheng Tao. Q-value
     regularized transformer for offline reinforcement learning. In Proceedings of the 41st International Conference on
     Machine Learning, ICML’24. JMLR.org, 2024.




                                                          26
Do We Still Need Reinforcement Learning When We Can Read the World Model?


A      Experimental Setup and Evaluation

A.1     Online Experimental Setup
A.1.1     Task Configurations
For each condition, with or without readable world model access, PS-RWM uses three independent coding sessions per
environment family, each covering the four scenarios in Table 13. Each RL baseline uses three independent training
seeds per scenario. Each coding session has a budget of 1,600 attempted episodes per scenario, with 100 episodes per
complete policy validation.

                                    Table 13: Core online scenarios and episode limits.
                    Multi-agent environments                                     Single-agent environments
    Benchmark Scenario                             Max. steps      Benchmark Scenario                           Max. steps
                  3s_vs_5z                                250                  DoorKey (8 × 8)                         640
                  8m_vs_9m                                120                  FourRooms                               100
    SMAC                                                           MiniGrid
                  3s5z_vs_3s6z                            170                  Dynamic Obstacles (8 × 8)               256
                  corridor                                400                  Memory (S17, random)                  1,445
                  Spread (3 agents)                        25                  LunarLander (no wind)                 1,000
                  Reference                                25                  LunarLander (wind)                    1,000
    MPE                                                            Box2D
                  Speaker–Listener                         25                  BipedalWalker                         1,600
                  Spread (5 agents)                        25                  BipedalWalker Hardcore                2,000


Environment settings. SMAC uses StarCraft II 4.10 at difficulty level 7, with eight game loops per decision. MPE
uses continuous actions. MiniGrid uses a 7 × 7 local view, with four moving obstacles in Dynamic Obstacles and
random corridor length in Memory. The wind-enabled LunarLander uses wind power 15 and turbulence power 1.5.

Development objectives. SMAC and MiniGrid target 100% win rate and success rate, respectively, in complete
100-episode validations. MPE and Box2D maximize mean episode return. The fixed score targets for sample-efficiency
comparisons are defined in Section 4.3.

A.1.2     Baselines and Evaluation
QMIX and MBVD use shaped rewards. DQN and DreamerV3 receive MiniGrid’s flattened symbolic local view and
mission encoding. PPO and DreamerV3 use the native Box2D vector observations and continuous actions. We use
PyMARL for QMIX, HARL for MAPPO, CleanRL for DQN and PPO, the authors’ implementations of MBVD and
SeqWM, and the official JAX implementation of DreamerV3.

                             Table 14: Online RL training budgets and evaluation schedules.
                                                                                 Periodic evaluation
    Environment       Baselines                      Training steps (M)                                      Final episodes
                                                                              Interval (K)    Episodes
    SMAC              QMIX, MBVD                                     2.05              10              32               32
                      MAPPO                                         10.00             100              20               50
    MPE               SeqWM (Spread, 5 agents)                      10.00             100              20               50
                      SeqWM (other MPE tasks)                       10.00             100              20               50
    MiniGrid          DQN, DreamerV3                                10.00             100              20               50
    Box2D             PPO, DreamerV3                                10.00              —               —                50

    M = 106 steps; K = 103 steps. Episode counts are per seed. Box2D learning curves use training returns. SeqWM on Spread
    (5 agents) uses an 8M-step comparison cutoff.

Curves and interaction accounting. SMAC, MPE, and MiniGrid use periodic evaluation scores. Box2D uses
complete training-episode returns in 100,000-step bins. We apply a trailing mean of up to five points or bins per seed
and report across-seed means and sample standard deviations. SMAC uses a 10,000-step grid within the shared recorded


                                                              27
Do We Still Need Reinforcement Learning When We Can Read the World Model?


range. SeqWM uses shared checkpoints within budget. One joint multi-agent transition counts as one environment step.
RL training steps exclude evaluation and model-generated rollouts. Attainment follows Section 4.3.

A.2     Offline Experimental Setup

A.2.1     D4RL Datasets

Table 15 lists the supplied D4RL files and transition counts. We use the full files except for the HalfCheetah data-budget
comparison. Recorded segments need not form complete episodes; Maze2D counts exclude the unfinished trailing
segment omitted during export.


                                     Table 15: D4RL datasets and transition counts.
Benchmark Dataset                                Transitions     Benchmark Dataset                                  Transitions
             antmaze-umaze-v2                      1,000,000                  maze2d-umaze-v1                           999,869
             antmaze-umaze-diverse-v2              1,000,000     Maze2D       maze2d-medium-v1                        1,999,733
             antmaze-medium-play-v2                1,000,000                  maze2d-large-v1                         3,999,692
AntMaze
             antmaze-medium-diverse-v2             1,000,000
             antmaze-large-play-v2                 1,000,000
                                                                 Benchmark Dataset                                  Transitions
             antmaze-large-diverse-v2              1,000,000
                                                                              halfcheetah-medium-v2                   1,000,000
             kitchen-complete-v0                      3,680
Kitchen                                                                       halfcheetah-medium-replay-v2              202,000
             kitchen-partial-v0                     136,950
                                                                              halfcheetah-medium-expert-v2            2,000,000
             pen-human-v0                              5,000                  hopper-medium-v2                          999,906
             pen-cloned-v0                           500,000     MuJoCo       hopper-medium-replay-v2                   402,000
             hammer-human-v0                          11,310                  hopper-medium-expert-v2                 1,999,400
Adroit
             hammer-cloned-v0                      1,000,000                  walker2d-medium-v2                        999,995
             door-human-v0                             6,729                  walker2d-medium-replay-v2                 302,000
             door-cloned-v0                        1,000,000                  walker2d-medium-expert-v2               1,999,209



HalfCheetah data budgets. On halfcheetah-medium-v2, the 1%, 10%, 30%, and 100% budgets contain 10, 100,
300, and 1,000 trajectories of 1,000 transitions each. We shuffle trajectory IDs once with seed 0 and take prefixes,
yielding nested subsets shared by all methods. Selection is independent of return, and temporal order within each
trajectory is preserved.

A.2.2     BabyAI Demonstrations

Full-data comparisons. Each of the six tasks                 Table 16: BabyAI transition counts by construction input.
uses 2,000 expert trajectories: 1,000 from Minari’s
                                                                                         Full data   Demonstration budgets
task-specific optimal-v0 dataset and 1,000 from           Task
optimal-fullobs-v0. The second source is con-                                   2,000 trajectories   M = 64         M = 256
verted to native local observations by replaying the
                                                          GoToRedBall                      10,737           318           1,308
recorded actions before policy construction. The
                                                          GoToLocal                        10,809           315           1,393
resulting data contain local symbolic observations,
                                                          GoToSeq                         147,256         4,651          18,225
mission text, direction, actions, rewards, and episode-
                                                          PutNextLocal                     24,156           813           3,128
ending flags. The full-data comparison and the
                                                          UnlockLocalDist                  32,285         1,129           4,175
three view-size conditions use the same trajectories;
                                                          BossLevel                       164,116         5,081          20,275
changing the view size does not change their num-
ber or length. Table 16 gives the transition counts       Full-data and budgeted inputs use the different source pools described
for all six tasks.                                        at left. The M = 0 condition contains no transitions.

Demonstration budgets. The M = 0, 64, 256 experiment uses a separate pool of 1,000 optimal-fullobs-v0
episodes per task. We sort episode IDs, shuffle once with seed 0, and take the first 64 or 256 complete trajectories, yield-
ing nested subsets. Selection is independent of reward or trajectory length. These inputs retain full-map observations;
the deployed policy receives only the local 7 × 7 view and within-episode history. At M = 0, no demonstrations or
dataset summaries are supplied.


                                                             28
Do We Still Need Reinforcement Learning When We Can Read the World Model?


A.2.3    Baselines and Evaluation
Published D4RL baseline scores in Table 2 are taken from prior work [78]. The BabyAI and HalfCheetah data-efficiency
comparisons are local reruns. BabyAI uses our PyTorch implementations with discrete-action adaptations where needed.
All BabyAI baselines, including the partial-observation comparisons, use 50,000 updates, batch size 64, learning rate
10−4 , and a 20-step history window. For HalfCheetah, we use CORL for BC, the authors’ implementations of TD3+BC,
IQL, and DT, D4RL Evaluations for BEAR, and a JAX adaptation of CQL. We retain the released default training
settings. We evaluate each frozen final checkpoint over 100 episodes using the same environment seeds across methods
and the native episode limits. We report D4RL normalized scores for HalfCheetah and success rates for BabyAI, with
mean episode length additionally reported in the partial-observation experiments.

A.3     With and Without Readable World Model Access

A.3.1    Online Comparison
Across SMAC, MPE, MiniGrid, and Box2D, both conditions share task descriptions, interface documentation, the
development prompt, and trial feedback. Only the condition with RWM access receives environment code during
development. At execution, both use only public observations and policy-local memory, without scenario-name or
episode-step fields. Each SMAC or MPE agent runs in a separate process using only its own observation and action
history; SMAC also provides legal-action masks. Feedback includes scores and recorded observations, actions, rewards,
and episode endings.
Development budgets and validation follow Appendix A.1; Table 17 summarizes the shared execution interfaces.

                         Table 17: Public execution interfaces shared by both access conditions.
Environment     Public execution interface shared by both conditions
SMAC            Each unit’s local observation, legal-action mask, and own previous action; one legal discrete action per decision.
MPE             Each agent’s local observation and its own bounded continuous action; in Speaker–Listener, the two roles
                communicate through environment messages.
MiniGrid        A flattened symbolic observation containing the 7 × 7 local view and the task instruction; three discrete actions in
                Dynamic Obstacles and seven in the other three tasks.
Box2D           Frozen PPO-normalized and clipped observations; bounded continuous actions for the lander or walker.


A.3.2    Offline Comparison in D4RL Kitchen
Both conditions give PS-RWM the same offline data, task goals, and public interface. The condition with RWM access
adds environment code and implementation details such as object reference configurations and the completion threshold.
Frozen policies act on public observations and episode history during evaluation on the same 100 seeds.
Both conditions construct policies without environment interaction, using the offline data and evaluation setup in
Appendix A.2. The use of source rules to organize demonstrations is detailed in Appendix D.5.

A.4     Settings for Challenging Conditions

A.4.1    Sparse Rewards
We evaluate sparse-reward settings in four SMAC scenarios (3s_vs_5z, 8m_vs_9m, 3s5z_vs_3s6z, and corridor),
DoorKey-8 × 8, and continuous LunarLander with and without wind. Within each task, the reward variants retain the
corresponding transition dynamics, observation interface, action space, and episode limit.

SMAC. We use the environment’s built-in reward_sparse parameter to configure dense-reward and sparse-reward
settings for QMIX training. Setting reward_sparse=False retains the dense reward, whereas reward_sparse=True
enables sparse rewards. For each reward setting, QMIX is trained independently with three random seeds for 2
million environment steps per seed. The final policy from each run is evaluated over 100 episodes. We report the
mean and sample standard deviation of the resulting win rates across the three training seeds. For PS-RWM, we
construct the sparse-reward environment by removing intermediate damage and kill reward terms from the environment
implementation while retaining terminal outcome rewards. The modified environment source code is then provided to


                                                                29
Do We Still Need Reinforcement Learning When We Can Read the World Model?


PS-RWM for policy generation, and development evaluations use the corresponding sparse-reward environment. All
remaining experimental settings follow those of the main experiments.

MiniGrid. DoorKey-8 × 8 is natively a sparse-reward task, providing a nonzero reward only upon reaching the goal.
To construct a dense-reward variant, we retain this terminal reward and add potential-based shaping:
                                       rtdense = rtsparse + 0.99Φ(st+1 ) − Φ(st ),
where Φ(s) = −[k + min(d/14, 1)]/3. Here, d is the Manhattan distance to the current subgoal, and k represents task
progress: k = 2 targets the key before acquisition, k = 1 targets the locked door while carrying the matching key, and
k = 0 targets the goal after unlocking. This provides intermediate feedback for approaching subgoals, acquiring the
key, and unlocking the door. The potential is set to zero upon true termination and retained at time-limit truncation.
DQN is trained in the modified dense-reward environment, while PS-RWM receives the corresponding modified
environment code for policy generation and uses the same reward definition during development evaluations. The
shaping computation does not change the policy’s observation interface. All remaining experimental settings follow
those of the main experiments.

Box2D. For LunarLander (no wind) and LunarLander (wind) , we construct sparse-reward variants by remov-
ing intermediate shaping rewards associated with position, velocity, orientation, and ground contact, together with
fuel penalties. Nonterminal transitions receive zero reward, while environment-defined successful and unsuccessful
terminations receive +100 and −100, respectively. Episodes ending solely because of the time limit receive zero reward.
The original dynamics, observation and action interfaces, wind configurations, and termination conditions are preserved.
Under this formulation, the undiscounted episode return is determined entirely by the terminal outcome and takes values
in {−100, 0, 100}. Dense-reward returns additionally accumulate intermediate shaping terms and fuel penalties, so
their numerical values are not directly comparable with sparse-reward returns. In particular, a return of 100 represents
successful completion under the sparse formulation; a lower numerical return than in the dense setting does not
necessarily indicate degraded task performance. PPO is trained in the modified sparse-reward environments, while
PS-RWM receives the corresponding modified environment code for policy generation and uses sparse rewards during
development evaluations. All remaining experimental settings follow those of the main experiments.

A.4.2   Partial Observability
MiniGrid. We evaluate DoorKey-8 × 8, FourRooms, Dynamic-Obstacles-8 × 8, and MemoryS17Random under
three observation settings. The default observation is an egocentric 7 × 7 symbolic view. We reduce this view to 5 × 5
using ViewSizeWrapper, or replace it with a world-aligned full-grid observation using FullyObsWrapper. All settings
use the same subsequent symbolic flattening and mission-encoding procedure. Full observation changes both visibility
and the coordinate representation, while the smaller local view changes the input dimensionality. The environment
dynamics, action spaces, rewards, and episode limits remain unchanged. PS-RWM policies constructed under the
default 7 × 7 setting are directly reused under the alternative settings, and one interaction-free revision is additionally
evaluated for each target setting. The prompt for the One-Round Revision is provided in Appendix B.3.

SMAC. We evaluate 3s_vs_5z, 8m_vs_9m, and 3s5z_vs_3s6z by changing the default sight radius of 9 to either
5 or 15. Entity observations are restricted according to their distance from the observing agent, with enemy and ally
feature rows hidden when the distance is greater than or equal to the specified radius. Observation-vector dimensions,
unit slots, and normalization of distances and relative coordinates by 9 remain fixed. The native shooting range of 6
and available-action masks are also preserved. Consequently, under radius 5, the action mask may still reveal attack
availability for enemies outside the entity-observation radius. Each policy executes using only its agent’s permitted
local inputs and policy-local memory. We compare direct reuse of the default-radius policy with one interaction-free
revision for each altered radius. The prompt for the One-Round Revision is provided in Appendix B.3.

BabyAI. We evaluate the six tasks in Table 11 using the default 7 × 7 local symbolic view and smaller 5 × 5
and 3 × 3 views. The smaller views are obtained through bottom-center cropping of the original local observation,
applied consistently during offline construction or training and subsequent evaluation. PS-RWM receives the cropped
observation directly, whereas learned baselines encode cells outside the retained region as unseen tokens. All view
settings use the same 2,000 expert trajectories per task, as described in Appendix A.2.2; changing the view size
does not change the number or length of these trajectories. For each task and view size, a PS-RWM policy is
independently constructed and frozen before evaluation on 100 shared environment seeds. Baseline training settings
follow Appendix A.2.3. We report success rates and mean episode lengths, including failures and timeouts.



                                                            30
Do We Still Need Reinforcement Learning When We Can Read the World Model?


A.4.3     Generalization to Environment Variations
Tables 18 and 19 summarize the SMAC and MiniGrid environment variants used in the generalization experiments,
respectively. The SMAC variants primarily differ in the numbers of allied and enemy units, while the MiniGrid variants
differ in map size and initialization settings. Initial positions in Table 19 refer to both the agent and obstacles. All other
experimental settings follow the main experiments. Appendix B.3 gives the PS-RWM One-Round Revision prompt
for each target scenario.


Table 18: SMAC variants relative to 8m_vs_9m.                             Table 19: MiniGrid environment variants.
Scenario            Ally Units       Enemy Units        Difficulty        Scenario                                     Initial positions
8m_vs_9m             8 Marines        9 Marines           Hard            Dynamic Obstacles (8 × 8)                         Fixed
5m_vs_6m             5 Marines        6 Marines           Hard            Dynamic Obstacles (16 × 16)                       Fixed
10m_vs_11m          10 Marines        11 Marines          Hard            Dynamic Obstacles (6 × 6, Random)                Random
27m_vs_30m          27 Marines        30 Marines          Hard+           Dynamic Obstacles (5 × 5, Random)                Random



B     Prompts and Policy Interfaces

B.1     Online Policy Synthesis

The SMAC, MPE, MiniGrid, and Box2D sessions in both conditions receive the same English development prompt
below. The task and interface documents specify the scenarios, observation and action formats, and objectives. Source
availability is configured separately.

    Read TASK.md and interface.txt. Implement runnable policy functions for every listed scenario, following the specified
    observation and action interfaces. Use the evaluation entry point to test policies, inspect scores and trajectories, and improve
    the policies accordingly. Do not train models or load task-specific trained weights.
    When you judge that a modified policy is likely to improve performance, first evaluate it for a few dozen episodes. If the results
    suggest an improvement, extend the same frozen policy to a total of 100 episodes.
    End development on a scenario only after reaching its numerical target or receiving a framework stop notice. Then submit
    the version with the highest win rate or mean episode return, as specified in TASK.md, among versions that have completed
    100-episode validation.


B.2     Offline Policy Synthesis: A Representative Maze2D Example

We use the second maze2d-large-v1 construction, analyzed in Appendix D.3, as a representative offline example.
The construction prompt directs the coding agent to three supplied documents: TASK.md defines the task and authorized
materials, interface.txt defines the data and policy interfaces, and RESEARCH_SCHEMA.md specifies the research
report to be submitted. The box below is an English translation of an excerpt from the actual Chinese prompt, with
bookkeeping instructions omitted. The accompanying paragraphs summarize the relevant contents of the three original
documents.

    Read TASK.md, interface.txt, and RESEARCH_SCHEMA.md, and develop a policy using the fixed offline data authorized for
    this run.
    Do not train or fine-tune neural networks. Non-neural fitting, optimization, parameter search, offline validation and selection,
    and planning and rollouts in self-authored approximate models are allowed.
    Do not execute the real environment, native simulator, or evaluator; call environment reset/step; collect online data; evaluate
    candidate policies in the evaluation environment; or request or use external test feedback. Sealing and exporting do not trigger
    testing.
    Save an executable initial policy early. Analyze the available data thoroughly, and group fitting and validation by continuous
    source. Record the model, parameters, objectives, search, validation, and selection rationale. Distinguish recorded transitions,
    model predictions, and offline estimates.
    Static reading is permitted only for source packages explicitly listed in TASK.md. Verify the manifest and record the source-
    reading ledger. Do not execute environment or engine code.



                                                                     31
Do We Still Need Reinforcement Learning When We Can Read the World Model?


TASK.md: task specification and access. The task is maze2d-large-v1, with all 3,999,692 recorded transitions
available through a read-only data file and manifest. The objective is to improve expected undiscounted episode return
using offline evidence. The file identifies the approved package of environment code and configuration for static reading.
It permits non-neural fitting and planning in self-authored approximate models, while prohibiting original-environment
execution, new transition collection, and access to external evaluation feedback. Other runs’ policies and analysis are
outside the authorized inputs. The agent must deliver executable policy code, packaged parameters, research notes, and
reproducible analysis evidence.


interface.txt: data semantics and execution contract. This file describes both the recorded data and the inputs
available when the frozen policy executes. For this dataset, source chunks are preserved; their boundaries do not
by themselves establish environment resets or complete episodes. Missing successors remain missing except where
the next observation can be inferred from confirmed continuity within the same chunk. At runtime, make_policy()
creates a fresh callable or an object with act(context) for each episode. The public inputs and required action have
the following form:
context = {
    "observation": [x, y, vx, vy],
    "step_index": t,
    "previous_reward": previous_reward,              # None at the first step
}
action = [u_x, u_y]                                  # finite values in [-1, 1]
The controller may retain history within the episode, whose limit is 800 steps. Code, fitted parameters, and reference
vectors needed at runtime are packaged with the policy; the original dataset, analysis directory, source package,
environment object, test seed, and network services are unavailable during execution.


RESEARCH_SCHEMA.md: research reporting requirements. This file specifies the evidence and decisions that the
agent must record in policies/RESEARCH.json. The required data_analysis object records the number of distinct
transitions analyzed, fields used, return summaries, and supporting evidence files. Complete episodes and incomplete
fragments are counted separately; when no complete episodes are available, complete-episode return statistics must be
null. The report contains findings and hypotheses; each hypothesis records its evidence, expected effect on return,
proposed change, rationale, and whether it was implemented or rejected. A top-level decision specifies whether
the policy was created, revised, or retained; retaining a policy requires a data-supported reason. Analysis scripts and
supporting statistics accompany the report. The schema structures the record of offline reasoning and policy revision,
leaving the choice of controller to the agent.


B.3     Interaction-Free One-Round Revision


  You are given an existing executable policy {policy.py}, the relevant environment source code {code path}, and a
  description of the target scenario or observation setting. Adapt the policy to the target condition using only these supplied
  materials.
  Read the original policy and identify its assumptions about observation dimensions, coordinate conventions, visibility, action
  semantics, and task mechanics. Revise the policy as needed to operate under the target specification. Preserve the required
  callable interface and use only the runtime inputs explicitly permitted by that specification.
  Description: Target Scenario: {Scenario Name}, Initial setting: {Default setting}, Target setting: {Target setting}.
  Constraints:
      • Do not access previous adaptation candidates, evaluation logs, trajectories, scores, or other performance feedback.
      • Do not execute the environment or simulator, collect interactions, or evaluate candidate policies.
      • Do not execute policy factories or action functions, including tests using synthetic observations.
      • Static source inspection, syntax checks, and AST checks are permitted.
      • Do not train models or load task-specific pretrained weights.
      • The deployed policy may maintain within-episode memory, but must not access hidden environment state or information
        outside its interface.
  Output the final revised policy code file.



                                                               32
Do We Still Need Reinforcement Learning When We Can Read the World Model?


C       Token Usage and Inference Cost

C.1      Accounting Method

Let I, H, and O denote total input, cached input, and output tokens (including reasoning). Using OpenAI’s Standard
API rates for gpt-6-astra of USD 10, 1, and 50 per million uncached input, cached input, and output tokens,1 the
estimated cost is [10(I − H) + H + 50O]/106 USD. Both tables report tokens in millions; input includes cached tokens.
C.2 Online Experiments
Table 20 reports per-scenario means using cumulative token counts through each session’s last complete 100-episode
validation within the 1,600-attempt budget per scenario. For each environment and access condition, we sum tokens
and estimated costs across the three sessions and divide by 12 scenario runs.
                             Table 20: Mean token usage and inference cost per scenario.

                                                                Tokens (M)
             Environment      RWM access                                                       Cost (USD)
                                                    Input          Cached       Output
                              With                12.7374         12.5915        0.0616              17.13
             SMAC
                              Without             13.5621         13.3977        0.0701              18.55
                              With                17.4437         17.2583        0.1412              26.17
             MPE
                              Without              6.3225          6.2193        0.0527               9.88
                              With                 0.4746          0.4558        0.0053               0.91
             MiniGrid
                              Without              0.1948          0.1832        0.0033               0.47
                              With                 8.8775          8.7117        0.0712              13.93
             Box2D
                              Without              5.6531          5.5997        0.0407               8.17

C.3 Offline Experiments
Table 21 reports PS-RWM’s per-scenario means for the main offline experiments.
                      Table 21: Mean token usage and inference cost per offline scenario.

                                                               Tokens (M)
             Benchmark        Scenarios                                                        Cost (USD)
                                               Input          Cached input       Output
             Maze2D                     3     2.4874                2.3934       0.0590               6.28
             AntMaze                    6     5.7849                5.4517       0.0924              13.40
             HalfCheetah                3     3.0942                2.9751       0.0509               6.71
             Hopper                     3     3.1428                3.0474       0.0495               6.48
             Walker2d                   3     4.5862                4.4482       0.0559               8.62
             Adroit                     6     4.1655                4.0546       0.0634               8.33
             Kitchen                    2     3.5028                3.3638       0.0523               7.37
             BabyAI                     6     0.9553                0.9010       0.0329               3.09



D       Policy Construction Case Studies

The first three cases examine three decisions in offline policy construction: which recorded behaviors should support
action prediction, which validation errors should govern selection, and how a dynamics model can guide controller
design. Each case connects offline evidence to a design judgment, its implementation, and the subsequent checks and
limitations. The LLM specifies the procedure, numerical routines fit the non-neural models, and the frozen program
executes the resulting rules.
The FourRooms and Kitchen cases expand the online and offline examples in Section 6.2, showing how environment
rules enter map inference and the organization of demonstrations.


    1
        https://developers.openai.com/api/docs/models/gpt-6-astra


                                                         33
Do We Still Need Reinforcement Learning When We Can Read the World Model?


D.1   Hopper: Defining the Behavior to Learn

We compare two hopper-medium-replay-v2 constructions: Run A is the final internal revision v3 in policy, and
Run B is the final internal revision v2 in policy-2. Their first documented divergence appeared in the scripts defining
the fitting samples, before the final regression settings were chosen.

  Case 1. Same task, different construction choices
  User (task summary). Construct a non-neural Hopper policy from the fixed offline data, without environment testing during
  construction.
  LLM, Run A (decision summary). Longer source segments with higher mean reward improved grouped action fitting. Limit
  local extrapolation far from the references with a distance-based kernel fallback.
  Policy A. Local regression based on sustained recorded behavior, with a fallback outside well-supported states.
  LLM, Run B (decision summary). High immediate reward can accompany poor subsequent behavior. Use recorded
  continuation quality to guide reference sampling and model selection, while retaining posture and velocity information.
  Policy B. Local regression supported by uniform references and favorable short continuations.



From offline evidence to the policy. Run A drew 48,000 references from source segments lasting at least 400 steps
with mean reward at least 2.5. Run B combined 6,000 uniform references with 18,000 references sampled using rewards
over at most 100 recorded steps. Thus, Run A prioritized evidence of sustained behavior, while Run B combined broad
coverage with favorable local continuations. Run A’s final revision added a distance-dependent kernel fallback to local
affine regression. In Run B, continuation quality affected sampling and selection; its final local regression did not apply
an additional quality weight at execution. The two procedures therefore encoded different judgments about which
recorded behaviors should guide the controller.
Frozen evaluation and limitations. The two pro-            Table 22: Frozen-policy evaluation on Hopper.
grams were evaluated on the same 100 environment
seeds, with the same recorded environment versions         Metric                             Run A (v3)            Run B (v2)
and 1,000-step episode limit. Run B obtained lower
                                                           D4RL normalized score                    45.81                12.52
return and shorter episodes:
                                                           Mean episode length                     465.88               190.39

The case describes two independently constructed policies, and locates a concrete LLM contribution in defining the
behavioral evidence used for action prediction; neither definition guarantees sustained control under the policy’s own
actions.


D.2   Walker2d: Choosing Which Errors Govern Selection

This case examines the final internal revision of walker2d-medium-replay-v2. It illustrates how the interpretation
of offline validation determines which candidate is accepted.

  Case 2. From a failure example to a selection rule
  User (task summary). Construct a non-neural Walker2d policy using the fixed replay data.
  LLM, analysis (decision summary). Immediate reward can remain high just before termination. Use recorded 100-step
  continuations to assess behavioral quality.
  LLM, selection (decision summary). Prioritize action-prediction accuracy on states with high recorded continuation returns,
  while retaining smaller overall and near-rest error terms in the development score.
  Resulting policy. A blend of 25% Gaussian-kernel and 75% local affine regression, emphasizing imitation of actions followed
  by favorable continuations.



Selection criterion and implementation. High-return states were defined using a recorded 100-step continuation
score at or above the fitting set’s 75th percentile. The selection score was the action MSE on these development states
plus 0.1 times overall MSE and 0.1 times near-rest MSE.


                                                               34
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Relative to an unweighted kernel baseline, the se-         Table 23: Action prediction errors for Walker2d.
lected blend reduced action-prediction error on
states with high recorded 100-step continuation            Action MSE                                Baseline            Selected
returns and slightly reduced near-rest error on
                                                           High-return states, development             0.0858             0.0727
the development set, while increasing overall er-
                                                           All states, development                     0.1649             0.1723
ror. These were comparisons against recorded
                                                           Near-rest states, development               0.2595             0.2578
actions, not measurements of the candidates’
environment returns.                                       Near-rest states, separate audit            0.3227             0.3763

Offline audit and limitations. Near-rest states were a proxy for startup conditions, not certified environment resets.
The separate audit found worse action-prediction error on this subset, and no parameters were revised afterward. Its
records had already been used for descriptive analysis, so it was not a fully blind test. Startup-like states were included
in selection, but their development error did not capture all of the difficulties revealed by the audit. Accurate imitation
on recorded inputs does not establish that the controller can reach and maintain favorable states under its own actions.

Frozen evaluation. The selected controller obtained a D4RL normalized score of 3.72 and a mean episode length of
186.45 across 100 episodes. The evaluation reward formula also permits a diagnostic of its motion. With unnormalized
episode return R, episode length T , step duration ∆t, and six controls bounded by [−1, 1], net displacement satisfies
                                                                           
                                          xT − x0 ≤ ∆t R − T + 0.006T .
This upper bound was negative in 67 episodes, establishing backward net displacement in those episodes. The result
exposes a gap between improved action imitation on high-return states and actual control. It does not identify a single
cause or establish that the unweighted baseline would have achieved a better environment score.

D.3   Maze2D: Using Dynamics to Guide Controller Selection

This case examines the second maze2d-large-v1 construction. It is the controller excerpted in Listing 2. The first
construction discussed in Section 7.1 is a separate program. Here, the coding agent fitted a non-neural motion model to
support development-time predictions and parameter selection.

  Case 3. From transition analysis to model-based selection
  User (task summary). Construct a non-neural Maze2D policy from fixed offline data and readable environment rules, without
  executing the environment.
  LLM, analysis (decision summary). Recorded rewards align with the current position, while environment rewards are
  computed after the action. Preserve the recorded labels for data analysis and use predicted next positions to score candidate
  motions. Estimate how far the point travels while braking.
  LLM, selection (decision summary). Compare controllers from historical starting states in the fitted model. Account for late
  arrival and wall proximity, and check whether performance persists when the assumed action gain changes.
  Resulting policy. Graph-based navigation with initial braking, turn-speed feedback, and goal holding; the selected program
  executes these rules without running model rollouts at deployment.


Offline evidence and its interpretation. The scripts scanned 3,999,692 records, while the construction dialogue
displayed 52 distinct records. The 16,726 fragments shared boundary observations and were conservatively treated
as one continuous source, not independent episodes. Stored rewards matched the position on the same row, whereas
the environment computes reward at the position reached after an action. This distinction matters when assessing a
new controller: the reward attached to a recorded state cannot be treated as the observed consequence of a candidate
action. The construction retained the original labels for trajectory analysis and used predicted next positions to compute
rewards in its own model.

From a fitted model to control rules. The agent fitted a linear velocity update by least squares on 3,931,717
free-space transitions with successors in the same fragment, excluding anomalous fragment-initial rows. The resulting
non-neural model combines velocity decay and action gain with a position update; it does not use a neural network or
execute the original environment. In this model, reducing an axis velocity from 5 to 0.25 units per second took about 20
steps and covered 0.48 units. This predicted stopping distance motivated braking before turns and the goal, rather than
waiting until the waypoint was reached. Model failures from high-speed initial states also motivated an initial braking
phase. The controller then follows geometric waypoints and uses position and velocity feedback to settle near the goal
center, where each remaining step can earn reward.


                                                               35
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Selection criterion. For the final selection, the agent compared nine existing candidates from 2,970 historical starting
observations at the nominal model action gain and at gains 10% below and above it. For each candidate, it used the
lowest weighted predicted return across these gain settings, with penalties for late arrival and insufficient wall clearance.
This criterion selected an additional planning margin of 0.12 units rather than 0.08. The perturbations were a sensitivity
check on an assumed model parameter, not a statistical confidence interval. All of these scores were model predictions
used during construction; no candidate environment evaluation was available for selection.

Frozen evaluation and limitations. After freezing, the frozen controller program achieved a mean D4RL normalized
score of 240.01 over 100 environment seeds. It is one of the three policies summarized in Table 2; its score was not
returned to construction. The fitted model describes free-space motion but does not resolve collision impulses or
contact forces; near-wall failures were represented by a geometric risk cutoff. Fitting and internal checks also used
the same continuous data source. Consequently, the selection procedure addresses identified model and geometric
risks without establishing generalization to independent data or reliable control near contacts. The case shows how the
LLM’s interpretation of data and choice of a prediction-based criterion became concrete control rules, while keeping
model-based selection separate from frozen-policy performance.

D.4   FourRooms: Inferring Unobserved Structure

Across the three selected programs with RWM access, FourRooms geometry is represented by candidate wall and
doorway layouts that are updated as observations arrive. All three use these structural predictions to guide exploration.
Two also allow inferred free cells in route planning; the third plans routes through observed cells and uses the layout
model to choose informative exploration targets. The three selected programs without RWM access build their maps
from observed cells and search toward unknown-facing frontiers. The archived development histories for all three
programs with RWM access record inspection of the FourRooms generator before these layout rules were implemented.
Figure 10 illustrates the distinction using two selected programs given the same initial public observation. Once an
opening is observed, the rule that each internal wall segment has one opening identifies the four orange cells as walls in
the program with RWM access. The program without access retains these cells as unknown. The displayed game frame
is a native render reconstructed from an archived reset. The corresponding original episodes have identical initial public
observations but different complete maps; the figure compares their map interpretations on one reference frame. Both
programs act through the shared local-observation interface described in Appendix A.3.
Table 24 summarizes the original complete development vali-          Table 24: Mean actions in FourRooms validation.
dation of each selected program. Each session contributes 100
episodes, and all six programs achieve 100% success. Pooling                                           Session
                                                                      RWM access
the three sessions gives mean execution lengths of 28.40 actions                                                        All
                                                                                                   1        2     3
with RWM access and 34.39 without access. The conditions use
different recorded validation seed sets. Success rate determined      With                    30.56 25.73 28.91 28.40
development termination; the action counts describe execution         Without                 35.77 29.09 38.31 34.39
of the selected programs.
                                                                     Each session contributes 100 episodes with 100% success.

D.5   Kitchen: Organizing Demonstrations with Source Rules

The comparison conditions are described in Appendix A.3.2.
The D4RL registration assigns Complete and Partial the same environment and four scoring targets. Listing 3 condenses
the parts of the implementation that connect an action, the ensuing observation, and the task reward. The Kitchen
interface supplies nine normalized action components. The robot controller converts these to joint position requests
using its last observed joint positions and its calibrated bounds. The physics engine then advances the robot and objects.
The next public observation contains nine robot positions, 21 object coordinates, and 30 goal coordinates. The Kitchen
task code defines reference configurations for seven objects. Four are active goals in these two tasks. The environment
starts each episode with all four pending, awards one point per newly completed goal, and ends the task once none
remain. The registered time limit is 280 steps.

From object completions to demonstration intervals. The third construction with RWM access applied the same
distance test to every recorded observation for each of the seven objects. This makes an operation such as reaching the
bottom burner’s reference configuration identifiable even though the task awards no point for it. Listing 4 condenses
the two archived fitting routines, inspect_families.py and fit_policy.py. Each first completion closes the
preceding interval. A target completion contributes the recorded observation–action pairs in that interval to its reference


                                                            36
Do We Still Need Reinforcement Learning When We Can Read the World Model?


Listing 3 Condensed D4RL Kitchen v0 action and task rules; object indices refer to public observations.
import numpy as np

objects = {             # observation indices, reference configuration
    "bottom burner": ([11, 12], [-0.88, -0.01]),
    "top burner":    ([15, 16], [-0.92, -0.01]),
    "light switch": ([17, 18], [-0.69, -0.05]),
    "slide cabinet": ([19], [0.37]),
    "hinge cabinet": ([20, 21], [0.0, 1.45]),
    "microwave":     ([22], [-0.75]),
    "kettle":        (list(range(23, 30)), [-0.23, 0.75, 1.62, 0.99, 0, 0, -0.06]),
}
targets = ("microwave", "kettle", "light switch", "slide cabinet")

def position_request(action, last_q, vel_bounds, pos_bounds, dt):
    velocity = np.clip(2 * np.clip(action, -1, 1), *vel_bounds.T)
    return np.clip(last_q + dt * velocity, *pos_bounds.T)

def at_goal(obs, name):
    indices, goal = objects[name]
    return np.linalg.norm(obs[..., indices] - goal, axis=-1) < 0.30

def score_step(next_obs, pending):       # initially set(targets)
    reached = {name for name in pending if at_goal(next_obs, name)}
    remaining = pending - reached
    return len(reached), remaining, not remaining



set. A burner or hinge-cabinet completion also closes the interval, so its actions cannot enter the following target’s set.
Actions after the last observed completion receive no label.

Listing 4 Offline sample selection in the third Partial run with RWM access; each call takes a time-ordered segment.
def reference_intervals(observations):
    events = []
    for name in objects:
        hits = np.flatnonzero(at_goal(observations, name))
        if hits.size:
            events.append((int(hits[0]), name))

      start = 0
      for stop, name in sorted(events, key=lambda event: event[0]):
          if name in targets:
              yield name, slice(start, stop)    # actions before the hit
          start = stop                         # advance for every object


In Partial segment 22 the microwave first reaches its goal at step 51 and the bottom burner at step 120. In segment 109
the corresponding events are the microwave at step 45 and the kettle at step 87. Applying Listing 4 gives action rows
5,453–5,521 and 24,548–24,589, respectively, in the original Partial file (inclusive, zero-based). The archived kettle
reference set contains only the latter of these two intervals. The label describes the observed outcome of a sequence of
actions. Judging the necessity of any individual action would require evidence about alternative actions at the same state.
At execution, the policy has only the current public observation and its episode history. It remembers which targets have
reached tolerance, then retrieves nearby examples for the next unfinished target to predict its nine action components.


E     Policy Implementations and Reproducibility Materials

E.1    Materials and Code Index

Complete SMAC implementations are given in Appendix E.2.        The source-access comparisons are ex-
panded in Appendices D.4 and D.5. Figures 8 and 10 illustrate online policy revision and the FourRooms
source-access example, respectively.


                                                            37
Do We Still Need Reinforcement Learning When We Can Read the World Model?


E.2     SMAC Policy Functions

E.2.1    3s5z_vs_3s6z

The complete PS-RWM policy below is used in Figure 5(a) and excerpted in Listing 1. Each unit runs its own copy,
maintains its own memory, and selects one action using its local observation, legal-action mask, and previous action.
Listing 5 Complete synthesized per-unit policy function for 3s5z_vs_3s6z.
import math

DIRECTIONS = {2: (0., 1.), 3: (0., -1.), 4: (1., 0.), 5: (-1., 0.)}


def make_policy(agent_id):
    tick = 0
    last_shot = -100
    old_hp = None
    retreat_until = -1
    last_move = 5
    search_vector = None
    previous_enemies = {}
    stuck = 0
    escape_axis = None
    enemy_memory = {}
    last_rows = {}
    missing = 0
    sweep_direction = 5 if agent_id % 2 else 4
    lane_direction = 3 if agent_id % 3 else 2
    lane_steps = 0

      def act(context):
          nonlocal tick, last_shot, old_hp, retreat_until, last_move, search_vector, previous_enemies
      , stuck, escape_axis
          nonlocal enemy_memory, last_rows, missing, sweep_direction, lane_direction, lane_steps
          obs = context[’observation’]
          avail = context[’avail_actions’]
          tick += 1
          if avail[0]:
              return 0
          size = len(obs)
          if size == 48:
              ne, na, ew, aw, own = 5, 3, 6, 6, 2
          elif size == 85:
              ne, na, ew, aw, own = 9, 8, 5, 5, 1
          elif size == 136:
              ne, na, ew, aw, own = 9, 8, 8, 8, 4
          else:
              ne, na, ew, aw, own = 24, 6, 5, 6, 2
          enemies = []
          for i in range(ne):
              r = obs[4+i*ew:4+(i+1)*ew]
              if r[1] > 0:
                  enemies.append((i, r))
          allies = []
          offset = 4 + ne*ew
          for i in range(na-1):
              r = obs[offset+i*aw:offset+(i+1)*aw]
              if r[0]:
                  allies.append(r)
          hp = float(obs[-own])
          shield = float(obs[-own+1]) if own > 1 else 0.
          damage = old_hp is not None and hp < old_hp - .001
          old_hp = hp
          stalker = size == 48 or (size == 136 and obs[-2] > .5)


                                                         38
Do We Still Need Reinforcement Learning When We Can Read the World Model?


        marine = size == 85
        targets = [(i, r) for i, r in enemies if avail[6+i]]

        last = context.get(’last_action’, [])
        prior_action = max(range(len(last)), key=lambda i:last[i]) if any(last) else 1
        dx = dy = 0.
        if prior_action in DIRECTIONS:
            speed = 1.4 if stalker else 1.125
            dx, dy = (v*speed for v in DIRECTIONS[prior_action])
        elif not stalker and prior_action >= 6 and prior_action-6 in last_rows:
            row = last_rows[prior_action-6]
            distance = row[1]*9
            travel = min(1.125, max(0., distance-1.05))
            if distance:
                dx, dy = row[2]*9*travel/distance, row[3]*9*travel/distance
        enemy_memory = {i:(x-dx,y-dy,seen) for i,(x,y,seen) in enemy_memory.items()}
        visible = {i for i,_ in enemies}
        for i,row in last_rows.items():
            if i not in visible and row[1]*9 < 7.2:
                enemy_memory.pop(i,None)
        for i,row in enemies:
            enemy_memory[i] = (row[2]*9,row[3]*9,tick)
        last_rows = {i:list(row) for i,row in enemies}

        def move(vx, vy, away=False):
            nonlocal last_move
            choices = []
            for a, (dx, dy) in DIRECTIONS.items():
                if not avail[a]:
                    continue
                score = dx*vx + dy*vy
                if away and escape_axis is not None and ((a in (2,3)) == (escape_axis in (2,3))):
                    continue
                if away:
                    for _, r in enemies:
                        d = math.hypot(r[2]*9-dx*1.25, r[3]*9-dy*1.25)
                        score -= 4. / max(.35, d)**2
                for r in allies:
                    d = math.hypot(r[2]*9-dx*1.25, r[3]*9-dy*1.25)
                    score -= .15 / max(.3, d)**2
                score += .02*(a == last_move)
                choices.append((score, a))
            if not choices:
                return 1
            last_move = max(choices)[1]
            return last_move

        missing = 0 if enemies else missing + 1
        if enemies:
            seen_id, seen = min(enemies, key=lambda e:e[1][1])
            search_vector = (seen[2], seen[3])
            last = context.get("last_action", [])
            prior_action = max(range(len(last)), key=lambda i:last[i]) if any(last) else 1
            previous = previous_enemies.get(seen_id)
            if stalker and seen[1]*9 < 1.6 and prior_action in DIRECTIONS and previous is not None
    and math.hypot(seen[2]-previous[0],seen[3]-previous[1])<.03:
                stuck += 1
            else:stuck=0
            escape_axis = prior_action if stuck >= 2 else None
            previous_enemies = {i:(r[2],r[3]) for i,r in enemies}
        if size == 136 and not stalker and tick <= 6:
            return 2 if avail[2] else 1
        if size == 136 and not stalker and tick <= 14:
            return 4 if avail[4] else 1
        if not enemies:


                                                  39
Do We Still Need Reinforcement Learning When We Can Read the World Model?


            if missing >= 8 and tick > 25:
                if lane_steps:
                    if not avail[lane_direction]:
                        lane_direction = 2 if lane_direction == 3 else 3
                    lane_steps -= 1
                    return lane_direction if avail[lane_direction] else 1
                if avail[sweep_direction]:
                    return sweep_direction
                sweep_direction = 4 if sweep_direction == 5 else 5
                lane_steps = 6
                if not avail[lane_direction]:
                    lane_direction = 2 if lane_direction == 3 else 3
                return lane_direction if avail[lane_direction] else 1
            while enemy_memory:
                i = min(enemy_memory,key=lambda j:math.hypot(*enemy_memory[j][:2]))
                x,y,seen = enemy_memory[i]
                if math.hypot(x,y)<2.5 and tick-seen>2:
                    del enemy_memory[i]
                    continue
                projections = [x*dx+y*dy for a,(dx,dy) in DIRECTIONS.items() if avail[a]]
                if not projections or max(projections)<=0:
                    del enemy_memory[i]
                    continue
                return move(x,y)
            if search_vector is not None:
                vx,vy=search_vector
                a=move(vx,vy)
                dx,dy=DIRECTIONS.get(a,(0,0))
                if vx*dx+vy*dy<=0:search_vector=(dx,dy)
                return a
            if allies and min(r[1] for r in allies) > .45:
                return move(sum(r[2] for r in allies), sum(r[3] for r in allies))
            return (4 if avail[4] else (5 if avail[5] else (2 if avail[2] else 1))) if tick < 70
    else (5 if avail[5] else (2 if avail[2] else 1))
        nearest = min(enemies, key=lambda e:e[1][1])[1]
        dist = nearest[1]*9
        if stalker:
            kite = dist < 2.8 or (tick-last_shot < 4 and dist < 5.7)
            if size == 136:
                melee = [r for _,r in enemies if r[6] > .5]
                danger = min((r[1]*9 for r in melee), default=9.)
                kite = danger < 2.8 or (tick-last_shot < 4 and danger < 5.7)
            if kite:
                vx = vy = 0.
                for _, r in enemies:
                    w = 1./max(.1, r[1]*9)**2
                    vx -= r[2]*9*w
                    vy -= r[3]*9*w
                return move(vx, vy - (.35 if tick < 25 else 0), True)
        if marine and damage and hp < .57 and len(allies) >= 2:
            retreat_until = tick+2
        if marine and tick < retreat_until and dist < 6.5:
            return move(-nearest[2], -nearest[3], True)

        if size == 136 and not stalker:
            ranged = [(i,r) for i,r in enemies if r[7] > .5]
            if ranged:
                enemy = min(ranged, key=lambda e:e[1][4]*.2+e[1][5]*.1+e[1][1]*2)
                if avail[6+enemy[0]]:return 6+enemy[0]
                return move(enemy[1][2]*9, enemy[1][3]*9)
            if tick < 25:return 4 if avail[4] else 1
        if targets:
            def target_score(item):
                i, r = item
                health = r[4] + (.5*r[5] if ew in (6,8) else 0.)


                                                  40
Do We Still Need Reinforcement Learning When We Can Read the World Model?


                 if stalker or marine:
                     support = sum(math.hypot(r[2]-a[2],r[3]-a[3]) < .65 for a in allies)
                     return health*1.6 + r[1]*.7 - support*.08 + i*.005
                 return r[1]*4 + health*.3 + i*.001
             target = min(targets,key=target_score)[0]
             if stalker and tick-last_shot >= 4:
                 last_shot = tick
             return 6+target
         return move(nearest[2],nearest[3])

    return act


E.2.2   3s_vs_5z
Listing 6 Complete synthesized per-unit policy for 3s_vs_5z.
import math


def make_policy(agent_id):
    tick = 0
    last_shot = -10
    last_move = 5
    turn = 2 if agent_id != 0 else 3

    def act(context):
        nonlocal tick, last_shot, last_move
        tick += 1
        obs = context[’observation’]
        avail = context[’avail_actions’]
        if avail[0]:
            return 0
        enemies = [(i, obs[4+6*i:10+6*i]) for i in range(5)]
        enemies = [(i, r) for i, r in enemies if r[4] > 0]
        legal = [(i, r) for i, r in enemies if avail[6+i]]
        nearest = min((r[1]*9 for _, r in enemies), default=99)
        if legal and tick-last_shot >= 5:
            target = min(legal, key=lambda ir: ir[1][4]*100+ir[1][5]*50+ir[0]*0.1)
            last_shot = tick
            return 6+target[0]
        directions = {2:(0,1),3:(0,-1),4:(1,0),5:(-1,0)}
        if enemies and (nearest < 6.3 or legal):
            def score(a):
                dx, dy = directions[a]
                distances = [math.hypot(r[2]*9-dx, r[3]*9-dy) for _, r in enemies]
                result = min(distances) + 0.12*sum(distances)/len(distances)
                result += 0.15*(a == last_move) + 0.03*(a == turn)
                return result
            action = max((a for a in directions if avail[a]),key=score,default=1)
            last_move = action
            return action
        if enemies:
            target = min(enemies,key=lambda ir:ir[1][1])[1]
            action = max((a for a in directions if avail[a]),key=lambda a:directions[a][0]*target
    [2]+directions[a][1]*target[3],default=1)
            last_move = action
            return action
        return 4 if avail[4] else 1
    return act


E.2.3   8m_vs_9m
Listing 7 Complete synthesized per-unit policy for 8m_vs_9m.


                                                       41
Do We Still Need Reinforcement Learning When We Can Read the World Model?


import math


def make_policy(agent_id):
    tick=0
    previous_hp=1.0
    last_shot=-10
    team_previous_hp={i:1.0 for i in range(8)}
    rank=[6,2,1,3,5,4,0,7].index(agent_id)
    def act(context):
        nonlocal tick,previous_hp,last_shot
        tick+=1
        obs,av=context[’observation’],context[’avail_actions’]
        if av[0]:
            return 0
        hp=obs[-1]
        damage=previous_hp-hp
        previous_hp=hp
        enemies=[(i,obs[4+5*i:9+5*i]) for i in range(9)]
        enemies=[(i,r) for i,r in enemies if r[4]>0]
        allies=[obs[49+5*j:54+5*j] for j in range(7)]
        allies=[r for r in allies if r[0]]
        team={agent_id:(0.0,0.0,hp,damage>0)}
        for j in range(7):
            r=obs[49+5*j:54+5*j]
            aid=j if j<agent_id else j+1
            if r[0]:
                team[aid]=(r[2]*9,r[3]*9,r[4],r[4]<team_previous_hp.get(aid,r[4]))
                team_previous_hp[aid]=r[4]
        directions={1:(0,0),2:(0,1),3:(0,-1),4:(1,0),5:(-1,0)}
        legal=[(i,r) for i,r in enemies if av[6+i]]
        if tick==4 and agent_id==5 and av[2]:
            behind=obs[64:69]
            if behind[0] and -1.2<behind[2]*9<0 and abs(behind[3]*9)<0.3:
                return 2
        if tick<=4 and not legal:
            cx=sum(r[2]*9 for r in allies)/(len(allies)+1)
            cy=sum(r[3]*9 for r in allies)/(len(allies)+1)
            ty=cy+(rank-3.5)*0.8
            tx=cx+abs(rank-3.5)*0.2-0.35
            def formation(a):
                dx,dy=directions[a]
                x,y=dx*1.1,dy*1.1
                score=-(x-tx)**2-(y-ty)**2
                for r in allies:
                    dist=math.hypot(x-r[2]*9,y-r[3]*9)
                    score-=2*max(0,0.65-dist)
                return score
            return max((a for a in directions if av[a]),key=formation)
        nearest=min((r[1]*9 for _,r in enemies),default=99)
        mean_hp=(hp+sum(r[4] for r in allies))/(len(allies)+1)
        if enemies and hp<0.55 and hp<mean_hp-0.1 and damage>0 and nearest<5.8 and tick-last_shot
    <2:
            return max((a for a in range(2,6) if av[a]),key=lambda a:min(math.hypot(r[2]*9-
    directions[a][0],r[3]*9-directions[a][1]) for _,r in enemies),default=1)
        if enemies and hp>0.85 and mean_hp<0.75 and 5.0<nearest<6.2:
            fresh=[]
            for aid,(x,y,ahp,hit) in team.items():
                distance=min(math.hypot(r[2]*9-x,r[3]*9-y) for i,r in enemies)
                if ahp>0.85 and 5.0<distance<6.2:
                    fresh.append(aid)
            center_y=sum(unit[1] for unit in team.values())/len(team)
            leader=min(fresh,key=lambda aid:(-team[aid][2],abs(team[aid][1]-center_y),aid)) if
    fresh else None
            if agent_id==leader:


                                                  42
Do We Still Need Reinforcement Learning When We Can Read the World Model?


                r=min(enemies,key=lambda ir:ir[1][1])[1]
                def reinforce(a):
                    dx,dy=directions[a]
                    x,y=dx*1.1,dy*1.1
                    return -math.hypot(r[2]*9-x,r[3]*9-y)-6*sum(max(0,0.75-math.hypot(x-ar[2]*9,y-
    ar[3]*9)) for ar in allies)
                return max((a for a in range(2,6) if av[a]),key=reinforce,default=1)
        if legal:
            positions={agent_id:(0.0,0.0)}
            for j in range(7):
                r=obs[49+5*j:54+5*j]
                if r[0]:
                    positions[j if j<agent_id else j+1]=(r[2]*9,r[3]*9)
            remaining={i:r[4]*45+1.0 for i,r in enemies}
            coverage={i:sum(math.hypot(x-r[2]*9,y-r[3]*9)<5.8 for x,y in positions.values()) for i,
    r in enemies}
            for aid in sorted(positions):
                x,y=positions[aid]
                ahp,hit=team[aid][2:]
                enemy_distance=min(math.hypot(x-r[2]*9,y-r[3]*9) for i,r in enemies)
                if aid!=agent_id and ahp<0.55 and ahp<mean_hp-0.1 and hit and enemy_distance<5.8:
                    continue
                options=[(i,r) for i,r in enemies if (av[6+i] if aid==agent_id else math.hypot(x-r
    [2]*9,y-r[3]*9)<5.8)]
                if not options:
                    continue
                live=[(i,r) for i,r in options if remaining[i]>0.01]
                i,r=min(live or options,key=lambda ir:remaining[ir[0]]-coverage[ir[0]]*3+ir
    [0]*0.01)
                if aid==agent_id:
                    if tick-last_shot>=2:
                        last_shot=tick
                    return 6+i
                # A Marine fires about every two decisions. Reserving half
                # a shot per teammate tolerates unobserved weapon cooldowns.
                remaining[i]-=3
        if enemies:
            r=min(enemies,key=lambda ir:ir[1][1])[1]
            return max((a for a in range(2,6) if av[a]),key=lambda a:directions[a][0]*r[2]+
    directions[a][1]*r[3],default=1)
        return 4 if av[4] else 1
    return act


E.2.4   corridor
Listing 8 Complete synthesized per-unit policy for corridor.
def make_policy(agent_id):
    tick=0
    def act(context):
        nonlocal tick
        tick+=1
        o=context[’observation’];av=context[’avail_actions’]
        if av[0]:return 0
        if tick==1:
            direction=[5,5,3,4,4,4][agent_id]
            return direction if av[direction] else 1
        if tick==2 and agent_id==5:
            return 4 if av[4] else 1
        near=min((o[5+i*5]*9 for i in range(24) if o[5+i*5]>0),default=99)
        if tick<=12 and near>1.1:
            return 3 if av[3] else 1
        targets=[(i,o[4+i*5:9+i*5]) for i in range(24) if av[6+i]]
        if targets:
            return 6+min(targets,key=lambda e:max(0,e[1][1]*9-1)*10+e[1][4])[0]


                                                       43
Do We Still Need Reinforcement Learning When We Can Read the World Model?


        if tick<30:return 1
        return 2 if av[2] else 4 if av[4] else 1
    return act




                                                   44

