# Training Reasoning Models in Simulation to Natively Use Real Robots
> PDF pinned (not copied): https://arxiv.org/pdf/2611.18562v1 — work/source.pdf is 2531332 bytes (> 2 MB limit), see /Users/sergii/.local/share/agentic_factory/distill/dec-distill-03-1796363249/.
Source: https://arxiv.org/pdf/2611.18562v1
Kind: pdf
Fetched: 2026-12-04T05:47:30.770756+00:00
Tool: pdftotext

                                                        Training Reasoning Models in Simulation to Natively Use Real Robots


                                                   Jiaming Tang * 1 5 † Zhuoyang Zhang * 1 Junxian Guo * 1 ‡ Fangzhou Zhao 2 5 Yilong Zhao 2 Zekai Li 3
                                                                   Xingyang Li 1 Yuyang Zhao 4 Song Bian 4 Zhijian Liu 3 5 Song Han 1 4
                                                                              https://github.com/mit-han-lab/pear


                                            Input                                                                                                                           Output
                                            Task instruction                   “Draw a simple line drawing of the attached picture …”
                                                                                                                                                                            Action end-effector pose




arXiv:2611.18562v1 [cs.RO] 13 Nov 2026
                                                                                                                                                                              {"left_arm": {"x": 0.0, "y": 0.0, "z": 10.0,
                                            Robot description                  dual-arm YAM and its workspace                                                                                                                                        IK +
                                                                                                                                                                                   "roll": 0.0, "pitch": 0.0, "yaw": 0.0},
                                            Observation                              camera frames           arm state                                                                                                                               controller
                                                                                                                                                                                  ..., "left_gripper": {"width": 0.0}, ...}




                                            Robot-use RL in simulation                                                                                                                                                                     Real-world deployment
                                                                                                                                                       in            out


                                                   Isaac Gym
                                                                                                              and more                    Robot-Use Agent
                                                                         rollouts             reward
                                                                                                                                           observe          reason          act
                                                                                                                                  train                                                sim to
                                               Success on LIBERO during RL (%)
                                                                                                                                                                                        real
                                               100
                                                            LIBERO-Goal, Spatial, Object                 + LIBERO-Long
                                                                                                                          74.4%
                                                   50
                                                            1.6%
                                                    0
                                                        0              50            100        150           200         step




                                            LIBERO                                           Instruction following                        Robustness                                       Transfer                                           General capabilities
                                            Frontier VLMs, by effort                         Same scene, different task                   Both trained on LIBERO only                      Tested where it was never trained                  Before and after RL
                                                                                                                                                                     π0.5     Ours              Base        Ours, before training on it                AIME
                                                                                                                                            96.9                                                                                                       GPQA
                                                                     74.4 76.2 80.6                                                                                                                                                                 IFBench
                                                                                                                                                                                                                                    60.0           LiveCode
                                                                                                                    57.4
                                                    48.1 49.3                                                                                                                                                                                  RealWorldQA
                                                                                                                                                                            62.1                     39.0          39.9                                ERQA
                                                                                                                                            74.4
                                                                                                                                                                                                                                                      MMMU
                                                                                                                                                                                                               10.7                            MMMU-Pro S
                                             1.6                                                      0.75                                                                  53.3               0.4                            0.0
                                                                                                                                                                                                                                               MMMU-Pro V
                                            Base    Sol Astra Ours Sol Astra                          π0.5          Ours                    LIBERO      LIBERO-Plus LIBERO-Pro            Unseen tasks        New robot     Real world                        0      50    100
                                                    med. med. xhigh max max                                                               trained on       unseen     unseen              LIBERO-Long RoboDojo pickup real robot
                                                                                                                                                                                                                                                          Base      Ours



                                         Figure 1. Overview of robot-use reinforcement learning (RURL). Like a computer-use agent, the robot-use agent (RUA) observes the
                                         scene, reasons in a chain of thought, and generates the next end-effector pose (top). It is trained with reinforcement learning entirely
                                         in simulation (left) and deployed on a real robot (right). The logos show examples of simulators and open-weight models; we train
                                         Qwen3.8-27B in LIBERO and RoboDojo. Bottom: results on LIBERO, instruction following, robustness, transfer to unseen tasks, a new
                                         robot and the real world, and general capabilities, all without a harness.

                                                                                           Abstract                                                                           pable. We show that an open-weight 27B rea-
                                                                                                                                                                              soning model can be trained to use real robots
                                                   Robot-use agents (RUAs) have emerged as a                                                                                  natively through reinforcement learning, entirely
                                                   promising approach to general-purpose robot con-                                                                           in simulation and without demonstrations. Like a
                                                   trol. However, strong performance has so far been                                                                          computer-use agent (CUA), the model observes
                                                   achieved only by frontier proprietary models such                                                                          the environment, reasons in a chain of thought,
                                                   as GPT-6 Astra and Claude Fable 5.2, whereas                                                                               and generates the next end-effector pose, with-
                                                   open-weight models remain substantially less ca-                                                                           out any harness. We build a Post-training En-
                                            *
                                                                                                                                                                              gine for Agentic Robotics (PEAR) and use it to
                                              Equal contribution † Part of this work was done during an intern-                                                               train the model on simulated robot tasks at scale
                                         ship at Inco AI. ‡ Part of this work was done during an internship
                                         at NVIDIA. 1 MIT 2 UC Berkeley 3 UCSD 4 NVIDIA 5 Inco AI.
                                                                                                                                                                              with robot-use reinforcement learning (RURL),
                                         Correspondence to: Song Han <songhan@mit.edu>.                                                                                       mirroring how frontier models acquire computer
                                                                                                                                                                              use. We find that the skills acquired in simulation
                                         Preprint. November 16, 2026.

                                                                                                                                                              1
                             Training Reasoning Models in Simulation to Natively Use Real Robots

     generalize well beyond the training tasks: they                 the ability to reason in a chain of thought is particularly
     transfer to an unseen robot, to the real world, and             important for generalization.
     to novel instructions. After training on LIBERO
                                                                     However, such performance has so far been obtained only
     and RoboDojo in simulation, the model succeeds
                                                                     with the strongest proprietary models. Open-weight models
     in 60% of our trials on a real dual-arm robot,
                                                                     have low success rates on the same benchmarks and fail on
     whereas the base model succeeds in none. On
                                                                     some simple tasks as well. Several works build a harness
     LIBERO, training raises the success rate from
                                                                     that adds skills and components such as the segmentation
     1.6% to 74.4%, approaching GPT-6 Astra and
                                                                     model SAM 3 (Carion et al., 2026) and turns some motions
     GPT-6.1 Sol at maximum reasoning effort. Com-
                                                                     into a small set of options (Yang et al., 2026c; Lu et al., 2026;
     pared with π0.5 , a vision-language-action model
                                                                     Zhang et al., 2026c; Chu et al., 2026; Huang et al., 2026; Si
     fine-tuned on demonstrations, our model is sub-
                                                                     et al., 2026; RoboDojo Team, 2026). Such a harness allows
     stantially more robust to changes in the task itself.
                                                                     open-weight models to complete some of the tasks (Yang
     On LIBERO-Pro, π0.5 succeeds in only 0.75% of
                                                                     et al., 2026c), but it may restrict their action space and
     episodes when assigned a new task in a familiar
                                                                     thereby make other tasks infeasible. As models become
     scene whereas our model succeeds in 57.4%. Fi-
                                                                     more capable, some components of the harness may also be
     nally, the model retains its general capabilities,
                                                                     absorbed into the models themselves.
     with no measurable degradation on nine reason-
     ing, coding and vision benchmarks. These results                Computer-use agents such as OpenAI’s are trained with
     highlight robot-use reinforcement learning as a                 reinforcement learning (RL) on computer tasks (OpenAI,
     promising component of foundation-model post-                   2025a;b; Wang et al., 2025), and the close resemblance
     training.                                                       between the two settings suggests that robot use could
                                                                     be learned in the same way. We therefore train an open-
                                                                     weight reasoning model with robot-use reinforcement learn-
                                                                     ing (RURL), entirely in simulation and without demonstra-
1. Introduction                                                      tions. To support this long-horizon, multi-turn RURL at
                                                                     scale, we build PEAR (a Post-training Engine for Agentic
Robot-use agents (RUAs) have recently become a promis-               Robotics), an infrastructure designed specifically for train-
ing direction for general-purpose robot control (Isola, 2026;        ing RUAs (Section 3.2). In each round, the model observes
Yang et al., 2026c; Zhang et al., 2026c; Lu et al., 2026).           camera images and the robot’s state, reasons about the task,
Similar to a computer-use agent (CUA) that operates a com-           and outputs the next end-effector pose (Figure 1). Inverse
puter from screenshots (OpenAI, 2025a; Anthropic, 2024),             kinematics converts this pose into joint targets, and the
an RUA uses a vision-language model (VLM) that observes              robot’s controller executes the movement before the model
the robot’s camera images, reasons about the task, and out-          receives the next observation. Earlier rounds remain in the
puts the next end-effector pose. Because the VLM operates            context, and each episode receives a binary reward indicat-
the robot directly, RUAs take advantage of the broad world           ing whether the task was completed (Figure 2). We provide
knowledge and the strong reasoning ability of a capable              no perception tools, planners, or skill libraries, so the model
foundation model, which allows them to generalize and to             itself must localize objects, determine how to manipulate
complete complex tasks.                                              them, and recognize when an action has failed. Because the
RUAs built on frontier models such as GPT-6 Astra (Ope-              model specifies poses rather than joint commands and each
nAI, 2026b; Pikus et al., 2026; Liu et al., 2026a) and Claude        robot’s own inverse kinematics and controller execute them,
Fable 5.2 (Anthropic, 2026) have shown exceptional gen-              the same interface applies in simulation and on a real robot.
eralization and language following. On RoboDojo (Chen                Although the model is trained entirely in simulation, the
et al., 2026; Zhang et al., 2026b) and RoboLab (Yang et al.,         skills it learns transfer well to the real world. We train the
2026b;a; SenseNova et al., 2026), agents built on GPT-6 As-          model first on LIBERO (Liu et al., 2023) and then on two
tra have outperformed the best previous policies. In contrast,       tasks in RoboDojo (Chen et al., 2026). On a real dual-arm
vision-language-action models (VLAs) (Zitkovich et al.,              robot that it never encountered during training, the model
2023; Kim et al., 2025; Black et al., 2025b;a) fine-tuned on         then completes 60% of our trials, whereas the base model
task-specific demonstrations often struggle to generalize to         completes none (Section 4.4). The checkpoint trained only
new goals and follow novel instructions (Liu et al., 2025a;          on the single-arm LIBERO tasks also succeeds in 23% of
Zhou et al., 2025; Fei et al., 2026; Fang et al., 2026; Kim          the trials. These results suggest that simulation-based RL
et al., 2026; Hou & Zhao, 2026; Zhang et al., 2026a). Two            can equip general-purpose reasoning models with robot-use
factors may contribute to the performance of frontier RUAs:          skills that transfer to unseen real-world embodiments.
the models have been trained for computer use, and they
have strong spatial reasoning abilities. We hypothesize that         Our main findings are as follows:

                                                                 2
                                Training Reasoning Models in Simulation to Natively Use Real Robots

                               Observe                        Reason                                    Act                        Execute


    Computer-use                                    “The Save button is at the                                             Operating
                                                                                               click(812, 431)
    agent                                           top right.”                                                            system
    for comparison
                     A screenshot                  Reasoning, in text                    A click or a keystroke         Moves the cursor and clicks
                                                                                  Next round


                                                                                            {"left_arm": {
                                                    “The gripper is right above
    Robot-use                                                                                 "x": 0.0, "y": 1.0,          IK +
                                                    the eraser. Lower it until the
    agent                                           fingers are on either side.”
                                                                                              "z": -17.4, ...},            controller
                                                                                             ...}

                     Camera and arm state          A chain of thought                    The end-effector’s next pose   Moves the arm to that pose
                                                                                  Next round
    Context
    the episode,       Instruction              Round 1           {}    ···                 Round t − 1           {}             Round t              {}
    round by round


Figure 2. One round of robot use. A computer-use agent (top) observes a screenshot, reasons about the task and outputs a click or a
keystroke, which the operating system executes. Our model (bottom) operates a robot in a similar way: it observes the camera views and
the arm’s state, reasons in a chain of thought and outputs the end-effector’s next pose, and inverse kinematics and the arm’s controller then
move the arm. Each round is added to the context, which also holds the instruction and all earlier rounds. The same steps are used in
simulation and on the real robot.

 • Approaching frontier models on LIBERO. The model                                • Retained general capabilities. Robot-use training
   improves from 1.6% to 74.4% on LIBERO, outper-                                    causes no measurable loss in performance on nine reason-
   forms GPT-6.1 Sol (OpenAI, 2026a) and GPT-6 Astra at                              ing, coding and vision benchmarks (Section 4.5). This
   medium effort (48.1% and 49.3%), and closes most of                               result suggests that RURL can be included as a compo-
   the gap to them at maximum effort (76.2% and 80.6%;                               nent of foundation-model post-training.
   Section 4.1).
 • Robustness and instruction following. The model
                                                                                  2. Related Work
   remains robust when its training tasks are perturbed
   and follows instructions it has never seen. LIBERO-                            Robot-use agents. Frontier VLMs such as GPT-6 As-
   Pro (Zhou et al., 2025) changes LIBERO’s goals and                             tra (OpenAI, 2026b) have been evaluated as RUAs in simu-
   layouts, and on this benchmark the model outperforms                           lation and on real robots (Zhang et al., 2026b; Yang et al.,
   the VLA π0.5 (Black et al., 2025a) (62.1% vs. 53.3%;                           2026a; SenseNova et al., 2026; Leet et al., 2026; Liu et al.,
   Section 4.2).                                                                  2026a), and RoboDojo (Chen et al., 2026) ranks robot agents
 • Zero-shot transfer to unseen tasks and robots. With-                           in a separate track (RoboDojo Team, 2026). Many recent
   out any training on LIBERO-Long, the model reaches                             works build RUA harnesses that provide perception tools,
   39.0% on this suite, on which the base model succeeds                          skill libraries, motion primitives, memory or code execu-
   in 0.4% of episodes. On two RoboDojo tasks with a                              tion, including ORA (Yang et al., 2026c), ASPIRE (Lu
   dual-arm robot, the model trained only on LIBERO suc-                          et al., 2026), Harness VLA (Zhang et al., 2026c), Open-
   ceeds in 39.9% and 17.0% of episodes, compared with                            RUA (Chu et al., 2026), RAX (Huang et al., 2026), uni-
   10.7% and 13.0% for the base model. On RoboLab-120,                            robot-agent (Yuan et al., 2026) and PyRUA-Lean (Si et al.,
   training only on LIBERO raises the success rate from                           2026). Concurrent work also trains open-weight models
   5.4% to 22.1%, and the model trained on LIBERO and                             inside such harnesses, with RL in PyRUA-Lean and with
   RoboDojo outperforms the π0.5 entry on the RoboLab                             supervised fine-tuning followed by multi-turn RL in CaP-
   leaderboard (37.3% vs. 28.0%; Section 4.3).                                    tain (Fan et al., 2026), AgenticRoboRL (Liu et al., 2026b)
 • Sim-to-real transfer. The skills also transfer zero-shot                       and ZAP (Pikus et al., 2026). In contrast, our model uses no
   from simulation to the real world: without any real-robot                      harness and no demonstrations. It is trained with RL alone
   data, the model trained on LIBERO and RoboDojo suc-                            and transfers from simulation to a real robot.
   ceeds in 60% of our trials on a real dual-arm robot and                        RL for computer-use agents. Computer-use agents operate
   the model trained only on LIBERO in 23%, whereas the                           a computer from screenshots (OpenAI, 2025a; Anthropic,
   base model succeeds in none (Section 4.4). Beyond these                        2024; Qin et al., 2025) and are evaluated on benchmarks
   trials, the model also performs reasoning tasks unlike any                     such as OSWorld (Xie et al., 2024) and WebArena (Zhou
   seen during training: it draws a simple line version of a                      et al., 2024). OpenAI reports that its agent is trained with su-
   painting on a whiteboard and selects a suitable reagent                        pervised learning followed by RL (OpenAI, 2025b). Open-
   to test whether a solution is alkaline (Figure 7c).                            weight agents have been trained with online multi-turn RL

                                                                              3
                                      Training Reasoning Models in Simulation to Natively Use Real Robots

                                        (a) Training curve                                            (b) Ours vs. frontier VLMs
                        LIBERO-Goal, Spatial, Object            + LIBERO-Long
              100                                                                                                              76.2     80.6
                                                                                                                      74.4



Success (%)
                                                                                 74.4                48.1     49.3
                                                         64.0      69.5
               50


                                                                                             1.6
                0
                    0       50              100          150              200                Base    Sol      Astra   Ours     Sol     Astra
                                                                                                    medium   medium   xhigh    max     max
                                               RL step

Figure 3. Training curve on LIBERO and comparison with frontier VLMs. (a) The success rate of training rollouts per RL step (thin
line) and smoothed (thick line); LIBERO-Long is added at step 149, and the diamonds are the same run evaluated on LIBERO’s 2,000
episodes. (b) The base model, our model at xhigh, the effort used in 1
                                                                     training, and GPT-6.1 Sol (OpenAI, 2026a) and GPT-6 Astra (OpenAI,
2026b) at medium and max effort, on LIBERO’s 2,000 evaluation episodes; all models use the same protocol, and effort is each model’s
own setting for how long it reasons.

on Android devices in DigiRL (Bai et al., 2024), on the                         of these abilities through RL on robot tasks in simulation
web in WebRL (Qi et al., 2025) and on desktop operat-                           (Section 3.2).
ing systems in UI-TARS-2 (Wang et al., 2025). RL with
                                                                                The system prompt states the protocol of this interaction, de-
verifiable rewards is also widely used to train long chains
                                                                                scribes the robot’s coordinate frame and cameras, and gives
of thought (Shao et al., 2024; Guo et al., 2025; Yu et al.,
                                                                                the task instruction (Section H). The protocol describes a
2025). RL on a new task erodes a model’s other skills less
                                                                                robot as a set of named parts with named quantities: the
than supervised fine-tuning does (Shenfeld et al., 2026), and
                                                                                position and orientation of each arm’s end effector. The
it generalizes better (Chu et al., 2025). RURL applies this
                                                                                state lists the current value of every quantity as a JSON
recipe to simulated robot tasks and uses the reasoning model
                                                                                object, and an action is a JSON object of the same structure
itself as the policy.
                                                                                that gives the change of every quantity, in centimeters and
                                                                                radians. The controller moves the robot until every target is
3. Robot-Use Reinforcement Learning                                             reached and the robot is at rest, or until the robot is blocked
                                                                                short of a target. An episode ends when the simulator reports
Our goal is to train a reasoning model in simulation to
                                                                                success, when the benchmark’s step limit or the token bud-
use a real robot. We first describe how a robot-use agent
                                                                                get of the context is reached, or when a response contains
operates a robot and the protocol that we use in simulation
                                                                                no valid action.
and on the real robot (Section 3.1). We then present our
training infrastructure PEAR and the RL algorithm that it                       Because an action is a pose-level target and the controller
runs (Section 3.2). Because the base model rarely succeeds                      stays outside the model, the protocol is identical for every
at first, training follows a curriculum (Section 3.3).                          robot: only the list of parts and the description of the robot
                                                                                change between LIBERO’s single-arm Franka (Liu et al.,
3.1. Robot-use agent                                                            2023), RoboDojo’s dual-arm ARX (Chen et al., 2026) and
                                                                                the real dual-arm YAM. Deployment on a real robot there-
A computer-use agent (OpenAI, 2025a; Anthropic, 2024)                           fore requires no further training: the model acts through the
observes a screenshot, reasons about the task, and outputs                      same protocol, the prompt describes the real robot’s frame
a click or a keystroke, which the operating system then                         and cameras, and the robot’s own inverse kinematics and
executes (Figure 2, top). Our model operates a robot (Isola,                    controller execute the actions.
2026) in the same way (Figure 2, bottom). In each round, it
observes the camera frames and the arm’s state, reasons in a
                                                                                3.2. PEAR: a Post-training Engine for Agentic Robotics
chain of thought, and outputs the end-effector’s next pose.
Inverse kinematics then converts this pose into joint angles,                   We build PEAR, an infrastructure for training RUAs, on
and the arm’s controller executes the move.                                     top of veRL (Sheng et al., 2025) and LMCache (Liu et al.,
                                                                                2025b). We train the model with reinforcement learning
We use no perception tools, grasp or motion planners (Yang
                                                                                on robot tasks in simulation, following the recipe used for
et al., 2026c), or skill libraries (Zhang et al., 2026c; Lu
                                                                                computer use (OpenAI, 2025a;b; Wang et al., 2025). Let
et al., 2026), so the model itself has to localize the objects in
                                                                                τ = (o1 , y1 , . . . , oT , yT ) denote an episode, where ot is
the camera frames, determine how to reach and manipulate
                                                                                the observation of round t and yt the model’s response,
them, and detect when a move has failed. Earlier rounds and
                                                                                which contains its reasoning and its action. The policy πθ
the instruction remain in the context, so each decision can
                                                                                generates each response token by token given the context
take the entire episode into account. The model acquires all


                                                                           4
                                              Training Reasoning Models in Simulation to Natively Use Real Robots

                                                                                     π0.5      Ours

                                 (a) Ours vs. π0.5                              (b) Unseen task                                (c) Unseen layout
                          96.9                                  100
              100                                                      96.9                                            96.9
                                       85.7



Success (%)
                                                                                             74.4             −17.0                         74.4             −16.9
               80                                                             −96.2                                           −76.1
                                                                 50                                        57.4                                           57.5
                      74.4                           62.1
               60                      62.2
                                                        53.3
                                                                                                                                     20.8
                                                                                     0.75
               40                                                 0
                      LIBERO       LIBERO-Plus LIBERO-Pro             LIBERO LIBERO-Pro LIBERO LIBERO-Pro             LIBERO LIBERO-Pro LIBERO LIBERO-Pro
                    trained on        unseen     unseen                       π0.5                  Ours                      π0.5                 Ours

Figure 4. Comparison with π0.5 on LIBERO, LIBERO-Plus and LIBERO-Pro. Both policies are trained only on LIBERO: π0.5 with
supervised fine-tuning on demonstrations and our model with RURL. (a) Success rate on LIBERO and on the two perturbed benchmarks.
                                                                    1 scene and swapped object positions; the arrow gives the drop from
(b, c) Two of LIBERO-Pro’s perturbations, an unseen task in a training
LIBERO. The π0.5 results are from prior work (Physical Intelligence, 2025; Yan et al., 2026; Zhou et al., 2025).

ht = (p, o1 , y1 , . . . , ot ), where p is the system prompt. The                       to keep the prefix cache hit rate high. For the policy up-
reward R(τ ) is 1 if the simulator reports success by the end                            date, a whole episode forms one training sequence, which
of the episode and 0 otherwise, and training maximizes its                               we fit in memory by combining FSDP (Zhao et al., 2023)
expectation over the training tasks.                                                     with sequence parallelism (Jacobs et al., 2024) and gradi-
                                                                                         ent checkpointing (Chen et al., 2016). Section A gives the
We use the group-normalized advantages of GRPO (Shao
                                                                                         configuration for each type of GPU.
et al., 2024): we sample groups of G episodes τ1 , . . . , τG
that share a task and an initial state and set
                                                                                         3.3. Training curriculum
                                   R(τi ) − meanj R(τj )
                             Âi =                       ,                    (1)        With a binary reward, the advantage in Equation (1) is
                                      stdj R(τj ) + ϵ
                                                                                         nonzero only in groups that contain both successful and
where ϵ is a small constant. Every generated token of an                                 failed episodes, so a task on which the model never succeeds
episode receives the advantage of that episode, whether                                  provides no learning signal. At the start of training, almost
it belongs to the reasoning or to an action and whichever                                every episode fails: the base model succeeds in about 2% of
round it is in, and the gradient estimate averages over the N                            episodes on LIBERO’s Spatial, Object and Goal suites, in
generated tokens of a batch:                                                             0.4% on its long-horizon suite LIBERO-Long, and almost
                                                                                         never on most RoboDojo tasks.
                1 X Xh                       k
                                                | cki,t
                                                        
         g=           Âi      ∇θ log πθ yi,t                                            We therefore train first on the tasks that already provide a
               N i
                          t,k                              (2)                           signal and rely on transfer to extend it to the others. The
                                                       i
                                                   k
                  − Ev∼µ(·|cki,t ) ∇θ log πθ v | ci,t ,                                  skills learned on the first tasks can raise the success rate
                                                                                         on tasks that the model has not been trained on, and we
        k
where yi,t  is the k-th token of the response in round t of                              add such tasks to training once the model begins to succeed
                            <k                                                           on them. In our experiments, training proceeds in three
episode i, cki,t = (hi,t , yi,t ) is its context, and µ is the
                                                                                         stages: LIBERO’s Goal, Spatial and Object suites, then
policy that generated the episode. The first term is the RE-
                                                                                         all four LIBERO suites, and then the two RoboDojo tasks
INFORCE estimator (Williams, 1992) with the group mean
                                                                                         that provide the strongest signal after training on LIBERO
as a baseline, used without PPO clipping (Schulman et al.,
                                                                                         (general pickup and align blocks; Section 4). Ex-
2017). Rollouts and updates run fully asynchronously, so
                                                                                         cluding LIBERO-Long from the first stage also provides a
µ lags one or two versions behind the policy being trained.
                                                                                         clean test of transfer (Section 4.3).
The second term is the score-centering correction (Marek
& Ryabinin, 2026) for this mismatch. We use this correc-
tion alone, without truncated importance sampling. As in                                 4. Experiments
DAPO (Yu et al., 2025), groups in which every episode
                                                                                         Training. We train the open-weight reasoning model
succeeds or every episode fails are discarded and replaced
                                                                                         Qwen3.8-27B (Qwen Team, 2026) with the curriculum of
because their advantages are zero.
                                                                                         Section 3.3: 148 steps on LIBERO’s Goal, Spatial and Ob-
Training is long-horizon, multi-round agentic RL, so a high                              ject suites, steps 149 to 225 on all four suites, and 115
prefix-cache hit rate is important for efficient rollouts. We                            further steps on the two RoboDojo tasks. We refer to the
therefore use LMCache to offload the prefix KV cache to                                  checkpoint at step 225 as the LIBERO-only model and la-
CPU memory and limit the number of concurrent episodes

                                                                                     5
                                         Training Reasoning Models in Simulation to Natively Use Real Robots

               (a) Zero-shot on LIBERO-Long           (b) Zero-shot on RoboDojo                                (c) Zero-shot on RoboLab-120
                                           53.2
              50                                               39.9



Success (%)
                                  39.0                                                                                  37.3   36.8
                                                                      +29.2                                     +31.9                  28.0
                                                                                     17.0                                                       25.7
              25                                                                                              22.1
                          +38.6                         10.7                  13.0
                                                                                             +4.0     +16.7
                                                                                                     5.4                                                7.2
                   0.4
               0
                   Base      RL without    RL with      Base Ours              Base Ours            Base       Ours      Ours Cosmos3- π0.5   DreamZero GR00T
                            LIBERO-Long LIBERO-Long                                                        (LIBERO only)      Nano-Policy                N1.6
                                                      general pickup          align blocks

Figure 5. Zero-shot success rate on unseen tasks, a new simulator and robot, and a new benchmark. (a) RL without LIBERO-Long is
trained on the other three LIBERO suites; RL with LIBERO-Long, the same run after LIBERO-Long is added, is shown for reference. (b)
                                                                    1
RoboDojo, a different simulator with a dual-arm ARX, after RL on LIBERO     only; error bars are 95% Wilson intervals. (c) RoboLab-120,
a third benchmark, against four generalist robot policies from the RoboLab leaderboard (NVIDIA, 2026c), all DROID (Khazatsky et al.,
2024) checkpoints.

bel it Ours (LIBERO only) in figures and tables. The last                                results are from the openpi repository (Physical Intelligence,
checkpoint is the final model, Qwen3.8-27B-PEAR, which                                   2025), its LIBERO-Plus result is from Yan et al. (2026),
we deploy on the real robot and label Ours.                                              and its LIBERO-Pro results are the per-suite results of Zhou
                                                                                         et al. (2025) averaged over the four suites. On RoboLab-
Evaluation. On LIBERO (Liu et al., 2023), we report the
                                                                                         120, we compare with four generalist robot policies from
success rate over its 2,000 evaluation episodes (50 for each
                                                                                         the RoboLab leaderboard (NVIDIA, 2026c): Cosmos3-
of its 40 tasks). LIBERO-Plus (Fei et al., 2026) perturbs
                                                                                         Nano-Policy (NVIDIA, 2026a), π0.5 , DreamZero (Ye et al.,
LIBERO along seven dimensions: camera, lighting, back-
                                                                                         2026) and GR00T N1.6 (NVIDIA GEAR Team, 2025).
ground, sensor noise, instruction wording, layout and the
                                                                                         All four are checkpoints trained on the real-robot dataset
robot’s initial state (10,030 episodes for our model). From
                                                                                         DROID (Khazatsky et al., 2024) and evaluated by the Robo-
LIBERO-Pro (Zhou et al., 2025), we use four perturbation
                                                                                         Lab organizers, so this π0.5 is a different checkpoint from
types (2,000 episodes each for our model): a different task
                                                                                         the LIBERO one above.
in the same scene, swapped object positions, a reworded
instruction and restyled objects. In RoboDojo (Chen et al.,
2026), we evaluate general pickup and align blocks                                       4.1. Learning robot use on LIBERO
with 163 to 200 episodes per task and report 95% Wilson                                  RL improves the policy from a near-zero start. On Goal,
intervals. RoboLab-120 (Yang et al., 2026b) comprises 120                                Spatial and Object, the base model succeeds in about 2% of
tabletop tasks at three levels of difficulty, performed by                               rollouts, so almost every rollout ends with no reward. The
a single-arm Franka with a Robotiq gripper. We run ten                                   training success rate on these three suites still rises to about
episodes per task (1,200 in total) and report the mean of two                            70% within 148 steps (Figure 3a). The skills learned on
evaluation runs for the final model. On the real dual-arm                                these three suites also transfer well to tasks that the model
YAM, we run 30 trials for each model: two in each of five                                has never been trained on. At step 148, before it is trained
scenes with the instruction “Use the set square to push the                              on LIBERO-Long, the model solves 39.0% of it, up from
three blocks into a straight, aligned row, then release the                              0.4% for the base model (Figure 5a). Its success rate on
set square and reset the robot arm” and two for each of ten                              LIBERO as a whole is 64.0% at this point, and we return
objects with the instruction “Pick up the ⟨object⟩ by 10 cm.”                            to this transfer in Section 4.3. Training on all four suites
A trial fails if it takes more than 25 rounds or if the model                            from step 149 then raises the success rate to 69.5% at step
reasons for more than 32k tokens in a single round. When                                 184 and to 74.4% at step 225, each about 5 points above the
the model outputs an invalid action that inverse kinematics                              last. At 74.4%, our model approaches GPT-6 Astra (80.6%;
cannot solve, it retries, and the retry also counts as a round.                          OpenAI, 2026b) and GPT-6.1 Sol (76.2%; OpenAI, 2026a)
Unless stated otherwise, our models run at xhigh effort.                                 at max effort and exceeds both at medium effort (49.3% and
Baselines. Frontier vision-language models use the same                                  48.1%; Figure 3b).
protocol as our model (Section 3.1): GPT-6.1 Sol (OpenAI,                                These results show that a base model with a low initial suc-
2026a) and GPT-6 Astra (OpenAI, 2026b) at the medium                                     cess rate can be trained to a high success rate with RL alone,
and max effort settings. Effort is each model’s own set-                                 from 1.6% to 74.4% in this case. The capability it acquires
ting for how long it reasons. π0.5 (Black et al., 2025a) is                              is also general rather than specific to LIBERO’s training
a VLA supervised fine-tuned on demonstrations of every                                   tasks: the following sections show that the model remains
LIBERO task. We do not evaluate π0.5 ourselves and use                                   robust when LIBERO’s scenes and tasks are perturbed, fol-
results reported for its released checkpoint. Its LIBERO                                 lows instructions it was never trained on (Section 4.2), and


                                                                                     6
                                   Training Reasoning Models in Simulation to Natively Use Real Robots

                                                    Base      Ours (LIBERO only)     Ours

                                (a) RL on RoboDojo (subset)                              (b) Before and after RL on RoboDojo
              100
                                                                                                                                    78.8
                                                                        73.0                           71.2



Success (%)
                                                                                                39.9          +31.3
               50                                                                                                                          +61.8
                    24.3                                                                                                     17.0
                                                                                         10.7                         13.0

                0
                    0      20      40       60        80         100                         general                      align
                                          RL step                                            pickup                      blocks

Figure 6. Training curve on RoboDojo subset and success rate before and after RL. The final model continues from the LIBERO-only
model with RURL on two RoboDojo tasks, entirely in simulation. (a) Success rate of training rollouts per RL step (thin line) and smoothed
                                                                       1
(thick line). (b) Success rate on the two tasks before and after this training; error bars are 95% Wilson intervals.

transfers to a new benchmark, a new robot and the real world            motion has to change, whereas our model loses between
(Sections 4.3 and 4.4).                                                 1 and 17 points on each perturbation but keeps following
                                                                        the instruction. This difference may come from imitating
4.2. Robustness and instruction following                               demonstrations versus reasoning about the task: our model
                                                                        keeps the base model’s ability to read an instruction and a
Trained only on LIBERO, our model generalizes beyond                    scene, and RL teaches it to act on what it reads.
its training tasks: it remains robust when they are per-
turbed and follows instructions that it has never seen (Fig-
                                                                        4.3. Zero-shot transfer to unseen tasks and robots
ure 4). π0.5 (Black et al., 2025a) outperforms our model on
LIBERO, where it is supervised fine-tuned on demonstra-                 Without training on LIBERO-Long episodes, our model
tions of every task, but it loses this lead when a task’s goal          reaches 39.0% on LIBERO-Long, where the base model
or object layout changes. We test both policies on LIBERO-              succeeds in 0.4% of episodes (Figure 5a). RL could hardly
Plus (Fei et al., 2026) and LIBERO-Pro (Zhou et al., 2025),             have learned LIBERO-Long from the base model, because a
which perturb the training tasks in ways that neither policy            model that almost never succeeds receives almost no reward
has seen. LIBERO-Plus mainly perturbs the observation,                  and has little to learn from. Transfer from the other three
such as the camera, the lighting, the background and sen-               suites changes this: when LIBERO-Long is added to train-
sor noise, and the two policies lose a similar amount on it:            ing at step 149, the model’s successes on it give RL a signal
11.2 points for π0.5 and 12.2 for our model. LIBERO-Pro                 to train on, and its success rate on LIBERO-Long reaches
also changes the goals and the object layouts. Our model                53.2%.
again loses about 12 points there, but π0.5 loses 43.6, so its
                                                                        The skills also transfer when both the simulator and
22.5-point lead on LIBERO becomes an 8.8-point deficit
                                                                        the robot change. RoboDojo (Chen et al., 2026) is
(Figure 4a).
                                                                        a different environment, and its tasks use a dual-arm
Our model’s lead on LIBERO-Pro comes from the pertur-                   ARX instead of LIBERO’s single-arm Franka. Trained
bations that change what the robot has to do. The task                  only on LIBERO, our model succeeds in 39.9% of Ro-
perturbation keeps a training scene and its initial state but           boDojo’s general pickup episodes and 17.0% of its
gives an instruction for a different task. π0.5 falls from              align blocks episodes, compared with 10.7% and 13.0%
96.9% on LIBERO to 0.75%, a drop of 96.2 points, while                  for the base model (Figure 5b). What the model learns on
our model falls from 74.4% to 57.4%, a drop of 17.0 points              LIBERO is therefore not tied to LIBERO’s simulator or to
(Figure 4b). π0.5 tends to carry out the task it was trained on         its robot.
in that scene, while our model does what the new instruction
                                                                        We also evaluate the final model zero-shot on RoboLab-
asks. The position perturbation tests the same ability from
                                                                        120 (Yang et al., 2026b), a third simulation benchmark.
the other side: it keeps the instruction but swaps the objects’
                                                                        It was trained with RL only on LIBERO and RoboDojo
positions, so following the instruction now takes a different
                                                                        (Section 3.3), and RoboLab’s tasks and scenes are new to
motion. π0.5 drops by 76.1 points to 20.8%, and our model
                                                                        it. It succeeds in 37.3% of RoboLab-120’s 1,200 episodes,
by 16.9 points to 57.5% (Figure 4c).
                                                                        while the base model succeeds in 5.4%. This is on par
π0.5 still leads on the other two perturbations, which reword           with Cosmos3-Nano-Policy (NVIDIA, 2026a) at 36.8% and
the instruction or restyle the objects but leave the original           above π0.5 (Black et al., 2025a) at 28.0%, DreamZero (Ye
task in place (Figure 10b). Thus, π0.5 remains robust when              et al., 2026) at 25.7% and GR00T N1.6 (NVIDIA GEAR
the motion it was shown is still correct and fails when the             Team, 2025) at 7.2%, four generalist robot policies on the

                                                                    7
                                       Training Reasoning Models in Simulation to Natively Use Real Robots

(a) General pickup            “Pick up the ⟨object⟩ by 10 cm.”
                                                                                                                                          75
                                                                                                                                                                   12/20



                                                                                                                            Success (%)
Base                                                                                                                                      50
                                                                                                                                                            6/20
                                                                                                                                          25

                                                                                                                                               0/20
Ours                                                                                                                                       0
                                                                                                                                               Base       Ours      Ours
                                                                                                                                                      (LIBERO only)

                 Dishwashing liquid                    Remote control                            Spray can

(b) Align blocks           “Use the set square to push the three blocks into a straight, aligned row, then release the set square and reset the robot arm.”
       Round 1                               Round 3                              Round 25                                                75            1
                                                                                                                                                                   6/10



                                                                                                                            Success (%)
Base                                                                                                                                      50

                                                                                                                                          25
       Round 1                               Round 3                              Round 8
                                                                                                                                                            1/10
                                                                                                                                               0/10
Ours                                                                                                                                       0
                                                                                                                                               Base       Ours      Ours
                                                                                                                                                      (LIBERO only)


(c) Reasoning tasks
Copy a painting.                                                                      Chemistry experiment.
Draw a simple line drawing of the attached picture on the whiteboard.                                                                          1 alkaline.
                                                                                      Choose a suitable reagent to test whether this solution is




Figure 7. Real-robot evaluation on a dual-arm YAM. Our training does not include this robot and uses no real-robot data. (a) General
pickup: three trials in which the final model picks up the object and the base model does not; the bar chart gives each model’s successful
trials out of 20, two for each of ten objects. (b) Align blocks: three rounds of one trial in which the final model succeeds and the base
model fails; the bar chart gives each model’s successful trials out of ten. (c) Reasoning tasks: the final model draws a simple line version
of a painting and selects a reagent that shows whether a solution is alkaline.

RoboLab leaderboard (NVIDIA, 2026c) (Figure 5c). The                                   The successful trials of the final model take between 7 and
LIBERO-only model succeeds in 22.1%. Section D reports                                 24 rounds and use between 23k and 132k tokens of context;
the results by task difficulty.                                                        Section G lists every trial and the cause of each failure.
                                                                                       Reasoning tasks. The trials above repeat the two tasks
4.4. Sim-to-real transfer                                                              on which the final model was trained in RoboDojo. We
Starting from the LIBERO-only model, we continue training                              additionally give it two reasoning tasks, which we define as
with RL on two RoboDojo tasks, entirely in simulation. RL                              tasks that have no counterpart in its training and that depend
works here as it does on LIBERO, on a different simulator                              on reasoning about what to do rather than on a trained
and a dual-arm robot: in 115 steps, the training success                               motion (Figure 7c). For such tasks, the prompt describes the
rate on the two tasks rises from about 25% to about 70%                                robot and the task in detail (Section 5). Given a picture of
(Figure 6a). Evaluated in RoboDojo, the final model suc-                               The Starry Night, the final model draws a simple line version
ceeds in 71.2% of general pickup episodes and 78.8% of                                 of the painting on a whiteboard. To test whether a solution
align blocks episodes, up from 39.9% and 17.0% before                                  is alkaline, it selects phenolphthalein rather than iodine or
this stage (Figure 6b).                                                                ethanol because phenolphthalein turns pink in an alkaline
                                                                                       solution, and the solution turns pink once the reagent is
We then evaluate the models zero-shot on a real dual-arm                               added. Such tasks require world knowledge and reasoning
YAM, a robot that no model was trained on. Without any                                 ability, which stem from the foundation model.
real-robot data, the final model succeeds in 18 of 30 trials,
whereas the base model succeeds in none. The LIBERO-
only model succeeds in 7 of the 30 trials, although it has
seen neither these tasks nor this robot (Figure 7a and b).


                                                                                  8
                                Training Reasoning Models in Simulation to Natively Use Real Robots

                                  Change after RL                                                     (a) Thinking                               (b) Accuracy                     (c) Speed
                                                                                                  4                                        100
        AIME 98.3→98.5                                       +0.2                                                                                                          800              747




                                                                           Tokens per round (k)                       LIBERO success (%)
                                                                                                              3.23k
                                                                                                                                                        74.4
        GPQA 89.6→89.7                                       +0.1


                                                                                                                                                                Tokens/s
     IFBench 73.0→72.7                                       −0.3
                                                                                                  2                                         50                             400
    LiveCode 88.0→88.4                                       +0.4
RealWorldQA 84.1→83.7                                        −0.4                                     0.86k                                      21.9                                 221
        ERQA 68.5→66.5                                       −2.0                                                                                                                52
       MMMU 80.7→81.0                                        +0.3                                 0                                          0                               0
                                                                                                      low     xhigh                              low    xhigh                    M5 RTX GB300
MMMU-Pro S 77.3→77.6                                         +0.3                                                                                                                Max 5090
MMMU-Pro V 75.4→75.4                                         +0.1
                                                                           Figure 9. Reasoning effort and inference speed. (a, b) Thinking
                           −6    −4     −2       0    +2                   tokens per round and success rate on LIBERO of the LIBERO-
                                        Points                             only model at low and xhigh 1effort, with BF16 weights; the low-
                                                                           effort values are the mean of two evaluation runs. (c) Decoding
Figure 8. General benchmarks before and after RL. The final                speed on one device, with NVFP4 weights quantized with NVIDIA
model against the base model on the same questions: the change             ModelOpt (NVIDIA, 2024) and Inco’s DFlash2 drafter throughout;
                                  1 interval (lines), and the scores
in score (dots) with its paired 95%                                        our megakernel on the GPUs and Inco’s Splash engine on the M5
before and after RL beside each name. The benchmarks are AIME              Max.
2026, GPQA Diamond, IFBench, LiveCodeBench v6 (LiveCode),
RealWorldQA, ERQA, the MMMU validation set and MMMU-
Pro in its standard (S) and vision (V) settings; the mean change           weights (Alvarez et al., 2025) and a DFlash2 drafter (Inco
over the nine is −0.15 points. Table 6 gives the full numbers and
the evaluation settings.                                                   AI, 2026a), it decodes 52 tokens/s on an M5 Max in Inco’s
                                                                           Splash engine (Inco AI, 2026b). We optimize our megaker-
                                                                           nel with KDA (NVIDIA, 2026b). With the megakernel, it
4.5. Retaining general capabilities                                        decodes 221 tokens/s on a single RTX 5090 and 747 token-
                                                                           s/s on a single GB300 (Figure 9c). At 747 tokens/s, a round
We compare the final model with the base model on the same
                                                                           of xhigh reasoning takes about 4.3 s and a round at low
questions using paired comparisons. On all nine bench-
                                                                           effort about 1.1 s, so the effort setting also trades success
marks (MAA, 2026; Rein et al., 2024; Pyatkin et al., 2025;
                                                                           for speed. We use Inco’s original DFlash2 checkpoint, with
Jain et al., 2025; xAI, 2024; Gemini Robotics Team et al.,
                                                                           an average acceptance length of 3.2 tokens. A drafter tuned
2025; Yue et al., 2024; 2025), the 95% interval includes zero
                                                                           specifically for our model may have a longer acceptance
(Figure 8). This is consistent with the finding that RL on a
                                                                           length, which would make decoding faster. The model can
new task erodes a model’s other skills less than supervised
                                                                           therefore run locally on a single consumer GPU or a laptop.
fine-tuning does (Shenfeld et al., 2026).
                                                                           However, NVFP4 quantization reduces our model’s accu-
While reaching 75.0% on RoboDojo’s general pickup                          racy and lengthens its chain of thought, so all evaluations
and align blocks, the final model scores 98.5 on AIME                      use BF16 weights.
2026 (MAA, 2026), 89.7 on GPQA Diamond (Rein et al.,
2024) and 88.4 on LiveCodeBench (Jain et al., 2025), and
                                                                            5. Limitations
remains within two points of the base model on every vision
benchmark. The same model now reasons, writes code,                                 • We have not been able to scale up our training. Mainly
answers questions about images and uses a robot.                                      because of limited GPU resources, we stopped after train-
                                                                                      ing on two RoboDojo tasks, and the training was stable.
4.6. Reasoning effort and inference speed                                             Training so far also covers only two simulators and a
                                                                                      small set of tasks, and it starts from a 27B base model.
Although the model is trained only at xhigh effort, the effort                        We believe that scaling up, by training in more diverse
setting in the chat template controls how long it reasons.                            simulations and on more diverse tasks and by starting
No RL rollout runs at a lower setting, yet at low effort                              from a stronger foundation model, could lead to stronger
the model uses 0.86k thinking tokens per round instead of                             robot-use performance.
3.23k (Figure 9a), so RL at a single effort has not fixed
                                                                                    • We did not use supervised fine-tuning (SFT), for two
the length of its reasoning. Its success rate falls with that
                                                                                      reasons. First, we lacked high-quality in-distribution data
length: on LIBERO, it is 21.9% at low effort (the mean of
                                                                                      and were concerned that SFT would harm the model’s
two evaluation runs) and 74.4% at xhigh. With less than a
                                                                                      general capabilities (Shenfeld et al., 2026). Second, we
third of the thinking, it keeps less than a third of its success
                                                                                      think that robotics data, even when available, should be
(Figure 9b). Most of what it can do on LIBERO therefore
                                                                                      added at the pretraining and mid-training stages rather
comes from reasoning at length before each move.
                                                                                      than used for SFT on a model that has already been
Because the model reasons at length before every move, how                            post-trained. We therefore train with RL alone.
fast it decodes determines how fast it can act. With NVFP4

                                                                       9
                            Training Reasoning Models in Simulation to Natively Use Real Robots

• Our model is still slow at carrying out tasks, because it            general capabilities. RURL in simulation thus offers a sim-
  reasons at length before every move. We apply no length              ple recipe for real-world robot-use agents with substantial
  penalty during RL and place no constraint on the length              room for improvement, and our results suggest that reason-
  of its chain of thought. The inference speed is high, at             ing allows such agents to generalize well beyond the tasks
  747 tokens/s on a single GB300, but a round of reasoning             they were trained on. We hope that these results encourage
  still takes about 4.3 s on average (Figure 9), and in a few          further work on RURL as a component of foundation-model
  cases the chain of thought can reach 32k tokens, so that             post-training.
  a single move takes more than half a minute. Shortening
  the reasoning without giving up success, for example by              Acknowledgements
  rewarding shorter chains of thought during RL, is left to
  future work.                                                         We thank MIT-IBM Watson AI Lab, Amazon and MIT
• Our base model, Qwen3.8-27B, is relatively small, and                Science Hub, MIT AI Hardware Program, National Science
  with its limited capabilities it often lacks knowledge               Foundation, and Samsung for supporting this research. We
  about the embodiment it controls, so this information                thank NVIDIA for donating the DGX server. We thank Shuo
  has to be provided in the prompt. As a result, the task              Yang for his insightful discussion on model deployment.
  success rate can depend considerably on whether the
  model can form a clear understanding of the embodiment               References
  and the environment from the prompt, and the model
  reaches its best performance when the prompt gives it                Alvarez, E., Almog, O., Chung, E., Layton, S., Stosic, D.,
  enough of the information it needs. For harder tasks,                  Krashinsky, R., and Aubrey, K. Introducing NVFP4 for
  such as those in Figure 7c, our model succeeds only after              efficient and accurate low-precision inference. https:
  we describe the embodiment and the task to it in detail in             //developer.nvidia.com/blog/introduc
  the prompt. Its performance therefore depends heavily                  ing-nvfp4-for-efficient-and-accurat
  on the prompt, but this also demonstrates, to some extent,             e-low-precision-inference/, 2025.
  its ability to follow detailed language instructions.                Anthropic. Introducing computer use, a new Claude 3.5
• Our current model is not yet able to plan action chunks                Sonnet, and Claude 3.5 Haiku. https://www.anth
  reliably, so it outputs the end-effector’s next pose; inverse          ropic.com/news/3-5-models-and-compute
  kinematics and a controller then move the arm to that                  r-use, 2024.
  pose and stop it there. Accuracy therefore depends partly
  on the controller: a poorly implemented one can move                 Anthropic. Introducing Claude Fable 5.2 and Claude
  the arm abruptly at some positions and miss the target                 Mythos 5.2. https://www.anthropic.com/cl
  pose, and an inefficient one consumes the task’s step                  aude-fable-and-mythos-5-2, 2026. November
  budget and leaves fewer moves, which matters mainly                    9, 2026.
  in simulated evaluation. This design also increases the              Bai, H., Zhou, Y., Cemri, M., Pan, J., Suhr, A., Levine,
  number of rounds a task needs: since each round moves                  S., and Kumar, A. DigiRL: Training in-the-wild device-
  the arm to a single pose, a complex motion that the model              control agents with autonomous reinforcement learning.
  could otherwise complete in one round with one action                  In Advances in Neural Information Processing Systems
  chunk now has to be split into several rounds. We hope                 (NeurIPS), volume 37, 2024. doi: 10.52202/079017-039
  future work can improve this.                                          7.
                                                                       Black, K., Brown, N., Darpinian, J., Dhabalia, K., Driess,
6. Conclusion                                                            D., Esmail, A., Equi, M., Finn, C., Fusai, N., Galliker,
A general reasoning model can learn to use real robots en-               M. Y., et al. π0.5 : a vision-language-action model with
tirely in simulation in the same way that frontier models                open-world generalization. In Proceedings of The 9th
learn to use computers. It acts through an interface with                Conference on Robot Learning, volume 305 of Proceed-
camera frames as input and end-effector poses as output                  ings of Machine Learning Research, pp. 17–40, 2025a.
and is trained with RL on robot tasks. After training only
                                                                       Black, K., Brown, N., Driess, D., Esmail, A., Equi, M., Finn,
on LIBERO and RoboDojo in simulation, our model suc-
                                                                         C., Fusai, N., Groom, L., Hausman, K., Ichter, B., et al.
ceeds in 60% of our trials on a real dual-arm robot, whereas
                                                                         π0 : A vision-language-action flow model for general
the base model succeeds in none. Starting from a base
                                                                         robot control. In Proceedings of Robotics: Science and
model that rarely succeeds at robot tasks, RURL also yields
                                                                         Systems, 2025b. doi: 10.15607/RSS.2025.XXI.010.
a model that follows instructions it was never trained on,
remains robust when its training tasks are perturbed, trans-           Carion, N., Gustafson, L., Hu, Y.-T., Debnath, S., Hu, R.,
fers to a new simulator and a new robot, and retains its                 Suris, D., Ryali, C., Alwala, K. V., Khedr, H., Huang,

                                                                  10
                              Training Reasoning Models in Simulation to Natively Use Real Robots

  A., et al. SAM 3: Segment anything with concepts. In                   Huang, R., Zhang, X., Chen, H., Li, Y., Wang, Y.-J., Lyu,
  International Conference on Learning Representations                     B., Ye, H., Hong, C., Wang, Y., Su, C., et al. Scal-
  (ICLR), 2026.                                                            ing online exploration for robot agents. arXiv preprint
                                                                           arXiv:2610.22496, 2026.
Chen, T., Xu, B., Zhang, C., and Guestrin, C. Training
  deep nets with sublinear memory cost. arXiv preprint                   Inco AI. DFlash 2: Keep drafting parallel. https://in
  arXiv:1604.06174, 2016.                                                  co.ai/blog/dflash2/, 2026a.
Chen, T., Chen, Y., Li, Z., Tang, J., Su, K., Lu, H., Wan, W.,           Inco AI. Splash: A local engine built around the model.
  Chen, B., Liu, S., Yan, H., et al. RoboDojo: A unified                   https://inco.ai/blog/splash/, 2026b.
  sim-and-real benchmark for comprehensive evaluation
  of generalist robot manipulation policies. arXiv preprint              Isola, P. Robot-use agents. https://web.mit.edu/
  arXiv:2607.04434, 2026.                                                   phillipi/www/writing/robot-use-agents.
                                                                            html, 2026.
Chu, T., Zhai, Y., Yang, J., Tong, S., Xie, S., Schuur-
  mans, D., Le, Q. V., Levine, S., and Ma, Y. SFT memo-                  Jacobs, S. A., Tanaka, M., Zhang, C., Zhang, M., Am-
  rizes, RL generalizes: A comparative study of foundation                 inabadi, R. Y., Song, S. L., Rajbhandari, S., and He,
  model post-training. In Proceedings of the 42nd Interna-                 Y. System optimizations for enabling training of ex-
  tional Conference on Machine Learning, volume 267 of                     treme long sequence Transformer models. In Proceed-
  Proceedings of Machine Learning Research, pp. 10818–                     ings of the 43rd ACM Symposium on Principles of Dis-
 10838, 2025.                                                              tributed Computing (PODC), pp. 121–130, 2024. doi:
Chu, Z., Barr, E. T., Le Goues, C., O’Hearn, P., Har-                      10.1145/3662158.3662806.
  man, M., Sarro, F., and Ye, H. OpenRUA: Robot-use
                                                                         Jain, N., Han, K., Gu, A., Li, W.-D., Yan, F., Zhang, T.,
  agents are zero-shot visuomotor policies. arXiv preprint
                                                                           Wang, S., Solar-Lezama, A., Sen, K., and Stoica, I. Live-
  arXiv:2610.02459, 2026.
                                                                            CodeBench: Holistic and contamination free evaluation
Fan, Y., He, X., Jiang, Y., Wu, D., Wang, J., and Yue, X.                   of large language models for code. In International Con-
  CaPtain: A pipeline for post-training code-as-policy robot                ference on Learning Representations (ICLR), 2025.
  agents. arXiv preprint arXiv:2610.40799, 2026.
                                                                         Khazatsky, A., Pertsch, K., Nair, S., Balakrishna, A., Dasari,
Fang, Y., Feng, Y., Jing, D., Liu, J., Yang, Y., Wei, Z., Szafir,          S., Karamcheti, S., Nasiriany, S., Srirama, M. K., Chen,
  D., and Ding, M. When vision overrides language: Eval-                   L. Y., Ellis, K., et al. DROID: A large-scale in-the-wild
  uating and mitigating counterfactual failures in VLAs.                   robot manipulation dataset. In Proceedings of Robotics:
  arXiv preprint arXiv:2602.17659, 2026.                                   Science and Systems, 2024. doi: 10.15607/RSS.2024.XX
                                                                           .120.
Fei, S., Wang, S., Shi, J., Dai, Z., Cai, J., Qian, P., Ji, L.,
  He, X., Zhang, S., Fei, Z., Fu, J., Gong, J., and Qiu, X.              Kim, C., Kim, M., Kang, M., Kim, H., and Jung, D.
  LIBERO-Plus: A progressive robustness benchmark for                      LIBERO-Para: A diagnostic benchmark and metrics for
  visual-language-action models. In Proceedings of the                     paraphrase robustness in VLA models. In Proceedings
  IEEE/CVF Conference on Computer Vision and Pattern                       of the 2026 Conference on Empirical Methods in Natural
  Recognition (CVPR), pp. 38574–38583, 2026.                               Language Processing (EMNLP), pp. 2378–2414, 2026.
Gemini Robotics Team, Abeyruwan, S., Ainslie, J., Alayrac,                 doi: 10.18653/2026.emnlp-main.101.
  J.-B., Arenas, M. G., Armstrong, T., Balakrishna, A.,
                                                                         Kim, M. J., Pertsch, K., Karamcheti, S., Xiao, T., Balakr-
  Baruch, R., Bauza, M., Blokzijl, M., et al. Gemini
                                                                           ishna, A., Nair, S., Rafailov, R., Foster, E., Sanketi, P.,
  Robotics: Bringing AI into the physical world. arXiv
                                                                           Vuong, Q., et al. OpenVLA: An open-source vision-
  preprint arXiv:2503.20020, 2025.
                                                                           language-action model. In Proceedings of The 8th Con-
Guo, D., Yang, D., Zhang, H., Song, J., Wang, P., Zhu, Q.,                 ference on Robot Learning, volume 270 of Proceedings
 Xu, R., Zhang, R., Ma, S., Bi, X., et al. DeepSeek-R1                     of Machine Learning Research, pp. 2679–2713, 2025.
  incentivizes reasoning in LLMs through reinforcement
  learning. Nature, 645(8081):633–638, 2025. doi: 10.103                 Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu,
  8/s41586-025-09422-z.                                                   C. H., Gonzalez, J. E., Zhang, H., and Stoica, I. Ef-
                                                                          ficient memory management for large language model
Hou, Y. and Zhao, L. LangGap: Diagnosing and closing the                  serving with PagedAttention. In Proceedings of the 29th
  language gap in vision-language-action models. arXiv                    Symposium on Operating Systems Principles (SOSP), pp.
  preprint arXiv:2603.00592, 2026.                                        611–626, 2023. doi: 10.1145/3600006.3613165.

                                                                    11
                            Training Reasoning Models in Simulation to Natively Use Real Robots

Leet, C., Menon, A., Machcha, S., Koenig, S., Chan, T. K.,            NVIDIA. NVIDIA Model Optimizer. https://gith
  and Chooi, J. The Bitter Lesson comes to robotics. arXiv             ub.com/NVIDIA/Model-Optimizer, 2024.
  preprint arXiv:2610.25287, 2026.
                                                                      NVIDIA. Cosmos 3: Omnimodal world models for physical
Liu, B., Zhu, Y., Gao, C., Feng, Y., Liu, Q., Zhu, Y., and             AI. arXiv preprint arXiv:2606.02800, 2026a.
  Stone, P. LIBERO: Benchmarking knowledge transfer
  for lifelong robot learning. In Advances in Neural In-              NVIDIA. KDA: Kernel Design Agents. https://gith
  formation Processing Systems (NeurIPS), Datasets and                 ub.com/NVlabs/kda, 2026b.
  Benchmarks Track, volume 36, 2023. doi: 10.52202/075
  280-1939.                                                           NVIDIA. RoboLab leaderboard. https://research
                                                                       .nvidia.com/labs/srl/projects/robola
Liu, F., Shen, Y., Cheng, A., Mi, W., Tang, C., Liu, C., Xi-           b/leaderboard.html, 2026c. Accessed November
  ang, Y., Li, T., Li, Y.-L., and Tang, Y. RoboICL: Embod-             9, 2026.
  ied in-context learning with GPT-6 Astra. arXiv preprint
  arXiv:2609.34261, 2026a.                                            NVIDIA GEAR Team. GR00T N1.6: An improved open
                                                                       foundation model for generalist humanoid robots. http
Liu, J., Gao, F., Wei, B., Chen, X., Liao, Q., Wu, Y., Yu, C.,         s://research.nvidia.com/labs/gear/gr
  and Wang, Y. What can RL bring to VLA generalization?                00t-n1_6/, 2025.
  An empirical study. In Advances in Neural Information
  Processing Systems (NeurIPS), volume 38, 2025a.                     OpenAI. Computer-Using Agent. https://openai.c
                                                                        om/index/computer-using-agent/, 2025a.
Liu, X., Xu, B., Bao, W., Li, M., Bao, W., Chen,
  C., and Shang, Y. AgenticRoboRL: Bringing coding-                   OpenAI. Operator system card. https://cdn.open
  agent post-training to agentic robotics. arXiv preprint               ai.com/operator_system_card.pdf, 2025b.
  arXiv:2610.28589, 2026b.                                             January 23, 2025.
Liu, Y., Cheng, Y., Yao, J., An, Y., Chen, X., Feng, S.,              OpenAI. Introducing GPT-6.1 Sol. https://openai
  Huang, Y., Shen, S., Zhang, R., Du, K., and Jiang, J.                 .com/index/introducing-gpt-6-1-sol/,
  LMCache: An efficient KV cache layer for enterprise-                  2026a.
  scale LLM inference. arXiv preprint arXiv:2510.09665,
  2025b.                                                              OpenAI. GPT-6 Astra: A new generation of intelligence.
                                                                        https://openai.com/index/gpt-6-astra/,
Loshchilov, I. and Hutter, F. Decoupled weight decay reg-               2026b.
  ularization. In International Conference on Learning
  Representations (ICLR), 2019.                                       Physical Intelligence. openpi. https://github.c
                                                                        om/Physical-Intelligence/openpi, 2025.
Lu, R., Wu, Y., Kou, E., Lin, H., Fu, L., Xiao, W., Man-                LIBERO results in the README of its LIBERO example,
  dlekar, A., Xu, Y., Shi, G., Goldberg, K., et al. ASPIRE:             September 8, 2025.
  Agentic /Skills discovery for robotics. arXiv preprint
  arXiv:2607.00272, 2026.                                             Pikus, B., Saunders, D., Mironenco, M., Mohammadi, S.,
                                                                        Mathew, M., Zhu, S., Makkar, D., Huang, X., Li, Q.,
MAA. American Invitational Mathematics Examination
                                                                        Narasimhaswamy, S., Cen, S., Xu, D., Buch, S., and
 (AIME). https://maa.org/maa-invitationa
                                                                        Neff, T. Pretraining knows what, simulation teaches how:
 l-competitions/, 2026.
                                                                        Compositional generalization for agentic robotics. arXiv
Marek, M. and Ryabinin, M. Score centering stabi-                       preprint arXiv:2610.35817, 2026.
 lizes off-policy reinforcement learning. arXiv preprint
                                                                      Pyatkin, V., Malik, S., Graf, V., Ivison, H., Huang, S.,
 arXiv:2609.20807, 2026.
                                                                        Dasigi, P., Lambert, N., and Hajishirzi, H. Generalizing
Mittal, M., Roth, P., Tigue, J., Richard, A., Zhang, O., Du,            verifiable instruction following. In Advances in Neural
 P., Serrano-Muñoz, A., Yao, X., Zurbrügg, R., Rudin,                 Information Processing Systems (NeurIPS), Datasets and
 N., et al. Isaac Lab: A GPU-accelerated simulation                     Benchmarks Track, volume 38, 2025.
 framework for multi-modal robot learning. arXiv preprint
 arXiv:2511.04831, 2025.                                              Qi, Z., Liu, X., Iong, I. L., Lai, H., Sun, X., Sun, J., Yang,
                                                                        X., Yang, Y., Yao, S., Xu, W., Tang, J., and Dong, Y.
ModelScope Team. EvalScope: Evaluation framework for                    WebRL: Training LLM web agents via self-evolving on-
 large models. https://github.com/modelscop                             line curriculum reinforcement learning. In International
 e/evalscope, 2024.                                                     Conference on Learning Representations (ICLR), 2025.

                                                                 12
                             Training Reasoning Models in Simulation to Natively Use Real Robots

Qin, Y., Ye, Y., Fang, J., Wang, H., Liang, S., Tian, S.,                technical report: Advancing GUI agent with multi-turn
  Zhang, J., Li, J., Li, Y., Huang, S., et al. UI-TARS:                  reinforcement learning. arXiv preprint arXiv:2509.02544,
  Pioneering automated GUI interaction with native agents.               2025.
  arXiv preprint arXiv:2501.12326, 2025.
                                                                       Williams, R. J. Simple statistical gradient-following algo-
Qwen Team. Qwen3.8-27B. https://huggingface.                            rithms for connectionist reinforcement learning. Machine
 co/Qwen/Qwen3.8-27B, 2026.                                             Learning, 8(3–4):229–256, 1992. doi: 10.1007/BF0099
                                                                        2696.
Rein, D., Hou, B. L., Stickland, A. C., Petty, J., Pang, R. Y.,
  Dirani, J., Michael, J., and Bowman, S. R. GPQA: A                   xAI. Grok-1.5 Vision preview. https://x.ai/news/
  graduate-level Google-proof Q&A benchmark. In First                    grok-1.5v, 2024.
  Conference on Language Modeling (COLM), 2024.
                                                                       Xie, T., Zhang, D., Chen, J., Li, X., Zhao, S., Cao, R.,
RoboDojo Team. RoboDojo sim leaderboard, agent track.
                                                                         Hua, T. J., Cheng, Z., Shin, D., Lei, F., et al. OSWorld:
  https://robodojo-benchmark.com/leade
                                                                         Benchmarking multimodal agents for open-ended tasks
  rboard, 2026. Agent-track entries added September 16
                                                                         in real computer environments. In Advances in Neural
  to October 30, 2026; accessed November 8, 2026.
                                                                         Information Processing Systems (NeurIPS), volume 37,
Schulman, J., Wolski, F., Dhariwal, P., Radford, A., and                 2024. doi: 10.52202/079017-1650.
  Klimov, O. Proximal policy optimization algorithms.
  arXiv preprint arXiv:1707.06347, 2017.                               Yan, G., Liu, J., Fan, Y., Cai, L., Liao, M., Zhang, J., and
                                                                         Fox, D. Flex-π: A multi-stream world-action model with
SenseNova, Joint Research Team, Cai, Z., Cao, Z., Chen, T.,              compute flexibility. arXiv preprint arXiv:2608.10860,
  Chua, H. C., Dai, L., Deng, H., Deng, H., Diao, H., et al.             2026.
  Has GPT-6-Astra achieved embodied intelligence? arXiv
  preprint arXiv:2610.22471, 2026.                                     Yang, J. X., Khetan, A., and Zhang, S. Astranomy: An
                                                                         empirical study of GPT-6 Astra as a native robot pol-
Shah, J., Bikshandi, G., Zhang, Y., Thakkar, V., Ramani, P.,             icy. https://research.nvidia.com/labs
  and Dao, T. FlashAttention-3: Fast and accurate atten-                 /srl/projects/astranomy/, 2026a. NVIDIA
  tion with asynchrony and low-precision. arXiv preprint                 Seattle Robotics Lab technical report (CoRL 2026 LBR),
  arXiv:2407.08608, 2024.                                                October 14, 2026.
Shao, Z., Wang, P., Zhu, Q., Xu, R., Song, J., Bi, X., Zhang,          Yang, X., Dagli, R., Zook, A., Hadfield, H., Goyal, A.,
  H., Zhang, M., Li, Y. K., Wu, Y., and Guo, D. DeepSeek-                Birchfield, S., Ramos, F., and Tremblay, J. RoboLab: A
  Math: Pushing the limits of mathematical reasoning in                  high-fidelity simulation benchmark for analysis of task
  open language models. arXiv preprint arXiv:2402.03300,                 generalist policies. In Proceedings of Robotics: Science
  2024.                                                                  and Systems, 2026b. doi: 10.15607/RSS.2026.XXII.096.
Shenfeld, I., Pari, J., and Agrawal, P. RL’s Razor: Why on-
                                                                       Yang, Y., Chen, S., Gao, J., and Zhang, H. ORA: Open
  line reinforcement learning forgets less. In International
                                                                         Robot-Use Agents. https://haoailab.com/blo
  Conference on Learning Representations (ICLR), 2026.
                                                                         gs/ora/, 2026c.
Sheng, G., Zhang, C., Ye, Z., Wu, X., Zhang, W., Zhang,
  R., Peng, Y., Lin, H., and Wu, C. HybridFlow: A flexible             Ye, S., Ge, Y., Zheng, K., Gao, S., Yu, S., Kurian, G.,
  and efficient RLHF framework. In Proceedings of the                    Indupuru, S., Tan, Y. L., Zhu, C., Xiang, J., et al. World
  Twentieth European Conference on Computer Systems                      action models are zero-shot policies. arXiv preprint
  (EuroSys), pp. 1279–1297, 2025. doi: 10.1145/3689031.                  arXiv:2602.15922, 2026.
  3696075.
                                                                       Yu, Q., Zhang, Z., Zhu, R., Yuan, Y., Zuo, X., Yue, Y.,
Si, R., Bi, J., Yang, S., Ni, R., Huang, W., Wang, Q., Jiang,            Dai, W., Fan, T., Liu, G., Liu, J., et al. DAPO: An
   S., Zhang, Y., Ruan, F., Zhang, K., Wang, D., Li, X., Feng,           open-source LLM reinforcement learning system at scale.
   H., Dong, Z., and Zhou, D. Fewer tokens, better action:               In Advances in Neural Information Processing Systems
   GPT-6 Astra robot agents with 14% higher success rate                 (NeurIPS), volume 38, 2025.
   but 65% fewer tokens. arXiv preprint arXiv:2610.01939,
   2026.                                                               Yuan, J., Zuo, Y., Huang, X., Zhang, W., Park, K., Yang, J.,
                                                                         Zhang, T., Chen, R., Ouyang, Y., He, B., et al. Democ-
Wang, H., Zou, H., Song, H., Feng, J., Fang, J., Lu, J.,                 ratizing robot-use agents: A unified harness with open
 Liu, L., Luo, Q., Liang, S., Huang, S., et al. UI-TARS-2                models. arXiv preprint arXiv:2611.01560, 2026.

                                                                  13
                            Training Reasoning Models in Simulation to Natively Use Real Robots

Yue, X., Ni, Y., Zhang, K., Zheng, T., Liu, R., Zhang, G.,           to robotic control. In Proceedings of The 7th Confer-
  Stevens, S., Jiang, D., Ren, W., Sun, Y., et al. MMMU: A           ence on Robot Learning, volume 229 of Proceedings of
  massive multi-discipline multimodal understanding and              Machine Learning Research, pp. 2165–2183, 2023.
  reasoning benchmark for expert AGI. In Proceedings
  of the IEEE/CVF Conference on Computer Vision and
  Pattern Recognition (CVPR), pp. 9556–9567, 2024.

Yue, X., Zheng, T., Ni, Y., Wang, Y., Zhang, K., Tong, S.,
  Sun, Y., Yu, B., Zhang, G., Sun, H., Su, Y., Chen, W., and
  Neubig, G. MMMU-Pro: A more robust multi-discipline
  multimodal understanding benchmark. In Proceedings of
  the 63rd Annual Meeting of the Association for Computa-
  tional Linguistics (Volume 1: Long Papers), pp. 15134–
  15186, 2025. doi: 10.18653/v1/2025.acl-long.736.

Zadouri, T., Hoehnerbach, M., Shah, J., Liu, T., Thakkar,
  V., and Dao, T. FlashAttention-4: Algorithm and kernel
  pipelining co-design for asymmetric hardware scaling.
  arXiv preprint arXiv:2603.05451, 2026.

Zhang, N., Zhu, B., Zhou, S., and Chen, J. Restoring lin-
  guistic grounding in VLA models via train-free attention
  recalibration. arXiv preprint arXiv:2603.06001, 2026a.

Zhang, W., Wang, K., Ouyang, Y., Huang, X., Li, L., Su,
  K., Jin, W., Chai, W., Liang, H., Dou, Z., Chen, Y., and
  Chen, T. An unexpected robot policy: Early evaluations
  of GPT-6 Astra on RoboDojo and beyond. arXiv preprint
  arXiv:2609.24170, 2026b.

Zhang, Y., Zhang, H., Gao, F., Li, X., Liu, Z., Nie, Y., Zhu,
  C., Qiu, J., Yan, Y., Liu, J., et al. Harness VLA: Steering
  frozen VLAs into reliable manipulation primitives via
  memory-guided agents. arXiv preprint arXiv:2607.08448,
  2026c.

Zhao, Y., Gu, A., Varma, R., Luo, L., Huang, C.-C., Xu, M.,
  Wright, L., Shojanazeri, H., Ott, M., Shleifer, S., et al.
  PyTorch FSDP: Experiences on scaling fully sharded data
  parallel. Proceedings of the VLDB Endowment, 16(12):
  3848–3860, 2023. doi: 10.14778/3611540.3611569.

Zhou, S., Xu, F. F., Zhu, H., Zhou, X., Lo, R., Sridhar, A.,
  Cheng, X., Ou, T., Bisk, Y., Fried, D., Alon, U., and
  Neubig, G. WebArena: A realistic web environment for
  building autonomous agents. In International Conference
  on Learning Representations (ICLR), 2024.

Zhou, X., Xu, Y., Tie, G., Chen, Y., Zhang, G., Chu, D.,
  Zhou, P., and Sun, L. LIBERO-PRO: Towards robust and
  fair evaluation of vision-language-action models beyond
  memorization. arXiv preprint arXiv:2510.03827, 2025.

Zitkovich, B., Yu, T., Xu, S., Xu, P., Xiao, T., Xia, F.,
  Wu, J., Wohlhart, P., Welker, S., Wahid, A., et al. RT-2:
  Vision-language-action models transfer web knowledge

                                                                14
                            Training Reasoning Models in Simulation to Natively Use Real Robots

A. Training details
Table 1 lists the training setup. Training runs on LIBERO (Liu et al., 2023) for 225 steps and then on two RoboDojo (Chen
et al., 2026) tasks for 115 steps (Section 4); Section 3.2 describes the RL algorithm and the training infrastructure. During
training, the framework executes the JSON object of an action as a tool call to the simulator, and the result of the call is the
next observation. The controller that executes an action is specific to each robot: it drives LIBERO’s operational-space
controller on the Franka and follows Cartesian waypoints with inverse kinematics on RoboDojo’s ARX. The reasoning
effort is xhigh in every rollout. Earlier rounds remain in the context, and an episode ends when the simulator reports success,
when the step limit or the token budget of the context is reached, or when a response contains no valid action.

                                                     Table 1. Training setup.

Setting                  Value
Base model               Qwen3.8-27B (Qwen Team, 2026)
RL algorithm             GRPO (Shao et al., 2024) with DAPO’s group filter (Yu et al., 2025) and score centering (Marek & Ryabinin,
                         2026); a REINFORCE (Williams, 1992) policy loss in bypass mode, without PPO clipping (Schulman et al.,
                         2017)
Batch                    128 groups of 8 rollouts per step, counted after the group filter
Optimization             AdamW (Loshchilov & Hutter, 2019) with a learning rate of 10−6 and one update per step; the loss is averaged
                         over the generated tokens of a batch (token-mean), without a KL penalty or an entropy bonus
Sampling                 Temperature 1.0 over the full distribution
Curriculum               LIBERO: Goal, Spatial and Object for steps 1–148; all four suites from step 149 to step 225 (the LIBERO-only
                         model). RoboDojo: general pickup and align blocks for 115 steps from the LIBERO-only model
                         (steps 226–340)
Max sequence length      256k tokens on LIBERO, 160k on RoboDojo
Reasoning effort         xhigh throughout training
Framework                veRL (Sheng et al., 2025), fully asynchronous
Rollout                  veRL + LMCache (Liu et al., 2025b). H100: tensor parallelism 4; 64 rollouts per engine at a 160k cap and 32
                         at a 256k cap; 95%+ prefix-cache hits. GB300: tensor parallelism 2, without LMCache
Training                 H100: FSDP (Zhao et al., 2023) over 8 GPUs with 8-way sequence parallelism (Jacobs et al., 2024)
                         (FSDP8 × SP8), 32,512 tokens per GPU, FlashAttention-3 (Shah et al., 2024), activation offloading. GB300:
                         FSDP4 × SP4, 69,632 tokens per GPU, FlashAttention-4 (Zadouri et al., 2026). Gradient checkpointing (Chen
                         et al., 2016) throughout; one FSDP group per node, InfiniBand between nodes
Simulators               LIBERO: rendered on CPU on the rollout nodes. RoboDojo: Isaac (Mittal et al., 2025) containers on separate
                         GPU nodes


Infrastructure. Our training infrastructure, PEAR (a Post-training Engine for Agentic Robotics), is built on veRL (Sheng
et al., 2025) and LMCache (Liu et al., 2025b). We train our models on H100, H200 and GB300 GPUs and optimize PEAR
for each of them. On H100 GPUs, we serve rollouts with tensor parallelism 4 and train the policy with FSDP (Zhao et al.,
2023) over 8 GPUs combined with 8-way sequence parallelism (Jacobs et al., 2024) (FSDP8 × SP8), so that each GPU
holds 32,512 tokens. On GB300 GPUs, we serve rollouts with tensor parallelism 2 and train the policy with FSDP4 × SP4,
with 69,632 tokens per GPU. Each node forms one FSDP group, and nodes communicate over InfiniBand. To fit such long
sequences in memory, we use gradient checkpointing (Chen et al., 2016) throughout. On H100 GPUs, we also offload
activations and use FlashAttention-3 (Shah et al., 2024), and on GB300 GPUs we use FlashAttention-4 (Zadouri et al., 2026).
Each RL step uses 128 groups of 8 rollouts. LIBERO is rendered on the CPUs of the rollout nodes, whereas RoboDojo runs
in Isaac (Mittal et al., 2025) containers on separate GPU nodes. Training took about 50,000 H100-equivalent GPU-hours in
total.
During RL on LIBERO and RoboDojo, an episode contains about 94k tokens on average (1.8k of prompt and 92k of
response), 19.7 rounds and 39 to 59 images. Episodes become shorter as training proceeds, from 119k tokens over 19.9
rounds at the start to 82k tokens over 18.5 rounds at the end. Because each round extends the same context, most of each
request is a prefix that has already been processed. On H100 nodes, LMCache offloads the KV cache of these prefixes to
CPU memory. We set the number of concurrent rollouts so that the prefix-cache hit rate stays at about 95% or above: each
engine runs 64 rollouts concurrently when sequences are capped at 160k tokens and 32 when they are capped at 256k. On
GB300 nodes, we serve without LMCache because their host memory is too small to serve as an offload tier. An H100 node
with 8 GPUs and a GB300 node with 4 GPUs each generate about 2,000 to 3,000 tokens/s during rollout. Because of some
bugs, we did not enable multi-token prediction (MTP) for rollouts, but we will support it later.


                                                                15
                                                  Training Reasoning Models in Simulation to Natively Use Real Robots

RL runs fully asynchronously in veRL, so the policy that generates a rollout lags one or two versions behind the policy
being trained. We correct for this mismatch with score centering (Marek & Ryabinin, 2026), which subtracts from each
token’s score function its expected value under the rollout policy’s next-token distribution. We use score centering alone,
without truncated importance sampling.

B. LIBERO by suite and effort
Table 2 breaks down the LIBERO results of Figure 3b and Figure 9b by suite, and Figure 10a shows them at max effort.
Among the vision-language models, the LIBERO-only model has the highest Spatial and Object scores; on Goal and
LIBERO-Long, its scores fall between those of the frontier models at medium and at max effort, and 19% and 33% of its
episodes on these two suites end when the context reaches the 256k-token budget.

Table 2. LIBERO success rate (%) by suite. The low-effort row is the mean of two evaluation runs. The π0.5 row is from the openpi
repository (Physical Intelligence, 2025). Bold: best VLM in each column, among the max and xhigh rows and among the medium rows.

                                    Model                                       Effort         Spatial     Object   Goal      Long    Average
                                    Vision-language models
                                    Qwen3.8-27B                                 xhigh            1.2         1.8     2.8        0.4      1.6
                                    GPT-6.1 Sol (OpenAI, 2026a)                 max             78.8        83.4    76.8       65.8     76.2
                                    GPT-6 Astra (OpenAI, 2026b)                 max             82.6        82.2    80.2       77.4     80.6
                                    GPT-6.1 Sol                                 medium          22.8        69.2    58.2       42.2     48.1
                                    GPT-6 Astra                                 medium          26.0        67.0    59.4       44.6     49.3
                                    Vision-language-action model, supervised fine-tuned on LIBERO
                                    π0.5                            –            98.8      98.2   98.0                         92.4     96.9
                                    This work
                                    Ours (LIBERO only)                          xhigh           85.8        97.0    61.4       53.2     74.4
                                    Ours (LIBERO only)                          low             30.4        35.9    18.9       2.5      21.9



                          (a) LIBERO by suite                        (b) LIBERO-Pro by perturbation                              (c) LIBERO-Plus by perturbation
               Sol, max       Astra, max      Ours (LIBERO only)                π0.5        Ours (LIBERO only)
              100                                                  100                                                                                 LIBERO 74.4
                                                                                                                     Background                            70.8
                                                                                                                           Lighting                        69.8




Success (%)
                                                                                                                       Language                            68.4
               50                                                   50                                                     Camera                          67.5
                                                                                                                            Layout                         65.4
                                                                                                                             Noise                         60.0

                                                                         0.75                                        Initial state                         37.9
                0                                                    0
                    Spatial    Object      Goal      Long                  task        position wording   object                  0             50           100

Figure 10. LIBERO by suite, and LIBERO-Pro and LIBERO-Plus by perturbation. (a) Success rate (%) on LIBERO by suite,
against the frontier VLMs at max effort (Table 2). (b) Success rate (%) on LIBERO-Pro by perturbation type: an unseen task in a training
scene, swapped object positions, a reworded instruction and restyled1objects (Table 3). (c) The LIBERO-only model on LIBERO-Plus by
perturbation dimension (10,030 episodes); the dashed line marks its success rate on LIBERO.




                                                                                             16
                               Training Reasoning Models in Simulation to Natively Use Real Robots

C. Robustness by perturbation and by suite
Table 3 reports LIBERO-Pro (Zhou et al., 2025) results by perturbation type, on which Figure 4b and c and Figure 10b are
based. Table 4 reports the success rate of the LIBERO-only model by suite on LIBERO and the two perturbed sets. On
LIBERO-Plus (Fei et al., 2026) (Figure 10c), the LIBERO-only model is most sensitive to the robot’s initial state, which
costs it 36.5 points.

Table 3. LIBERO-Pro success rate (%) by perturbation type, both policies trained on LIBERO; 2,000 episodes per type for our model.
The π0.5 row averages the per-suite results of Zhou et al. (2025, Tables 2–5 of the first arXiv version) over the four suites. Bold: best in
each column. Task: the same scene with a different task. Position: the objects’ positions swapped. Semantic: the instruction reworded.
Object: the objects restyled. Mean: over the four types.

                       Model                                       Task      Position   Semantic    Object    Mean
                       π0.5 , supervised fine-tuned on LIBERO      0.75       20.8        95.8       96.0      53.3
                       Ours (LIBERO only), xhigh effort            57.4       57.5        73.3       60.2      62.1



Table 4. The LIBERO-only model by suite, on LIBERO and on the two perturbed sets (success rate, %); perturbations reduce
every suite’s success rate by 7–15 points. LIBERO-Pro’s numbers include its unperturbed tasks (64.5 on average; 62.1 over the four
perturbations alone). LIBERO-Pro results by perturbation type are in Table 3, and LIBERO-Plus results by perturbation dimension in
Figure 10c.

                                          Suite      LIBERO      LIBERO-Plus          LIBERO-Pro
                                          Spatial      85.8           75.7               78.9
                                          Object       97.0           82.7               86.4
                                          Goal         61.4           46.8               48.7
                                          Long         53.2           44.5               43.8



D. RoboLab-120 by task difficulty
Table 5 breaks down the RoboLab-120 (Yang et al., 2026b) results of Section 4.3 by task difficulty and adds RoboLab’s
Score, which gives partial credit for the subtasks that a policy completes. Among the policies in Table 5, the final model
achieves the highest success rate on simple and moderate tasks. On complex tasks, Cosmos3-Nano-Policy (NVIDIA, 2026a)
leads with 25.3%, whereas the final model reaches 13.2%. The LIBERO-only model improves over the base model mainly
on simple and moderate tasks (from 5.2% to 28.6% and from 7.7% to 19.5%).

Table 5. RoboLab-120 by task difficulty. Success rate (%) on all 120 tasks and by difficulty (64 simple, 39 moderate and 17 complex
tasks, ten episodes each), and Score, RoboLab’s graded measure of progress through a task’s subtasks, where a success scores 100. The
final model is trained with RL on LIBERO and RoboDojo, and its values are the mean of two evaluation runs (2,400 episodes). Other
policies: the RoboLab leaderboard (NVIDIA, 2026c, data of 29 October 2026). Bold: best in each column.

                    Model                                            All      Simple    Moderate    Complex      Score
                    Our base model
                    Qwen3.8-27B                                      5.4        5.2        7.7         1.2        12.1
                    Generalist robot policies
                    Cosmos3-Nano-Policy (NVIDIA, 2026a)             36.8       40.6       35.4         25.3       51.9
                    π0.5 (Black et al., 2025a)                      28.0       29.7       31.5         13.5       43.4
                    DreamZero (Ye et al., 2026)                     25.7       26.1       30.0         14.1       39.8
                    GR00T N1.6 (NVIDIA GEAR Team, 2025)              7.2        8.8        7.9          0.0       17.1
                    This work
                    Ours (LIBERO only)                              22.1       28.6       19.5         3.5        35.0
                    Ours                                            37.3       44.6       35.8         13.2       51.3




                                                                    17
                               Training Reasoning Models in Simulation to Natively Use Real Robots

E. The full RoboDojo benchmark
Figure 11 shows the average success rate on the full RoboDojo simulation benchmark (Chen et al., 2026), of which
Section 4.4 reports two tasks. The benchmark has 42 tasks in five capability dimensions: Generalization, Memory, Long-
Horizon, Precision and Open. Its 12 Generalization tasks are evaluated in a standard and a randomized setting, which
gives 54 task settings, and we run 10 episodes of each, 540 episodes in total. We follow RoboDojo’s official scoring
rule: the success rate measures binary task completion, the success rate of a dimension is the mean over its tasks, and the
overall success rate is the mean of the five dimensions rather than of all tasks. The leaderboard entries of GPT-5.5 and
DeepSeek-Flash are scored with the same rule, so their results can be compared with ours.
The base model succeeds in 1 of the 540 episodes, on stack blocks random. The final model succeeds in 21 episodes:
8 of 10 on general pickup and 7 of 10 on align blocks, the two tasks used in training, and 3 of 10 on each of
match and pick from conveyor and solve equation.

A large part of the failures is due to the length of RoboDojo’s tasks. The context window of our model is 256k tokens, and
370 of the final model’s 540 episodes (68.5%) end in failure because this window is exhausted. We believe that a stronger
foundation model with a longer context window, trained with RURL, or a harness that manages the context could reach
higher success rates.

                                                                     RoboDojo (54 tasks)

                                                          6                                   5.50




                                            Success (%)
                                                          4

                                                                                   1.92
                                                          2
                                                                        0.88
                                                              0.08
                                                          0
                                                              Base     GPT-5.5   DeepSeek-    Ours
                                                                                   Flash

Figure 11. Average success rate on the full RoboDojo benchmark. All four models are scored with RoboDojo’s official rule, the mean
success rate of its five capability dimensions. The base model and the final model are evaluated with 10 episodes per task setting. GPT-5.5
and DeepSeek-Flash are entries of the leaderboard (RoboDojo Team,    1 2026) from the RoboDojo team’s evaluation of language models as
policies (Zhang et al., 2026b), with 50 and 10 episodes per task.


F. General benchmarks
Table 6 lists the numbers behind Figure 8, together with the category of each benchmark and its number of questions and
samples per question.

Table 6. General benchmarks. The final model and the base model on the same questions, with paired 95% intervals and the
number of questions (and samples per question). The intervals are from a paired bootstrap over questions with 2,000 resamples.
evalscope (ModelScope Team, 2024) 1.13.0, vLLM (Kwon et al., 2023) in BF16, thinking-mode sampling (temperature 1.0, top-p 0.95,
top-k 20). Changes and means are computed before rounding. Nine-benchmark means: 81.64 for the base model and 81.49 for the final
model. For reference, the LIBERO-only model averages 81.31.

            Benchmark                 Category                            Questions          Base    Ours   Change     95% CI
            AIME 2026                 math                                 30×16             98.3    98.5   +0.2     [−1.7, +2.9]
            GPQA Diamond              science                              198×8             89.6    89.7   +0.1     [−1.0, +1.2]
            IFBench                   instruction following           300, prompt strict     73.0    72.7   −0.3     [−4.0, +3.3]
            LiveCodeBench v6          coding                               131×4             88.0    88.4   +0.4     [−2.1, +2.9]
            RealWorldQA               visual QA                              765             84.1    83.7   −0.4     [−2.4, +1.6]
            ERQA                      embodied reasoning                     400             68.5    66.5   −2.0     [−6.2, +2.2]
            MMMU (val)                multimodal                             900             80.7    81.0   +0.3     [−1.3, +2.0]
            MMMU-Pro standard         multimodal                      1730, 10 options       77.3    77.6   +0.3     [−1.1, +1.7]
            MMMU-Pro vision           multimodal                            1730             75.4    75.4   +0.1     [−1.4, +1.5]




                                                                           18
                               Training Reasoning Models in Simulation to Natively Use Real Robots

G. Real-robot trials
Table 7 lists every real-robot trial and the cause of each failure. All three models use the same protocol on the same robot at
xhigh effort, and none of them was trained on this robot or on any real-robot data. The final model was trained on the two
corresponding tasks in RoboDojo with a different robot, whereas the LIBERO-only model and the base model were not.
The final model succeeds in 18 of 30 trials, the LIBERO-only model in 7 and the base model in none. The successful trials
of the final model take between 7 and 24 rounds, and its failed trials end after between 6 and 25 rounds.
Failure causes. A trial fails when it exceeds 25 rounds or 32k reasoning tokens in a single round (Section 4), or when the
model does not complete the task. The base model runs out of rounds in 25 of its 30 trials, knocks the object over in 4 and
finishes with the blocks not aligned in 1. The 23 failures of the LIBERO-only model are more varied: it runs out of rounds
in 10 trials, knocks the object over in 4, reasons for more than 32k tokens in a single round in 4, stops automatically in an
unsafe pose in 2, does not fully lift the object in 2 and picks up the wrong object in 1. The final model shows none of these
last four kinds of failure: in its 12 failed trials, it runs out of rounds in 6, finishes with the blocks not aligned in 3 and knocks
the object over in 2, and the tennis ball rolls away in 1. No model picks up the air pump, which is knocked over in all 6 of its
trials, or the brush, with which 5 of the 6 trials run out of rounds.

Table 7. Every real-robot trial, all models at xhigh effort on a dual-arm YAM. Align blocks: two trials in each of five scenes, which
differ in the initial layout of the blocks and the set square, all with the instruction “Use the set square to push the three blocks into a
straight, aligned row, then release the set square and reset the robot arm.” General pickup: two trials per object, “Pick up the ⟨object⟩ by
10 cm.” S: success within the budget of 25 rounds; F: failure, followed by its cause. Rounds: ran out of rounds; 32k tokens: reasoned for
more than 32k tokens in a single round; toppled: knocked the object over; unaligned: finished with the blocks not aligned; not lifted: did
not fully lift the object; wrong object: picked up the wrong object; rolled: the ball rolled away; unsafe: stopped automatically in an unsafe
pose. Rounds: the number of rounds, at most 25. Context: tokens used by the last of these rounds, out of 260,096.

                                      Qwen3.8-27B (base)                  Ours (LIBERO only)                            Ours
  Scene or object       Trial Result          Rounds Context Result                  Rounds Context Result              Rounds Context
  Align blocks
  Scene 1                 1    F: unaligned        12     40.0k   F: unsafe               20     78.2k   S                     10    54.8k
                          2    F: rounds           25     77.7k   S                       24     57.8k   F: unaligned           9    34.5k
  Scene 2                 1    F: rounds           25    103.4k   F: 32k tokens           10     99.4k   S                     14    47.1k
                          2    F: rounds           25     60.6k   F: rounds               25    106.0k   S                      8    26.1k
  Scene 3                 1    F: rounds           25     69.6k   F: rounds               25    131.8k   S                     18    80.0k
                          2    F: rounds           25     54.6k   F: rounds               25     72.0k   F: rounds             25   119.6k
  Scene 4                 1    F: rounds           25     72.1k   F: rounds               25    121.0k   F: unaligned           8    44.5k
                          2    F: rounds           25    176.4k   F: rounds               25    117.2k   S                     20    72.0k
  Scene 5                 1    F: rounds           25     66.2k   F: rounds               25    136.8k   S                     13    40.1k
                          2    F: rounds           25    141.8k   F: rounds               25     98.5k   F: unaligned          11    40.7k
  General pickup
  Air pump                1    F: toppled           5     17.6k   F: toppled               6     22.0k   F: toppled             7    28.9k
                          2    F: toppled           3      7.4k   F: toppled              13     33.4k   F: toppled             6    20.6k
  Brush                   1    F: rounds           25     66.0k   F: unsafe               19     86.4k   F: rounds             25   107.5k
                          2    F: rounds           25     71.8k   F: rounds               25    126.2k   F: rounds             25    92.1k
  Dishwashing liquid      1    F: rounds           25     40.0k   F: 32k tokens           15     79.7k   F: rounds             25   108.3k
                          2    F: rounds           25     74.8k   F: 32k tokens           17    131.4k   S                     13    33.8k
  Stapler                 1    F: rounds           25     85.0k   F: wrong object         10     59.7k   S                     13    52.5k
                          2    F: rounds           25    103.1k   F: rounds               25     93.4k   F: rounds             25   138.8k
  Remote control          1    F: rounds           25    100.0k   F: rounds               25    157.9k   S                     14    48.9k
                          2    F: rounds           25     87.7k   S                       21     76.5k   S                      7    23.5k
  Rope                    1    F: rounds           25     75.4k   S                       22    135.7k   S                      9    47.6k
                          2    F: rounds           25     38.4k   S                        7     15.2k   S                      9    25.6k
  Screw                   1    F: rounds           25     46.6k   S                       13     31.8k   S                     18    82.3k
                          2    F: rounds           25     77.6k   S                       11     33.4k   S                     24   132.0k
  Spray can               1    F: toppled          16     51.9k   F: toppled               6     21.1k   F: rounds             25   129.4k
                          2    F: toppled          15     31.3k   F: toppled               8     21.5k   S                      8    36.8k
  Tennis ball             1    F: rounds           25     60.8k   F: 32k tokens           15    141.1k   S                     22    91.5k
                          2    F: rounds           25     90.3k   S                       19     69.1k   F: rolled             17    81.9k
  Turtle plush toy        1    F: rounds           25     54.2k   F: not lifted           11     33.1k   S                     15    28.2k
                          2    F: rounds           25     67.3k   F: not lifted           10     27.3k   S                     10    23.6k
  Successes                    0/30                               7/30                                   18/30


                                                                     19
                          Training Reasoning Models in Simulation to Natively Use Real Robots

H. Prompts
The system prompt consists of a protocol that is the same for every environment, an ENVIRONMENT section that is specific
to the benchmark, and the task. The template is given below, where {environment} and {instruction} stand for
the benchmark’s ENVIRONMENT section and the task instruction and all other text is given to the model as shown.
 You are controlling a robot. Each turn you see the robot's current state and its camera images, and
 you respond with the next action.

 ## OBSERVATION

 The robot is made of named parts, and each part has named quantities you can set. Every turn begins
 with the current value of every such quantity, grouped by part, followed by the camera images:

 {"<part>": {"<quantity>": <value>, ...}, ...}

 Lengths are in centimeters and angles in radians; any other quantity is a plain number. Nothing
 beyond these names is given about what each quantity corresponds to.

 ## ACTION

 The action changes the listed quantities by these amounts:

 {"<part>": {"<quantity>": <change>, ...}, ...}

 Write the change of every quantity; 0 leaves a quantity as it is.

 ## EXECUTION

 The action ends once every target is reached and the robot is at rest. If something keeps a target
 from being reached, the robot stops there and the action ends. Either way, you then receive the next
 observation.

 ## RESPONSE FORMAT

 End your response with exactly one fenced json block containing the action, and nothing after it:

 ```json
 <action>
 ```

 ## ENVIRONMENT

 {environment}

 ## TASK

 {instruction}

LIBERO’s ENVIRONMENT section describes its two cameras.
 − agentview: a fixed camera; the robot's base is at the top of its image, +x points toward the
 bottom of the image and +y toward its left.
 − wrist: a camera on the gripper; with the gripper pointing straight down at yaw 0, +x points toward
 the top of its image and +y toward its right.
 − the episode ends by itself as soon as the task is done: while observations keep coming, the task
 is not done yet.




                                                          20
                         Training Reasoning Models in Simulation to Natively Use Real Robots

RoboDojo’s ENVIRONMENT section describes the frame of the two arms, the orientation of the grippers and the three
cameras. On the real YAM, the prompt follows the same template with this section.
 Robot and frame:
 − left_arm and right_arm share one frame. The origin is midway between the two arms' bases, at the
 height they are mounted at; +x points forward, +y to the robot's left, +z up.
 − left_arm works on the +y side, right_arm on the −y side.

 Gripper orientation:
 − Both grippers start pointing forward (roll −1.57, pitch 0, yaw 1.57).
 − To grasp from above, first turn the gripper to point down: from the start, a roll change of +1.57
 points it straight down.
 − Pointing down, yaw turns the gripper about the vertical: at yaw 1.57 its fingers sit on its left
 and right and pinch along y; at yaw 0 they sit in front and behind and pinch along x.

 Cameras:
 − head: fixed above the robot, looking forward and down. Up in the image is +x (farther from the
 robot), left is +y.
 − left_wrist, right_wrist: one on each gripper, looking along its fingers, which show at the left
 and right edges of the image. With the gripper pointing straight down at yaw 1.57, up in the image
 is +x and left is +y.

 Ending:
 − The episode ends by itself as soon as the task is done: while observations keep coming, the task
 is not done yet.
 − Unless the task is to end up holding something, it is done only once both arms are back near the
 values they started with.

 Answer format:
 − Every action lists all four parts with every quantity; write 0 for whatever should not change. For
 example, this action only lowers the right gripper by 5 and closes it:
 ```json
 {"left_arm": {"x": 0, "y": 0, "z": 0, "roll": 0, "pitch": 0, "yaw": 0}, "right_arm": {"x": 0, "y":
 0, "z": −5, "roll": 0, "pitch": 0, "yaw": 0}, "left_gripper": {"width": 0}, "right_gripper":
 {"width": −1}}
 ```

RoboLab’s ENVIRONMENT section describes the frame of the arm, the gripper and the two cameras.
 Robot and frame:
 − The arm's frame has its origin at the robot's base, at the height of the table top: +x points
 forward, +y to the robot's left, +z up.
 − The arm's position is the point between the gripper's finger pads, about 2 above the fingertips.

 Gripper:
 − Pointing straight down is roll 3.14 (or −3.14) and pitch 0; pointing down, yaw turns the gripper
 about the vertical, and at yaw 0 its fingers pinch along y. Yaws 3.14 apart pinch alike, and the
 wrist turns a little less than half a turn either way from yaw 0: of two such yaws, turn to the one
 nearer 0.
 − Open, the fingers are about 8 cm apart. A close lasts until an open: when it left the fingers wide
 apart, closing again changes nothing. Closing also draws the gripper back a little along its axis,
 so the fingers close where they were.

 Cameras:
 − over_shoulder: fixed on the robot's left, looking forward and down across the table; +x points
 toward the upper left of the image and +y toward its left.
 − wrist: on the gripper, behind the fingers and to their right, looking down past them; with the
 gripper pointing down at yaw 0, +x points toward the bottom of the image and +y toward its right,
 and the spot straight below the fingers lies right of the image centre, and above it while the
 gripper is high.

 Ending:
 − The episode ends by itself as soon as the task is done.
 − The task has a time limit, and every action spends some of it.


                                                         21

