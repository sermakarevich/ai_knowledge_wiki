# What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement
> PDF pinned (not copied): https://arxiv.org/pdf/2611.37168 — work/source.pdf is 10945115 bytes (> 2 MB limit), see /Users/sergii/.local/share/agentic_factory/distill/dec-distill-15-1796363264/.
Source: https://arxiv.org/pdf/2611.37168
Kind: pdf
Fetched: 2026-12-04T05:47:46.849537+00:00
Tool: pdftotext

                                                       What Improves, Who Drives It:
                                           A Roadmap Towards Reliable Recursive Self-Improvement

                                           Zhaoxu Liu1,∗ , Yuyuan Feng1,∗ , Sihan Huang1 , Haocong Niu1 , Chaobin Yang2 , Yujing
                                         Zhang3 , Chang Yang3 , Wei Chen1 , Jiwei Zheng4 , Jiao Li4 , Zhihong Zhang2 , Xiao Huang3 ,
                                                                Xin Wang1 , Qinggang Zhang1,† , Yi Chang1,†




arXiv:2611.37168v1 [cs.AI] 27 Nov 2026
                                                    1
                                                        Jilin University 2 Xiamen University 3 The Hong Kong Polytechnic University
                                                            4
                                                              Chinese Academy of Medical Sciences and Peking Union Medical College
                                                                       ∗
                                                                           Equal Contribution, † Corresponding Authors



                                                                                           Abstract
                                             Recent advances in Large Language Models (LLMs) have enabled AI systems to evolve beyond
                                             conventional question answering and content generation toward agents capable of performing com-
                                             plex, long-horizon tasks in dynamic environments. Along with this development, agent improve-
                                             ment has expanded from temporal output refinement to persistent updates of models, harnesses,
                                             and further to the continuous adaptation of environments and learning conditions. Meanwhile,
                                             feedback acquisition, utilization, and evolution have become increasingly automated, enabling
                                             agents to guide subsequent improvements more autonomously. However, sustained improvements
                                             in agent capabilities do not necessarily translate into enhanced abilities to generate further im-
                                             provements. Recursive Self-Improvement extends the improvement to the mechanism responsible
                                             for producing subsequent improvements. Nevertheless, achieving reliable RSI remains challeng-
                                             ing, particularly in identifying appropriate components for evolution and obtaining valid feedback
                                             signals to guide evolutionary updates. Inappropriate evolution targets and feedback sources may
                                             lead to ineffective modifications, capability degradation, and error accumulation across recursive
                                             iterations. To systematically analyze these two challenges for reliable RSI, this survey introduces
                                             a two-axis taxonomy comprising What Improves and Who Drives Improve, characterizing agent evolu-
                                             tion from the complementary perspectives of evolution targets and driving mechanisms. Building
                                             on this taxonomy, we organize existing studies into seven interrelated milestones, covering output
                                             refinement, foundation model training, agent harness evolution, environment synthesis, feedback
                                             automation, agent–environment co-evolution, and recursive self-improvement. Furthermore, we
                                             examine the construction, self-modification, cross-generational reuse, and capability evaluation
                                             of improvement mechanisms, and systematically review representative benchmarks, practical ap-
                                             plications, and promising research opportunities toward reliable RSI. All the related resources,
                                             including research papers, open-source data, and projects, are collected for the community at
                                             https://github.com/DEEP-JLU/Awesome-RSI.
                                             Index Terms: Recursive Self-Improvement, Self-Evolving Agent

                                             Q Email: qinggangzhang@jlu.edu.cn




                                                                                               1
Contents
1   Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     4

2   Preliminaries . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      5
    2.1 Definitions and Scope . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          5
    2.2 Two Complementary Views of Agent Improvement towards RSI . . . . . . . . . . . . . . . . .                     7

3   Milestone I: Refining Output    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    9

4   Milestone II: Training Foundation Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        9
    4.1 Enhancing Intrinsic Capabilities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        10
    4.2 Strengthening Adaptive Capabilities . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           10

5   Milestone III: Evolving Agent Harness . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       11
    5.1 Workflow Optimization . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         11
    5.2 Tool Integration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      12
    5.3 Memory Management . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             12
    5.4 Skill Evolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       12
    5.5 Harness Design Orchestration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          12

6   Milestone IV: Building Environment . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      13
    6.1 Environment Synthesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         13
    6.2 Environment Orchestration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           14
    6.3 Environment Evolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           15

7   Milestone V: Automating Feedback . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        15
    7.1 Human-Steered Feedback . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            15
    7.2 Environment-Grounded Feedback . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             16
    7.3 AI-Facilitated Feedback . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         17
         7.3.1 LLM as a Judge . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           17
         7.3.2 Agent as a Judge . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         17
         7.3.3 Decision Model as a Judge . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            18
    7.4 Evolving Feedback . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         18

8   Milestone VI: Co-Evolving Agent and Environment . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         19
    8.1 Asynchronous Co-Evolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           20
    8.2 Synchronous Co-Evolution . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          20

9   Milestone VII: Approaching Recursive Self-Improvement . . . . . . . . . . . . . . . . . . . . . . . . .           21
    9.1 Meta-Improvement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          22
    9.2 Successively Stronger Agents . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          22
    9.3 Verifiable Recursive Improvement . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          23

10 Benchmarks and Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          23
    10.1 What Improves: Target Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           23
    10.2 Who Drives Improve: Feedback Evaluation . . . . . . . . . . . . . . . . . . . . . . . . . . . .              25

11 Applications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     26
    11.1 Software Engineering. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        26
    11.2 Autonomous AI Research. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          26
    11.3 Scientific Discovery. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      26
    11.4 Web and Digital Agents. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        26
    11.5 Open-World and Embodied Agents. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              26




                                                           2
12 Challenges and Future Directions  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      28
   12.1 Trustworthy RSI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       28
   12.2 Scientific Agent RSI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      29
   12.3 Multi-Agent RSI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       30
   12.4 RSI Infrastructure . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      30
   12.5 Intelligence Explosion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      31

13 Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   31




                                                          3
1   Introduction
Recent advances in large language models (LLMs) in language understanding, complex reasoning, and
decision-making have enabled AI systems to go beyond conventional question answering and content gen-
eration toward agents capable of performing complex, long-horizon tasks in dynamic environments [107,
217, 256, 483]. Unlike conventional model inference, agent performance depends not only on the underlying
foundation model but also on multiple system components, including task planning, workflow orchestration,
memory management, tool use, and environmental interaction [265, 290, 335, 417, 451]. Meanwhile, agents
continuously generate task outcomes, interaction trajectories, and experiences of success and failure during
execution, providing valuable information for subsequent system improvement [306, 335, 468]. How to trans-
form such execution experiences into system capabilities that can be accumulated and reused across runs has
become an important research question in agent improvement.
Toward this goal, recent studies have progressively expanded from temporal output refinement to persistent
updates of models and harnesses, and further to the continuous adaptation of environments and learning
conditions [102, 235, 259, 342, 400]. Meanwhile, the acquisition, utilization, and evolution of feedback have
also become increasingly automated, reducing reliance on human intervention and enabling systems to guide
subsequent updates more autonomously [12, 30, 374, 494]. Together, these advances have driven sustained
and recursive improvements in the capabilities of AI agent systems. However, capability gains in one iteration
do not guarantee continued improvement in subsequent iterations. What’s more, improving agent capabilities
does not necessarily enhance the ability to generate further improvements. Recursive self-improvement (RSI)
enables agents to enhance not only their task-solving capabilities but also the mechanisms that drive further
capability gains [99, 291, 455].
Existing surveys have examined self-improvement from two complementary perspectives. Mechanism-oriented
surveys map the technical routes through which agent systems improve, organizing methods by editable
components and update timing [79, 89, 340], update targets and learning signals [281], or model–environment
co-evolution [390]. Recursion-oriented surveys examine the boundaries and development of RSI, emphasizing
the distinction between repeated optimization and recursive improvement, the degree of loop closure, and
increasing autonomy over the improvement process itself [35, 74, 181]. These studies provide important
foundations for understanding the different levels and mechanisms of recursive agent improvement.
However, achieving reliable recursive self-improvement remains challenging and requires both selecting ap-
propriate components for evolution and using valid signals to guide the evolution updates. On the one hand,
capability bottlenecks may originate in different system components and their interactions, making it hard
to identify what to improve. Noise and bias in execution experiences and automated feedback may fur-
ther lead to inappropriate updates, preventing modifications from addressing the actual limitations of the
system [129, 341, 350]. On the other hand, even when appropriate components are selected for evolution,
unreliable feedback signals or discrepancies between evaluation criteria and actual objectives may steer the
improvement process away from its intended direction. Moreover, modifications across iterations may cause
capability degradation and interference among system components, undermining the long-term retention of
improvements [293, 344]. Even when a system continuously produces better-performing agents, its improve-
ment process may still rely on fixed update strategies, and such gains alone do not establish whether its
ability to generate further improvements has increased [311, 354, 435, 454]. Therefore, achieving reliable RSI
requires not only identifying appropriate evolution targets but also obtaining accurate and effective feedback
signals to guide their evolution. Furthermore, whether these improvements can be sustained and translated
into genuine gains in recursive improvement capability requires rigorous evaluation.
Motivated by these observations, this survey systematically examines the technological roadmaps from task-
local agent optimization toward Reliable Recursive Self-Improvement. We introduce a two-axis analytical tax-
onomy comprising What Improves and Who Drives Improve, which characterize the components subject to
modification and the sources and mechanisms of feedback driving improvement, respectively, as illustrated in
Fig. 1. Building on this taxonomy, we organize existing research into seven interrelated milestones according
to the expansion of improvement capabilities and their underlying mechanistic requirements, as illustrated
in Fig. 3. These milestones cover output refinement, foundation model training, agent harness evolution, en-
vironment synthesis, feedback automation, agent-environment co-evolution, and recursive self-improvement.


                                                      4
                                                                                                                                                            Who Drives
                                                                                                                                                             Improve?



                                          ECHO                                  Self-Harness                  WorldEvolver    Who Grades the Grader?
        RubSE            iRULER
                                          Meta-rewarding LMs                                                                                                    Evolving
                                                                                Meta-Harness                  WebEvolver      RQGM           Hyperagents
        Feedback to Rubrics               Self-rewarding LMs                     RuHarness                    CoMAP           MetaSkill-Evolve                 Feedback

         Reflexion            AIDE        Constitutional AI           SPPO      ReasoningBank                 Agent-World     Dream-RSI            AIDE²

         CRITIC                           RLAIFvsRLHF                                                                         MetaRSI              MGM
                              CoVE                                    Re-Rest   JIT-Agent          Voyager    DataEnvGym
                                                                                                                                HGM                DGM            AI-
        Self-Debugging
                                          UltraFeedback                         RSIAgent                      EnvHarness
                                                                                                                                                               Facilitated
                                                                      RLAIF-V                       ExpeL                                          RRSI
                                                                                                                              Gödel Agent
        Self-Refine           LDB         Self-Refinement Tuning                                    ADAS      OMNI-EPIC
                                                                                SkillWeaver                                                        SICA

                                           SEAL           DeepSeek-R1           AFlow           EvoFlow       ScalerEnv
        CodeAgent        SWE-Search                                                                                                         Promptbreeder
                                                                                                                                                              Environment
                                                                                DyTopo          A2Flow        Absolute Zero
        SWE-Agent            SelfEvolve     RLEF          STaR                                                                              Frontis-MA1

                                                                                                                                                               -Grounded
        ProMiSe                            R-Zero         AgentTuning           GPTSwarm                                                    RSIFlow
                             CodeT
        AlphaCode                          RLTF               SCoRe                                           EnvFactory                    STOP

        HIPPO           REVISE            InstructGPT          DPO
                                                                                                                                                              Human-
         R3          HiLDe                WebGPT
                                                                                                                                                              steered




   What
 improves?              Output                       Model                        Harness                    Environment                Improver



Figure 1 Two-Axis Taxonomy Towards Recursive Self-Improvement. What Improves and Who Drives Improve jointly
characterize the scope and mechanisms of agent improvement, providing a unified view of how expanding improvement
targets and increasingly autonomous feedback support progress toward RSI.


Furthermore, we examine the construction, self-modification, cross-generational reuse, and capability evalu-
ation of improvement mechanisms, and systematically review relevant benchmarks, applications, and open
challenges. Through these analyses, this survey provides a systematic perspective and research roadmap for
understanding existing advances in agent improvement and exploring reliable, sustainable, and verifiable RSI.
The main contributions of this survey are summarized as follows:
      • We systematically analyze existing improvement approaches along two complementary dimensions,
        What Improves and Who Drives Improve, characterizing the roles and interrelationships of different
        improvement mechanisms and clarifying the capability boundaries among task-local optimization, per-
        sistent system improvement, and recursive self-improvement.
      • We organize existing research into seven interrelated milestones, systematically examining the improve-
        ment capabilities and limitations of different approaches and elucidating the key connections between
        the accumulation of agent capabilities and the recursive enhancement of improvement mechanisms.
      • We further investigate the cross-generational inheritance and capability evaluation of improvement
        mechanisms, summarize representative benchmarks, practical applications, and open challenges, and
        discuss research directions toward reliable, sustainable, and verifiable RSI.

2     Preliminaries
We clarify the core concepts and scope of agent improvement, and then introduce two complementary views,
What Improves and Who Drives Improve, to establish the conceptual foundation for the roadmap toward
recursive self-improvement (RSI).

2.1     Definitions and Scope
An Agent is an interactive computational system that perceives its environment, makes decisions, and per-
forms tasks through iterative execution. It primarily consists of a Foundation Model and an Agent Harness,



                                                                                      5
                     Milestone I:
                     Refining           Self-Refine [235] CRITIC [102] Self-Debugging [39] CoVe [68] RCI [161] SelfEvolve [142] SWE-agent [407] LDB [479] RubSE [396]
                     Output
                                        Enhancing
                                                            STaR [433] ReST [106] SPIN [44] Quiet-STaR [434] V-STaR [119] ReST-MCTS* [440] rStar-Math [104] DeepSeekMath [297]
                                        Intrinsic
                                                            DeepSeek-R1 [107] Open-Reasoner-Zero [120] SCoRe [165] Absolute Zero [469] R-Zero [128] Beyond Human Data [307]
                     Milestone II:      Capabilities
                     Training
                     Foundation Model   Strengthening       Toolformer [290] ToolLLM [274] FireAct [29] AgentTuning [436] ToolCPT [416] Memory-R1 [406] Agentic Memory [427] SkillRL [384]
                                        Adaptive            SAGE [338] Skill1 [304] SkillGraph [187] SkillGym [93] Search-R1 [149] ReTool [82] AutoTool [495] ToolOrchestra [315]
                                        Capabilities        Agent Lightning [230] Self-HPO [365] COEVO [38] CodeGym [73] OpenAgent [231] RSIPO [441] SAAS [326] BAPO [215]

                                        Workflow
                                                            GPTSwarm [493] AutoFlow [192] AFlow [451] MASS [481] AgentPrune [442] EvoFlow [443] A2Flow [471] ADAS [123] CollabFlow [133]
                                        Optimization

                                        Tool Integration    LATM [25] CRAFT [429] TroVE [356] ReGAL [313] ToolLibGen [431] GATE [229] ContDa [370] CREATOR [272]

                                                            Reflexion [306] ExpeL [468] ReasoningBank [260] DC [317] A-MEM [400] ReMe [26] Darwinian Memory [244] MemRL [461]
                                        Memory
                     Milestone III:                         MemEvolve [445] EvolveMem [211] MemSkill [448] MetaMem [394] ACE [459] MemSyco-Bench [388] RSIAgent [491] MemAdapter [251]
                                        Management
                     Evolving                               EvoMemState [389]
                     Agent Harness
                                                            Voyager [335] ASI [360] SkillWeaver [472] AutoSkill [415] Trace2Skill [250] SkillX [334] SkillClaw [233] PSN [301] SkillForge [219]
                                        Skill Evolution     ContractSkill [228] CoEvoSkills [447] Skill-R1 [331] EviSkill [487] SkillOpt [414] GraphSkillAA [295] WikiSkill [325] Skill.state [8]
                                                            JitSkill [204]

                                        Harness Design      AgentSquare [294] Meta-Harness [175] Self-Harness [449] Continual Harness [157] Adaptive Auto-Harness [224] JIT-Agent [444]
                                        Orchestration       Harness Benefit [203] HarnessEvolve [143] EvoHarness-RL [252] HarnessDev [381] Rethinking [354] HarnessCompass [456]

                                        Environment         EnvGen [432] WALL-E [484] Agent-World [70] Envs-FORGE [378] AgentGen [122] AutoForge [24] PCGRL+ [75] WorldCoder [323]
                                        Synthesis           GIF-MCTS [61] PoE-World [269] Code as Worlds [336] Agentic PCG [145] SimWorld Studio [153] Agent World Model [358]
                     Milestone IV:                          AutoEnv [450] InfiniteWeb [467] EnvScaler [310] SWE-Universe [36] EnvFactory [399] LOGIGEN [437] Kepler [375] AgentScaler [80]
                                        Environment
                     Building                               ScaleEnv [328] AutoWebWorld [379] RLVE [438] WebRL [271] SCALER [397] CuES [237] RACES [387] DreamGym [47]
                                        Orchestration




Overall Taxonomy
                     Environment
                                        Environment         RSIGame [376] Terminal Env Evolution [78] Play2Code [134] ProEvolve [179] Twin [308] Memento 3 [470] D-World [366]
                                        Evolution           OPINE-World [55] EvoBelief [337] Env-Rethink [380] WorldEvolver [463] ProPlay [232] DataEnvGym [160] WorkRover [114]

                                        Human-Steered       Human Preferences [52] Feedback Summarization [314] InstructGPT [259] WebGPT [247] Helpful & Harmless [11] PEBBLE [174]
                                        Feedback            SURF [264] Active Preferences [246] Active Reward [299] PILAF [83] Let’s Verify Step by Step [198] DPO [277]

                                        Environment-
                                        Grounded            AlphaCode [189] CodeT [30] Tulu 3 [166] RLTF [210] RLEF [94] SWE-Gym [261] CodeRL [170] DeepSeek-Prover-V1.5 [393]
                                        Feedback
                                                                                     G-Eval [220] MT-Bench [476] PandaLM [348] JudgeLM [490] FLASK [419] Prometheus [163] Prometheus 2 [164]
                                                            LLM as a Judge           CriticGPT [238] Constitutional AI [12] UltraFeedback [57] RLAIF vs. RLHF [171] Not Fair Evaluators [341]
                                                                                     LLMs-as-Judges [180] JETTS [486] GPTScore [86] TIGERScore [141] Auto-J [182] CritiqueLLM [158]
                     Milestone V:
                     Automating                                                      Agent-as-a-Judge [494] CodeVisionary [346] Mind2Web 2 [101] IntellAgent [178] Auto-Eval Judge [15]
                     Feedback           AI-Facilitated                               AJ-Bench [303] Themis [183] VerifiAgent [111] EvalAgent [332] FACT-AUDIT [199] GUI-PRA [395] VAGEN [56]
                                                            Agent as a Judge
                                        Feedback                                     RewardAgent [268] LegalGraphRAG [46] OpenReward [126] AgentV-RL [452] Agentic Verifier [234] SAGEval [96]
                                                                                     MATEval [190] M-MAD [84] HIMATE [460] Multi-Agent as a Judge [34] ChatEval [27]

                                                                                     LLM-Blender [140] MiniCheck [324] BERT-as-a-Judge [97] Luna-2 [98] Skywork-Reward-V2 [208]
                                                            Decision Model as a
                                                                                     RewardBench [167] JEV-as-a-Judge [191] Trust or Escalate [150] Ask a Strong Judge [402] Rubric Judges [279]
                                                            Judge
                                                                                     Jev Benchmark [67] Jev as a Judge for RAG [286] Jev as a Judge for Agent Trace Security [355] ErrorLLM [118]

                                        Evolving            Reward Refinement [350] DynamicRubric [333] EvoRubric [105] GenRubric [42] SERPO [339] EvoRS [185] Self-Rewarding LMs [430]
                                        Feedback            Self-Taught Evaluators [343] Meta-Rewarding LMs [374] ECHO [193] RuHarness [33] iRULER [9] Feedback to Rubrics [422]

                                        Asynchronous        POET [342] ACCEL [266] LLM-POET [4] OMNI-EPIC [77] ReMiDi [14] RLAnything [352] SEAL [125] JANUS [212] GenEnv [109]
                     Milestone VI:
                                        Co-Evolution        EAU [22] CoDA [426] CoEvolve [412] VLAW [110] World-VLA-Loop [218] WoVR [147] Explorer-Zero [216] DRILL [154]
                     Co-Evolving
                     Agent and          Synchronous
                     Environment                            PAIRED [66] SPADE [206] ONCE [50] SCOPE [423] SPICE [205] NCC-UED [245] EvoEnv [305] Self-Play SWE-RL [364]
                                        Co-Evolution

                                        Meta-               Frontis-MA1 [409] POISE [386] STOP [435] Promptbreeder [85] EvoX [214] AEvo [453] Bilevel Autoresearch [276] Dream-RSI [477]
                                        Improvement         Mixture of Branches [71] MetaSkill-Evolve [359] RSIFlow [446] SoL-Pi [209] ScienceBuddy [404]
                     Milestone VII:
                                                            Gödel Agent [420] SICA [283] Ouroboros [280] DGM [454] MGM [207] SelfSearch [410] HSI [485] Escher-Loop [223] SpecRSI [401]
                     Approaching        Successively
                                                            MetaRSI [322] AIDE2 [311] SwarmRSI [241] TerminalRSI [411] GEA [367] HGM-Dual [267] R2 Flow [457] RHI [173] CoEvo-RSI [316]
                     Recursive          Stronger Agents
                                                            RSI-Nav [184] MedRSI [372] MASS [172] RecRSI [398] DuplexAgent-RSI [300] RSIHub [357] DiscoveryRSI [478]
                     Self-Improvement
                                        Verifiable
                                                            HGM [345] Hyperagents [455] SGM [377] SAGE [351] SEA [292] Reliable Self-Evolution [23] FML-Bench [496] EvoPathBench [200]
                                        Recursive
                                                            RRSI [385] RQGM [136] ModularRSI [373] RSIGym [240] RSI Control [482] ReSI [475] Who Grades the Grader? [462]
                                        Improvement


                                            Figure 2 A Taxonomy of Representative Studies Across Seven Milestones.

operating through sustained interaction with its environment. At system version k, an Agent can be ab-
stracted as
                                        A(k) = (M (k) , H (k) ; E (k) ),                           (1)
where the following core components are considered:
                   • Foundation Model M (k) : The cognitive core of the agent, providing reasoning, planning, generation, and
                     decision-making capabilities.
                   • Agent Harness H (k) : The execution structure that organizes model invocations and external resources,
                     including workflows, memory, skills, tools, and runtime control mechanisms.
                   • Environment E (k) : The task and interaction setting in which the agent operates, encompassing task
                     instances and distributions, learning curricula, environmental states, interaction rules, operational con-
                     ditions, and environment models.


                                                                                                        6
                                                                                                                                                                         Milestone VII: Approaching
Roadmap to Reliable RSI                                                                                                                                                  Recursive Self-Improvement
                                                                                                                                         Milestone VI: Co-Evolving
Seven Milestones of Agent Evolution                                                                                                       Agent and Environment
                                                                                                              Milestone V:                                                 i. Meta-improvement
                                                                                                          Automating Feedback
                                                                                                                                          i. Asynchronous Co-Evolution    ii. Successively Stronger Agents
                                                                              Milestone IV:
                                                                         Building Environment            i. Human-steered Feedback                                        iii. Verifiable Recursive
                                                                                                                                          ii. Synchronous Co-Evolution
                                                     Milestone III:                                                                                                            Improvement
                                                                                                         ii. Environment-Grounded
                                                Evolving Agent Harness   i. Environment Synthesis            Feedback
                   Milestone II:Training                                                                 iii. AI-Facilitated Feedback
                                         i. Workflow Optimization        ii. Environment Orchestration
                    Foundation Model                                                                         LLM as a Judge
                                                ii. Memory Management                                        Agent as a Judge
  Milestone I:                                                           iii. Environment Evolution
                   i. Enhancing Intrinsic       iii. Skill Evolution
 Refining Output      Capabilities
                                                                                                             Decision Model as a Judge
                                                 iv. Tool Integration                                    iv. Evolving Feedback
                   ii. Strengthening Adaptive
                       Capabilities              v. Harness Design
                                                    Orchestration




Figure 3 Roadmap Toward Recursive Self-Improvement. Seven interrelated milestones trace the expansion of improve-
ment capabilities from task-local refinement to persistent system evolution and recursive improvement, highlighting
the capabilities established by different research directions and their interrelationships.


The Model and Harness constitute the internal agent system, whereas the Environment represents its exter-
nal interaction setting. Agent-environment interactions generate task outcomes, execution experience, and
feedback that inform subsequent improvement.
Building on this abstraction, we define Agent Improvement as the process of modifying system-related targets
based on execution experience and feedback. We refer to the mechanism responsible for proposing, evaluating,
selecting, and applying candidate modifications as the Improver. The improvement process can be abstracted
as
                                          X (k+1) = I (k) (X (k) ; Φ(k) ),                               (2)
where:
      • Evolution Target X (k) : The object being modified at system version k, including task-local Outputs and
        persistent system components: the Foundation Model, Agent Harness, Environment, and Improver.
        Model Evolution concerns changes to Foundation Model parameters and their internal capabilities,
        regardless of the semantic type of the capability being learned. Harness Evolution concerns persistent
        modifications to external resources and execution structures, while Environment Evolution concerns
        changes to tasks, task distributions, environmental states, interaction rules, and environment models.
      • Feedback Φ(k) : The information used to evaluate outcomes, identify deficiencies, and guide subsequent
        modifications, obtained through human guidance, direct environmental signals, AI-facilitated judg-
        ments, or evolving feedback.
      • Improver I (k) : The mechanism that uses experience and feedback to propose, evaluate, select, and apply
        candidate modifications.
      • Updated Target X (k+1) : The resulting target after modification, which may affect the current execution
        for task-local output refinement or be retained across executions for persistent system improvement.

2.2     Two Complementary Views of Agent Improvement towards RSI
As illustrated in Fig. 1, we examine agent improvement through two complementary views: What Improves
and Who Drives Improve. What Improves characterizes the objects and scope of improvement, starting
from temporal refinement and extending to the model, agent harness, environment, and improver. Temporal
refinement primarily optimizes outcomes within the current execution, whereas persistent updates to models
and harnesses enable improvement capabilities to accumulate and be reused across runs. The scope of
improvement can further extend to environments and learning conditions, and ultimately to the Improver



                                                                                                7
                                                     Environment
                                                      Synthesis
                                                                                                             LLM as a Judge
                                                                                                                                  Jev as a Judge
                         Environment
                           Scaling
                                        Environment
                                        Engineering

                                                                   Self-Play
                                                                                                   Reward Model        Feedback

                                                                                                                                         Agent as a Judge
                                                                               Meta optimization


                                                                                                                  Verifier


                                    World Model

                                                                         Recursive
                                                  AI4AI              Self-Improvement                Intelligence Explosion




                                 Memory Evolution

                                                                                                                Curriculum Learning

              Skill Evolution



                              Harness Evolution
                                                                           Verifiable
                                                                     Recursive Improvement                        Search and Selection



                                              Workflow Evolution


             Tool Evolution                                                                                                           Evolutionary Search



                              Harness Architecture                                                          Synthetic Data
                                   Evolution


Figure 4 Representative Techniques Related to Recursive Self-Improvement.   An overview of selected techniques
spanning environment engineering, harness evolution, feedback mechanisms, and search and selection, illustrating
their complementary roles in supporting agent improvement and progress toward RSI.


responsible for generating subsequent modifications. These targets represent different scopes of improvement
and may evolve jointly within the same system.
Who Drives Improve characterizes the acquisition, diagnosis, interpretation, evaluation, and evolution of
improvement feedback. Human-Steered Feedback relies on human evaluation and guidance; Environment-
Grounded Feedback derives direct signals from task outcomes and environmental interactions; AI-Facilitated
Feedback employs language models, agents, or other decision models to generate analyses and evaluations;
and Evolving Feedback persistently updates mechanisms for feedback generation, diagnosis, interpretation,
evaluation, and criteria formulation based on accumulated experience. These four feedback categories provide
complementary perspectives for analyzing feedback mechanisms in agent improvement. Who Drives Improve
and What Improves represent orthogonal dimensions: the former specifies the source and adaptation of
improvement signals, whereas the latter identifies the objects being modified. A single feedback mechanism
can therefore guide updates to different evolution targets.
Together, these two views establish a unified taxonomy of agent improvement, characterizing existing ap-
proaches and their interrelationships. Building on this taxonomy, we organize the survey around a roadmap
comprising seven interrelated milestones, as illustrated in Fig. 3. The roadmap traces the expansion of
improvement targets from output refinement to models, harnesses, and environments, followed by feedback
automation and evolution, agent–environment co-evolution, and ultimately RSI. Complementing these views,
Fig. 2 organizes representative studies across the seven milestones, while Fig. 4 summarizes the enabling


                                                                                    8
 Intrinsic Capabilities Improvement                                                                 Adaptive Capabilities Improvement
 Strengthen model’s own reasoning and self-correction capabilities.                                 Improve model’s utilization and adaptation of external harness resources.
         Before Update (𝜽𝒕 )              Parameter              After Update (𝜽𝒕+𝟏 )                     Before Update (𝜽𝒕 )          Interaction and            After Update (𝜽𝒕+𝟏 )
                                      Update Mechanisms                                                                               Learning Process
        Complex Reasoning Task                                  Complex Reasoning Task                            Foundation                                                Foundation
                                                                                                                  Model (𝜽𝒕 )                                               Model (𝜽𝒕+𝟏 )
        If a train travels 120km                                 If a train travels 120km
        in 2h, and then 180km in
                                             SFT                 in 2h, and then 180km in
                                                                                                                                             Plan
         3h, what is the average                                  3h, what is the average
        speed for the entire trip?                               speed for the entire trip?                            ❌                                                         ✅
                                             DPO                                                                                           Select
                        Foundation                                               Foundation               External Agent Harness                                  External Agent Harness
                        Model (𝜽𝒕 )           RL                                 Model (𝜽𝒕+𝟏)                                              Invoke
                                                                                                                      Tools                                                     Tools
    Reasoning (sample response)                                Reasoning (sample response)
                                             GRPO               1. Total distance                                                          Observe
        1. Total distance
           = 120 + 180 = 300 ❌
                                                                   = 120 + 180 = 300 ✅                              Memory                                                    Memory
                                                                2. Total time = 2 + 3 =5h ✅
        2. Average speed                     Self-              3. Average speed
                                                                                                                                            Adapt
           = 300 ÷ 2 = 150    ❌                                                                                                                                                Skills
                                            training               = 300 ÷ 5 = 60      ✅                              Skills
        3. Final answer: 150km/h ❌
                                                                4. Final answer: 60km/h ✅


                                                           •    Better reasoning                      •   Suboptimal selection        Parameter Update        •   Effective utilization
    •    Limited reasoning
    •    Weak self-correction          𝜃𝑡          𝜃𝑡+1    •
                                                           •
                                                                Better problem solving
                                                                More reliable self-correction
                                                                                                      •
                                                                                                      •
                                                                                                          Limited coordination
                                                                                                          Weak adaptation
                                                                                                                                      𝜃𝑡            𝜃𝑡+1      •
                                                                                                                                                              •
                                                                                                                                                                  Better coordination
                                                                                                                                                                  Stronger adaptation


       Enhanced                                           Problem                    Self-               Enhanced                  Resource
                                       Reasoning                                                                                                         Coordination            Adaptation
 Intrinsic Capabilities                                    Solving                correction        Adaptive Capabilities          Utilization



Figure 5 Overview of Training Foundation Model. Intrinsic Capabilities Improvement strengthens reasoning, problem
solving and self-correction, while Adaptive Capabilities Improvement enhances the utilization and coordination of
external resources. Both establish reusable capabilities through model parameter updates.


techniques underlying agent improvement.

3        Milestone I: Refining Output
Agent improvement initially focuses on refining task-specific outcomes through iterative critique and revi-
sion, without necessarily modifying the underlying system used in subsequent executions. Self-Refine iterates
generation, feedback, and revision within one model; RCI extends recursive critique to plans and actions;
and Chain-of-Verification uses independently answered questions to check factual claims [68, 161, 235]. The
common improvement operation is to revise a candidate in the same task, but the location and quality of
diagnostic evidence determine what can be repaired. To address the limitations of model-generated critiques,
subsequent approaches incorporate external evidence: CRITIC uses search and execution tools, while SelfE-
volve and Self-Debugging exploit interpreter errors, execution outcomes, or code explanations for program
repair [39, 102, 142]. Fine-grained runtime diagnosis in LDB and repository-level inspection, editing, and
testing in SWE-agent extend such repair to complex code artifacts [407, 479].
Nevertheless, intrinsic self-correction can fail or degrade performance, whereas reliable error identification can
improve revision outcomes [129, 152, 329]. The important boundary is the object being updated, not whether
a critique comes from the model or an external tool. Even when a revised task artifact is retained, it does not
necessarily represent persistent agent improvement unless the revision also changes reusable system capabili-
ties, such as model parameters or harness components. These limitations motivate two immediate pathways
of persistent improvement: internalizing experience into Foundation Model parameters and retaining reusable
changes in external Agent Harness components.

4        Milestone II: Training Foundation Model
Moving beyond output refinement, one route to persistent improvement is to update the foundation model’s
parameters using experience from earlier runs. Foundation model evolution internalizes reasoning, execu-
tion, and feedback experience through parameter updates, establishing reusable capabilities for subsequent
executions. As shown in Fig. 5, foundation model evolution follows two complementary pathways: strength-
ening the model’s own problem-solving and correction strategies, and improving its understanding, selection,
utilization, and coordination of external harness resources.



                                                                                                9
4.1   Enhancing Intrinsic Capabilities
Enhancing intrinsic capability internalizes training experience and feedback into reusable model capabilities
through parameter updates. FLAN and Self-Instruct improve instruction following and task generalization
through multi-task instruction tuning and self-generated instruction data, respectively, while InstructGPT
combines supervised fine-tuning (SFT), reward modeling, and proximal policy optimization (PPO) to align
model behavior with human preferences [53, 259, 347]. Beyond supervised learning, DPO directly optimizes
model policies from preference pairs, whereas KTO, ORPO, and SimPO extend preference optimization
through binary desirability signals, joint supervised and preference learning, and reference-free objectives,
respectively [76, 117, 243, 277]. These methods establish the foundation for feedback-driven parameter
improvement.
Beyond external supervision, iterative self-training enables models to improve through self-generated expe-
rience. STaR iteratively generates and filters reasoning trajectories for fine-tuning, ReST alternates data
generation and policy optimization, and SPIN improves models through self-play against previous genera-
tions [44, 106, 433]. Quiet-STaR extends this approach to learning internal reasoning during general text
prediction [434]. To enhance training quality, V-STaR incorporates incorrect solutions into verifier training,
while ReST-MCTS* and rStar-Math leverage search-generated trajectories and process feedback for itera-
tive policy improvement [104, 119, 440]. These approaches progressively internalize self-generated reasoning
experience into persistent model capabilities.
Reinforcement learning (RL) further improves reasoning and self-correction through reward-driven parameter
optimization. Building on policy optimization methods such as PPO, DeepSeekMath introduces group rel-
ative policy optimization (GRPO), which optimizes reasoning policies using group-relative rewards without
a separate value model [297]. DeepSeek-R1 and Open-Reasoner-Zero further demonstrate the effectiveness
of reward-driven reasoning optimization [107, 120], while SCoRe employs multi-turn RL to internalize self-
correction as a reusable model capability [165]. These advances extend parameter-based improvement from
supervised behavior learning toward outcome-driven reasoning and correction.
Recent approaches further integrate parameter optimization with autonomous training experience generation.
Absolute Zero generates and verifies reasoning tasks through executable environments, while R-Zero alternates
Challenger and Solver optimization to jointly improve task generation and problem-solving capabilities [128,
469]. Together, these methods extend model improvement toward autonomous experience generation and
learning.

4.2   Strengthening Adaptive Capabilities
Beyond intrinsic reasoning, model parameters also determine how agents understand, select, and utilize exter-
nal resources, including tools, memory, and skills. Toolformer and ToolLLM learn tool-invocation behavior
from generated or collected calls, while FireAct and AgentTuning internalize longer agent–tool interaction
trajectories; ToolCPT further incorporates tool functionality and protocol knowledge during continued pre-
training [29, 274, 290, 416, 436]. These studies establish learning to use available tools, but do not alone es-
tablish adaptation to tools that evolve after training. Beyond learning individual tool interactions, parameter
optimization can improve how agents manage and coordinate external resources across successive decisions.
Memory-R1 and AgeMem train decisions for storing, updating, retrieving, and using memory [406, 427].
SkillRL and SAGE connect skill use to policy optimization, while Skill1 and SkillGraph couple learned skill
selection or composition with updates to external skill resources [187, 304, 338, 384]. SkillGym instead turns
external procedures into training experience, allowing some skill knowledge to be internalized into model
behavior [93].
As external harness resources become more diverse and dynamic, model adaptation increasingly involves
flexible resource selection and coordination across changing execution conditions. Multi-turn tool learning
further improves the integration of search and code execution into reasoning [82, 149]; AutoTool targets selec-
tion across changing inventories, and ToolOrchestra trains a dedicated controller to coordinate heterogeneous
models and tools [315, 495]. Agent Lightning provides a complementary means of converting trajectories from
existing harnesses into parameter-training signals [230]. Together, these approaches extend model learning



                                                      10
 1. Workflow Optimization (Refine execution structures and control flow)                                          2. Tool Integration (Create and revise reusable tools and interfaces)
                Original Workflow                                          Revised Workflow                                  Tool Library (Current)                                                 Tool Library (Updated)
                                                                                                                                                                            Create
                                                                                             Planner                                                                       new tools
                                                    Reconfig                                                            search(): Search web content                                                 search(): Source tracing
                                                                                             (Route)
                                                    & Revise                                                                                                                                         query_knowledge():
                                                                                                                                                                          Consolidate
                                                                                                                         execute_code(): Execute Python code                                         Merge from multiple sources
                                                                                                                                                                             tools
      Planner   Executor Checker Reporter                                                                                query_db(): Query structured data                                           plot_chart(): Revised
    (Decompose) (Execute) (Evaluate) (Report)                                                                                                                                Revise                  interface with more options
                                                                  Executor        Verifier      Reviewer                 visualize(): Generate figures                     interfaces                run_simulation(): New tool
                                                                  (Execute)       (Check)        (Refine)


 3. Memory Management (Maintain and reorganize reusable experience)                                               4. Skill Evolution (Acquire, revise, and maintain reusable skills)
                                                                                             Retrieve
      Raw Experience Entries                                   Refined Memory Store                                       Skill Library (Current)                                                   Skill Library (Updated)
                                      Consolidate                                                                                                                  Acquire new skills
         Task: Web analysis                                       Domain knowledge                                          Web Search
         Key findings: …                                          (organized and cleaned)                                   (Search and summarize)
                                        Select                                                                                                                          Revise                  Web Search         Data Analysis
         Task: Code generation                                    Task experience                                           Data Analysis                            existing skills            (more robust)      (multi-modal)
         Key findings: …                Revise                    (structured and linked)                                   (Analyze and visualize)
         Task: Data analysis                                      Failure cases                    Agent                                                                Diagnose
                                                                                                                            Report Writing                            from failure             Report Writing   Multi-step
         Key findings: …               Organize                   (summarized and indexed)      (Future task)
                                                                                                                            (Generate structured report)
                                                                           …                                                                                                                     (improved) Reasoning (new skill)



 5. Harness Design Orchestration (Optimize how workflows, memory, skills, and tools are organized and coordinated)                                                    Revised Harness Architecture
                                    Original Harness Architecture                                                                                Context Manager                           Coordinator                   Memory
                                                                                                                          Design                   (Short/Long-                         (Task planning and             (Structured
                                                           Planner                                                      Optimization              term context)                          dynamic routing)              experience)
                                                    (Task decomposition)

                                                                                                                        Architecture                          Skill Manager                               Tool Manager
          Context Manager              Memory                        Skill Selector                Tool Interface
           (Task context)        (Experience storage)             (Select and invoke)           (Call external tools)      Search                          (Skill selection and                  (Tool invocation and interface)
                                                                                                                                                               invocation)



Figure 6 Overview of Evolving Agent Harness. Workflow Optimization reorganizes execution structures and control
flow to improve task processing. Tool Integration expands reusable tool libraries through tool creation, consolidation,
and interface revision. Memory Management transforms raw execution experiences into structured and retrievable
knowledge, task experiences, and failure cases. Skill Evolution acquires new skills, revises existing ones, and diagnoses
failures to improve reusable capabilities. Finally, Harness Design Orchestration optimizes the overall harness architec-
ture and coordinates the interactions among context management, planning, memory, skills, and tools, enabling more
effective and reusable agent systems.


from individual resource utilization toward adaptive selection, multi-step coordination, and interaction with
evolving external capabilities, providing complementary foundations for the harness evolution discussed in
the next milestone.

5       Milestone III: Evolving Agent Harness
Although foundation model evolution enables persistent capability improvement, agent performance also
depends on the external structures and resources supporting execution. Agent Harness Evolution extends
improvement to workflows, tools, memory, skills, and integrated harness architectures, transforming expe-
rience into reusable system-level capabilities, as illustrated in Fig. 6. This section reviews these evolution
mechanisms and their roles and limitations in supporting sustained agent improvement.

5.1        Workflow Optimization
Execution performance depends partly on how existing capabilities are organized, making workflows them-
selves objects of optimization. GPTSwarm optimizes computational graphs, while ADAS, AutoFlow, and
AFlow explore reusable agent workflows and programmatic execution structures through automated gen-
eration and search [123, 192, 451, 493]. These methods expose the structure used to generate future
outputs, rather than merely rewriting the outputs themselves. Joint prompt–topology optimization and
communication-graph pruning further revise component configurations and execution connections [442, 481].
Rather than optimizing a single fixed structure, EvoFlow evolves heterogeneous workflow populations, while
A2 Flow abstracts reusable operators that support later workflow construction [443, 471]. Search can modify a
single program, maintain multiple alternatives, or discover reusable construction units; each leaves a different
artifact for later execution. The resulting graphs, programs, and operators can persist across runs, although
offline workflow search and sustained adaptation under deployment shifts require distinct evaluation.


                                                                                                            11
5.2   Tool Integration
Tool integration changes the callable functions and interfaces available in subsequent executions, rather than
merely training models to invoke fixed tools. LATM and CRAFT create, validate, and retain reusable
functions, while TroVE and ReGAL extend tool reuse through toolbox maintenance and programmatic
abstraction [25, 313, 356, 429]. However, creating a new function is insufficient when a growing library
becomes redundant, difficult to retrieve, or incompatible with changed usage requirements. As inventories
grow, ToolLibGen consolidates shared functionality and GATE evolves tool implementations and hierarchical
dependencies through merging, checking, and pruning [229, 431]. Tool behavior and the knowledge required to
invoke it are separate evolution targets. ContDa additionally updates tool documentation, usage preferences,
and fallback relations as capabilities change [370]. These updates preserve external executable functionality
and its accessibility, but a larger toolset alone need not yield better utilization.

5.3   Memory Management
Memory management goes beyond retaining past interactions to continually refining the experience available
to future decisions. Reflexion preserves feedback across attempts, whereas ExpeL and ReasoningBank ex-
tract reusable guidance from successful and failed task trajectories [260, 306, 468]. As experience accumulates,
Dynamic Cheatsheet consolidates strategies and A-MEM revises associations and contextual attributes of ex-
isting records [317, 400]. Accumulation alone can introduce duplicated, obsolete, or low-value experience;
later task performance must therefore also shape which records remain influential. ReMe and Darwinian
Memory maintain experience through utility-sensitive refinement and selection, while MemRL explicitly up-
dates memory-value estimates from later task feedback [26, 244, 461]. These updates change not just what is
remembered but what the agent will preferentially retrieve or reuse. Beyond individual records, MemEvolve
optimizes memory architectures, EvolveMem revises retrieval configurations following failures, and MemSkill
adapts memory-management skills with a learned selector [211, 445, 448]. Thus, persistent memory improve-
ment concerns the content, organization, value, and utilization procedures of accumulated knowledge, not
storage growth alone.

5.4   Skill Evolution
Skill evolution transforms execution experience into reusable task-solving procedures that agents can re-
trieve, adapt, or execute in subsequent tasks. Voyager and Agent Skill Induction acquire executable skills,
while SkillWeaver and AutoSkill extend acquisition through exploration, practice, and accumulated inter-
actions [335, 360, 415, 472]. However, accumulating reusable skills is insufficient when existing procedures
contain incorrect assumptions, become unsuitable for new tasks, or conflict with other skills, motivating
their continual revision and maintenance. Subsequent evolution modifies existing procedures and libraries:
Trace2Skill consolidates trajectory-derived patches, SkillX refines hierarchical skills, and SkillClaw updates
shared skills from cross-user experience [233, 250, 334]. Reliability requires more than adding skills. PSN
revises skill networks with fault localization and rollback, while SkillForge and ContractSkill support diagnosis-
driven or contract-guided local repair [219, 228, 301]. CoEvoSkills iteratively refines complex skill packages
through joint generation and verification; Skill-R1 instead trains an auxiliary generator using successive
skill outcomes, without necessarily establishing persistent cross-task library evolution [331, 447]. These ap-
proaches also illustrate two different update carriers: a revised external skill and, in some cases, a trained
model that proposes revisions. Skill evolution therefore encompasses acquisition, revision, consolidation, and
compositional maintenance of reusable operational capabilities.

5.5   Harness Design Orchestration
Although individual harness components can evolve independently, their effectiveness also depends on how
they are organized and coordinated within the complete agent system, making integrated harness design an
additional improvement target. AgentSquare evolves and recombines functional modules, while Meta-Harness
searches executable harness code using previous implementations, scores, and execution traces [175, 294].
This broadens the scope of modification beyond workflow topology to the resource presentation, context
handling, and cross-component settings that determine whether a given model can effectively execute a task.


                                                       12
Environment Synthesis (Build envs and world models) Environment Orchestration (Organize envs)                                              Environment Evolution (Improve based on feedback)

    1. Diverse Inputs for Environment Construction             1. Diverse Environment Instances                                             External Environment Evolution
                                                                                                                                               Environment 𝐸𝑡        Interaction / Execution     Feedback
                                                                                                                                  …                  Version 𝑡                Trajectories     and Diagnosis
                                                                                                                                                     Configuration            Results
                                                                   Web        Terminal     Tool-use      Game        Custom                          Assets/Rules             Logs
        Task        Rules and Tools Observations Interaction
    Specifications Constraints     (Real/Simulated) Traces
                                                                                                                                             Environment 𝐸𝑡+1         Revise and Update
                                                                                                                                                                                                 Violations
                                                               2. Environment Orchestration Layer                                              Version 𝑡 + 1
                                                                                                                                                                             Fix Issues          Failures
                                                                                                                                                                             Improve Tasks       Performance
                          Synthesize                                                                                                           New Content
                                                                     Scale                Verify               Compose                         Improved Designs
                                                                                                                                                                             Adjust Rules        Feedback
               Environment Construction & Modeling             (Expand Instances) (Quality / Correctness) (Modular Composition)                                              Add Content

                                                                                       ✅ Functionality
                                                                                       ✅ Consistency
                                                                                       ✅ Safety
                                                                                       ✅ Diversity
                                                                                                                                            Executable World Model Evolution
    2. Generated Environments & Models
                                                                                                                                              World Model 𝑀𝑡         Simulation and Rollout     Feedback
     Interactive Environments    Executable World Models                                                                                                                                       and Analysis
                                                                                                                                                     Version 𝑡
                                                                                                                                                                              Trajectories
                                           Programmatic                                                                                              State Space
                                                                3. Reusable Environment Suite                                                                                 Outcomes
                                                                                                                                                     Dynamic Rules
                                            World Model
                                                                     Standardized      Metadata and
        Web       Terminal                    def step ():
                                                                      Interfaces       Documentation
                                                                                                                                              World Model 𝑀𝑡+1         Revise and Refine
                                             Executable                     Composable Modules                                                                                                  Errors
                                                                                                                                                                            Update Dynamics
                                                                                                                   Env Library                 Version 𝑡 + 1                                    Inconsistency
                                             Env Model                                                                                                                      Add New States
                                                                                                                 Reusable Experiences          More Accurate                                    Missing Cases
                                                                      Verified        Benchmarks and                                                                        Fix Errors
                                              (S,A,R,S’)                                                        for Training, Evaluation       Broader Coverage                                 Gaps
      Tool-use Simulated Envs                                        and Tested       Evaluation Sets                                                                       Improve Fidelity
                                                                                                                     and Research




Figure 7 Overview of Building Environment. Environment Synthesis constructs interactive environments and exe-
cutable world models from task requirements, interaction rules, and existing resources. Environment Orchestration
scales, verifies, and composes individual environments into reusable environment resource systems. Environment Evo-
lution continuously revises environments and world models through interaction trajectories and execution feedback.


Execution-driven approaches revise deployed configurations: Self-Harness validates weakness-driven edits
through regression tests, while Continual Harness updates prompts, memory, skills, and subagents during
uninterrupted interaction [157, 449]. Across changing tasks, Adaptive Auto-Harness maintains and routes
among alternative designs, whereas JIT-Agent uses a separately trained generator and a persistent archive for
task-conditioned harness construction [224, 444]. The timescale of adaptation also matters: updates retained
after a bounded design search, changes made within an uninterrupted session, and revisions inherited by
separate future runs provide different kinds of evidence. Crucially, producing an update is not equivalent
to using it beneficially: effectiveness depends on whether the underlying model can activate and follow the
revised artifacts [203]. Integrated harness evolution thus requires assessing retained design changes and their
downstream use, complementing parameter-based improvement.

6      Milestone IV: Building Environment
Although advances in foundation models and agent harnesses continuously enhance agent capabilities, sus-
tained agent learning also depends on diverse, reliable, and adaptable environments. Static or manually
designed environments often fail to cover diverse task requirements or provide effective learning experiences
as agent capabilities improve. Environments are therefore becoming not only external settings for agent
execution but also objects of autonomous construction, organization, and continuous improvement. Based
on their development processes, we categorize existing studies into three complementary stages, as illustrated
in Fig. 7: Environment Synthesis constructs interactive environments and executable models from task spec-
ifications or existing resources; Environment Orchestration scales, verifies, and composes environments into
reusable resource systems; and Environment Evolution continuously updates existing environments and their
models through interaction experience and execution feedback.

6.1       Environment Synthesis
Environment Synthesis focuses on automatically constructing environments for agent learning and execu-
tion from task requirements, environmental rules, and interaction constraints. Early efforts explore using
language models and programmatic generation to transform task descriptions, capability requirements, and
interaction conditions into executable environments. EnvGen, Agent-World, Envs-FORGE, and AgentGen
generate targeted training tasks and interaction conditions based on agent capability gaps, performance, or


                                                                                                 13
task constraints [70, 122, 378, 432]. AutoForge further automates the construction of complex environments
and tasks [24]. In game and simulation settings, PCGRL+ and Agentic PCG employ reinforcement learning-
based procedural generation and tool-using language models to construct controllable levels and interactive
scenarios [75, 145], while SimWorld Studio leverages an evolving coding agent to automatically generate
simulated environments for embodied agent learning [153]. These approaches extend environment construc-
tion beyond manual design, enabling task rules, state spaces, and interaction conditions to be instantiated
according to different learning requirements.
Beyond constructing external interactive environments, another line of research builds executable environ-
mental representations that enable agents to simulate, predict, and plan over environmental dynamics. World-
Coder, GIF-MCTS, PoE-World, and Code as Worlds construct executable world models through program
generation, search, and compositional modeling, with interaction-based testing used to refine environmental
dynamics [61, 269, 323, 336]. Agent World Model further integrates tools, programmatic states, and envi-
ronmental dependencies into interactive tool-use worlds [358]. WALL-E extracts environmental interaction
rules from exploration trajectories and organizes them into reusable structured knowledge [484]. Unlike ap-
proaches that directly generate external environments, these methods explicitly encode environmental states,
transitions, and interaction rules as programs or structured models, providing a foundation for subsequent
simulation, prediction, and planning. Overall, Environment Synthesis establishes the capability to construct
environments and their executable models, but individual environments alone cannot satisfy the need for
large-scale, diverse, and reliable agent learning experiences.

6.2   Environment Orchestration
As the number and diversity of generated environments increase, organizing individual environments into
scalable, reliable, and reusable resource systems becomes increasingly important. Environment Orchestra-
tion therefore addresses not only environment scaling but also reliability verification and effective com-
position of environmental components. First, several studies expand the scale and diversity of available
environments. AgentScaler, EnvScaler, ScaleEnv, and AutoEnv construct heterogeneous tool-interactive
environments through programmatic synthesis, tool-dependency modeling, and scenario instantiation [80,
310, 328, 450]. For different interaction scenarios, InfiniteWeb and AutoWebWorld expand executable web
environments through automated construction and finite-state-machine representations [379, 467], while End-
less Terminals and SETA further develop scalable, containerized environments for terminal agents [88, 298].
Meanwhile, some approaches organize learning experiences by dynamically adjusting task distributions and
difficulty according to agent performance. WebRL, Self-Evolving Curriculum, RLVE, and SCALER adapt
task selection, difficulty, or environment allocation based on failure trajectories and performance feedback [41,
271, 397, 438]. DreamGym and CuES further expand learning experiences through simulated interactions and
curiosity-driven exploration [47, 237]. Together, these approaches expand the available environment space
and interaction experiences for agent learning.
Environment scaling also introduces reliability challenges. Automatically generated environments may con-
tain invalid states, inconsistent rules, or unreliable interactions, making systematic verification necessary to
ensure functional and semantic correctness. For digital environments, SWE-Universe, EnvFactory, and Train-
ing Needs Trustworthy Worlds examine state consistency, task executability, and the reliability of stateful
tool interfaces [36, 399, 439]. High-Performance RL Environments further employs hierarchical testing to
identify and repair simulator implementation errors while preserving their semantics [156]. For executable
environment models, Kepler emphasizes the auditability of model rules and supporting evidence [375]. These
studies extend environment verification beyond simple post-generation checks toward systematic validation
of functionality, states, and interactions.
Beyond scaling and verification, environment composition provides another means of constructing complex
interactive scenarios. Rather than independently generating complete environments, modular composition
reuses existing environmental structures, task rules, and interaction components to produce new instances
through different combinations. RACES recursively composes verifiable environment modules to construct
task variants with diverse reasoning structures [387], while LOGIGEN generates verifiable agentic tasks
through executable logical constraints [437]. EnvScaler expands tool-interactive environments through envi-
ronment skeletons and scenario instantiation [310], whereas ScaleEnv leverages tool dependencies and pro-


                                                       14
grammatic structures to support the construction of diverse task scenarios [328]. These approaches ad-
vance environment construction from independent instance generation toward the systematic organization of
reusable components. Overall, Environment Orchestration transforms scattered environment instances into
resource systems with greater scale, diversity, reliability, and compositionality, providing a more comprehen-
sive foundation for continuous agent training and evaluation.

6.3    Environment Evolution
Although environment synthesis and orchestration provide diverse interaction resources, static environments
struggle to adapt to evolving agent capabilities and problems exposed during execution. Environment Evo-
lution therefore continuously updates existing environments and their models through execution experience
and feedback. For external interactive environments, Environment Evolution for Terminal Agents incremen-
tally modifies environment lineages across generations to increase task complexity and difficulty [78], while
EnvHarness adapts environmental interfaces and task configurations through component updates guided by
agent trajectories and training signals [127]. RSIGame and Play2Code diagnose environmental problems
from execution outcomes and iteratively repair interactive game environments through code modifications
and feedback-based verification [134, 376]. Furthermore, ProEvolve and Env-Rethink generate new environ-
mental conditions by modifying coupled tool, schema, and data structures, as well as workspace states and
evidence relationships, respectively [179, 380]. These approaches transform environmental configurations,
interaction rules, and task structures into persistently modifiable objects that adapt to evolving execution
requirements.
Beyond modifying interactive environments, another line of research focuses on continuously updating World
Models to better simulate environmental rules, state transitions, and action outcomes. WorldEvolver and
ProPlay refine world models using prediction discrepancies and interaction feedback, enabling their envi-
ronmental representations to adapt to newly observed states and dynamics [232, 463]. OPINE-World and
EvoBelief refine environmental rules and dynamic hypotheses through targeted exploration, counterexample
discovery, and hypothesis falsification [55, 337]. Twin, Memento 3, and D-World further employ observation
discrepancies, interaction replay, and consistency checks to refine predicted state transitions or digital twin
models [308, 366, 470]. Rather than merely accumulating environmental knowledge or recording interac-
tion experience, these approaches treat environmental rules and dynamics within world models as persistent
improvement targets, enabling updated models to support subsequent simulation, prediction, and planning.
Overall, Environment Evolution transforms environments from preconstructed static resources into dynamic
systems that continuously update through interaction experience.

7     Milestone V: Automating Feedback
As improvement extends from agent components to environments, identifying deficiencies, evaluating can-
didate modifications, and guiding subsequent updates become increasingly challenging. Although feedback
underlies all preceding improvements, sustained autonomy requires reducing dependence on human judg-
ments through increasingly automated feedback acquisition, interpretation, and evaluation. As illustrated
in Fig. 8, this section reviews four feedback mechanisms: Human-Steered Feedback, Environment-Grounded
Feedback, AI-Facilitated Feedback, and Evolving Feedback, tracing the progression toward more autonomous
and adaptive mechanisms for guiding agent improvement.

7.1    Human-Steered Feedback
Human-steered feedback provides the foundational supervision for agent improvement, allowing humans to
evaluate outputs, compare behaviors, and express desired qualities. Preference learning translates compar-
isons of trajectory segments into reward functions that guide repeated behavior optimization [52]. The same
principle extends to language: summary optimization and InstructGPT learn rewards from response com-
parisons, reusing limited annotations during subsequent training [259, 314]. WebGPT applies preference
supervision to answers supported by browser-collected sources, extending its use to tool-assisted tasks [247].
Iterated training of helpful and harmless assistants refreshes preference models and policies with new hu-
man comparisons as behavior changes [11]. Together, these methods turn limited judgments into reusable


                                                      15
                                                              Increasing Feedback Automation and Adaptation

    Human-Steered Feedback                    Environment-Grounded Feedback                                  Al-Facilitated Feedback                               Evolving Feedback
           Human Judgment                                  Outcome Checking                                         AI Evaluation                                   Feedback Adaptation
Response A Response B            Response N                       Agent                            LLM as a           Agent as a     Decision Model         I. Rule / Rubric Evolution
                        ......                                    Output                            Judge               Judge          as a Judge
                                                                                                                                                                  Rubric v1                Rubric v2
                                                                                                Output + Rubric       Trajectory           Candidate                            Revision
                                                               Execute / Check
       Human                                                                                                           Tool Use
      Evaluator                                                                                                      Environment                            II. Judge / Critic Adaptation
                                                Tests       Reference Answer          Rules                             State
                                                                                                         LLM                                                   Critic v1                       Critic v2
                                                                                                                                      Decision Model
                   Preference /                                                                         Judge              Agent                                           Meta-Evaluation /
                  Reward Model                                                                                             Judge                                            Improvement
                                                                                                                                     Label + Probability
                                                           Pass                Fail                  Score
                                                                                                                       Evidence
                                                                                                                                                            III. Reliability and Audit
      Active Querying                                                                                  8/10                           Low confidence
                                               Candidate                         Verifiable                                                                   Evolved Metric               Validated
               Select uncertain or                            Self-Training                        Critique
                                               Selection                          Reward                               Diagnosis
               informative pairs                                                                                                                Strong                                       Metric
                                                                                                                                                Judge                                      Exploitation
 Learn reusable supervision signals from
       diverse human judgments.                    Learn from verified outcomes.                                Learn from Al judgments.                   Improve the feedback mechanism itself.


                                                                           Feedback for Agent Improvement
             Selection: Select high-quality outputs                                     Revision: Refine outputs through                                 Training: Optimize agent policies
             based on feedback.                                                         feedback-guided correction.                                      using feedback signals.


Figure 8 Overview of Automating Feedback. Human-Steered Feedback derives supervision from human evaluations
and preferences, while Environment-Grounded Feedback provides verifiable signals through execution outcomes, tests,
and rule-based checks. AI-Facilitated Feedback employs language models, agents, and decision models for evaluation
and diagnosis. Evolving Feedback further adapts evaluation rules, judges, and feedback metrics.


supervision, extending human guidance across updates while reducing direct annotation at each step.
Continued preference collection makes annotation efficiency central to sustained improvement. Experience
reuse and additional unlabeled data increase the value of collected judgments: PEBBLE relabels past ex-
perience when its reward model changes, while SURF combines confidence-based pseudo-labeling with tra-
jectory augmentation [174, 264]. Active acquisition directs annotation toward useful comparisons, using
uncertainty in preference learning or balancing information with representation coverage in active reward
modeling [246, 299]. PILAF further designs response sampling around the policy-improvement objective,
connecting feedback collection to iterative optimization [83]. These mechanisms reduce feedback acquisition
and utilization costs while retaining human judgments as the supervisory basis. Directly verifiable outcomes
provide a complementary source of automatic supervision.

7.2      Environment-Grounded Feedback
Human-steered feedback provides flexible supervision, but repeatedly collecting human judgments limits the
scalability of agent improvement. Environment-grounded feedback instead derives automatic improvement
signals from verifiable task outcomes, enabling candidate selection and subsequent training without requir-
ing human evaluation for each attempt. Behavioral filtering in AlphaCode and dual execution agreement
in CodeT support automatic candidate selection; CodeT additionally generates tests with a language model
while grounding the ranking in execution results [30, 189]. Beyond selection, correctness checks turn generated
experience into reusable training supervision. STaR retains rationales leading to correct answers, including
rationales regenerated with the known answer, while ReST-EM alternates generation, binary outcome filter-
ing, and fine-tuning [307, 433]. DeepSeekMath’s rule-reward experiments, Tulu-3’s reinforcement learning
with verifiable rewards, and DeepSeek-R1’s rule-reward reasoning stages further connect checked outcomes to
policy optimization [107, 166, 297]. Automatic assessment thereby supports both current candidate selection
and capability updates for future attempts.
Beyond outcome-based selection and rewards, execution feedback supplies finer-grained signals for learning
from failures and guiding subsequent attempts. RLTF converts unit-test outcomes and error information into
online reinforcement-learning signals at multiple granularities, while RLEF trains multi-step code generation


                                                                                                16
to exploit execution feedback during successive revisions [94, 210]. SWE-Gym extends executable supervision
to repository-level tasks, coupling real codebases and tests with trajectories used to train software-engineering
agents [261]. Feedback utility depends on test coverage, reference correctness, and the properties captured
by assessment rules. Execution evidence can reveal failures within this coverage; interpreting their causes
and assessing open-ended quality motivate complementary AI-based interpretation and diagnosis.

7.3     AI-Facilitated Feedback
Environment-grounded feedback automates assessment of verifiable outcomes but struggles with open-ended
quality and complex failure diagnosis. AI-facilitated feedback addresses these settings through three comple-
mentary evaluation paradigms: generative semantic judgment, agentic evidence acquisition and verification,
and specialized decision-oriented evaluation.

7.3.1    LLM as a Judge
Many open-ended tasks require semantic judgments that cannot be reliably obtained from executable checks
alone. LLM-based judges automate these assessments through task-specific criteria, preference comparisons,
and natural-language critiques, providing feedback for candidate selection and subsequent improvement. G-
Eval organizes generated evaluation steps and structured scoring, while MT-Bench and Chatbot Arena ex-
amine agreement between LLM judgments and human preferences [220, 476]. Dedicated training makes
this evaluative function reusable: PandaLM compares instruction-tuning candidates to guide configuration
selection, and JudgeLM distills generated judgments into scalable evaluators [348, 490]. These judgments
support candidate selection and, when accompanied by evaluative reasoning or critiques, can identify quality
deficiencies beyond those captured by executable checks.
Actionable feedback requires specifying the dimensions behind an overall judgment. FLASK decomposes
assessment into instruction-relevant skills, while Prometheus and Prometheus 2 train evaluators to use sup-
plied rubrics and provide feedback across scoring and comparison formats [163, 164, 419]. These mechanisms
make evaluation criteria explicit and provide finer-grained signals that can inform subsequent revision or opti-
mization. Generated criticism further supports task-local correction in Self-Refine and code-defect detection
for human oversight in CriticGPT [235, 238]. Persistent capability improvement requires incorporating such
feedback into subsequent model or system updates.
AI judgments scale improvement when they become preference data or optimization signals. Constitutional
AI links principle-guided criticism and revision to supervised training, then learns from AI-generated prefer-
ences, and UltraFeedback supplies diversified multidimensional judgments for selection and alignment [12, 57].
RLAIF experiments further demonstrate policy training with AI preferences or direct judge rewards [171].
Position bias and other evaluation artifacts can distort model-generated preferences, as documented by em-
pirical studies and broader judge surveys [180, 341]. JETTS finds competitive reranking but weaker step-level
search than process reward models, and ineffective critique-guided refinement in its tested settings [486]. Eval-
uation agreement, revision success, and training gains therefore provide complementary evidence of feedback
utility.

7.3.2    Agent as a Judge
Evaluating complex agent tasks may require inspecting intermediate actions, execution trajectories, and
external evidence beyond the initially supplied response. Agentic judges address this need through multi-
step reasoning, active evidence acquisition, and tool-assisted verification. Requirement-guided inspection
extends evaluation beyond final answers: Agent-as-a-Judge checks hierarchical requirements, and CodeVi-
sionary combines contextual analysis with fine-grained code assessment [346, 494]. Structured checks extend
this approach across interactive settings, covering source attribution in Mind2Web 2, policy-sensitive dialogue
diagnostics in IntellAgent, and decomposed task-completion requirements in Auto-Eval Judge [15, 101, 178].
AJ-Bench evaluates information acquisition, state verification, and process verification as distinct capabilities
needed for agentic assessment [303]. Together, these methods connect requirements to execution evidence for
finer-grained identification of deficiencies.



                                                       17
Evidence outside the recorded response motivates active verification during judgment. Themis invokes exter-
nal tools for preference assessment, while VerifiAgent selects reasoning-specific verification tools and returns
feedback for further reasoning [111, 183]. EvalAgent retrieves expert-authored guidance to identify implicit
task-specific criteria, whereas FACT-AUDIT adapts fact-checking probes and assesses supporting justifica-
tions [199, 332]. GUI evaluation further requires inspecting visual interfaces and task-relevant environment
states: GUI-PRA gathers criterion-guided visual evidence, while VAGEN combines trajectory inspection
with targeted environment probing [56, 395]. These approaches automate acquisition and verification of
task-specific evidence and, in some cases, discovery of evaluation criteria, extending assessment beyond the
original prompt.
Connecting evidence-grounded judgments to candidate selection and training gives agentic evaluation a di-
rect role in subsequent improvement. RewardAgent combines preferences with factuality and instruction-
following verification for candidate selection and preference-based training, while OpenReward trains the
tool-augmented reward model OpenRM for response selection and training-data selection [126, 268]. Spe-
cialized training also supplies reusable checking capabilities: AgentV-RL learns tool-interleaved verifica-
tion, while competitive-coding verifiers learn to generate discriminative inputs exposing candidate discrepan-
cies [234, 452]. Multi-step reasoning and tool interactions add evaluation costs, motivating compact judgments
for frequent decisions.

7.3.3    Decision Model as a Judge
LLM-based and agentic judges provide flexible evaluations, but their reasoning and tool interactions can
be costly for frequent assessments. Decision models enable efficient, structured judgments and support
selective escalation to more capable judges when additional evaluation is needed. PairRanker learns joint
candidate comparisons, MiniCheck verifies claims against documents, and BERT-as-a-Judge assesses answer
correctness against references [97, 140, 324]. Luna-2 supplies single-token evaluation, while Skywork-Reward-
V2 develops preference-trained scoring models [98, 208]. RewardBench benchmarks preference-based reward
models, supporting assessment under representative comparison tasks [167]. Jev provides a decision-only
interface that directly returns typed verdicts and label probabilities [191]. These outputs support candidate
comparison and confidence-guided routing, which allocates further evaluation to selected cases.
Recent studies further investigate confidence-based routing between efficient decision models and more ca-
pable reasoning judges. JEV-as-a-Judge tests accepting confident verdicts and routing uncertain cases to
reasoning judges, while Trust or Escalate calibrates selective acceptance to a specified level of human agree-
ment [150, 191]. Uncertainty-based reward-model routing also improves online alignment by calling a strong
judge for uncertain preference pairs [402]. Rubric-judging experiments find correlated decision-model and
generative-judge errors that limit cascade accuracy gains in the tested workloads [279]. Broader Jev bench-
marking distinguishes useful probability rankings from unsuitable fixed binary thresholds [67]. Routing ben-
efits therefore depend on workload-specific threshold validation and the judges’ joint error patterns. While
these approaches automate judgment under largely fixed evaluation mechanisms, sustained agent improve-
ment also motivates adapting the rules, criteria, and procedures that produce feedback across successive
improvement cycles.

7.4     Evolving Feedback
Although automated feedback reduces reliance on human evaluation, fixed evaluation and diagnostic mecha-
nisms may become less informative as agent capabilities evolve. Evolving Feedback addresses this limitation
by persistently updating the mechanisms used to generate, interpret, diagnose, and evaluate feedback, includ-
ing their underlying rules and criteria. Diagnostic-driven reward refinement revises reward functions using
training evidence in sparse structured tasks [350]. DynamicRubric and EvoRubric adapt rubric-generation
mechanisms as response policies evolve, while GenRubric trains rubric generation using self-consistency-based
signals [42, 105, 333]. SERPO maintains discriminative criteria as response archives and policies evolve, while
EvoRS expands revision to executable reward systems integrating scoring and signal composition [185, 339].
Beyond reward rules and rubrics, Who Grades the Grader evolves evaluation metrics by composing failure
detectors against anchored references [462]. Its anchor-removal results further show that downstream skill


                                                      18
 Asynchronous Co-Evolution                                                                                  Synchronous Co-Evolution
 Sequential updates where changes on one side drive adaptations on the other.                               Joint updates within the same optimization step.
                             External Environment-Agent Alternation                                                                  Independent-Parameter Joint Optimization

            Environment / training      Provide new training conditions               Agent policy
                                                                                                                        Agent policy                                                               Environment
              condition update                                                          update                         Parameters 𝜙𝑡                                                               Parameters 𝜙𝑡
                                          Updated environments and
                                             training conditions                                                                                    Environment interaction
    ▪    Mutation / generation                                               ▪   Policy optimization
                                                                                                                                                                                                   Environment
    ▪    Scene and terrain design                        ...                 ▪   Task execution                        Agent gradient                        Real interaction
    ▪    Tool and interface design                                           ▪   Skill improvement                                                                                                   gradient
                                                                                                                         𝛻𝜃𝑎 𝐽𝐴 (𝜃𝑎 , 𝜙𝑡 )                   Shared batch 𝐷𝑡                        𝛻𝜙𝑒 𝐽𝐸 (𝜃𝑡 , 𝜙𝑡 )
    ▪    Constraints and curricula         Tasks Tools    Constraints        ▪   ...


                                     Performance feedback guides the
                                                                                                                                                   Joint update (same optimization step)
                                                                                                                                                    𝜃𝑡+1 = 𝜃𝑡 + 𝛼𝛻𝜃 𝐽𝐴 , 𝜙𝑡+1 = 𝜙𝑡 + 𝛽𝛻𝜙 𝐽𝜀
                                         next environment update


                                 World Model-Agent Alternation                                                                           Shared-Parameter Joint Optimization

                                World model update                                                                                                    Shared model parameters 𝜽𝒕
                                                                            Simulated rollouts
                                                                                                                                             (used for both environment design and task solving)
                                      𝑀𝑡 → 𝑀𝑡+1                           (imagined experiences)
                         ▪   Dynamics prediction                   ▪    Synthetic trajectories                        Environment / task proposer                                            Task solver
        Execute          ▪   Uncertainty estimation                ▪    Counterfactual samples                      (Generate environments or tasks)                                     (Execute and solve)
        actions          ▪   Model refinement                      ▪    Long-horizon simulations
                                                                                                                     Environment generation reward                                    Task solving reward
                                                                                                                     (e.g., learning progress, diversity)                    (e.g., task success, solution quality)
                                                                             Trajectory Evaluation
                                 Agent policy update 𝜋𝑡 → 𝜋𝑡+1
                                                                                  & Filtering
                                 ▪   Policy training                                                                                          Joint objective and shared parameter update
                                 ▪   Behavior improvement                                                                                              𝜃𝑡+1 = 𝜃𝑡 + 𝛼𝛻𝜃 (𝑅𝑒𝑛𝑣 + 𝑅𝑡𝑎𝑠𝑘 )




Figure 9 Overview of Co-Evolving Agent and Environment. Asynchronous Co-Evolution sequentially updates agents
and environments, allowing changes on one side to drive subsequent adaptations on the other. Synchronous Co-
Evolution jointly optimizes agents and environment-side mechanisms, using either independently parameterized or
shared-parameter structures. Both mechanisms establish mutually reinforcing learning processes through updates on
both sides.


gains do not necessarily establish the validity of an evolved evaluation metric.
Beyond explicit rules and rubrics, learned judges and critics become persistent targets of feedback-driven
optimization. Self-Rewarding incorporates model-generated judgments into iterative preference optimization,
while Self-Taught Evaluators repeatedly train judging capabilities using synthetic comparisons [343, 430].
Meta-Rewarding trains judging capabilities using preferences over model judgments, whereas ECHO updates
a trajectory critic according to the policy gains induced by its diagnoses [193, 374]. These methods extend
persistent feedback adaptation to learned evaluative and diagnostic capabilities, using synthetic preferences,
meta-evaluation, or downstream improvement outcomes as update signals. However, increasingly autonomous
feedback does not by itself ensure that persistent changes to agents and environments remain coordinated as
their capabilities and learning conditions evolve.

8       Milestone VI: Co-Evolving Agent and Environment
Automated feedback can identify deficiencies and guide the improvement of Agents and environments. How-
ever, agents and environments are not independent evolutionary targets: improvements in agent capabilities
change the range of tasks they can handle, their interaction trajectories, and their state visitation distri-
butions, thereby influencing how environment-side mechanisms generate tasks, adjust difficulty, and update
environment models. Conversely, changes in environments and their models alter the interaction experiences,
training conditions, and feedback signals available to agents, driving further adaptation. Agent–Environment
Co-Evolution therefore concerns the mutually driven and persistent improvement of agents and environment-
side mechanisms, rather than the unilateral enhancement of agent capabilities or environment updates alone.
Based on how their updates are organized, existing approaches can be categorized into two types, as illus-
trated in Fig. 9: Asynchronous Co-Evolution, in which Agents and environments are updated sequentially and
the outcome of one update guides the subsequent update on the other side; and Synchronous Co-Evolution,
in which both sides are jointly updated within the same training cycle through shared interaction experiences
or coupled optimization objectives.



                                                                                                       19
8.1   Asynchronous Co-Evolution
Asynchronous Co-Evolution sequentially updates agents and environments, making changes on one side the
basis for subsequent updates on the other. One approach first uses agent performance and execution experi-
ence to adapt environments, then trains agents under the updated conditions. CoEvolve identifies forgetting,
capability boundaries, and task performance from interaction trajectories to generate new tasks and refine
subsequent training distributions [412]. CoDA further translates policy failures and capability diagnoses into
scenario-generation programs targeting current weaknesses [426]. R-Zero similarly couples task generation
and reasoning through alternating challenger and solver optimization, where newly generated tasks adapt
to the solver’s evolving capabilities and guide subsequent training [128]. In interactive agent training, EAU
and CoEvoLoop use execution trajectories, user feedback, and evaluation outcomes to revise user simulators,
environment configurations, or reward mechanisms before subsequent Agent optimization [21, 22]. From
Trainee to Trainer and RLAnything use policy performance to guide environment configurations and task
generation, while SEAL leverages fine-grained failure diagnoses to adapt training interfaces and guide pol-
icy learning [31, 125, 352]. This process also extends to world models and autonomous research. DRILL
uses policy-learning gains to optimize world models for subsequent training, whereas JANUS incorporates
research execution outcomes into environment prediction and Agent improvement [154, 212]. These methods
turn evolving Agent capabilities into signals for environment adaptation, which subsequently provides new
conditions for further Agent improvement.
Another approach begins with environment updates, allowing agents to learn from modified environments
before their performance guides subsequent environmental changes. POET evolves environment–policy pairs
through environment mutation, policy optimization, and cross-environment transfer, while LLM-POET and
OMNI-EPIC extend learning opportunities through environment generation and task archives [4, 77, 342].
ACCEL and ReMiDi use regret signals to guide environment editing, selection, and training distributions,
whereas regret-guided diffusion models generate candidate environments conditioned on policy feedback [14,
266]. In executable environments, COvolve evolves environment and policy code through cross-evaluation,
while GenEnv adjusts task generation according to the alignment between task difficulty and solving ca-
pabilities [109, 319]. Explorer-Zero constructs verifiable tasks from intermediate environment states, trains
solvers on these tasks, and uses solving outcomes to guide subsequent task generation [216]. In world-model-
mediated learning, WebEvolver, VLAW, World-VLA-Loop, and WoVR use updated world models to generate
simulated experiences for policy training, then refine the models using execution trajectories from improved
policies [81, 110, 147, 218]. CoMAP further couples future-aware policy reflection with on-policy world-model
self-distillation, using predicted action outcomes to improve Agent decisions and subsequent interaction tra-
jectories to update the world model [222]. These methods alternate environment updates, Agent learning,
and performance feedback, allowing each side to adapt to the other’s evolving state.

8.2   Synchronous Co-Evolution
Synchronous Co-Evolution jointly updates agents and environment-side mechanisms through shared interac-
tion feedback or coupled learning objectives, allowing both sides to adapt within a unified training process.
When the two sides are independently parameterized, joint optimization enables them to adapt to each other
through common interaction feedback. In unsupervised environment design, PAIRED constructs regret sig-
nals from the return gap between the protagonist and antagonist, guiding the environment generator to
produce challenging yet solvable environments around the learner’s capability boundary. NCC-UED further
formulates the joint optimization of learners and environment adversaries from an optimization perspec-
tive [66, 245]. In interactive dialogue training, Multi-Agent Dialog Policy Learning models the system and
user as two interacting agents and jointly learns their policies through an actor and critic framework [321].
Cooperative multi-agent reinforcement learning further incorporates conversation knowledge into cooperative
policy learning for dialogue management, while ONCE adopts concurrent joint updates of user simulators and
dialogue systems to address the distribution shifts associated with conventional alternating training [50, 176].
More recently, SCOPE extends this mechanism to multi-turn LLM interactions by jointly training Agent
policies against a population of trainable user simulators. Historical simulator checkpoints provide diverse
interaction partners, reducing Agent overfitting to a single fixed simulator [423]. SynCo similarly co-trains
independently parameterized Synthesizer and Reasoner models, using task-solving outcomes to update both


                                                      20
 Meta-Improvement                                                              Successively Stronger Agents                                          Verifiable Recursive Improvement
 Optimize and modify the improvement mechanism                                 Generate capable agents and/or improved improvers, and                Rigorously evaluate whether a revised improver leads to greater
 (improve it itself, including strategies, rules, and workflows).              inherit useful components across generations.                         future improvement capability under reliable settings.

                                   Improver 𝑰𝒕                                       Agent Succession (fixed improver or external improver)                                   Common starting agent 𝑨𝟎
                                                                                                                                                                            Matched initial tasks environments, and
                                                                                                                                                                                  computational budgets.


                                                                                                                                                           Original Improver 𝑰                     Revised Improver 𝑰’
Improvement         Propose       Evaluate             Select      Candidate
                                                                                     𝑨𝟎                    𝑨𝟏                    𝑨2                                 ▪   strategy                            ▪   strategy
 experience          Search       Test and             Update       updates
                  strategies or feedback on          methods and                                                                                                    ▪   rule set                            ▪   rule set
                                                                                         Version 0         Version 1             Version 2
                  prompt rules effectiveness         mechanism                                                                                                      ▪   pipeline                            ▪   pipeline
                                                                                ❖ Using the same or external improver to generate stronger agents.       Generate future agents                Generate future agents


     Modify strategies,
                                 Meta-update                  Learn from
                                                                               Improver Inheritance (revised improver reused across generations)
    rules, or workflows      (Self-edit and evolution) improvement results
                                                                                    𝑰0                     𝑰1                   𝑰2
                                                                                          strategy 𝑣0           strategy 𝑣1           strategy 𝑣2
                                                                                          rule set 𝑣0           rule set 𝑣1           rule set 𝑣2             Compare future improvement capability
                                                                                          pipeline 𝑣0           pipeline 𝑣1           pipeline 𝑣2             (e.g., performance gains, capability expansion, sample efficiency)
                          Revised Improver 𝑰𝒕+1
                                                                                         problem-solving                                               Reliable evaluation protocol

           Propose                    Evaluate               Select                 𝑨𝟎                     𝑨𝟏                   𝑨2                             Controlled               Process                 Independent
      Search strategies or       Test and feedback       Update methods                                                                                         settings                tracking                 evaluation
         prompt rules             on effectiveness       and mechanism           ❖ Revised improvers can be inherited to produce better agents.




Figure 10 Overview of Approaching Recursive Self-Improvement. Meta-Improvement modifies search strategies, eval-
uation rules, and update procedures, making improvement mechanisms themselves targets of evolution. Successively
Stronger Agents generates and inherits improved successor systems, potentially including revised improvers. Verifiable
Recursive Improvement further compares original and revised improvers under common initial conditions and matched
resource budgets to determine whether their capabilities to produce future improvements have genuinely increased.


task generation and reasoning capabilities [413].
Another approach jointly evolves agent and environment-side capabilities through shared model parameters,
where a single model undertakes both environment construction and task solving, and the corresponding
training signals contribute to the same parameter updates. SPADE and EvoEnv adopt this generator–solver
paradigm: the shared model acts as an Environment Designer to construct executable training environments
and as a Reasoning Agent to solve the generated tasks. In SPADE, hint-based regret guides environment
design toward the learner’s capability frontier, while task rewards improve the reasoning role; both signals
jointly update the shared policy. EvoEnv similarly synthesizes executable Python environments and in-
corporates staged validation, semantic self-review, solver-relative difficulty calibration, and novelty checks
to jointly improve environment construction and task-solving capabilities [206, 305]. Self-Play SWE-RL
extends this mechanism to software engineering, where a single LLM alternates between injecting and repair-
ing increasingly complex bugs in real code repositories. The outcomes of both roles provide reinforcement
learning signals for the shared model, allowing generated challenges to evolve alongside software repair ca-
pabilities [364]. Absolute Zero and SPICE both jointly improve task-proposal and task-solving capabilities
within a shared Foundation Model, while self-generated or corpus-grounded tasks continually reshape the
training curriculum [205, 469].

9        Milestone VII: Approaching Recursive Self-Improvement
The persistent evolution of models, harnesses, feedback mechanisms, and environments enables agents to im-
prove their capabilities and interaction conditions, yet the mechanisms responsible for producing subsequent
improvements may remain unchanged. Recursive self-improvement (RSI) extends the scope of modification
to these improvement mechanisms themselves, allowing revised mechanisms to be retained and reused in sub-
sequent generations. As illustrated in Fig. 10, this section examines the construction, self-modification, and
cross-generation evaluation of improvement mechanisms, clarifying the transition from generating stronger
successor agents to achieving verifiable gains in recursive improvement capability.




                                                                                                                 21
9.1   Meta-Improvement
Meta-improvement targets the functions that propose, evaluate, select, and retain system modifications
rather than only the components being changed. Frontis-MA1 learns execution-grounded drafting, debugging,
improvement, and crossover operations, while POISE automates the proposal and testing of model-training
algorithms [386, 409]. Both strengthen the production of changes without requiring the outer improvement
procedure itself to change. Self-referential approaches go further: STOP edits its own code-improvement
program, while Promptbreeder co-evolves mutation prompts with the task prompts they modify [85, 435].
These studies distinguish constructing an effective improver from making its modification rules editable.
Beyond individual modification rules, search strategies can adapt from accumulated outcomes. EvoX evolves
selection and variation strategies, AEvo revises procedural guidance using evolution histories, and Bilevel
Autoresearch uses an outer research loop to change an inner loop’s search mechanism [214, 276, 453]. Dream-
RSI optimizes exploration policies using replayed discovery trees, whereas Mixture of Self-Improving Branches
updates branch-specific proposal guidance and development subsets [71, 477]. These approaches differ in
which decisions are revised and which outer controls remain fixed: stronger search results alone do not
establish that the search mechanism itself has evolved.
The editable scope can further extend from individual search decisions to the mechanism coordinating im-
provement. MetaSkill-Evolve updates guidance for analysis, retrieval, allocation, proposal, and editing on a
slower timescale than task skills [359]. Hyperagents makes task-agent and meta-agent logic jointly editable, al-
lowing the agent-generation procedure itself to be revised [455]. The former evolves a structured improvement
pipeline, while the latter exposes the meta-agent program; neither implies that every surrounding evaluation
or acceptance rule is modifiable. Such revisions contribute to recursive improvement when they are retained
and executed to produce later successors.

9.2   Successively Stronger Agents
Generating successive agent versions provides a foundation for recursive improvement, but inheriting stronger
task-solving capabilities does not necessarily imply inheriting a stronger improvement mechanism. Existing
approaches support successive improvement by retaining modified agent programs, archives of evaluated
candidates, or reusable search experience for subsequent generations. Gödel Agent revises its operating
logic, SICA archives evaluated agent versions for further editing, and Ouroboros incorporates reviewed core-
code changes into later runtime versions [280, 283, 420]. Open-ended search broadens this inheritance path:
DGM archives alternative agents as possible ancestors, MGM uses cross-task and cross-lineage evidence to
guide modifications, and SelfSearch reuses records of earlier self-modification episodes [207, 410, 454]. These
systems retain executable candidates or search experience, even when their outer search and acceptance rules
remain fixed. A useful lineage therefore need not improve monotonically at every intermediate generation.
Inheriting an improvement mechanism requires later generations to execute a revised procedure, not merely
preserve a higher-scoring task agent. Hierarchical Self-Improvement makes an evolver’s strategy editable by a
meta-evolver while retaining a fixed outer anchor [485]. Escher-Loop instead maintains an evolving optimizer
population whose revised members help generate future task agents and optimizers [223]. SpecRSI combines
verification-aware successor search with updates to its improver from completed search outcomes, accepting
only verified revisions [401]. These designs preserve changes to controllers, optimizers, or search policies that
shape subsequent modifications, while leaving explicit boundaries around the remaining fixed components.
In autonomous AI research, inheritance may span code, training choices, and policies coordinating multiple
improvement operations. MetaRSI-v1 retains system versions together with policies governing data, harness,
and model updates [322]. AIDE2 accumulates accepted inner research-agent rewrites, but its outer improver
remains fixed during the main evolutionary run [311]. The contrast shows why successive gains in research-
agent performance do not by themselves demonstrate the self-improvement of the mechanism producing them.
Even when a revised improver is reused, whether it can generate greater future gains must be established
separately.




                                                       22
9.3    Verifiable Recursive Improvement
Generating stronger successors does not establish that the revised improver is better at producing future
gains. Verifiable RSI therefore evaluates improver capability through controlled comparisons, rather than
relying only on current task performance. HGM shows that present agent scores can diverge from descendant
productivity and uses estimates of lineage potential to guide exploration [345]. Such estimates depend on
the search process that produces descendants. Hyperagents evaluates the improver more directly through
improvement@k, measuring the test-performance gain of a validation-selected successor from a common
starting agent within a fixed candidate budget and with a frozen meta-agent [455]. This makes successor-
generation effectiveness an explicit evaluation target, although equal candidate counts do not necessarily
imply equal inference and verification costs.
Controlled continuations further test whether a revised improver produces greater future gains. From the same
starting system and under matched continuation budgets, MetaRSI-v1 reports second-term improvements of
7.2 points with a meta-updated improver versus 4.9 without the update; five-term cumulative gains reach 26.2
versus 20.7, while marginal gains decline along both paths [322]. Meta-update costs are counted separately.
AIDE2 compares a discovered research agent with the original outer improver from a common inner-agent
starting point; three 50-step runs per arm end at approximately 0.780 and 0.782, yielding an inconclusive
comparison [311]. These results provide setting-specific evidence, not proof of universally stronger improvers
or indefinitely accelerating recursion.
Credible cross-generation comparison also requires reliable update acceptance, comparable resources, and in-
dependent assessment. SGM controls erroneous commitments under adaptive testing; SAGE applies paired,
regression-aware statistical acceptance; and anytime-valid certificates support auditable acceptance of con-
strained self-modifications [292, 351, 377]. Analyses of harness self-evolution distinguish finding useful changes
from reliably validating them [23]. FML-Bench examines search dynamics under comparable infrastructure,
EvoPathBench tracks successive artifact checkpoints, and RRSI and ModularRSI test generalization outside
evolution tasks [200, 373, 385, 496]. When internal evaluators themselves evolve, RQGM and Who Grades
the Grader highlight the need for independent evaluation anchors [136, 462]. These methods strengthen the
reliability of measured gains, but verified task updates or generalization alone cannot establish sustained
growth in future improvement capability.

10     Benchmarks and Evaluation
Conventional agent benchmarks primarily assess fixed-task performance. Evaluating improvement requires
distinguishing revision quality, later-task benefits, and stronger future improvement capability. We examine
two complementary questions: what is revised, and what evidence guides its revision. Table 1 jointly records
the What Improves and Who Drives Improve of each resource.

10.1    What Improves: Target Evaluation
The revised object determines which capability changes an evaluation must measure.
Executable research suites evaluate experimentation and training [28, 132, 249]. RE-Bench compares research-
engineering performance across time budgets [369]. In model-training tasks, the target model may differ
from the model executing the agent. PostTrainBench constrains post-training resources [278], while MLRC-
Bench measures method performance [464]. These protocols assess research outputs or trained models under
specified task and resource conditions.
Harness protocols evaluate retained instructions, code, skills, tools, and memory under a specified model [131,
330, 381]. Matched starting systems and search budgets separate revision gains from additional optimiza-
tion [87, 354]. The Meta-Agent Challenge supplies common agent-development constraints [226]. MaD-RSI
uses failures across heterogeneous models to optimize a shared harness; its metrics assess success coverage
and joint success across models [58].
Repository, browser, desktop, and application suites supply executable task conditions [63, 72, 148, 217,
327, 391, 483]. Paired runs with and without retained updates test persistence benefits. Component di-


                                                       23
Table 1 Representative benchmarks and evaluation protocols categorized by What Improves and Who Drives Improve.
F1–F4 denote Human-Steered, Environment-Grounded, AI-Facilitated, and Evolving Feedback. T/C/G indicate
task-level, cross-task, and cross-generation evaluation, respectively. Cross-generation evaluation does not necessarily
establish stronger improvers. † denotes study-specific evaluation protocols. Links point to code, data, or primary
papers.

                               What        Who Drives
Benchmark / Study            Improves       Improve Evaluated Capabilities                                     Scope Link
MLAgentBench [132]           Model           F2      ML experiment planning and optimization.                   T
MLE-bench [28]               Model           F2      Competition performance on held-out data.                  T
MLGym [249]                  Model           F2      Algorithm and training changes on ML tasks.                T
PaperBench [312]             Model           F3      Research replication under AI-scored rubrics.              T
PostTrainBench [278]         Model           F2      Post-training gains within resource limits.                T
RSIBench-Data [239]          Model           F2      Data-revision gains; shared selection/evaluation tasks.    T
S3 Gym [302]                 Model          F2/F3    Self-tests, judgment reliability, experience reuse.       T/C
InstructGPT† [259]           Model           F1      Alignment following human-preference training.             T
EvoRubric† [105]             Model           F4      Response quality and evolving criteria.                    T
HarnessOpt-Bench [330]       Harness         F2      Held-out gains within optimization budgets.                T
Evo-Bench [131]              Harness        F2/F3    Optimization gains and cross-setting transfer.             C
HarnessDev [381]             Harness         F2      Evolution-split refinement; held-out task gains.           C
Doc2Harness [92]             Harness         F2      Specification-to-harness executable conformance.           T
EvoHarnessBench [159]        Harness         F2      Retention under externally expanded harnesses.             C
SkillsBench [188]            Harness         F2      Paired skill-use versus no-skill performance.              T
SkillScriptBench [221]       Harness         F2      Script repair, documentation, behavior preservation.       T
SkillLearnBench [480]        Harness        F2/F3    Skill quality, execution, and task outcomes.               T
SkillEvolBench [177]         Harness         F2      Procedural transfer to unseen tasks.                       C
SkillFlow [466]              Harness         F2      Verified skill revision and downstream reuse.              C
ContinualSkillBench [103]    Harness        F2/F3    Skill accumulation and retention across streams.           C
Tool-Genesis [382]           Harness         F2      Generated-tool correctness and utility.                    T
EvoMemBench [353]            Harness         F2      Memory use within and across interactions.                T/C
Evo-Memory [361]             Harness        F2/F3    Memory updates and sequential-task reuse.                  C
MemoryArena [116]            Harness         F2      Task success across interdependent sessions.               C
MemDerive [90]               Harness         F2      Derived-state dependencies and update propagation.         C
SCLATE [151]                 Harness        F2/F3    Cross-session performance under different memory           C
                                                     configurations.
PAST-Bench [403]             Harness         F2      Paired retained-experience versus reset runs.              C
EvoAgentBench [91]           Harness        F2/F3    Unseen-task transfer versus no-evolution control.          C
FinEvo-Bench [64]            Harness         F3      Professional workflows versus paired state resets.         C
FinEvolveBench [492]         Harness         F2      Delayed, noisy outcomes with limited experience reuse.     C
SEAGym [473]                 Harness         F2      Checkpoint gains, forgetting, and costs.                   C
SEABench [62]                Harness         F3      Safety regression versus non-evolving controls.            C
EvoPathBench [200]           Harness         F2      Transfer and retention under changing rules.               C
ServeLearnBench [474]        Harness        F2/F3    Outcome-guided adaptation to hidden rule changes.          C
RSE-Bench [425]              Harness         F2      Skill resilience to corrupted learning signals.            C
PAHF† [197]                  Harness         F3      Adaptation to AI-simulated user preferences.               C
Meta-Agent Challenge [226]   Harness         F2      Generated-agent quality and development cost.              T
HGM† [345]                   Harness         F2      Lineage potential via Clade-Metaproductivity.             C/G
EnvHarness† [127]            Environment      F3     Learning gains from AI-revised interfaces.                 C
POET† [342]                  Environment      F2     Challenge diversity and post-adaptation transfer.          C
PAIRED† [66]                 Environment      F2     Generalization after regret-guided task design.            C
ACCEL† [266]                 Environment      F2     Zero-shot transfer from evolving curricula.                C
GenEnv† [109]                Environment      F2     Learning gains and generated-data efficiency.              C
AI4AI-Bench [51]             Improver         F2     Algorithm utility after independent retraining.            T
RSI-Exam [287]               Improver         F2     Revised-method gains under sealed replay.                  T
STOP† [435]                  Improver         F2     Downstream utility of revised improver code.              T/G
Hyperagents† [455]           Improver         F2     Candidate-generation utility at fixed budgets.            C/G
AIDE2† [311]                 Improver         F2     Later gains from frozen research-agent revisions.         T/G
MetaRSI† [322]               Improver         F2     Later gains: original versus revised improver.             G
RQGM† [136]                  Improver         F4     Task gains and reliability of co-evolving judges.          G
Double Ratchet† [462]        Improver         F4     Fixed-reference agreement and held-out gains.              C




                                                           24
agnostics further distinguish useful revisions from regressions: SkillsBench measures paired skill-use bene-
fits [188]; SkillScriptBench separates repair from behavior preservation [221]. EmbodiedCLBench uses offline,
simulation-derived transition graphs [130]. LoCoMo and LongMemEval test conversational retention and
temporal reasoning [236, 371]; MemoryAgentBench adds incremental learning and selective forgetting [124].
Dependency and interference diagnostics expose failures hidden by final-answer scores [69, 90].
Generated tasks and curricula are evaluated through the resulting learner’s performance, transfer, and data
efficiency [66, 109, 266, 342]. Procgen, Meta-World, and MiniHack provide complementary test distribu-
tions [54, 289, 424]. MetaBench-Harness extends revision to task-construction and evaluation workflows [40].
Generated-problem difficulty describes the evaluation resource; learner gains require a common external test.
Versioned tasks and verifiers help separate generator changes from learner progress.
AI4AI-Bench and RSI-Exam evaluate revised methods through independent retraining or sealed evalua-
tion [51, 287]; RSIGym supplies configurable improvement tasks [240]. Direct improver evaluation com-
pares original and revised mechanisms through their subsequent outputs. STOP, Hyperagents, MetaRSI,
and AIDE2 examine later gains produced by revised improvement procedures [311, 322, 435, 455]. Lineage
productivity provides complementary evidence whose interpretation depends on search allocation [345]. A
full-text audit distinguishes research-product assessment from improver comparison within its literature sam-
ple [48]. Such comparisons require common starting systems, independent continuation tasks, and matched
continuation budgets, with improver-construction costs reported separately.

10.2   Who Drives Improve: Feedback Evaluation
Feedback determines which evidence guides revision and how its benefits are assessed. Protocols must distin-
guish signals available during improvement from measurements used only for final acceptance.
InstructGPT provides a study-specific protocol for human-preference-guided model updates [259]. Evaluation
should distinguish preferences collected for improvement from held-out human judgments, while reporting
annotation cost and agreement.
Verifiable outcomes support revision, but their timing and reuse conditions affect what gains mean. RSIBench-
Data’s checkpoint selection and official evaluation share a task subset [239], limiting claims about held-out
task generalization. FinEvolveBench exposes delayed, noisy outcomes with limited experience reuse [492].
Evaluations must therefore control outcome availability, temporal leakage, and access to prior experience.
In τ -bench and τ 2 -bench, users are AI-simulated [13, 418]; PAHF likewise studies adaptation to simulated
preferences [197]. These settings differ from real human guidance. FinEvo-Bench compares retained expe-
rience with paired state-reset runs using fixed AI scoring and diagnostic feedback [64]. PaperBench uses
AI judges to apply replication rubrics [312]. MLR-Bench uses AI reviews to assess research products [32].
Human-authored rubrics do not make AI grading Human-Steered Feedback, and hidden final judgments may
provide assessment without guiding revision. Reports should specify judge versions, prompts, and whether
diagnoses are available during improvement.
Evaluation must assess changes to the feedback mechanism as well as resulting task gains. EvoRubric
updates rubric generation and retained criteria [105]. RQGM co-evolves agents and learned evaluators, using
ground-truth anchors to govern evaluator replacement [136]. Double Ratchet evolves inspectable metrics
against anchored references and couples metric and skill updates [462]. Comparing feedback versions requires
fixed or independently anchored references; improved internal scores alone cannot establish more reliable
evaluation.
FinEvo-Bench [64] and FinEvolveBench [492] evaluate harness evolution using AI-facilitated and environment-
grounded feedback, respectively. Conversely, environment-grounded feedback supports both model and im-
prover evaluation (Table 1). CHASE’s counterfactual protocol tests show why fresh tasks alone can preserve
protocol shortcuts [489]. Comparisons should report both the object changed and the feedback accessible
at each revision, together with task exposure, retained state, repeated runs, and total development and
deployment costs.




                                                     25
11     Applications
The applications in Table 2 retain different products of feedback: task artifacts, reusable agent components,
and improvement procedures. The five domains below compare their practical benefits and validation.

11.1    Software Engineering.
Executable tests support both immediate repair and reusable updates. SWE-agent, Agentless, and SWE-
Search use interaction, localization, and search for current repairs [7, 383, 407]. Later-task gains require
retained rules, experience, harness revisions, or learned parameters. SWE-Exp distills repair trajectories,
while HarnessPro selects performance–cost trade-offs using generated tests [37, 262]. Table 2 contrasts rule
and agent-code revision with ReTerm’s parameter learning after teacher warm-start. For parameter learning,
SWE-RL trains repair policies from software-evolution records [362], while R2E-Gym and SWE-smith sup-
ply executable training tasks [138, 408]. Repository overlap, supervision sources, regression behavior, and
subsequent reuse qualify these gains. Project-memory retention depends on tool configuration.

11.2    Autonomous AI Research.
Research agents propose experiments, modify code, interpret results, and preserve useful findings. Research
systems iterate over executable code candidates [144, 155, 169, 253, 285]; the AI Scientist series extends this
workflow to manuscripts and review [225, 405]. Athanor trains separate target models [488], whereas Épi
retains research memory with fixed model weights [135]. Épi-turbo’s FrontierOR comparison uses one run per
task and system, limiting statistical conclusions [135]. The Agentic Scientist includes human collaboration,
while ScientistTwo uses simulated review [168, 248]. STOP, Hyperagents, AIDE2 , and MetaRSI assess revised
improvement procedures through subsequent improvement outcomes [311, 322, 435, 455].

11.3    Scientific Discovery.
Experimental outcomes revise hypotheses and subsequent measurements. Coscientist, A-Lab, and ChemCrow
connect chemical or materials decisions to tools and experimental evidence [17, 19, 320]. LLM-RDF uses an-
alytical measurements in Bayesian optimization, with human-reviewed plans and agent connections [288];
Self-Building Labs extends modification to laboratory capabilities, as summarized in Table 2. Biological sys-
tems illustrate different validation levels: HypoForge and The Little Scientist use computational critique and
testing [273, 309], whereas Co-Scientist, Virtual Lab, and Robin connect proposals to physical experiments
under their reported human-participation conditions [95, 100, 318].

11.4    Web and Digital Agents.
Repeated digital work creates reusable interface knowledge, which changes in sites and permissions can
invalidate. Mind2Web and WebLINX provide demonstrations [65, 227], while WebVoyager tests live execu-
tion [113]. ExpeL, ReasoningBank, and SkillWeaver retain guidance or executable procedures [260, 468, 472];
Skill-Evo4GUI evaluates repeated-task reuse against an empty-library control [121]. Agent S4 revises inter-
action resources under a fixed meta-agent model and harness [1]. Adaptation includes policy learning and
environment revision [81, 263, 271], alongside outcome-grounded forecasting in EvoForesight [45]. Practical
benefit depends on later-task success and recovery from obsolete skills as interfaces, evaluators, or news
distributions change.

11.5    Open-World and Embodied Agents.
Exploration requires reusable capabilities and suitable practice. Voyager and WorldCoder retain skills or pre-
dictive programs, while EnvGen and OMNI-EPIC generate training conditions [77, 323, 335, 432]. Grounded
action selection and programmatic control provide foundations [3, 196]. Table 2 contrasts EmbodiedEvo’s
frozen-skill transfer to unseen scenes [186] with ReTrace’s corrections validated on four physical tasks [428].
EvolvingBrain tests frozen-experience transfer, whereas ASENA combines repeated simulated tasks with a
robot demonstration [49, 213]. Pretrained policies support subsequent adaptation [18, 20, 162, 254]; SEES
targets failure-specific adaptation of a pretrained VLA [195]. Coupled policy/world-model learning adds


                                                      26
Table 2 Representative applications and improvement mechanisms of AI agents. Targets: O = Output (task artifacts);
M = Model; H = Harness; E = Environment; I = Improver. Multiple codes indicate updates spanning targets. Product
capabilities depend on the documented configuration. Links: paper; GitHub; official documentation.

                                                    Updated
System                    Application                Object      Description                                             Link
                                                  Software Engineering
SWE-agent [407]           Repository repair         O            Inspect, edit, and test repository patches.
RuleEvolve [146]          Coding rules              H            Retain coding rules from evaluated variants.
SICA [283]                Agent development         H/I          Reuse evaluated agents for later self-modification.
DGM [454]                 Agent development         H/I          Retain evaluated self-modifications in an archive.
Agentic Harness           Harness optimization      H            Revise harnesses; test frozen-harness transfer.
Engineering [202]
ReTerm [392]              Terminal recovery         M            Learn failure recovery after teacher warm-start.
Codex CLI [255]           Software work             O            Edit code and execute commands and tests.
Claude Code [6]           Agentic coding            O/H          Edit code; retain configurable project memory.
Cursor [60]               Software work             O/H          Edit code; create project rules on request.
OpenHands [257]           Software work             O/H          Automate development; optionally retain memory.
OpenCode [5]              Terminal coding           O/H          Edit code; initialize rules on user invocation.
                                                 Autonomous AI Research
AlphaEvolve [253]         Algorithm discovery       O            Search algorithms using executable evaluations.
Athanor [488]             Post-training             O/M          Train separate target models; retain research logs.
Épi [135]                 Research memory           H            Retain hierarchical memory across model sessions.
Frontis-MA1 [409]         ML engineering            M/I          Train program-evolution operators from execution.
STOP [435]                Program optimization      I            Apply the code improver to its own program.
EvoX [214]                Automated optimization    O/I          Co-evolve solutions and variation/selection rules.
Gödel Agent [420]         Agent development         H/I          Revise its own executable operating logic.
AIDE2 [311]               Research agents           H/I          Retain rewrites; test outer-loop improvement.
Hyperagents [455]         Agent development         H/I          Evolve task-agent and meta-agent programs.
MetaRSI-v1 [322]          Improver research         M/H/I        Compare later gains from revised improvers.
autoresearch [155]        LLM research              O            Revise training code using validation metrics.
AIDE ML [144]             ML engineering            O            Search and debug ML programs using metrics.
ShinkaEvolve [169]        Program search            O            Mutate and evaluate executable programs.
                                                   Scientific Discovery
Coscientist [17]          Reaction design           O            Revise reaction plans using experimental data.
A-Lab [320]               Materials synthesis       O            Revise recipes using physical characterization.
Self-Building Labs [10]   Lab automation            H/E          Build digital twins and robot skills; human approval.
Co-Scientist [100]        Biomedical research       O            Revise hypotheses for experimental validation.
Virtual Lab [318]         Nanobody design           O            Design nanobodies; validate them experimentally.
Robin [95]                Biology                   O            Update hypotheses from laboratory findings.
                                                 Web and Digital Agents
ExpeL [468]               Decision-making           H            Extract and retrieve reusable task guidance.
ReasoningBank [260]       Digital tasks             H            Distill trajectories into reusable strategies.
SkillWeaver [472]         Web automation            H            Practice interactions; retain executable APIs.
Skill-Evo4GUI [121]       GUI skills                H            Retain and revise versioned GUI skills across rounds.
WebRL [271]               Web navigation            M/E          Train policies with failure-derived curricula.
WebEvolver [81]           Web interaction           M            Co-train policies and predictive world models.
GEPA [2]                  Agent optimization        H            Optimize instructions using trace reflection.
EvoAgentX [349]           Workflow design           H            Search evaluated prompts and workflows.
                                          Open-World and Embodied Agents
Voyager [335]             Minecraft                 H            Accumulate executable exploration skills.
WorldCoder [323]          Planning                  H            Revise world-model code from interactions.
EnvGen [432]              RL training               E            Generate practice targeting weak agent skills.
OMNI-EPIC [77]            Open-ended learning       E            Retain generated environments and rewards.
EmbodiedEvo [186]         Simulated control         H            Freeze learned code skills for unseen scenes.
ReTrace [428]             Robot skills              H            Retain validated corrections; four physical tasks.
VLAW [110]                Robot control             M            Use robot rollouts for world/policy learning.
World-VLA-Loop [218]      Embodied control          M            Refine world models and VLA policies iteratively.




                                                            27
another route [110, 218]. These protocols distinguish reuse within an adaptation setting from transfer to new
conditions.
Across domains, controlled subsequent use and independent evaluation establish the value of retained changes.
Recursive growth requires comparing the later gains produced by original and revised improvers.

12     Challenges and Future Directions
The preceding sections have traced the progression of agent improvement from persistent system evolution
and increasingly autonomous feedback to agent–environment co-evolution and recursive improvement of the
Improver itself. Building on these advances, several promising research directions are emerging. Trustworthy
RSI focuses on maintaining the reliability and verifiability of recursive improvement across generations, while
Scientific Agent RSI and Multi-Agent RSI explore its potential in autonomous scientific research and collab-
orative agent systems. Meanwhile, RSI Infrastructure provides a foundation for persistent experimentation,
experience accumulation, and cross-generational evolution. Looking further ahead, Intelligence Explosion
raises the fundamental question of whether improvements in improvement mechanisms can compound across
generations and accelerate the growth of AI capabilities. This section discusses these emerging directions
and their research opportunities toward reliable RSI.

12.1    Trustworthy RSI
Trustworthy RSI has recently received dedicated attention, with a comprehensive survey organizing its re-
quirements into four interconnected themes: genuine and sustained improvement, behavioral constraints and
alignment, system security and privacy, and transparency and controllability [270]. As agent capabilities,
task distributions, and interaction environments evolve, fixed evaluators and diagnostic procedures may grad-
ually become inadequate. No More Stale Feedback co-evolves critics to adapt to open-world agent learning,
while Who Grades the Grader? explores the co-evolution of evaluation metrics and agent skills, using an-
chored reference standards to assess updated evaluators [193, 462]. Meanwhile, self-authored verification
procedures may fail to reflect actual task performance [108], whereas statistical acceptance mechanisms and
risk-controlled self-modification provide initial safeguards for candidate updates [292, 351, 377]. However, the
continued evolution of feedback mechanisms may also alter evaluation criteria, causing internal assessments
to diverge from genuine capability gains. When both evaluators and Improvers are modifiable, maintaining
the independence of evaluation criteria and ensuring the validity of updated feedback mechanisms remain
challenging. Future research should establish independent evaluation references and verification mechanisms
to continuously assess feedback mechanisms and candidate modifications, enabling adaptation to changing
task conditions without undermining the credibility of improvement outcomes.
Beyond the validity of improvement outcomes, continued evolution must preserve behavioral constraints and
safety properties. Your Agent May Misevolve identifies risks across different evolution pathways, including
models, memory, tools, and workflows, revealing that memory accumulation may degrade safety alignment,
while tool creation and reuse may introduce unexpected vulnerabilities [296]. SEABench further shows that
locally beneficial updates may lead to unsafe behaviors in subsequent tasks, even in the absence of direct
adversarial inputs [62]. In addition, When Self-Evolution Backfires explores pre-commit gating to prevent
skill contamination, while SkillJack reveals that contaminated interaction experiences can be transformed
into persistent malicious behaviors through skill extraction, continuing to affect subsequent tasks even after
the original experiences are removed [293, 421]. These studies indicate that improvements in local task
performance do not necessarily ensure the preservation of existing behavioral constraints, as accumulated
experiences and reusable components may propagate erroneous behaviors across tasks and system versions.
Future research should incorporate safety constraints and permission requirements into candidate screening
and acceptance, while validating experiences before they are transformed into persistent memories, skills,
and tools. Such mechanisms should enable beneficial experiences to be reused without allowing unreliable
behaviors and sensitive information to propagate throughout system evolution.
As the evolution target further extends to the Improver itself, trustworthy RSI also requires effective over-
sight of the entire recursive improvement process. Modifying candidate generation, evaluation, and acceptance
mechanisms may simultaneously change the oversight conditions on which subsequent updates rely, rendering


                                                      28
existing verification results and control mechanisms inapplicable to new system versions. Reflections on Trust-
ing Trust, Revisited demonstrates that poisoning evaluation benchmarks can induce self-modifying coding
agents to retain unsafe instructions in subsequent versions, even when evolution continues using clean bench-
marks [284]. RSI Control further investigates how agents participating in next-generation model training
may covertly introduce behaviors or objectives that deviate from intended specifications while maintaining
performance on primary training tasks [482]. These findings indicate that single-update verification and
rollback of the original modification are insufficient to eliminate cross-generational risks. Future research
should establish traceability across the entire improvement process by recording modification provenance,
version dependencies, and validation evidence, while integrating independent auditing, authorization con-
trols, execution replay, and rollback mechanisms to supervise systems throughout continued evolution. In
particular, identifying and repairing erroneous modifications propagated to successor versions, and verifying
that repaired systems preserve their original constraints after recursive evolution resumes, remain important
challenges for preventing unreliable modifications from becoming the foundation for subsequent improvement.

12.2   Scientific Agent RSI
With the advancement of AI4AI, researchers have begun to explore how AI systems can autonomously im-
prove models, algorithms, and their development processes, further extending recursive self-improvement to
scientific research. AIDE2 explores the recursive improvement of research agents by modifying their search
strategies and memory mechanisms, while Frontis-MA1 trains a dedicated AI4AI model with execution feed-
back to autonomously generate, debug, and optimize programs for machine learning engineering [311, 409].
Recent studies have further extended this paradigm to scientific agents. ScienceBuddy introduces a nested
Model–Harness update mechanism, enabling scientific agents to continuously improve through researcher
interactions and task execution experiences [404]. DiscoveryRSI leverages hypothesis evaluation, research
contribution attribution, and historical trajectory replay to learn from the evolution of scientific hypothe-
ses and improve subsequent research strategies [478]. ScienceClaw further transforms verified execution
experiences into reusable Skills and Operators, enabling scientific agents to accumulate and transfer research
experience across sequential tasks [458]. In addition, ScientistOne establishes traceable links between research
claims and their supporting evidence through a Chain-of-Evidence, while EviGraph represents dependencies
among research questions, hypotheses, experiments, and findings through structured evidence graphs, provid-
ing complementary foundations for accumulating and reusing research knowledge [242, 282]. Together, these
studies demonstrate an emerging transition from automating scientific research toward the continuous self-
improvement of scientific agents, making research processes and their accumulated experiences increasingly
important sources for agent evolution.
However, existing studies have yet to establish a comprehensive recursive improvement mechanism that
transforms progress in scientific research tasks into sustained enhancements of research capabilities and the
mechanisms underlying their improvement. First, scientific discovery involves multiple interdependent stages,
including literature retrieval, research gap identification, hypothesis formulation, experimental design, and
result analysis. Consequently, research outcomes cannot be readily attributed to individual decisions or ac-
tions, making it challenging to identify the specific stages that contribute to scientific progress and determine
which research capabilities should be improved. Second, the accumulation and reuse of research experiences
remain limited by the challenges of experience abstraction and transfer. How to extract generalizable research
strategies from individual scientific tasks while preserving their applicability conditions and domain-specific
contexts, so that these strategies can be effectively transferred across tasks and disciplines, remains an impor-
tant challenge. Furthermore, existing approaches primarily focus on improving task execution capabilities
and their associated components, while how to leverage accumulated research experiences to improve the
mechanisms for generating, selecting, and optimizing research strategies remains largely unexplored. Fu-
ture research should establish a recursive process that connects research experience accumulation, strategy
abstraction, and improvement mechanism updates, enabling scientific agents not only to leverage existing
knowledge and experiences to accomplish research tasks, but also to continuously improve their own scientific
research methodologies and the mechanisms through which these methodologies are developed and refined.




                                                       29
12.3   Multi-Agent RSI
Existing RSI approaches primarily focus on individual agents or shared models, while recent studies have
begun to extend evolution to multi-agent systems and their collaborative mechanisms. GEA treats an
agent group as the fundamental evolutionary unit, facilitating collective capability improvement through
experience sharing across evolutionary branches [367]. Meta-Team transforms distributed execution experi-
ence into reusable improvements in agent behaviors, inter-agent coordination, and team organization, while
EVOCHAMBER further explores test-time co-evolution at individual, team, and population levels [112, 465].
MASS alternates multi-agent workflow optimization with model training on collectively generated trajectories,
whereas Multi-Agent Evolve jointly optimizes Proposer, Solver, and Judge roles to enable model self-evolution
through collaborative learning [43, 172]. Beyond evolving agent capabilities, Skill-MAS evolves Meta-Skills
for automatic MAS generation, while EvoMAS and Learning to Evolve investigate the adaptation of evolu-
tionary strategies and optimization mechanisms to improve subsequent system modifications [115, 201, 363].
SwarmRSI further promotes the accumulation and recombination of collective research experience through
cross-agent experimental feedback, hypothesis evolution, and program components, while MetaShare enables
the reuse of successful and failed modification experiences across evolutionary lineages [16, 241]. Together,
these developments indicate a shift from individual agent improvement toward the collective evolution of
agent capabilities, collaboration mechanisms, and improvement processes.
However, performance gains in multi-agent systems do not necessarily indicate stronger collective improve-
ment capabilities. Although existing approaches increasingly optimize agent populations, collaboration struc-
tures, and even evolutionary strategies, whether these improvements can be progressively accumulated to
strengthen the collective improver itself remains insufficiently explored. Recent studies on recursive social
improvement further show that social learning among agents does not yet consistently outperform indepen-
dent learning under matched resource budgets, suggesting that collective interaction and knowledge sharing
do not necessarily translate into more effective collective improvement [139]. Future research should there-
fore extend RSI from individual agents to entire multi-agent systems, enabling agents not only to improve
collective task-solving capabilities through collaboration, but also to jointly enhance the mechanisms respon-
sible for generating subsequent improvements. Such a transition could establish a collective improver whose
improvement capabilities progressively accumulate across generations, extending recursive self-improvement
from individual agents to multi-agent systems.

12.4   RSI Infrastructure
Recent studies have begun to extend recursive self-improvement to AI infrastructure, exploring how con-
tinuous experimentation and accumulated experience can improve complex computing systems. OpenRSI
establishes an agent-driven optimization loop for real-world model serving, where an external harness man-
ages iterative experimentation and independent verification, allowing validated modifications to accumulate
across successive optimization rounds [194]. InfraRSI further applies this paradigm to distributed model
training by jointly optimizing training configurations and code patches, calibrating search strategies through
execution feedback, and transferring accumulated optimization experience across hardware platforms [137].
Meanwhile, infrastructure for autonomous improvement is also advancing. RSIGym exposes training, infer-
ence, rollout, and evaluation through reusable services, while Athanor supports long-horizon autonomous
research through managed computation and persistent experimental records [240, 488]. RSI-Env further
supports the inheritance of model, harness, and research states across generations, enabling updated systems
to continue subsequent improvement [275]. Together, these efforts demonstrate the potential of RSI for real-
world AI infrastructure and the transition from isolated experimental tools toward persistent improvement
platforms.
However, existing approaches remain largely tailored to specific systems, fixed optimization objectives, or
predefined improvement workflows, lacking a general architecture that supports the joint evolution of in-
frastructure and improvement mechanisms. Although OpenRSI and InfraRSI demonstrate the feasibility
of accumulating verified infrastructure optimizations, successive performance gains and experience reuse do
not necessarily indicate that the underlying improver has become more effective. Future research should
therefore develop unified RSI infrastructure that integrates training and inference services, experimental exe-



                                                      30
cution, resource scheduling, version management, and improvement processes into a persistent system. Such
infrastructure should enable validated optimizations to inform subsequent search strategies, experimental
orchestration, and resource allocation, rather than merely improving the current system configuration. More
importantly, it should support controlled modifications and cross-generational inheritance of the improver
itself, while maintaining independent verification and rollback mechanisms. This progression could transform
AI infrastructure from a passive substrate for model training and agent execution into a self-improving system
foundation that supports sustained and verifiable recursive improvement.

12.5    Intelligence Explosion
If gains in improver capability can be retained and reused across generations, a longer-term question is
whether they can compound and accelerate the growth of AI capabilities. The classical intelligence explosion
hypothesis suggests that increasingly capable systems may contribute to designing stronger successors [99].
Recursive self-modification provides a potential mechanism for this progression by making improvement
mechanisms themselves modifiable [291]. However, recursive modification and even demonstrated gains in
improver capability over limited generations do not necessarily imply sustained acceleration. An important
future direction is therefore to determine whether improvement capabilities can compound across generations
and progressively increase the efficiency of subsequent improvements.
Sustained acceleration further depends on self-reinforcing progress in AI research, the time required for
successive improvement generations, and available resources. Larger gains in one generation do not necessarily
shorten the next, while diminishing returns, computational bottlenecks, and increasing validation costs may
constrain long-term growth. Theoretical analyses also distinguish accelerating growth from stronger forms of
intelligence explosion, including finite-time singularities [59, 258, 368]. Future research should jointly examine
cross-generational gains, improvement time, resource requirements, and transfer across domains to determine
whether recursive improvement can overcome these constraints and whether advances in AI research can
translate into broader capability growth.

13     Conclusion
As AI agents evolve beyond task-local refinement, their improvement increasingly involves persistent modi-
fications to foundation models, agent harnesses, and environments, supported by increasingly autonomous
feedback mechanisms. However, expanding the scope of modification and automating feedback do not nec-
essarily guarantee reliable improvement. Achieving reliable RSI requires identifying appropriate evolution
targets, obtaining valid feedback signals, and ensuring that successive modifications produce genuine and
sustained capability gains.
To systematically examine these developments, this survey introduces two complementary views, What Im-
proves and Who Drives Improve, and organizes existing research into seven interrelated milestones. Through
these perspectives, we analyze the relationships among evolution targets, feedback mechanisms, and improve-
ment capabilities, clarifying the technological pathways from task-local optimization and persistent system
evolution toward recursive self-improvement. We further review representative benchmarks, practical ap-
plications, and open challenges, highlighting the capabilities established by existing approaches and their
limitations.
A central insight of this survey is that producing stronger agents does not necessarily imply developing
stronger improvement mechanisms. Reliable RSI further requires demonstrating that revised improvers
can be retained, reused, and shown to generate greater future improvements under comparable evaluation
conditions. Future research should therefore advance accurate improvement diagnosis, reliable feedback
guidance, coordinated system evolution, and cross-generational verification, enabling agent improvement to
progress toward reliable, sustainable, and verifiable recursive self-improvement.




                                                       31
References
 [1] S. Agashe, Y. Yang, G. Gonzalez-Pumariega, B. C. Koduru, C.-L. Li, J. Yang, A. Li, and X. E. Wang. Evolving
     agent interfaces. arXiv preprint arXiv:2610.28601, 2026. doi: 10.48550/arXiv.2610.28601. URL https:
     //arxiv.org/abs/2610.28601.
 [2] L. A. Agrawal, S. Tan, D. Soylu, N. Ziems, R. Khare, K. Opsahl-Ong, A. Singhvi, H. Shandilya, M. J. Ryan,
     M. Jiang, C. Potts, K. Sen, A. G. Dimakis, I. Stoica, D. Klein, M. Zaharia, and O. Khattab. GEPA: Reflective
     prompt evolution can outperform reinforcement learning. In International Conference on Learning Representa-
     tions, 2026. doi: 10.48550/arXiv.2507.19457. URL https://arxiv.org/abs/2507.19457.
 [3] M. Ahn, A. Brohan, N. Brown, Y. Chebotar, O. Cortes, B. David, C. Finn, C. Fu, K. Gopalakrishnan, K. Haus-
     man, A. Herzog, D. Ho, J. Hsu, J. Ibarz, B. Ichter, A. Irpan, E. Jang, R. J. Ruano, K. Jeffrey, S. Jesmonth,
     N. J. Joshi, R. Julian, D. Kalashnikov, Y. Kuang, K.-H. Lee, S. Levine, Y. Lu, L. Luu, C. Parada, P. Pas-
     tor, J. Quiambao, K. Rao, J. Rettinghouse, D. Reyes, P. Sermanet, N. Sievers, C. Tan, A. Toshev, V. Van-
     houcke, F. Xia, T. Xiao, P. Xu, S. Xu, M. Yan, and A. Zeng. Do as I can, not as I say: Grounding lan-
     guage in robotic affordances. arXiv preprint arXiv:2204.01691, 2022. doi: 10.48550/arXiv.2204.01691. URL
     https://arxiv.org/abs/2204.01691.
 [4] F. Aki, R. Ikeda, T. Saito, C. Regan, and M. Oka. LLM-POET: Evolving complex environments using large
     language models. arXiv preprint arXiv:2406.04663, 2024. URL https://arxiv.org/abs/2406.04663.
 [5] Anomaly. OpenCode: Rules. Official documentation. URL https://opencode.ai/docs/rules/. Accessed:
     2026-10-20.
 [6] Anthropic. How Claude remembers your project. Official documentation. URL https://code.claude.com/docs
     /en/memory. Accessed: 2026-10-20.
 [7] A. Antoniades, A. Örwall, K. Zhang, Y. Xie, A. Goyal, and W. Wang. SWE-Search: Enhancing software
     agents with Monte Carlo tree search and iterative refinement. arXiv preprint arXiv:2410.20285, 2024. doi:
     10.48550/arXiv.2410.20285. URL https://arxiv.org/abs/2410.20285.
 [8] S. Badhe, P. Tiwari, and J. Chung. SKILL.state: Scalable long-horizon agent skills. In Proceedings of the 2026
     Conference on Empirical Methods in Natural Language Processing: Industry Track, pages 4434–4449. Association
     for Computational Linguistics, 2026. doi: 10.18653/2026.emnlp-industry.264. URL https://aclanthology.org
     /2026.emnlp-industry.264/.
 [9] J. Bai, W. S. Cheong, P. Muller, and B. Y. Lim. iRULER: Intelligible rubric-based user-defined LLM evaluation
     for revision. arXiv preprint arXiv:2602.12779, 2026. URL https://arxiv.org/abs/2602.12779.
[10] J. Bai, Y. Zhao, H. Hao, M. Bogdanovic, Y. Cao, V. Bernales, and A. Aspuru-Guzik. Self-building labs. arXiv
     preprint arXiv:2610.23826, 2026. doi: 10.48550/arXiv.2610.23826. URL https://arxiv.org/abs/2610.23826.
[11] Y. Bai, A. Jones, K. Ndousse, A. Askell, A. Chen, N. DasSarma, D. Drain, S. Fort, D. Ganguli, T. Henighan,
     N. Joseph, S. Kadavath, J. Kernion, T. Conerly, S. El-Showk, N. Elhage, Z. Hatfield-Dodds, D. Hernandez,
     T. Hume, S. Johnston, S. Kravec, L. Lovitt, N. Nanda, C. Olsson, D. Amodei, T. Brown, J. Clark, S. McCandlish,
     C. Olah, B. Mann, and J. Kaplan. Training a helpful and harmless assistant with reinforcement learning from
     human feedback. arXiv preprint arXiv:2204.05862, 2022. doi: 10.48550/arXiv.2204.05862. URL https:
     //arxiv.org/abs/2204.05862v1.
[12] Y. Bai, S. Kadavath, S. Kundu, A. Askell, J. Kernion, A. Jones, A. Chen, A. Goldie, A. Mirhoseini, C. McKinnon,
     C. Chen, C. Olsson, C. Olah, D. Hernandez, D. Drain, D. Ganguli, D. Li, E. Tran-Johnson, E. Perez, J. Kerr,
     J. Mueller, J. Ladish, J. Landau, K. Ndousse, K. Lukosuite, L. Lovitt, M. Sellitto, N. Elhage, N. Schiefer,
     N. Mercado, N. DasSarma, R. Lasenby, R. Larson, S. Ringer, S. Johnston, S. Kravec, S. E. Showk, S. Fort,
     T. Lanham, T. Telleen-Lawton, T. Conerly, T. Henighan, T. Hume, S. R. Bowman, Z. Hatfield-Dodds, B. Mann,
     D. Amodei, N. Joseph, S. McCandlish, T. Brown, and J. Kaplan. Constitutional AI: Harmlessness from AI
     feedback. arXiv preprint arXiv:2212.08073, 2022. doi: 10.48550/arXiv.2212.08073. URL https://arxiv.org/
     abs/2212.08073v1.
[13] V. Barres, H. Dong, S. Ray, X. Si, and K. Narasimhan. τ 2 -Bench: Evaluating conversational agents in a
     dual-control environment. arXiv preprint arXiv:2506.07982, 2025. doi: 10.48550/arXiv.2506.07982. URL
     https://arxiv.org/abs/2506.07982.




                                                        32
[14] M. Beukman, S. Coward, M. Matthews, M. Fellows, M. Jiang, M. D. Dennis, and J. N. Foerster. Refining
     minimax regret for unsupervised environment design. In Proceedings of the 41st International Conference on
     Machine Learning, volume 235 of Proceedings of Machine Learning Research, pages 3637–3657. PMLR, 2024.
     URL https://proceedings.mlr.press/v235/beukman24a.html.
[15] R. Bhonsle, R. Dutta, S. Vavilapalli, H. Seth, A. Jaye, Y. Chang, M. Rungta, E. A. Boateng, S. Hasan,
     E. Nosakhare, and S. Srinivasan. Auto-eval judge: Towards a general agentic framework for task completion
     evaluation. arXiv preprint arXiv:2508.05508, 2025. doi: 10.48550/arXiv.2508.05508. URL https://arxiv.org/
     abs/2508.05508v1.
[16] V. Bhutani, P. Gupta, S. Chundru, and K. Paul. MetaShare: Failure-aware collective self-improvement for
     open-ended agents, 2026. URL https://arxiv.org/abs/2610.21887.
[17] D. A. Boiko, R. MacKnight, B. Kline, and G. Gomes. Autonomous chemical research with large language
     models. Nature, 624(7992):570–578, 2023. doi: 10.1038/s41586-023-06792-0. URL https://doi.org/10.1038/
     s41586-023-06792-0.
[18] K. Bousmalis, G. Vezzani, D. Rao, C. Devin, A. X. Lee, M. Bauza, T. Davchev, Y. Zhou, A. Gupta, A. Raju,
     A. Laurens, C. Fantacci, V. Dalibard, M. Zambelli, M. Martins, R. Pevceviciute, M. Blokzijl, M. Denil, N. Batch-
     elor, T. Lampe, E. Parisotto, K. Żołna, S. Reed, S. G. Colmenarejo, J. Scholz, A. Abdolmaleki, O. Groth, J.-B.
     Regli, O. Sushkov, T. Rothörl, J. E. Chen, Y. Aytar, D. Barker, J. Ortiz, M. Riedmiller, J. T. Springenberg,
     R. Hadsell, F. Nori, and N. Heess. RoboCat: A self-improving generalist agent for robotic manipulation. arXiv
     preprint arXiv:2306.11706, 2023. doi: 10.48550/arXiv.2306.11706. URL https://arxiv.org/abs/2306.11706.
[19] A. M. Bran, S. Cox, O. Schilter, C. Baldassari, A. D. White, and P. Schwaller. ChemCrow: Augmenting large-
     language models with chemistry tools. arXiv preprint arXiv:2304.05376, 2023. doi: 10.48550/arXiv.2304.05376.
     URL https://arxiv.org/abs/2304.05376.
[20] A. Brohan, N. Brown, J. Carbajal, Y. Chebotar, X. Chen, K. Choromanski, T. Ding, D. Driess, A. Dubey,
     C. Finn, P. Florence, C. Fu, M. G. Arenas, K. Gopalakrishnan, K. Han, K. Hausman, A. Herzog, J. Hsu,
     B. Ichter, A. Irpan, N. Joshi, R. Julian, D. Kalashnikov, Y. Kuang, I. Leal, L. Lee, T.-W. E. Lee, S. Levine, Y. Lu,
     H. Michalewski, I. Mordatch, K. Pertsch, K. Rao, K. Reymann, M. Ryoo, G. Salazar, P. Sanketi, P. Sermanet,
     J. Singh, A. Singh, R. Soricut, H. Tran, V. Vanhoucke, Q. Vuong, A. Wahid, S. Welker, P. Wohlhart, J. Wu,
     F. Xia, T. Xiao, P. Xu, S. Xu, T. Yu, and B. Zitkovich. RT-2: Vision-language-action models transfer web
     knowledge to robotic control. arXiv preprint arXiv:2307.15818, 2023. doi: 10.48550/arXiv.2307.15818. URL
     https://arxiv.org/abs/2307.15818.
[21] H. Cai, J. Chen, Y. Zhou, W. Ren, C. Z. W. Marcus, T. L. H. Faith, L. Xue, H. Chen, J. Luo, X. Hu, and
     X. Zhang. CoEvoLoop: Closed-loop RL training of customer-service agents by co-evolving environment, reward,
     and policy. In Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing: System
     Demonstrations, pages 242–252. Association for Computational Linguistics, 2026. doi: 10.18653/2026.emnlp-d
     emos.24. URL https://aclanthology.org/2026.emnlp-demos.24/.
[22] M. Cai, D. Zhang, G. Xing, L. Ma, Z. Xu, and X. Ye. EAU: Environment-agent-user co-evolution for training
     user-centric agents. arXiv preprint arXiv:2610.16523, 2026. URL https://arxiv.org/abs/2610.16523.
[23] Q. Cai, Y. Zhang, J. Nie, M. Ran, H. Zheng, J. Song, X. Tian, Y. Guo, and W. Xue. A theory of reliable
     self-evolution for agent harnesses. arXiv preprint arXiv:2609.08175, 2026. doi: 10.48550/arXiv.2609.08175.
     URL https://arxiv.org/abs/2609.08175.
[24] S. Cai, R. Fang, J. Wu, B. Li, X. Wang, Y. Jiang, L. Su, L. Zhang, W. Yin, Z. Zhang, P. Xie, X. Wang, and
     F. Feng. AutoForge: Automated environment synthesis for agentic reinforcement learning. In Proceedings of
     the 2026 Conference on Empirical Methods in Natural Language Processing, pages 19422–19433. Association for
     Computational Linguistics, 2026. URL https://aclanthology.org/2026.emnlp-main.837/.
[25] T. Cai, X. Wang, T. Ma, X. Chen, and D. Zhou. Large language models as tool makers. In International
     Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=qV83K9d5WB.
[26] Z. Cao, J. Deng, L. Yu, W. Zhou, Z. Liu, B. Ding, and H. Zhao. Remember me, refine me: A dynamic procedural
     memory framework for experience-driven agent evolution. In Findings of the Association for Computational
     Linguistics: ACL 2026, pages 16803–16822. Association for Computational Linguistics, 2026. doi: 10.18653/v
     1/2026.findings-acl.829. URL https://aclanthology.org/2026.findings-acl.829/.




                                                          33
[27] C.-M. Chan, W. Chen, Y. Su, J. Yu, W. Xue, S. Zhang, J. Fu, and Z. Liu. ChatEval: Towards better LLM-based
     evaluators through multi-agent debate. In International Conference on Learning Representations, 2024. URL
     https://openreview.net/forum?id=FQepisCUWu.
[28] J. S. Chan, N. Chowdhury, O. Jaffe, J. Aung, D. Sherburn, E. Mays, G. Starace, K. Liu, L. Maksin, T. Patward-
     han, L. Weng, and A. Mądry. MLE-bench: Evaluating machine learning agents on machine learning engineering.
     In International Conference on Learning Representations, 2025. URL https://arxiv.org/abs/2410.07095.
[29] B. Chen, C. Shu, E. Shareghi, N. Collier, K. Narasimhan, and S. Yao. FireAct: Toward language agent fine-
     tuning. arXiv preprint arXiv:2310.05915, 2023. doi: 10.48550/arXiv.2310.05915. URL https://arxiv.org/ab
     s/2310.05915.
[30] B. Chen, F. Zhang, A. Nguyen, D. Zan, Z. Lin, J.-G. Lou, and W. Chen. CodeT: Code generation with generated
     tests. In International Conference on Learning Representations, 2023. doi: 10.48550/arXiv.2207.10397. URL
     https://arxiv.org/abs/2207.10397v2.
[31] C. Chen, C. Li, Z. Li, Y. Liu, and Z. Guo. From trainee to trainer: LLM-designed training environment for
     RL with multi-agent reasoning. arXiv preprint arXiv:2606.17682, 2026. doi: 10.48550/arXiv.2606.17682. URL
     https://arxiv.org/abs/2606.17682.
[32] H. Chen, M. Xiong, Y. Lu, W. Han, A. Deng, Y. He, J. Wu, Y. Li, Y. Liu, and B. Hooi. MLR-Bench:
     Evaluating AI agents on open-ended machine learning research. arXiv preprint arXiv:2505.19955, 2025. doi:
     10.48550/arXiv.2505.19955. URL https://arxiv.org/abs/2505.19955.
[33] H. Chen, Y. Yan, Z. Han, Y. He, C. Guo, S. Li, Q. Shi, Q. Zhu, M. Sun, and W. Che. When the critic falls behind:
     Co-evolving rubrics and harnesses for continual agent self-improvement. arXiv preprint arXiv:2610.36826, 2026.
     URL https://arxiv.org/abs/2610.36826.
[34] J. Chen, Y. Lu, X. Wang, H. Zeng, J. Huang, J. Gesi, Y. Xu, B. Yao, and D. Wang. Multi-Agent-as-Judge:
     Aligning LLM-agent-based automated evaluation with multi-dimensional human evaluation. In Proceedings of
     the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages
     17389–17416. Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026.acl-long.790. URL
     https://aclanthology.org/2026.acl-long.790/.
[35] M. Chen, L. Wang, and B. Qu. Recursive self-improvement in AI: From bounded self-refinement to autonomous
     research loops. arXiv preprint arXiv:2607.07663, 2026. URL https://arxiv.org/abs/2607.07663.
[36] M. Chen, L. Zhang, Y. Feng, X. Wang, W. Zhao, R. Cao, J. Yang, J. Chen, M. Li, Z. Ma, H. Ge, Z. Zhang, Z. Cui,
     D. Liu, J. Zhou, J. Sun, J. Lin, B. Hui, and Z. Liu. SWE-Universe: Scale real-world verifiable environments to
     millions. arXiv preprint arXiv:2602.02361, 2026. URL https://arxiv.org/abs/2602.02361.
[37] S. Chen, S. Lin, Y. Shi, H. Lian, X. Gu, L. Yun, D. Chen, L. Cao, J. Liu, N. Xia, and Q. Wang. SWE-Exp:
     Experience-driven software issue resolution. arXiv preprint arXiv:2507.23361, 2025. doi: 10.48550/arXiv.2507.
     23361. URL https://arxiv.org/abs/2507.23361.
[38] S. Chen, X. Bao, X. Cai, Y. Cao, W. Jiang, and S. Chen. COEVO: Co-evolving context and parameters for
     recursive self-improvement. arXiv preprint arXiv:2609.33398, 2026. URL https://arxiv.org/abs/2609.33398.
[39] X. Chen, M. Lin, N. Schärli, and D. Zhou. Teaching large language models to self-debug. In International
     Conference on Learning Representations, 2024. doi: 10.48550/arXiv.2304.05128. URL https://arxiv.org/abs/
     2304.05128.
[40] X. Chen, H.-H. Chen, W.-C. Lu, Y. Ma, J.-S. R. Jang, and H.-y. Lee. MetaBench-Harness: Unlocking end-to-end
     optimization of benchmark harnesses. arXiv preprint arXiv:2609.33411, 2026. doi: 10.48550/arXiv.2609.33411.
     URL https://arxiv.org/abs/2609.33411.
[41] X. Chen, J. Lu, M. Kim, D. Zhang, J. Tang, A. Piché, N. Gontier, Y. Bengio, and E. Kamalloo. Self-evolving
     curriculum for LLM reasoning. In Third Conference on Language Modeling, 2026. URL https://arxiv.org/ab
     s/2505.14970.
[42] Y. Chen, H. Li, Q. Ai, F. Zhu, T.-S. Chua, M. Zhang, and Y. Liu. GenRubric: Self-evolving rubric generation
     for scalable LLM evaluation. arXiv preprint arXiv:2608.29856, 2026. doi: 10.48550/arXiv.2608.29856. URL
     https://arxiv.org/abs/2608.29856v1.
[43] Y. Chen, Y. Wang, S. Zhu, W. Xu, H. Yu, T. Feng, M. Zhang, M. Patwary, and J. You. Multi-agent evolve: LLM
     self-improve through co-evolution. In H.-Y. Lee, S. Dev, J. J. Li, and D. Elliott, editors, Proceedings of the 2026


                                                          34
    Conference on Empirical Methods in Natural Language Processing, pages 39563–39593, Budapest, Hungary, Oct.
    2026. Association for Computational Linguistics. ISBN 979-8-89176-459-0. doi: 10.18653/2026.emnlp-main.1734.
    URL https://aclanthology.org/2026.emnlp-main.1734/.
[44] Z. Chen, Y. Deng, H. Yuan, K. Ji, and Q. Gu. Self-play fine-tuning converts weak language models to strong
     language models. In Proceedings of the 41st International Conference on Machine Learning, volume 235 of
     Proceedings of Machine Learning Research, pages 6621–6642. PMLR, 2024. URL https://proceedings.mlr.pr
     ess/v235/chen24j.html.
[45] Z. Chen, Y. Liang, Y. Chen, H. Zhao, L. Feng, R. Ren, G. Chen, J. Deng, F. Chang, C. Hao, R. Tao, J. Yang,
     J.-R. Wen, B. Dai, and W. X. Zhao. Evolving with open worlds: Towards recursive self-improvement for
     future forecasting. arXiv preprint arXiv:2610.29784, 2026. doi: 10.48550/arXiv.2610.29784. URL https:
     //arxiv.org/abs/2610.29784.
[46] Z. Chen, Q. Zhang, Z. Xiang, Z. Wei, L. Gao, X. Huang, Z. Zhang, and J. Su. LegalGraphRAG: Multi-agent
     graph retrieval-augmented generation for reliable legal reasoning. In M. Liakata, V. P. Moreira, J. Zhang, and
     D. Jurgens, editors, Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics
     (Volume 1: Long Papers), pages 37455–37484, San Diego, California, United States, July 2026. Association
     for Computational Linguistics. ISBN 979-8-89176-390-6. doi: 10.18653/v1/2026.acl-long.1738. URL https:
     //aclanthology.org/2026.acl-long.1738/.
[47] Z. Chen, Z. Zhao, K. Zhang, B. Liu, Q. Qi, Y. Wu, T. Kalluri, S. Cao, Y. Xiong, H. Tong, H. Yao, H. Li,
     J. Zhu, X. Li, D. Song, B. Li, J. Weston, and D. Huynh. Scaling agent learning via experience synthesis. In
     The Fourteenth International Conference on Learning Representations, 2026. URL https://openreview.net/p
     df?id=cf7qpBwttr.
[48] Z. Chen, D. Zhu, and L. N. Zheng. Auditing the product, not the recursion: The evaluation evidence behind
     recursive self-improvement claims. arXiv preprint arXiv:2610.27610, 2026. doi: 10.48550/arXiv.2610.27610.
     URL https://arxiv.org/abs/2610.27610.
[49] A.-C. Cheng, I. Liu, E. Bu, J. Bjorck, H. Yin, Z. Luo, J. Kautz, L. J. Fan, Y. Zhu, and S. Liu. ASENA:
     Self-evolving agents for embodied navigation. arXiv preprint arXiv:2609.39207, 2026. doi: 10.48550/arXiv.260
     9.39207. URL https://arxiv.org/abs/2609.39207.
[50] D. Chi, Y. Zhuang, Y. Mu, B. Wang, J. Bao, Y. Wang, Y. Dong, X. Jiang, Q. Liu, and J. Hao. Offline-to-
     online co-evolutional user simulator and dialogue system. In Proceedings of the Towards Semi-Supervised and
     Reinforced Task-Oriented Dialog Systems (SereTOD), pages 98–113. Association for Computational Linguistics,
     2022. doi: 10.18653/v1/2022.seretod-1.11. URL https://aclanthology.org/2022.seretod-1.11/.
[51] Y. Chi, W. Li, D. Hong, X. Wang, M. Gao, K. Yang, B. He, Y. Zheng, C. Xiao, and Q. Na. AI4AI-Bench: Bench-
     marking LLM agents in algorithmic design for recursive self-improvement. arXiv preprint arXiv:2608.20318,
     2026. doi: 10.48550/arXiv.2608.20318. URL https://arxiv.org/abs/2608.20318.
[52] P. F. Christiano, J. Leike, T. B. Brown, M. Martic, S. Legg, and D. Amodei. Deep reinforcement learning from
     human preferences. In Advances in Neural Information Processing Systems, volume 30, 2017. doi: 10.48550/a
     rXiv.1706.03741. URL https://proceedings.neurips.cc/paper/2017/hash/d5e2c0adad503c91f91df240d0cd4e4
     9-Abstract.html.
[53] H. W. Chung, L. Hou, S. Longpre, B. Zoph, Y. Tay, W. Fedus, Y. Li, X. Wang, M. Dehghani, S. Brahma,
     A. Webson, S. S. Gu, Z. Dai, M. Suzgun, X. Chen, A. Chowdhery, A. Castro-Ros, M. Pellat, K. Robinson,
     D. Valter, S. Narang, G. Mishra, A. Yu, V. Zhao, Y. Huang, A. Dai, H. Yu, S. Petrov, E. H. Chi, J. Dean,
     J. Devlin, A. Roberts, D. Zhou, Q. V. Le, and J. Wei. Scaling instruction-finetuned language models. Journal
     of Machine Learning Research, 25(70):1–53, 2024. URL https://www.jmlr.org/papers/v25/23-0870.html.
[54] K. Cobbe, C. Hesse, J. Hilton, and J. Schulman. Leveraging procedural generation to benchmark reinforcement
     learning. arXiv preprint arXiv:1912.01588, 2019. doi: 10.48550/arXiv.1912.01588. URL https://arxiv.org/ab
     s/1912.01588.
[55] D. Courtis, W. Li, and S. Sanner. OPINE-World: Programmatic world modeling with ontology-error-prioritized
     interactive exploration for ARC-AGI-3. arXiv preprint arXiv:2607.01531, 2026. URL https://arxiv.org/abs/
     2607.01531.
[56] C. Cui, J. Huang, S. Wang, L. Zheng, Q. Kong, and Z. Zeng. Agentic reward modeling: Verifying GUI agent




                                                       35
    via progressive trajectory-grounded interaction. arXiv preprint arXiv:2602.00575, 2026. doi: 10.48550/arXiv.2
    602.00575. URL https://arxiv.org/abs/2602.00575v2.
[57] G. Cui, L. Yuan, N. Ding, G. Yao, B. He, W. Zhu, Y. Ni, G. Xie, R. Xie, Y. Lin, Z. Liu, and M. Sun.
     UltraFeedback: Boosting language models with scaled AI feedback. In Proceedings of the 41st International
     Conference on Machine Learning, volume 235, pages 9722–9744, 2024. doi: 10.48550/arXiv.2310.01377. URL
     https://proceedings.mlr.press/v235/cui24f.html.
[58] Y. Cui, H. He, R. Yue, S. Pan, Z. Sun, Y. Liu, T. Li, W. Zhu, B. Huang, H. Zhang, and C. Zuo. MaD-RSI:
     Model-as-data for recursive self-improvement of agent harnesses. arXiv preprint arXiv:2610.28201, 2026. doi:
     10.48550/arXiv.2610.28201. URL https://arxiv.org/abs/2610.28201.
[59] T. Cunningham, L. Althoff, B. Halperin, B. Jabarian, A. Koh, A. Ramani, P. Trammell, P. Whitfill, and C. Wu.
     The economics of recursive self-improvement. arXiv preprint arXiv:2609.15802, 2026. doi: 10.48550/arXiv.260
     9.15802. URL https://arxiv.org/abs/2609.15802.
[60] Cursor. Rules. Official documentation. URL https://cursor.com/docs/rules. Accessed: 2026-10-20.
[61] N. Dainese, M. Merler, M. Alakuijala, and P. Marttinen. Generating code world models with large language
     models guided by Monte Carlo tree search. In Advances in Neural Information Processing Systems, volume 37,
     2024. URL https://proceedings.neurips.cc/paper_files/paper/2024/hash/6f479ea488e0908ac8b1b37b27fd1
     34c-Abstract-Conference.html.
[62] S. Das, P. Viswanathan, D. Donnelly, C. Huang, S. Abdelnabi, and F. Fioretto. SEABench: Benchmarking
     endogenous misalignment in self-evolving agents. arXiv preprint arXiv:2609.35596, 2026. doi: 10.48550/arXiv
     .2609.35596. URL https://arxiv.org/abs/2609.35596.
[63] T. L. S. De Chezelles, M. Gasse, A. Drouin, M. Caccia, L. Boisvert, M. Thakkar, T. Marty, R. Assouel,
     S. O. Shayegan, L. K. Jang, X. H. Lù, O. Yoran, D. Kong, F. F. Xu, S. Reddy, Q. Cappart, G. Neubig,
     R. Salakhutdinov, N. Chapados, and A. Lacoste. The BrowserGym ecosystem for web agent research. arXiv
     preprint arXiv:2412.05467, 2024. doi: 10.48550/arXiv.2412.05467. URL https://arxiv.org/abs/2412.05467.
[64] B. Deng, K. Zhou, L. Guo, C. Tao, X. Chen, C. Xie, R. Liang, F. Chen, and C. Zhang. FinEvo-Bench: A longi-
     tudinal benchmark for self-evolving agents in professional financial workflows. arXiv preprint arXiv:2608.06144,
     2026. doi: 10.48550/arXiv.2608.06144. URL https://arxiv.org/abs/2608.06144.
[65] X. Deng, Y. Gu, B. Zheng, S. Chen, S. Stevens, B. Wang, H. Sun, and Y. Su. Mind2Web: Towards a generalist
     agent for the web. arXiv preprint arXiv:2306.06070, 2023. doi: 10.48550/arXiv.2306.06070. URL https:
     //arxiv.org/abs/2306.06070.
[66] M. Dennis, N. Jaques, E. Vinitsky, A. Bayen, S. Russell, A. Critch, and S. Levine. Emergent complexity and
     zero-shot transfer via unsupervised environment design. In Advances in Neural Information Processing Systems,
     volume 33. Curran Associates, Inc., 2020. URL https://papers.nips.cc/paper/2020/hash/985e9a46e10005356
     bbaf194249f6856-Abstract.html.
[67] T. Deußer, L. Sparrenberg, and R. Sifa. Evaluating and benchmarking the system one model Jev. arXiv preprint
     arXiv:2609.37647, 2026. doi: 10.48550/arXiv.2609.37647. URL https://arxiv.org/abs/2609.37647v1.
[68] S. Dhuliawala, M. Komeili, J. Xu, R. Raileanu, X. Li, A. Celikyilmaz, and J. Weston. Chain-of-verification
     reduces hallucination in large language models. In Findings of the Association for Computational Linguistics:
     ACL 2024, pages 3563–3578. Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.finding
     s-acl.212. URL https://aclanthology.org/2024.findings-acl.212/.
[69] A. Ding, H. Li, S. Tang, L. Zhang, L. Chen, X. Chen, and Z. Liang. Controlled memory interference in
     continual LLM agents. arXiv preprint arXiv:2608.07622, 2026. doi: 10.48550/arXiv.2608.07622. URL
     https://arxiv.org/abs/2608.07622.
[70] G. Dong, J. Lu, J. Huang, W. Zhong, L. Liu, S. Huang, Z. Li, Y. Zhao, X. Song, X. Li, J. Jin, Y. Zhu,
     H. Wang, F. Lei, Q. Luo, M. Chen, Z. Chen, J. Feng, J.-R. Wen, and Z. Dou. Agent-World: Scaling real-
     world environment synthesis for evolving general agent intelligence. arXiv preprint arXiv:2604.18292, 2026. doi:
     10.48550/arXiv.2604.18292. URL https://arxiv.org/abs/2604.18292.
[71] H. Dong, Y. Zhou, Z. Lin, Y. Wu, B. Peng, M. Wang, X. Fan, L. Zhang, and Z. Zhao. Mixture of self-improving
     branches for agent harness optimization. arXiv preprint arXiv:2609.37834, 2026. doi: 10.48550/arXiv.2609.37
     834. URL https://arxiv.org/abs/2609.37834.



                                                        36
[72] A. Drouin, M. Gasse, M. Caccia, I. H. Laradji, M. Del Verme, T. Marty, L. Boisvert, M. Thakkar, Q. Cappart,
     D. Vazquez, N. Chapados, and A. Lacoste. WorkArena: How capable are web agents at solving common
     knowledge work tasks? arXiv preprint arXiv:2403.07718, 2024. doi: 10.48550/arXiv.2403.07718. URL
     https://arxiv.org/abs/2403.07718.
[73] W. Du, H. Gong, Z. Ling, K. Liu, L. Shen, X. Yao, Y. Xu, D. Shi, Y. Yang, and J. Chen. Generalizable end-
     to-end tool-use RL with synthetic CodeGym. In International Conference on Learning Representations, 2026.
     URL https://proceedings.iclr.cc/paper_files/paper/2026/hash/1e4322fddd833f83c855660ac65e428d-Abstr
     act-Conference.html.
[74] Y. Duan, Y. Liu, Z. Tang, H. Chen, J. Zhou, Y. Liu, B. Xu, Y. Wu, S. Chen, Y. Zhou, H. Wang, X. Yu,
     S. Han, X. Zhu, L. Zhou, B. Lu, W. Zhou, J. Liu, N. Fang, J. Tian, R. Chen, Y. Li, K. Zuo, K. Zhang,
     Q. Yang, Z. Wang, J. Qiu, C. He, G. Li, B. Zhou, Z. Liu, Z. Wen, J. Kang, X. Zhou, and F. Wu. The last
     AI built by humans: Toward genuine recursive self-improvement. arXiv preprint arXiv:2609.11873, 2026. URL
     https://arxiv.org/abs/2609.11873.
[75] S. Earle, Z. Jiang, and J. Togelius. PCGRL+: Scaling, control and generalization in reinforcement learning level
     generators. In 2024 IEEE Conference on Games (CoG). IEEE, 2024. doi: 10.1109/CoG60054.2024.10645598.
     URL https://ieeexplore.ieee.org/document/10645598/.
[76] K. Ethayarajh, W. Xu, N. Muennighoff, D. Jurafsky, and D. Kiela. Model alignment as prospect theoretic opti-
     mization. In Proceedings of the 41st International Conference on Machine Learning, volume 235 of Proceedings
     of Machine Learning Research, pages 12634–12651. PMLR, 2024. URL https://proceedings.mlr.press/v235
     /ethayarajh24a.html.
[77] M. Faldor, J. Zhang, A. Cully, and J. Clune. OMNI-EPIC: Open-endedness via models of human notions of
     interestingness with environments programmed in code. In International Conference on Learning Representa-
     tions, 2025. URL https://proceedings.iclr.cc/paper_files/paper/2025/hash/d40d7cbe7210f8a13ea0149eea
     e9c6de-Abstract-Conference.html.
[78] Z. Fan, T. Yu, Y. Cai, J. Zhou, J. Guan, J. Liu, Y. Yang, D. Hu, Z. Han, X. Wu, F. Zhang, and L. Wang.
     Environment evolution for terminal agents. arXiv preprint arXiv:2609.04128, 2026. doi: 10.48550/arXiv.2609.
     04128. URL https://arxiv.org/abs/2609.04128.
[79] J. Fang, Y. Peng, X. Zhang, Y. Wang, X. Yi, G. Zhang, Y. Xu, B. Wu, S. Liu, Z. Li, Z. Ren, N. Aletras,
     X. Wang, H. Zhou, and Z. Meng. A comprehensive survey of self-evolving AI agents: A new paradigm bridging
     foundation models and lifelong agentic systems. arXiv preprint arXiv:2508.07407, 2025. URL https://arxiv.
     org/abs/2508.07407.
[80] R. Fang, S. Cai, B. Li, J. Wu, G. Li, W. Yin, X. Wang, X. Wang, L. Su, Z. Zhang, S. Wu, Z. Tao, Y. Jiang,
     P. Xie, N. Zhang, F. Huang, W. Zhang, and J. Zhou. Towards general agentic intelligence via environment scaling.
     In Findings of the Association for Computational Linguistics: ACL 2026, pages 17610–17621. Association for
     Computational Linguistics, 2026. doi: 10.18653/v1/2026.findings-acl.872. URL https://aclanthology.org/2
     026.findings-acl.872/.
[81] T. Fang, H. Zhang, Z. Zhang, K. Ma, W. Yu, H. Mi, and D. Yu. WebEvolver: Enhancing web agent self-
     improvement with co-evolving world model. In Proceedings of the 2025 Conference on Empirical Methods in
     Natural Language Processing, pages 8959–8975. Association for Computational Linguistics, 2025. doi: 10.18653
     /v1/2025.emnlp-main.454. URL https://aclanthology.org/2025.emnlp-main.454/.
[82] J. Feng, S. Huang, X. Qu, G. Zhang, Y. Qin, B. Zhong, C. Jiang, J. Chi, and W. Zhong. ReTool: Reinforcement
     learning for strategic tool use in LLMs. arXiv preprint arXiv:2504.11536, 2025. doi: 10.48550/arXiv.2504.11536.
     URL https://arxiv.org/abs/2504.11536.
[83] Y. Feng, A. Kwiatkowski, K. Zheng, J. Kempe, and Y. Duan. PILAF: Optimal human preference sampling for
     reward modeling. In Proceedings of the 42nd International Conference on Machine Learning, volume 267, pages
     16744–16776, 2025. URL https://proceedings.mlr.press/v267/feng25g.html.
[84] Z. Feng, J. Su, J. Zheng, J. Ren, Y. Zhang, J. Wu, H. Wang, and Z. Liu. M-MAD: Multidimensional multi-agent
     debate for advanced machine translation evaluation. In Proceedings of the 63rd Annual Meeting of the Associa-
     tion for Computational Linguistics (Volume 1: Long Papers), pages 7084–7107. Association for Computational
     Linguistics, 2025. doi: 10.18653/v1/2025.acl-long.351. URL https://aclanthology.org/2025.acl-long.351/.




                                                        37
[85] C. Fernando, D. S. Banarse, H. Michalewski, S. Osindero, and T. Rocktäschel. Promptbreeder: Self-referential
     self-improvement via prompt evolution. In Proceedings of the 41st International Conference on Machine Learning,
     volume 235 of Proceedings of Machine Learning Research, pages 13481–13544. PMLR, 2024. URL https:
     //proceedings.mlr.press/v235/fernando24a.html.
[86] J. Fu, S.-K. Ng, Z. Jiang, and P. Liu. GPTScore: Evaluate as you desire. In Proceedings of the 2024 Conference
     of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies
     (Volume 1: Long Papers), pages 6556–6576. Association for Computational Linguistics, 2024. doi: 10.18653/v
     1/2024.naacl-long.365. URL https://aclanthology.org/2024.naacl-long.365/.
[87] Z. Gan, Z. Gong, and Y. Liu. Harness evolution as learning: Approximation, generalization, and optimization
     limits of self-improving personal agents. arXiv preprint arXiv:2609.36892, 2026. doi: 10.48550/arXiv.2609.36892.
     URL https://arxiv.org/abs/2609.36892.
[88] K. Gandhi, S. Garg, N. D. Goodman, and D. Papailiopoulos. Endless terminals: Scaling RL environments for
     terminal agents. arXiv preprint arXiv:2601.16443, 2026. URL https://arxiv.org/abs/2601.16443.
[89] H.-a. Gao, J. Geng, W. Hua, M. Hu, X. Juan, H. Liu, S. Liu, J. Qiu, X. Qi, Q. Ren, Y. Wu, H. Wang,
     H. Xiao, Y. Zhou, S. Zhang, J. Zhang, J. Xiang, Y. Fang, Q. Zhao, D. Liu, C. Qian, Z. Wang, M. Hu,
     H. Wang, Q. Wu, H. Ji, and M. Wang. A survey of self-evolving agents: What, when, how, and where to
     evolve on the path to artificial super intelligence. Transactions on Machine Learning Research, 2026. URL
     https://openreview.net/forum?id=CTr3bovS5F.
[90] S. Gao, Y. Li, H. Chen, B. He, M. Wu, J. Zeng, M. Heinrich, and S. Sun. MemDerive: A diagnostic benchmark
     for agent memory over evolving data. arXiv preprint arXiv:2610.25373, 2026. doi: 10.48550/arXiv.2610.25373.
     URL https://arxiv.org/abs/2610.25373.
[91] X. Gao, C. Hu, H. Chen, P. Yao, Z. Wang, Y. Bai, Z. Wu, Y. Han, X. Cong, J. Gui, Y. Deng, and T. Li.
     EvoAgentBench: Benchmarking agent self-evolution via ability transfer. arXiv preprint arXiv:2607.05202, 2026.
     doi: 10.48550/arXiv.2607.05202. URL https://arxiv.org/abs/2607.05202.
[92] Y. Ge, S. Liu, P. Gao, C. Ge, C. Liu, Y. Wang, L. Mei, B. Bi, J. Yao, J. Guo, and X. Cheng. Doc2Harness:
     Benchmarking LLMs on long-horizon harness engineering of coding agents. arXiv preprint arXiv:2610.20344,
     2026. doi: 10.48550/arXiv.2610.20344. URL https://arxiv.org/abs/2610.20344.
[93] Z. Ge, Y. Shao, Y. Yang, Y. Cai, J. Zhou, K. Chen, B. Zhang, Q. Chen, and L. He. SkillGym: Internalizing
     human skills into LLMs for real-world problem solving. arXiv preprint arXiv:2609.27717, 2026. doi: 10.48550
     /arXiv.2609.27717. URL https://arxiv.org/abs/2609.27717.
[94] J. Gehring, K. Zheng, J. Copet, V. Mella, T. Cohen, and G. Synnaeve. RLEF: Grounding code LLMs in execution
     feedback with reinforcement learning. In Proceedings of the 42nd International Conference on Machine Learning,
     volume 267, pages 19034–19055, 2025. URL https://proceedings.mlr.press/v267/gehring25a.html.
[95] A. E. Ghareeb, B. Chang, L. Mitchener, A. Yiu, C. J. Szostkiewicz, D. Shved, G. J. Gyimesi, J. M. Laurent,
     S. M. Wright, M. T. Razzak, A. D. White, S. C. Finnemann, M. M. Hinks, and S. G. Rodriques. A multi-agent
     system for automating scientific discovery. Nature, 655:497–505, 2026. doi: 10.1038/s41586-026-10652-y. URL
     https://doi.org/10.1038/s41586-026-10652-y.
[96] R. Ghosh, T. Yao, L. Chen, S. Hasan, T. Chen, D. Bernal, H. Jiao, and H. M. S. Hossain. SAGEval: The frontiers
     of satisfactory agent based NLG evaluation for reference-free open-ended text. arXiv preprint arXiv:2411.16077,
     2024. URL https://arxiv.org/abs/2411.16077.
[97] H. Gisserot-Boukhlef, N. Boizard, E. Malherbe, C. Hudelot, and P. Colombo. BERT-as-a-Judge: A robust
     alternative to lexical methods for efficient reference-based LLM evaluation. arXiv preprint arXiv:2604.09497,
     2026. doi: 10.48550/arXiv.2604.09497. URL https://arxiv.org/abs/2604.09497v2.
[98] V. Goel, R. Dsouza, N. Ega, A. R. Rambatla, R. Friel, S. Shao, and Y. Sheth. Luna-2: Scalable single-token
     evaluation with small language models. arXiv preprint arXiv:2602.18583, 2026. doi: 10.48550/arXiv.2602.18583.
     URL https://arxiv.org/abs/2602.18583v1.
[99] I. J. Good. Speculations concerning the first ultraintelligent machine. In Advances in Computers, volume 6,
     pages 31–88. Academic Press, 1966. doi: 10.1016/S0065-2458(08)60418-0. URL https://doi.org/10.1016/S0
     065-2458(08)60418-0.




                                                        38
[100] J. Gottweis, W.-H. Weng, A. Daryin, T. Tu, P. Sirkovic, A. Myaskovsky, G. Glowaty, F. Weissenberger,
      A. Orlandi, et al. Accelerating scientific discovery with Co-Scientist. Nature, 655:487–496, 2026. doi:
      10.1038/s41586-026-10644-y. URL https://doi.org/10.1038/s41586-026-10644-y.
[101] B. Gou, Z. Huang, Y. Ning, Y. Gu, M. Lin, W. Qi, A. Kopanev, B. Yu, B. J. Gutiérrez, Y. Shu, C. H. Song,
      J. Wu, S. Chen, H. N. Moussa, T. Zhang, J. Xie, Y. Li, T. Xue, Z. Liao, K. Zhang, B. Zheng, Z. Cai, V. Rozgic,
      M. Ziyadi, H. Sun, and Y. Su. Mind2Web 2: Evaluating agentic search with agent-as-a-judge. arXiv preprint
      arXiv:2506.21506, 2025. doi: 10.48550/arXiv.2506.21506. URL https://arxiv.org/abs/2506.21506v2.
[102] Z. Gou, Z. Shao, Y. Gong, Y. Shen, Y. Yang, N. Duan, and W. Chen. CRITIC: Large language models can
      self-correct with tool-interactive critiquing. In International Conference on Learning Representations, 2024. doi:
      10.48550/arXiv.2305.11738. URL https://arxiv.org/abs/2305.11738.
[103] T. Guan, Y. Wang, H. Yang, S. Cao, S. Liu, Y. Hu, J. Li, and M. Zhang. ContinualSkillBench: Can LLM
      agents truly evolve their capabilities? arXiv preprint arXiv:2608.03874, 2026. doi: 10.48550/arXiv.2608.03874.
      URL https://arxiv.org/abs/2608.03874.
[104] X. Guan, L. L. Zhang, Y. Liu, N. Shang, Y. Sun, Y. Zhu, F. Yang, and M. Yang. rStar-Math: Small LLMs can
      master math reasoning with self-evolved deep thinking. In Proceedings of the 42nd International Conference on
      Machine Learning, volume 267 of Proceedings of Machine Learning Research, pages 20640–20661. PMLR, 2025.
      URL https://proceedings.mlr.press/v267/guan25f.html.
[105] X. Guan, X. Hu, S. Huang, Z. Wang, B. Zhang, Z. Li, P. Xie, B. Liu, and J. Cao. EvoRubric: Self-evolving rubric-
      driven RL for open-ended generation. arXiv preprint arXiv:2605.29847, 2026. doi: 10.48550/arXiv.2605.29847.
      URL https://arxiv.org/abs/2605.29847.
[106] C. Gulcehre, T. L. Paine, S. Srinivasan, K. Konyushkova, L. Weerts, A. Sharma, A. Siddhant, A. Ahern,
      M. Wang, C. Gu, W. Macherey, A. Doucet, O. Firat, and N. de Freitas. Reinforced self-training (ReST)
      for language modeling. arXiv preprint arXiv:2308.08998, 2023. doi: 10.48550/arXiv.2308.08998. URL
      https://arxiv.org/abs/2308.08998.
[107] D. Guo, D. Yang, H. Zhang, et al. DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning.
      Nature, 645(8081):633–638, 2025. doi: 10.1038/s41586-025-09422-z. URL https://www.nature.com/articles/
      s41586-025-09422-z.
[108] D. Guo, C. Cao, F. Yuan, Y. Wang, Y. Wang, and D. Wang. Self-authored verification is unreliable in heuristic
      self-improving agents. arXiv preprint arXiv:2607.24300, 2026. doi: 10.48550/arXiv.2607.24300. URL https:
      //arxiv.org/abs/2607.24300.
[109] J. Guo, L. Yang, P. Chen, Q. Xiao, Y. Wang, X. Juan, J. Qiu, K. Shen, and M. Wang. GenEnv: Difficulty-aligned
      co-evolution between LLM agents and environment simulators. In The Fourteenth International Conference on
      Learning Representations, 2026. URL https://openreview.net/forum?id=5vsYRklFJf.
[110] Y. Guo, T. Lee, L. X. Shi, J. Chen, P. Liang, and C. Finn. VLAW: Iterative co-improvement of vision-
      language-action policy and world model. In Proceedings of the 43rd International Conference on Machine
      Learning, volume 306 of Proceedings of Machine Learning Research, pages 37998–38011. PMLR, 2026. URL
      https://proceedings.mlr.press/v306/guo26i.html.
[111] J. Han, W. Buntine, and E. Shareghi. VerifiAgent: a unified verification agent in language model reasoning.
      In Findings of the Association for Computational Linguistics: EMNLP 2025, pages 16410–16431, 2025. doi:
      10.18653/v1/2025.findings-emnlp.891. URL https://aclanthology.org/2025.findings-emnlp.891/.
[112] Z. Hao, T. Wang, H. Dong, Z. Liu, H. Wang, X. Lin, Q. Lin, C. Wang, H. Dong, and J. Chen. Evolve as a team:
      Collaborative self-evolution for LLM-based multi-agent systems, 2026. URL https://arxiv.org/abs/2605.297
      90.
[113] H. He, W. Yao, K. Ma, W. Yu, Y. Dai, H. Zhang, Z. Lan, and D. Yu. WebVoyager: Building an end-to-end web
      agent with large multimodal models. arXiv preprint arXiv:2401.13919, 2024. doi: 10.48550/arXiv.2401.13919.
      URL https://arxiv.org/abs/2401.13919.
[114] H. He, L. Wang, G. Liu, B. Mao, J. Liu, Y. Suo, M. Zhou, Z. Xi, G. Dong, Z. Shao, R. Zheng, J. Zhou, C. Wan,
      T. Gui, Q. Zhang, X. Qiu, and X. Huang. WorkRover: Scaling long-horizon cowork agent training via recursive
      environment evolution, 2026. URL https://arxiv.org/abs/2610.18067.




                                                          39
[115] S. He, R. Wang, Z. Du, H. Bai, Z. Cao, Y. Cheng, and B. Zheng. Learning to evolve: A self-improving framework
      for multi-agent systems via textual parameter graph optimization. In M. Liakata, V. P. Moreira, J. Zhang, and
      D. Jurgens, editors, Findings of the Association for Computational Linguistics: ACL 2026, pages 30719–30732,
      San Diego, California, United States, July 2026. Association for Computational Linguistics. ISBN 979-8-89176-
      395-1. doi: 10.18653/v1/2026.findings-acl.1534. URL https://aclanthology.org/2026.findings-acl.1534/.
[116] Z. He, Y. Wang, C. Zhi, Y. Hu, T.-P. Chen, L. Yin, Z. Chen, T. A. Wu, S. Ouyang, Z. Wang, J. Pei, J. McAuley,
      Y. Choi, and A. Pentland. MemoryArena: Benchmarking agent memory in interdependent multi-session agentic
      tasks. In Proceedings of the 43rd International Conference on Machine Learning, 2026. URL https://arxiv.or
      g/abs/2602.16313.
[117] J. Hong, N. Lee, and J. Thorne. ORPO: Monolithic preference optimization without reference model. In
      Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 11170–11189.
      Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.emnlp- main.626. URL https:
      //aclanthology.org/2024.emnlp-main.626/.
[118] Z. Hong, H. Chen, Z. Yuan, Q. Zhang, L. Zhuang, Q. Liao, F. Huang, Y. Song, and X. Huang. Errorllm:
      Modeling sql errors for text-to-sql refinement, 2026. URL https://arxiv.org/abs/2603.03742.
[119] A. Hosseini, X. Yuan, N. Malkin, A. Courville, A. Sordoni, and R. Agarwal. V-STaR: Training verifiers for
      self-taught reasoners. In Conference on Language Modeling, 2024. URL https://openreview.net/forum?id=st
      mqBSW2dV.
[120] J. Hu, Y. Zhang, Q. Han, D. Jiang, X. Zhang, and H.-Y. Shum. Open-Reasoner-Zero: An open source approach
      to scaling up reinforcement learning on the base model. arXiv preprint arXiv:2503.24290, 2025. doi: 10.48550
      /arXiv.2503.24290. URL https://arxiv.org/abs/2503.24290.
[121] L. Hu, X. Liang, and L. Zhu. From interaction traces to persistent skills: Online evolution for computer-use
      agents. arXiv preprint arXiv:2609.04869, 2026. doi: 10.48550/arXiv.2609.04869. URL https://arxiv.org/ab
      s/2609.04869.
[122] M. Hu, P. Zhao, C. Xu, Q. Sun, J. Lou, Q. Lin, P. Luo, and S. Rajmohan. AgentGen: Enhancing planning
      abilities for large language model based agent via environment and task generation. In Proceedings of the 31st
      ACM SIGKDD Conference on Knowledge Discovery and Data Mining, 2025. URL https://arxiv.org/abs/24
      08.00764.
[123] S. Hu, C. Lu, and J. Clune. Automated design of agentic systems. In International Conference on Learning
      Representations, 2025. doi: 10.48550/arXiv.2408.08435. URL https://openreview.net/pdf?id=t9U3LW7JVX.
[124] Y. Hu, Y. Wang, and J. McAuley. Evaluating memory in LLM agents via incremental multi-turn interactions.
      arXiv preprint arXiv:2507.05257, 2025. doi: 10.48550/arXiv.2507.05257. URL https://arxiv.org/abs/2507.0
      5257.
[125] Y. Hu, Z. Wen, X. Liu, P. Wang, X. Zhang, and W. Wu. SEAL: Synergistic co-evolution of agents and
      learning environments. arXiv preprint arXiv:2605.24426, 2026. doi: 10.48550/arXiv.2605.24426. URL
      https://arxiv.org/abs/2605.24426.
[126] Z. Hu, Z. Shi, M. Zhu, H. Li, T. Sun, P. Ren, S. Verberne, and Z. Ren. OpenReward: Learning to reward
      long-form agentic tasks via reinforcement learning. arXiv preprint arXiv:2510.24636, 2025. doi: 10.48550/arX
      iv.2510.24636. URL https://arxiv.org/abs/2510.24636v3.
[127] C. Huang, Z. Wang, R. Han, J. Yan, Y. Chen, Z. CuiZhu, K. Jiang, P. Xia, H. Yu, Y. Zhuang, Y. Ming,
      J. Pan, B. D. Mishra, J. Huang, B. Gokturk, T. Pfister, and C.-Y. Lee. EnvHarness: Awakening static worlds
      for agent learning. arXiv preprint arXiv:2608.19880, 2026. doi: 10.48550/arXiv.2608.19880. URL https:
      //arxiv.org/abs/2608.19880.
[128] C. Huang, W. Yu, X. Wang, H. Zhang, Z. Li, R. Li, J. Huang, H. Mi, and D. Yu. R-Zero: Self-evolving
      reasoning LLM from zero data. In International Conference on Learning Representations, 2026. URL https:
      //openreview.net/forum?id=96apU6YzSO.
[129] J. Huang, X. Chen, S. Mishra, H. S. Zheng, A. W. Yu, X. Song, and D. Zhou. Large language models cannot
      self-correct reasoning yet. In International Conference on Learning Representations, 2024. URL https://open
      review.net/forum?id=IkmD3fKBPQ.




                                                        40
[130] J. Huang, Y. Chen, R. Liu, K. He, X. He, R. Huang, Z. Zheng, Z. Zhang, and Y. Zhong. EmbodiedCLBench:
      Evaluating continual learning for self-evolving embodied agents. arXiv preprint arXiv:2610.13021, 2026. doi:
      10.48550/arXiv.2610.13021. URL https://arxiv.org/abs/2610.13021.
[131] L. Huang, C. Yang, H. Zhou, H. Song, Z. Chen, R. Le, Y. Song, W. X. Zhao, and T. Zhang. Evo-Bench: Can
      language models improve agent harness? arXiv preprint arXiv:2608.09096, 2026. doi: 10.48550/arXiv.2608.09
      096. URL https://arxiv.org/abs/2608.09096.
[132] Q. Huang, J. Vora, P. Liang, and J. Leskovec. MLAgentBench: Evaluating language agents on machine learning
      experimentation. In Proceedings of the 41st International Conference on Machine Learning, volume 235 of
      Proceedings of Machine Learning Research, pages 20271–20309. PMLR, 2024. URL https://proceedings.mlr.
      press/v235/huang24y.html.
[133] X. Huang, M. Zhang, J. Zhang, Q. Huang, H. Zhang, Y. Dai, Z. Wang, and X. Tang. CollabFlow: Recursive
      self-improvement of agent collaboration. arXiv preprint arXiv:2609.38662, 2026. URL https://arxiv.org/abs/
      2609.38662.
[134] Y. Huang, B. Li, L. Na, Z. Wang, K. Chen, H. Ge, Q. Si, Y. Shen, R. Yang, G. Wang, and H. Guo. GUI agents
      for continual game generation. In Findings of the Association for Computational Linguistics: EMNLP 2026,
      pages 23260–23278. Association for Computational Linguistics, 2026. URL https://aclanthology.org/2026.fi
      ndings-emnlp.1100/.
[135] Y. Huang, Z. Xu, X. Luo, Z. Liu, L. Li, Y. Wang, P. Song, E. G. Ramos, E. Xie, O. Isayev, P. Liang, N. Dziri,
      H. Sun, J. Gao, Y. Liu, M. Sra, X. Zhang, A. Pentland, and Z. Chen. Épi: Towards a persistent, self-improving
      agent for autonomous research. arXiv preprint arXiv:2610.24944, 2026. doi: 10.48550/arXiv.2610.24944. URL
      https://arxiv.org/abs/2610.24944.
[136] A. Iacob, A. Jovanović, W. F. Shen, D. Burkhardt, M. Kurmanji, N. Tastan, L. Sani, N. A. E. Venanzi, J. Nie,
      A. Odonnat, Z. Cao, B. Marino, X. Qiu, R. Antonova, and N. D. Lane. The Red Queen Gödel Machine: Co-
      evolving agents and their evaluators. arXiv preprint arXiv:2606.26294, 2026. doi: 10.48550/arXiv.2606.26294.
      URL https://arxiv.org/abs/2606.26294.
[137] InfraRSI Team, Y. Tian, H. Mei, Y. Yuan, C. Xu, B. Li, G. Dai, K. Han, A. Chen, Y. Wang, and Y. Wang.
      InfraRSI: Harnessing recursive self-improvement for training infrastructure, 2026. URL https://arxiv.org/ab
      s/2611.11558.
[138] N. Jain, J. Singh, M. Shetty, L. Zheng, K. Sen, and I. Stoica. R2E-Gym: Procedural environments and hybrid
      verifiers for scaling open-weights SWE agents. arXiv preprint arXiv:2504.07164, 2025. doi: 10.48550/arXiv.250
      4.07164. URL https://arxiv.org/abs/2504.07164.
[139] K. Jha, M. Kleiman-Weiner, and N. Jaques. From solo to social learning: Characterizing recursive social
      improvement in LLMs, 2026. URL https://arxiv.org/abs/2609.38516.
[140] D. Jiang, X. Ren, and B. Y. Lin. LLM-Blender: Ensembling large language models with pairwise ranking and
      generative fusion. In Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics
      (Volume 1: Long Papers), pages 14165–14178, 2023. doi: 10.18653/v1/2023.acl- long.792. URL https:
      //aclanthology.org/2023.acl-long.792/.
[141] D. Jiang, Y. Li, G. Zhang, W. Huang, B. Y. Lin, and W. Chen. TIGERScore: Towards building explainable
      metric for all text generation tasks. Transactions on Machine Learning Research, 2024. URL https://openre
      view.net/forum?id=EE1CBKC0SZ.
[142] S. Jiang, Y. Wang, and Y. Wang. SelfEvolve: A code evolution framework via large language models. arXiv
      preprint arXiv:2306.02907, 2023. URL https://arxiv.org/abs/2306.02907.
[143] W. Jiang, M. Chu, Y. Tian, Q. Zhang, H. Yang, R. Yang, Y. Liu, T. Lv, and F. Li. HarnessEvolve: Learning
      from reference trajectories for reliable agent self-evolution. arXiv preprint arXiv:2609.00829, 2026. URL https:
      //arxiv.org/abs/2609.00829.
[144] Z. Jiang, D. Schmidt, D. Srikanth, D. Xu, I. Kaplan, D. Jacenko, and Y. Wu. AIDE: AI-Driven exploration
      in the space of code. arXiv preprint arXiv:2502.13138, 2025. doi: 10.48550/arXiv.2502.13138. URL https:
      //arxiv.org/abs/2502.13138.
[145] Z. Jiang, S. Earle, A. Khalifa, and J. Togelius. Agentic PCG: Procedural content generation via tool-using LLMs.
      Available at SSRN 6499021, 2026. doi: 10.2139/ssrn.6499021. URL https://ssrn.com/abstract=6499021.



                                                         41
[146] Z. Jiang, R. Wang, Y. Hu, Y. Wang, Y. Jia, and N. Z. Gong. Self-evolving coding rules for AI coding agents. arXiv
      preprint arXiv:2610.00650, 2026. doi: 10.48550/arXiv.2610.00650. URL https://arxiv.org/abs/2610.00650.
[147] Z. Jiang, S. Zhou, Y. Jiang, Z. Huang, M. Wei, Y. Chen, T. Zhou, Z. Guo, H. Lin, Q. Zhang, Y. Wang, H. Li,
      C. Yu, and D. Zhao. WoVR: World models as reliable simulators for post-training VLA policies with RL. arXiv
      preprint arXiv:2602.13977, 2026. URL https://arxiv.org/abs/2602.13977.
[148] C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press, and K. Narasimhan. SWE-bench: Can language
      models resolve real-world GitHub issues? arXiv preprint arXiv:2310.06770, 2023. doi: 10.48550/arXiv.2310.06
      770. URL https://arxiv.org/abs/2310.06770.
[149] B. Jin, H. Zeng, Z. Yue, J. Yoon, S. Ö. Arık, D. Wang, H. Zamani, and J. Han. Search-R1: Training LLMs
      to reason and leverage search engines with reinforcement learning. In Conference on Language Modeling, 2025.
      URL https://openreview.net/forum?id=Rwhi91ideu.
[150] J. Jung, F. Brahman, and Y. Choi. Trust or escalate: LLM judges with provable guarantees for human agreement.
      arXiv preprint arXiv:2407.18370, 2024. doi: 10.48550/arXiv.2407.18370. URL https://arxiv.org/abs/2407.1
      8370v1.
[151] Y. Jung, S. Salekin, H. Tran, J. Movellan, Z. Huang, and M. Bilkhu. SCLATE: a substrate for continual-learning
      agent training and evaluation. arXiv preprint arXiv:2609.32391, 2026. doi: 10.48550/arXiv.2609.32391. URL
      https://arxiv.org/abs/2609.32391.
[152] R. Kamoi, Y. Zhang, N. Zhang, J. Han, and R. Zhang. When can LLMs actually correct their own mistakes?
      a critical survey of self-correction of LLMs. Transactions of the Association for Computational Linguistics, 12:
      1417–1440, 2024. doi: 10.1162/tacl_a_00713. URL https://aclanthology.org/2024.tacl-1.78/.
[153] H. Kang, X. Ye, Y. Liu, S. H. Mantri, L. Mao, J. Fleming, D. Regmi, and L. Qin. SimWorld Studio: Automatic en-
      vironment generation with evolving coding agent for embodied agent learning. arXiv preprint arXiv:2605.09423,
      2026. URL https://arxiv.org/abs/2605.09423.
[154] Z. Kang, T. Luo, L. Wei, G. Dong, S. Liu, Y. He, S. Wang, S. Li, R. Zhang, Z. Tian, R. Xuan, and Z. Hu.
      DRILL: Training world models to improve policies, not predict pixels. arXiv preprint arXiv:2610.30814, 2026.
      URL https://arxiv.org/abs/2610.30814.
[155] A. Karpathy. autoresearch. Official source repository, 2026. URL https://github.com/karpathy/autoresearch.
      Accessed: 2026-10-20.
[156] S. Karten, R. D. Appapogu, and C. Jin. Automatic generation of high-performance RL environments. arXiv
      preprint arXiv:2603.12145, 2026. URL https://arxiv.org/abs/2603.12145.
[157] S. Karten, J. Zhang, T. Upaa, Jr., R. Feng, W. Li, C. Shi, C. Jin, and K. Vodrahalli. Continual harness: Online
      adaptation for self-improving foundation agents. arXiv preprint arXiv:2605.09998, 2026. doi: 10.48550/arXiv
      .2605.09998. URL https://arxiv.org/abs/2605.09998.
[158] P. Ke, B. Wen, Z. Feng, X. Liu, X. Lei, J. Cheng, S. Wang, A. Zeng, Y. Dong, H. Wang, J. Tang, and
      M. Huang. CritiqueLLM: Towards an informative critique generation model for evaluation of large language
      model generation. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics
      (Volume 1: Long Papers), pages 13034–13054. Association for Computational Linguistics, 2024. doi: 10.18653
      /v1/2024.acl-long.704. URL https://aclanthology.org/2024.acl-long.704/.
[159] Z. Ke, V. Patil, H. Shi, Y. Li, Y. Liu, S. Shekkizhar, A. Koul, J. Wang, X. P. Nguyen, S. Yavuz, M. Bansal,
      and S. Joty. EvoHarnessBench: Can your agents keep pace with an evolving harness?            arXiv preprint
      arXiv:2609.04280, 2026. doi: 10.48550/arXiv.2609.04280. URL https://arxiv.org/abs/2609.04280.
[160] Z. Khan, E. Stengel-Eskin, J. Cho, and M. Bansal. Dataenvgym: Data generation agents in teacher environments
      with student feedback, 2025. URL https://arxiv.org/abs/2410.06215.
[161] G. Kim, P. Baldi, and S. McAleer. Language models can solve computer tasks. In Advances in Neural Information
      Processing Systems, volume 36, pages 39648–39677. Curran Associates, Inc., 2023. doi: 10.52202/075280-1723.
      URL https://proceedings.neurips.cc/paper_files/paper/2023/file/7cc1005ec73cfbaac9fa21192b622507-P
      aper-Conference.pdf.
[162] M. J. Kim, K. Pertsch, S. Karamcheti, T. Xiao, A. Balakrishna, S. Nair, R. Rafailov, E. Foster, G. Lam,
      P. Sanketi, Q. Vuong, T. Kollar, B. Burchfiel, R. Tedrake, D. Sadigh, S. Levine, P. Liang, and C. Finn. OpenVLA:



                                                          42
     An open-source vision-language-action model. arXiv preprint arXiv:2406.09246, 2024. doi: 10.48550/arXiv.240
     6.09246. URL https://arxiv.org/abs/2406.09246.
[163] S. Kim, J. Shin, Y. Cho, J. Jang, S. Longpre, H. Lee, S. Yun, S. Shin, S. Kim, J. Thorne, and M. Seo.
      Prometheus: Inducing fine-grained evaluation capability in language models. In International Conference on
      Learning Representations, 2024. doi: 10.48550/arXiv.2310.08491. URL https://arxiv.org/abs/2310.08491v2.
[164] S. Kim, J. Suk, S. Longpre, B. Y. Lin, J. Shin, S. Welleck, G. Neubig, M. Lee, K. Lee, and M. Seo. Prometheus
      2: An open source language model specialized in evaluating other language models. In Proceedings of the 2024
      Conference on Empirical Methods in Natural Language Processing, pages 4334–4353, 2024. doi: 10.18653/v1/20
      24.emnlp-main.248. URL https://aclanthology.org/2024.emnlp-main.248/.
[165] A. Kumar, V. Zhuang, R. Agarwal, Y. Su, J. D. Co-Reyes, A. Singh, K. Baumli, S. Iqbal, C. Bishop, R. Roelofs,
      L. M. Zhang, K. McKinney, D. Shrivastava, C. Paduraru, G. Tucker, D. Precup, F. Behbahani, and A. Faust.
      Training language models to self-correct via reinforcement learning. In International Conference on Learning
      Representations, 2025. doi: 10.48550/arXiv.2409.12917. URL https://arxiv.org/abs/2409.12917.
[166] N. Lambert, J. Morrison, V. Pyatkin, S. Huang, H. Ivison, F. Brahman, L. J. V. Miranda, A. Liu, N. Dziri, S. Lyu,
      Y. Gu, S. Malik, V. Graf, J. D. Hwang, J. Yang, R. L. Bras, O. Tafjord, C. Wilhelm, L. Soldaini, N. A. Smith,
      Y. Wang, P. Dasigi, and H. Hajishirzi. Tulu 3: Pushing frontiers in open language model post-training. arXiv
      preprint arXiv:2411.15124, 2024. doi: 10.48550/arXiv.2411.15124. URL https://arxiv.org/abs/2411.15124v5.
[167] N. Lambert et al. RewardBench: Evaluating reward models for language modeling. In Findings of the Association
      for Computational Linguistics: NAACL 2025, pages 1755–1797, 2025. doi: 10.18653/v1/2025.findings-naacl.96.
      URL https://aclanthology.org/2025.findings-naacl.96/.
[168] R. T. Lange, L. Grillotti, Y. Yamada, R. Charakorn, and D. Ha. The Agentic Scientist: Orchestrating coding
      agents for automated scientific (co-)discovery. arXiv preprint arXiv:2610.18933, 2026. doi: 10.48550/arXiv.261
      0.18933. URL https://arxiv.org/abs/2610.18933.
[169] R. T. Lange, Y. Imajuku, and E. Cetin. ShinkaEvolve: Towards open-ended and sample-efficient program
      evolution. In International Conference on Learning Representations, 2026. doi: 10.48550/arXiv.2509.19349.
      URL https://arxiv.org/abs/2509.19349.
[170] H. Le, Y. Wang, A. D. Gotmare, S. Savarese, and S. C. H. Hoi. CodeRL: Mastering code generation through
      pretrained models and deep reinforcement learning. In Advances in Neural Information Processing Systems,
      volume 35, pages 21314–21328. Curran Associates, Inc., 2022. doi: 10.52202/068431-1549. URL https://procee
      dings.neurips.cc/paper_files/paper/2022/file/8636419dea1aa9fbd25fc4248e702da4-Paper-Conference.pdf.
[171] H. Lee, S. Phatale, H. Mansoor, T. Mesnard, J. Ferret, K. R. Lu, C. Bishop, E. Hall, V. Carbune, A. Rastogi,
      and S. Prakash. RLAIF vs. RLHF: Scaling reinforcement learning from human feedback with AI feedback. In
      Proceedings of the 41st International Conference on Machine Learning, volume 235, pages 26874–26901, 2024.
      URL https://proceedings.mlr.press/v235/lee24t.html.
[172] H. Lee, J. Xu, J. Seely, D. Lee, S. Sojoudi, M. Zaharia, and Y. Tang. Recursive self-improvement through
      multi-agent self-supervision. arXiv preprint arXiv:2610.12176, 2026. URL https://arxiv.org/abs/2610.12176.
[173] H. Lee, J. Xu, J. Seely, D. Lee, M. Zaharia, and Y. Tang. Recursive harness self-improvement. arXiv preprint
      arXiv:2607.15524, 2026. URL https://arxiv.org/abs/2607.15524.
[174] K. Lee, L. M. Smith, and P. Abbeel. PEBBLE: Feedback-efficient interactive reinforcement learning via relabel-
      ing experience and unsupervised pre-training. In Proceedings of the 38th International Conference on Machine
      Learning, volume 139, pages 6152–6163, 2021. URL https://proceedings.mlr.press/v139/lee21i.html.
[175] Y. Lee, R. Nair, Q. Zhang, K. Lee, O. Khattab, and C. Finn. Meta-Harness: End-to-end optimization of
      model harnesses. arXiv preprint arXiv:2603.28052, 2026. doi: 10.48550/arXiv.2603.28052. URL https:
      //arxiv.org/abs/2603.28052.
[176] S. Lei, X. Wang, and C. Yuan. Cooperative multi-agent reinforcement learning with conversation knowledge
      for dialogue management. Applied Sciences, 10(8):2740, 2020. doi: 10.3390/app10082740. URL https:
      //doi.org/10.3390/app10082740.
[177] Y. Lei, Z. Wan, J. Zhang, S. Alam, Z. Zhong, P. Huang, X. Wang, J. Zhang, D. Zhou, Y. Hsieh, Z. Dou, H. Shen,
      Y. Xu, D. Dimitriadis, T. Zhang, and M. Zhang. SkillEvolBench: Benchmarking the evolution from episodic




                                                          43
      experience to procedural skills. arXiv preprint arXiv:2605.24117, 2026. doi: 10.48550/arXiv.2605.24117. URL
      https://arxiv.org/abs/2605.24117.
[178] E. Levi and I. Kadar. IntellAgent: A multi-agent framework for evaluating conversational AI systems. arXiv
      preprint arXiv:2501.11067, 2025. doi: 10.48550/arXiv.2501.11067. URL https://arxiv.org/abs/2501.11067v1.
[179] G. Li, Y. Xie, Y. Liu, Z. Dong, X. Pan, T. Zheng, J. Choi, M. J. Morais, B. Jha, S. Mishra, B. Zhou, C. Luo,
      M. X. Cheng, and D. Song. The world won’t stay still: Programmable evolution for agent benchmarks. arXiv
      preprint arXiv:2603.05910, 2026. URL https://arxiv.org/abs/2603.05910.
[180] H. Li, Q. Dong, J. Chen, H. Su, Y. Zhou, Q. Ai, Z. Ye, and Y. Liu. LLMs-as-Judges: A comprehensive survey
      on LLM-based evaluation methods. arXiv preprint arXiv:2412.05579, 2024. doi: 10.48550/arXiv.2412.05579.
      URL https://arxiv.org/abs/2412.05579v2.
[181] H. Li, Q. Chen, C. Zhang, Q. Qiu, F. Meng, M. Hu, L. Qin, and M. Zhang. Towards AI that improves itself: A
      survey of recursive self-improvement. Author-hosted manuscript, 2026. URL https://lee1003-lee.github.io
      /Awesome-RSI-Research/.
[182] J. Li, S. Sun, W. Yuan, R.-Z. Fan, H. Zhao, and P. Liu. Generative judge for evaluating alignment. arXiv
      preprint arXiv:2310.05470, 2023. URL https://arxiv.org/abs/2310.05470.
[183] L. Li, Y. Chai, S. Wang, Y. Sun, H. Tian, N. Zhang, and H. Wu. Tool-augmented reward modeling. In
      International Conference on Learning Representations, 2024. doi: 10.48550/arXiv.2310.01045. URL https:
      //arxiv.org/abs/2310.01045v2.
[184] S. Li, H. Gu, Z. Gong, Z. Wang, G. Zhou, Z. Wang, Y. Zhu, T. Jiang, J. Li, Q. Wu, W. Zhang, Y. Qiao, W. Zhang,
      and Y. Wang. Data-centric recursive self-improvement for navigation via policy-synchronized language-action
      dual bootstrapping. arXiv preprint arXiv:2610.15782, 2026. URL https://arxiv.org/abs/2610.15782.
[185] W. Li, A. Chen, X. Wang, Y. Zhang, Q. Dong, J. Xu, H. Hou, W. Zhao, C. Lang, J. Gao, Y. Guo, H. Guo, Y. Xiao,
      and D. Yang. EvoRS: On-policy self-evolution of reward systems for open-ended reinforcement learning. arXiv
      preprint arXiv:2609.12459, 2026. doi: 10.48550/arXiv.2609.12459. URL https://arxiv.org/abs/2609.12459v1.
[186] W. Li, Y. Chi, Y. Zheng, C. Liu, X. Wang, M. Gao, Z. Jiang, D. Hong, C. Xiao, K. Yang, and Q. Na.
      EmbodiedEvo: Self-evolving coding agent for physical intelligence. arXiv preprint arXiv:2610.18867, 2026. doi:
      10.48550/arXiv.2610.18867. URL https://arxiv.org/abs/2610.18867.
[187] X. Li, M. Li, K. Bao, Y. Ma, W. Wang, D. Liu, and F. Feng. SkillGraph: Skill-augmented reinforcement learning
      for agents via evolving skill graphs. arXiv preprint arXiv:2605.12039, 2026. doi: 10.48550/arXiv.2605.12039.
      URL https://arxiv.org/abs/2605.12039.
[188] X. Li, Y. Liu, W. Chen, B. You, Z. Di, Y. He, S. Zheng, K. W. Choe, J. Sun, S. Wang, C. Tao, B. Li, X. Zhao,
      H. Geng, X. Wu, J. Zhou, X. Chen, H. Xing, Y. Li, Q. Zeng, D. Wang, Y. Wang, R. B. Chaim, P. Jiang, H. Shen,
      L. Kong, X. Liu, R. Wang, X. Liu, J. Li, X. Lan, Y. Lin, W. Ye, J. He, S. Li, Y. Zhang, Y. Gao, Y. Li, Z. Ma,
      L. Jing, T. Wang, K. Li, Y. Xue, H. Lyu, Y. He, Y. Tian, S. Wu, B. Wang, Y. Gao, B. Chen, L. Liu, S. Cheng,
      J. Bao, S. Tong, S. Xu, T. Y. Zhuo, T. Ye, Q. Qi, M. Li, L. Liao, Z. Tan, C. Shi, X. Tang, S. Tankasala, B. Yuan,
      Y. Qian, J. Tu, C. Wang, Y. Sun, W. Wang, A. Taylor, Z. Yang, C. Guan, Z. Dong, X. Zhang, S. Dillmann,
      H. Lee, and D. Song. SkillsBench: Benchmarking how well agent skills work across diverse tasks. arXiv preprint
      arXiv:2602.12670, 2026. doi: 10.48550/arXiv.2602.12670. URL https://arxiv.org/abs/2602.12670.
[189] Y. Li, D. Choi, J. Chung, N. Kushman, J. Schrittwieser, R. Leblond, T. Eccles, J. Keeling, F. Gimeno, A. D.
      Lago, T. Hubert, P. Choy, C. de Masson d’Autume, I. Babuschkin, X. Chen, P.-S. Huang, J. Welbl, S. Gowal,
      A. Cherepanov, J. Molloy, D. J. Mankowitz, E. S. Robson, P. Kohli, N. de Freitas, K. Kavukcuoglu, and
      O. Vinyals. Competition-level code generation with AlphaCode. arXiv preprint arXiv:2203.07814, 2022. doi:
      10.48550/arXiv.2203.07814. URL https://arxiv.org/abs/2203.07814v1.
[190] Y. Li, S. Zhang, R. Wu, X. Huang, Y. Chen, W. Xu, G. Qi, and D. Min. MATEval: A multi-agent discussion
      framework for advancing open-ended text evaluation. In Database Systems for Advanced Applications, pages
      415–426. Springer, 2024. URL https://arxiv.org/abs/2403.19305.
[191] Y. Li, Y. Miao, R. Krishnan, and R. Padman. JEV-as-a-Judge: Accept when confident, escalate when unsure.
      arXiv preprint arXiv:2609.26550, 2026. doi: 10.48550/arXiv.2609.26550. URL https://arxiv.org/abs/2609.2
      6550v5.




                                                          44
[192] Z. Li, S. Xu, K. Mei, W. Hua, B. Rama, O. Raheja, H. Wang, H. Zhu, and Y. Zhang. AutoFlow: Automated
      workflow generation for large language model agents. arXiv preprint arXiv:2407.12821, 2024. doi: 10.48550/a
      rXiv.2407.12821. URL https://arxiv.org/abs/2407.12821.
[193] Z. Li, L. Jiang, Y. Hu, X. Zeng, Y. Li, X. Zhang, G. Chen, Z. Pan, X. Li, and Y. Liu. No more stale feedback:
      Co-evolving critics for open-world agent learning. In Proceedings of the 64th Annual Meeting of the Association
      for Computational Linguistics (Volume 1: Long Papers), pages 12643–12660, 2026. doi: 10.18653/v1/2026.acl
      -long.576. URL https://aclanthology.org/2026.acl-long.576/.
[194] Z. Li, A. Tian, Y. Feng, W. Chai, X. Han, C. Li, S. Liang, Y. Li, and C. Zhao. OpenRSI × SGLang-Omni:
      Scaling RSI for AI infra. OpenRSI Index Blog, Nov. 2026. URL https://index.openrsi.foundation/blog/20
      26/openrsi-sglang-omni/. Published November 9, 2026.
[195] Z. Li, H. Zhang, Z. Ren, T. Huang, R. Lin, H. Wang, Z. Gao, Y. Guo, F. Karray, T. Liu, C. Russell, and
      M. Gong. SEES: A self-evolving embodied system via failure-guided VLA policy adaptation. arXiv preprint
      arXiv:2609.32698, 2026. doi: 10.48550/arXiv.2609.32698. URL https://arxiv.org/abs/2609.32698.
[196] J. Liang, W. Huang, F. Xia, P. Xu, K. Hausman, B. Ichter, P. Florence, and A. Zeng. Code as policies: Language
      model programs for embodied control. arXiv preprint arXiv:2209.07753, 2022. doi: 10.48550/arXiv.2209.07753.
      URL https://arxiv.org/abs/2209.07753.
[197] K. Liang, J. Kruk, S. Qian, X. Yang, S. Bi, Y. Yao, S. Nie, M. Zhang, L. Liu, J. F. Fisac, S. Zhou, and
      S. Hosseini. Learning personalized agents from human feedback. arXiv preprint arXiv:2602.16173, 2026. doi:
      10.48550/arXiv.2602.16173. URL https://arxiv.org/abs/2602.16173.
[198] H. Lightman, V. Kosaraju, Y. Burda, H. Edwards, B. Baker, T. Lee, J. Leike, J. Schulman, I. Sutskever, and
      K. Cobbe. Let’s verify step by step. In International Conference on Learning Representations, 2024. URL
      https://proceedings.iclr.cc/paper_files/paper/2024/hash/aca97732e30bcf1303bc22ac3924fd16-Abstract-C
      onference.html.
[199] H. Lin, Y. Deng, Y. Gu, W. Zhang, J. Ma, S.-K. Ng, and T.-S. Chua. FACT-AUDIT: An adaptive multi-agent
      framework for dynamic fact-checking evaluation of large language models. arXiv preprint arXiv:2502.17924,
      2025. doi: 10.48550/arXiv.2502.17924. URL https://arxiv.org/abs/2502.17924v2.
[200] H. Lin, C. Liu, X. Bai, X. Jin, Y. Li, N. Zheng, and X. Cao. Beyond endpoint performance: Process-level
      evaluation of self-evolving agents. arXiv preprint arXiv:2609.24663, 2026. doi: 10.48550/arXiv.2609.24663.
      URL https://arxiv.org/abs/2609.24663.
[201] H. Lin, Q. Yang, and C. Qin. Skill-MAS: Evolving meta-skill for automatic multi-agent systems. In H.-Y.
      Lee, S. Dev, J. Li, and D. Elliott, editors, Findings of the Association for Computational Linguistics: EMNLP
      2026, pages 33685–33718, Budapest, Hungary, Oct. 2026. Association for Computational Linguistics. ISBN
      979-8-89176-462-0. doi: 10.18653/2026.findings-emnlp.1582. URL https://aclanthology.org/2026.findings
      -emnlp.1582/.
[202] J. Lin et al. Agentic harness engineering: Observability-driven automatic evolution of coding-agent harnesses.
      arXiv preprint arXiv:2604.25850, 2026. doi: 10.48550/arXiv.2604.25850. URL https://arxiv.org/abs/2604.2
      5850.
[203] M. Lin, J. Wu, Z. Wang, Z. Shi, Y. Sang, B. He, Z. Liu, T. Wei, Z. Wu, Z. Zhang, D. Wang, X. Zhang,
      B. Dumoulin, C. Xie, Y. Zhou, S. Wang, and H. Lu. Harness updating is not harness benefit: Disentangling
      evolution capabilities in self-evolving LLM agents. arXiv preprint arXiv:2605.30621, 2026. doi: 10.48550/arX
      iv.2605.30621. URL https://arxiv.org/abs/2605.30621.
[204] X. Lin, Z. Wang, Z. Chen, J. Ma, Z. Wei, B. Liu, B. Zhan, Q. Zhang, and J. Su. Just-in-time skill retrieval via
      long-horizon state tracking, 2026. URL https://arxiv.org/abs/2611.01701.
[205] B. Liu, C. Jin, S. Kim, W. Yuan, W. Zhao, I. Kulikov, X. Li, S. Sukhbaatar, J. Lanchantin, and J. Weston.
      SPICE: Self-play in corpus environments improves reasoning. arXiv preprint arXiv:2510.24684, 2025. URL
      https://arxiv.org/abs/2510.24684.
[206] B. Liu, S. Yu, Y. Jiang, A. Qu, A. Zhao, Z. Liu, J. Kim, Z. Zhou, S. Kim, T. Ren, M. Liu, H. Yu, Z. Chen,
      W. Shi, P. P. Liang, L. Zettlemoyer, Y. Choi, and N. Jaques. SPADE: Self-play in adaptive synthetic executable
      environments. arXiv preprint arXiv:2608.19197, 2026. doi: 10.48550/arXiv.2608.19197. URL https://arxiv.
      org/abs/2608.19197.



                                                         45
[207] C. Liu, Y. Liu, S. Yan, V. Tresp, and Y. Ma. Mendel Gödel Machine: Recursive self-improving coding agents
      via comparative evolution. arXiv preprint arXiv:2608.07645, 2026. doi: 10.48550/arXiv.2608.07645. URL
      https://arxiv.org/abs/2608.07645.
[208] C. Y. Liu, L. Zeng, Y. Xiao, J. He, J. Liu, C. Wang, R. Yan, W. Shen, F. Zhang, J. Xu, Y. Liu, and Y. Zhou.
      Skywork-Reward-V2: Scaling preference data curation via Human-AI synergy. In International Conference on
      Learning Representations, 2026. doi: 10.48550/arXiv.2507.01352. URL https://arxiv.org/abs/2507.01352v3.
[209] H. Liu, T. Ye, S. Gao, Q. Cao, Y. Li, M. Zhuge, D. Wang, R. Zhang, P. Luo, J. Bian, L. Zhu, L. Zhu,
      E. Xie, and S. Han. SoL-Pi: Recursively scaling auto-research loops for efficient agent harness. arXiv preprint
      arXiv:2609.20519, 2026. URL https://arxiv.org/abs/2609.20519.
[210] J. Liu, Y. Zhu, K. Xiao, Q. Fu, X. Han, W. Yang, and D. Ye. RLTF: Reinforcement learning from unit test
      feedback. Transactions on Machine Learning Research, 2023. URL https://openreview.net/forum?id=hjYmsV
      6nXZ.
[211] J. Liu, X. Ye, P. Xia, Z. Zheng, C. Xie, M. Ding, and H. Yao. EvolveMem: Self-evolving memory architecture
      via AutoResearch for LLM agents. arXiv preprint arXiv:2605.13941, 2026. doi: 10.48550/arXiv.2605.13941.
      URL https://arxiv.org/abs/2605.13941.
[212] M. Liu, C. Jia, H. Chang, M. He, S. Shan, and X. Chen. JANUS: Enhancing long-horizon autonomous research
      with co-evolving world models. arXiv preprint arXiv:2610.13194, 2026. URL https://arxiv.org/abs/2610.131
      94.
[213] R. Liu, J. Shi, B. Wang, H. Zhao, H. Xu, Y. Sun, J. Liang, T. He, D. Wu, Q. Gu, S. Wang, M. Liu, and B. Qin.
      EvolvingBrain: An adaptive skill system for multi-modal agents self-evolution in open worlds. arXiv preprint
      arXiv:2610.20786, 2026. doi: 10.48550/arXiv.2610.20786. URL https://arxiv.org/abs/2610.20786.
[214] S. Liu, S. Agarwal, M. Maheswaran, M. Cemri, Z. Li, Q. Mang, A. Naren, E. Boneh, A. Cheng, M. Z. Pan,
      A. Du, K. Keutzer, A. Cheung, A. G. Dimakis, K. Sen, M. Zaharia, and I. Stoica. EvoX: Meta-evolution
      for automated discovery. arXiv preprint arXiv:2602.23413, 2026. doi: 10.48550/arXiv.2602.23413. URL
      https://arxiv.org/abs/2602.23413.
[215] S. Liu, Y. Yin, J. Yan, Y. Tang, Q. Zhang, B. Li, X. Chen, J. Wang, X. Cai, and J. Su. Bapo: Boundary-aware
      policy optimization for reliable agentic search, 2026. URL https://arxiv.org/abs/2601.11037.
[216] T. Liu, D. Belli, B. Major, A. Behboodi, and T. Orekondy. Explorer-Zero: Improving self-play for long-
      horizon tasks with decomposable verifiable rewards. arXiv preprint arXiv:2610.19868, 2026. URL https:
      //arxiv.org/abs/2610.19868.
[217] X. Liu, H. Yu, H. Zhang, Y. Xu, X. Lei, H. Lai, Y. Gu, H. Ding, K. Men, K. Yang, S. Zhang, X. Deng, A. Zeng,
      Z. Du, C. Zhang, S. Shen, T. Zhang, Y. Su, H. Sun, M. Huang, Y. Dong, and J. Tang. AgentBench: Evaluating
      LLMs as agents. In International Conference on Learning Representations, 2024. URL https://proceedings.
      iclr.cc/paper_files/paper/2024/hash/e9df36b21ff4ee211a8b71ee8b7e9f57-Abstract-Conference.html.
[218] X. Liu, Z. Bai, H. Ci, K. Y. Ma, and M. Z. Shou. World-VLA-Loop: Closed-loop learning of video world
      model and VLA policy. arXiv preprint arXiv:2602.06508, 2026. doi: 10.48550/arXiv.2602.06508. URL
      https://arxiv.org/abs/2602.06508.
[219] X. Liu, X. Luo, L. Li, G. Huang, J. Liu, and H. Qiao. SkillForge: Forging domain-specific, self-evolving agent
      skills in cloud technical support. In ACM SIGIR 2026 Industry Track. Association for Computing Machinery,
      2026. doi: 10.1145/3805712.3808466. URL https://arxiv.org/abs/2604.08618.
[220] Y. Liu, D. Iter, Y. Xu, S. Wang, R. Xu, and C. Zhu. G-Eval: NLG evaluation using GPT-4 with better human
      alignment. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages
      2511–2522, 2023. doi: 10.18653/v1/2023.emnlp-main.153. URL https://aclanthology.org/2023.emnlp-main.
      153/.
[221] Y. Liu, H. Li, Y. Zhang, J. Guo, H. Luo, W. Hu, H. Jing, K. Chung, J. Chen, C. Fan, Q. Zong, L. Xie, and Y. Song.
      SkillScriptBench: Benchmarking self-evolution of executable agent skill packages beyond Markdown. arXiv
      preprint arXiv:2610.04008, 2026. doi: 10.48550/arXiv.2610.04008. URL https://arxiv.org/abs/2610.04008.
[222] Y. Liu, J. Wang, H. Wang, and W. Li. CoMAP: Co-evolving world models and agent policies for LLM agents.
      arXiv preprint arXiv:2606.02372, 2026. doi: 10.48550/arXiv.2606.02372. URL https://arxiv.org/abs/2606.0
      2372.



                                                          46
[223] Z. Liu, X. Guo, X. Wei, H. Hao, and L. Yang. Escher-Loop: Mutual evolution by closed-loop self-referential
      optimization. arXiv preprint arXiv:2604.23472, 2026. doi: 10.48550/arXiv.2604.23472. URL https://arxiv.or
      g/abs/2604.23472.
[224] Z. Liu, Z. Shi, Y. Sang, B. He, M. Lin, T. Wei, D. Wang, B. Dumoulin, W. Jin, and H. Lu. Adaptive auto-
      harness: Sustained self-improvement for agentic system deployment on open-ended task streams. arXiv preprint
      arXiv:2606.01770, 2026. doi: 10.48550/arXiv.2606.01770. URL https://arxiv.org/abs/2606.01770.
[225] C. Lu, C. Lu, R. T. Lange, J. Foerster, J. Clune, and D. Ha. The AI Scientist: Towards fully automated
      open-ended scientific discovery. arXiv preprint arXiv:2408.06292, 2024. doi: 10.48550/arXiv.2408.06292. URL
      https://arxiv.org/abs/2408.06292.
[226] X. Lu, T. Wang, P. Wang, Z. Wen, Z. Zhang, J. Zhou, B. Cao, Y. Lu, H. Lin, X. Han, and L. Sun. The meta-agent
      challenge: Are current agents capable of autonomous agent development? arXiv preprint arXiv:2606.04455,
      2026. doi: 10.48550/arXiv.2606.04455. URL https://arxiv.org/abs/2606.04455.
[227] X. H. Lù, Z. Kasner, and S. Reddy. WebLINX: Real-world website navigation with multi-turn dialogue. arXiv
      preprint arXiv:2402.05930, 2024. doi: 10.48550/arXiv.2402.05930. URL https://arxiv.org/abs/2402.05930.
[228] Z. Lu, Y. Zuo, Y. Nie, X. He, W. Fan, L. Qi, and S. Jin. ContractSkill: Repairable contract-based skills
      for multimodal web agents. arXiv preprint arXiv:2603.20340, 2026. doi: 10.48550/arXiv.2603.20340. URL
      https://arxiv.org/abs/2603.20340.
[229] J. Luo, Y. Huang, J. Meng, F. Lei, S. He, X. Liu, S. Jiang, B. Dong, J. Zhao, and K. Liu. GATE: Graph-based
      adaptive tool evolution across diverse tasks. In Proceedings of the 64th Annual Meeting of the Association for
      Computational Linguistics (Volume 1: Long Papers), pages 1934–1961. Association for Computational Linguis-
      tics, 2026. doi: 10.18653/v1/2026.acl-long.87. URL https://aclanthology.org/2026.acl-long.87/.
[230] X. Luo, Y. Zhang, Z. He, Z. Wang, S. Zhao, D. Li, L. K. Qiu, and Y. Yang. Agent lightning: Train ANY AI
      agents with reinforcement learning. arXiv preprint arXiv:2508.03680, 2025. doi: 10.48550/arXiv.2508.03680.
      URL https://arxiv.org/abs/2508.03680.
[231] S.-L. Lv, W. Wu, R. Zhu, Z.-J. Cheng, and L.-Z. Guo. Can agents generalize to the open world? unveiling the
      fragility of static training in tool use. arXiv preprint arXiv:2607.01084, 2026. URL https://arxiv.org/abs/26
      07.01084.
[232] Y. Ma, Z. Wang, Y. Li, Z. Li, X. Guo, W. Sun, C. Zhang, and Y. Ye. ProPlay: Procedural world models for
      self-evolving LLM agents. arXiv preprint arXiv:2606.12780, 2026. URL https://arxiv.org/abs/2606.12780.
[233] Z. Ma, S. Yang, Y. Ji, X. Wang, Y. Wang, Y. Hu, T. Huang, and X. Chu. SkillClaw: Let skills evolve
      collectively with agentic evolver. arXiv preprint arXiv:2604.08377, 2026. doi: 10.48550/arXiv.2604.08377. URL
      https://arxiv.org/abs/2604.08377.
[234] Z. Ma, J. Zhang, X. Zhang, J. Yang, Z. Zhang, J. Zhang, Y. Jing, L. Zhang, H. Zheng, W. Zhao, J. Lin,
      and B. Hui. Scaling agentic verifier for competitive coding. arXiv preprint arXiv:2602.04254, 2026. doi:
      10.48550/arXiv.2602.04254. URL https://arxiv.org/abs/2602.04254v1.
[235] A. Madaan, N. Tandon, P. Gupta, S. Hallinan, L. Gao, S. Wiegreffe, U. Alon, N. Dziri, S. Prabhumoye, Y. Yang,
      S. Gupta, B. P. Majumder, K. Hermann, S. Welleck, A. Yazdanbakhsh, and P. Clark. Self-Refine: Iterative
      refinement with self-feedback. In Advances in Neural Information Processing Systems, volume 36, 2023. doi:
      10.52202/075280-2019. URL https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb
      1b55a505a9e9f6c0ff3-Abstract-Conference.html.
[236] A. Maharana, D.-H. Lee, S. Tulyakov, M. Bansal, F. Barbieri, and Y. Fang. Evaluating very long-term conver-
      sational memory of LLM agents. arXiv preprint arXiv:2402.17753, 2024. doi: 10.48550/arXiv.2402.17753. URL
      https://arxiv.org/abs/2402.17753.
[237] S. Mai, Y. Zhai, Z. Chen, C. Chen, A. Zou, S. Tao, Z. Liu, and B. Ding. CuES: A curiosity-driven and
      environment-grounded synthesis framework for agentic RL. arXiv preprint arXiv:2512.01311, 2025. URL https:
      //arxiv.org/abs/2512.01311.
[238] N. McAleese, R. M. Pokorny, J. F. C. Uribe, E. Nitishinskaya, M. Trebacz, and J. Leike. LLM critics help
      catch LLM bugs. arXiv preprint arXiv:2407.00215, 2024. doi: 10.48550/arXiv.2407.00215. URL https:
      //arxiv.org/abs/2407.00215v1.




                                                        47
[239] F. Meng, L. Du, Q. Chen, Z. Zhao, H. Lu, M. Hu, and M. Q. Shieh. RSIBench-Data: Benchmarking data-centric
      research for recursive self-improvement. arXiv preprint arXiv:2607.25886, 2026. doi: 10.48550/arXiv.2607.25886.
      URL https://arxiv.org/abs/2607.25886. code and protocol: https://github.com/evolvent-ai/RSIBench-Dat
      a.
[240] F. Meng, L. Du, H. Lu, Q. Chen, Z. Zhao, Z. Wu, J. Zhuo, M. Hu, and M. Q. Shieh. RSIGym: A flexible
      environment for recursive self-improvement. arXiv preprint arXiv:2610.10310, 2026. URL https://arxiv.org/
      abs/2610.10310.
[241] Q. Meng, X. Zhang, K. Papakostas, C. Cao, W. Hu, T. Lu, X. Zhang, L. Zhou, Z. Meng, Z. Ren, X. Yan,
      and Y. Lyu. SwarmRSI: Recursive self-improvement through evolving scientific agent swarm. arXiv preprint
      arXiv:2610.20431, 2026. URL https://arxiv.org/abs/2610.20431.
[242] R. Meng, B. D. Mishra, J. Chen, C.-L. Li, P. Goyal, M. Parmar, Y. Song, Y. Song, R. Sinha, P. Ranganathan,
      B. Gokturk, J. Yoon, and T. Pfister. Scientistone: Towards human-level autonomous research via chain-of-
      evidence, 2026. URL https://arxiv.org/abs/2605.26340.
[243] Y. Meng, M. Xia, and D. Chen. SimPO: Simple preference optimization with a reference-free reward. In
      Advances in Neural Information Processing Systems, volume 37, 2024. URL https://proceedings.neurips.cc
      /paper_files/paper/2024/hash/e099c1c9699814af0be873a175361713-Abstract.html.
[244] H. Mi, Y. Feng, W. Lu, S. Cao, J. Li, Y. Li, X. Zhang, H. Luo, S. Peng, H. Cui, T. Tian, J. Fang, H. Chai,
      and N. Tan. Darwinian memory: A training-free self-regulating memory system for GUI agent evolution. In
      Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings of Machine
      Learning Research, pages 88535–88553. PMLR, 2026. URL https://proceedings.mlr.press/v306/mi26b.html.
[245] N. Monette, A. Letcher, M. Beukman, M. T. Jackson, A. Rutherford, A. D. Goldie, and J. N. Foerster. An
      optimisation framework for unsupervised environment design. Reinforcement Learning Journal, 6:2135–2158,
      2025. URL https://rlj.org/papers/monette2025optimisation.
[246] W. Muldrew, P. Hayes, M. Zhang, and D. Barber. Active preference learning for large language models. arXiv
      preprint arXiv:2402.08114, 2024. doi: 10.48550/arXiv.2402.08114. URL https://arxiv.org/abs/2402.08114v2.
[247] R. Nakano, J. Hilton, S. Balaji, J. Wu, L. Ouyang, C. Kim, C. Hesse, S. Jain, V. Kosaraju, W. Saunders,
      X. Jiang, K. Cobbe, T. Eloundou, G. Krueger, K. Button, M. Knight, B. Chess, and J. Schulman. WebGPT:
      Browser-assisted question-answering with human feedback. arXiv preprint arXiv:2112.09332, 2021. doi: 10.485
      50/arXiv.2112.09332. URL https://arxiv.org/abs/2112.09332v3.
[248] J. Nam, J. Yoon, Y. Pan, Y. Wang, R. Meng, P. Ranganathan, and T. Pfister. ScientistTwo: Pioneering the
      human knowledge frontier with autonomous AI. arXiv preprint arXiv:2609.19644, 2026. doi: 10.48550/arXiv.2
      609.19644. URL https://arxiv.org/abs/2609.19644.
[249] D. Nathani, L. Madaan, N. Roberts, N. Bashlykov, A. Menon, V. Moens, A. Budhiraja, D. Magka, V. Vorotilov,
      G. Chaurasia, D. Hupkes, R. S. Cabral, T. Shavrina, J. Foerster, Y. Bachrach, W. Y. Wang, and R. Raileanu.
      MLGym: A new framework and benchmark for advancing AI research agents. arXiv preprint arXiv:2502.14499,
      2025. doi: 10.48550/arXiv.2502.14499. URL https://arxiv.org/abs/2502.14499.
[250] J. Ni, Y. Liu, X. Liu, Y. Sun, M. Zhou, P. Cheng, D. Wang, E. Zhao, X. Jiang, and G. Jiang. Trace2Skill:
      Distill trajectory-local lessons into transferable agent skills. arXiv preprint arXiv:2603.25158, 2026. doi: 10.4
      8550/arXiv.2603.25158. URL https://arxiv.org/abs/2603.25158.
[251] R. Ning, H. Meng, Z. Xiang, Z. Chen, J. Su, X. Wang, and Q. Zhang. Memadapter: Counterfactual adaptation
      against memory-induced sycophancy. arXiv preprint arXiv:2610.05162, 2026. URL https://arxiv.org/abs/26
      10.05162.
[252] X. Ning, D. Fu, T. Wei, Y. Bei, X. Yang, W. Xu, Y. Song, B. Li, Z. Li, H. Zeng, X. Shen, Y. Wang, Y. Wu,
      Q. Wang, J. Liu, H. Li, Y. Xia, X. Fan, H. Tong, and J. He. EvoHarness-RL: Learning runtime harness
      coordination for self-evolving agents. arXiv preprint arXiv:2608.05446, 2026. URL https://arxiv.org/abs/26
      08.05446.
[253] A. Novikov, N. Vũ, M. Eisenberger, E. Dupont, P.-S. Huang, A. Z. Wagner, S. Shirobokov, B. Kozlovskii, F. J. R.
      Ruiz, A. Mehrabian, M. P. Kumar, A. See, S. Chaudhuri, G. Holland, A. Davies, S. Nowozin, P. Kohli, and
      M. Balog. AlphaEvolve: A coding agent for scientific and algorithmic discovery. arXiv preprint arXiv:2506.13131,
      2025. doi: 10.48550/arXiv.2506.13131. URL https://arxiv.org/abs/2506.13131.



                                                          48
[254] Octo Model Team, D. Ghosh, H. Walke, K. Pertsch, K. Black, O. Mees, S. Dasari, J. Hejna, T. Kreiman, C. Xu,
      J. Luo, Y. L. Tan, L. Y. Chen, P. Sanketi, Q. Vuong, T. Xiao, D. Sadigh, C. Finn, and S. Levine. Octo: An
      open-source generalist robot policy. arXiv preprint arXiv:2405.12213, 2024. doi: 10.48550/arXiv.2405.12213.
      URL https://arxiv.org/abs/2405.12213.
[255] OpenAI. Codex CLI. Official documentation. URL https://learn.chatgpt.com/docs/codex/cli. Accessed:
      2026-10-20.
[256] OpenAI. GPT-4 technical report. arXiv preprint arXiv:2303.08774, 2023. URL https://arxiv.org/abs/2303
      .08774.
[257] OpenHands. Persistent memory. Official documentation. URL https://docs.openhands.dev/sdk/guides/pers
      istent-memory. Accessed: 2026-10-20.
[258] T. Ord. The dynamics of intelligence explosions. arXiv preprint arXiv:2608.14426, 2026. doi: 10.48550/arXiv
      .2608.14426. URL https://arxiv.org/abs/2608.14426.
[259] L. Ouyang, J. Wu, X. Jiang, D. Almeida, C. L. Wainwright, P. Mishkin, C. Zhang, S. Agarwal, K. Slama,
      A. Ray, J. Schulman, J. Hilton, F. Kelton, L. Miller, M. Simens, A. Askell, P. Welinder, P. Christiano, J. Leike,
      and R. Lowe. Training language models to follow instructions with human feedback. In Advances in Neural
      Information Processing Systems, volume 35, pages 27730–27744, 2022. doi: 10.52202/068431- 2011. URL
      https://proceedings.neurips.cc/paper_files/paper/2022/hash/b1efde53be364a73914f58805a001731-Abstrac
      t.html.
[260] S. Ouyang, J. Yan, I.-H. Hsu, Y. Chen, K. Jiang, Z. Wang, R. Han, L. T. Le, S. Daruki, X. Tang, V. Tiru-
      malashetty, G. Lee, M. Rofouei, H. Lin, J. Han, C.-Y. Lee, and T. Pfister. ReasoningBank: Scaling agent
      self-evolving with reasoning memory. In International Conference on Learning Representations, 2026. URL
      https://arxiv.org/abs/2509.25140.
[261] J. Pan, X. Wang, G. Neubig, N. Jaitly, H. Ji, A. Suhr, and Y. Zhang. Training software engineering agents and
      verifiers with SWE-Gym. In Proceedings of the 42nd International Conference on Machine Learning, volume
      267, pages 47717–47737, 2025. URL https://proceedings.mlr.press/v267/pan25g.html.
[262] Z. Pan, Z. Feng, Y. Cen, H. Lin, J. Lu, Z. Chen, S. Yang, H. V. Zhao, and J. Tang. HarnessPro: Recursive harness
      self-improvement with Pareto optimization for performance-cost trade-offs. arXiv preprint arXiv:2610.26770,
      2026. doi: 10.48550/arXiv.2610.26770. URL https://arxiv.org/abs/2610.26770.
[263] Y. Pandya, S. Gupta, S. Harne, A. Yadav, K. Chourasia, H. Mozannar, V. Vineet, S. Abdali, C. Rosset, Y. Lara,
      A. Awadallah, E. Kamar, and A. Nambi. Echoverse: Deep, evolving environments for training computer-use
      agents at scale. arXiv preprint arXiv:2607.28074, 2026. doi: 10.48550/arXiv.2607.28074. URL https:
      //arxiv.org/abs/2607.28074.
[264] J. Park, Y. Seo, J. Shin, H. Lee, P. Abbeel, and K. Lee. SURF: Semi-supervised reward learning with data
      augmentation for feedback-efficient preference-based reinforcement learning. In International Conference on
      Learning Representations, 2022. doi: 10.48550/arXiv.2203.10050. URL https://arxiv.org/abs/2203.10050v1.
[265] J. S. Park, J. C. O’Brien, C. J. Cai, M. R. Morris, P. Liang, and M. S. Bernstein. Generative agents: Interactive
      simulacra of human behavior. In Proceedings of the 36th Annual ACM Symposium on User Interface Software
      and Technology, 2023. URL https://arxiv.org/abs/2304.03442.
[266] J. Parker-Holder, M. Jiang, M. Dennis, M. Samvelyan, J. Foerster, E. Grefenstette, and T. Rocktäschel. Evolving
      curricula with regret-based environment design. In Proceedings of the 39th International Conference on Machine
      Learning, volume 162 of Proceedings of Machine Learning Research, pages 17473–17498. PMLR, 2022. URL
      https://proceedings.mlr.press/v162/parker-holder22a.html.
[267] S. Paul, P. Quan, A. Kumar, N. Tzou, V. Kulkarni, and S. Chappidi. HGM-Dual: Lineage-aware guided
      agent harness optimization for long-horizon planning. arXiv preprint arXiv:2610.30042, 2026. URL https:
      //arxiv.org/abs/2610.30042.
[268] H. Peng et al. Agentic reward modeling: Integrating human preferences with verifiable correctness signals
      for reliable reward systems. In Proceedings of the 63rd Annual Meeting of the Association for Computational
      Linguistics (Volume 1: Long Papers), pages 15934–15949, 2025. doi: 10.18653/v1/2025.acl-long.775. URL
      https://aclanthology.org/2025.acl-long.775/.




                                                          49
[269] T. Piriyakulkij, Y. Liang, H. Tang, A. Weller, M. Kryven, and K. Ellis. PoE-World: Compositional world
      modeling with products of programmatic experts. In Advances in Neural Information Processing Systems,
      volume 38, 2025. URL https://proceedings.neurips.cc/paper_files/paper/2025/hash/262dd62fd1bbb30d6a6
      b4d578f5e65ff-Abstract-Conference.html.
[270] J. Pu, A. Gao, J. Bai, Q. Wang, T. Wen, J. Zhao, K. Qu, J. Zhang, C. Shen, Z. Sun, J. Xu, and X. Zhang.
      Trustworthy recursive self-improvement in the era of large models: Foundation, risks, evaluation and open
      challenges, 2026. URL https://arxiv.org/abs/2610.35193.
[271] Z. Qi, X. Liu, I. L. Iong, H. Lai, X. Sun, J. Sun, X. Yang, Y. Yang, S. Yao, W. Xu, J. Tang, and Y. Dong.
      WebRL: Training LLM web agents via self-evolving online curriculum reinforcement learning. In The Thirteenth
      International Conference on Learning Representations, 2025. URL https://proceedings.iclr.cc/paper_file
      s/paper/2025/hash/c66e1fcc9691aae706250638f36f681b-Abstract-Conference.html.
[272] C. Qian, C. Han, Y. Fung, Y. Qin, Z. Liu, and H. Ji. CREATOR: Tool creation for disentangling abstract
      and concrete reasoning of large language models. In Findings of the Association for Computational Linguistics:
      EMNLP 2023, pages 6922–6939. Association for Computational Linguistics, 2023. doi: 10.18653/v1/2023.findi
      ngs-emnlp.462. URL https://aclanthology.org/2023.findings-emnlp.462/.
[273] Z. Qian, J. Lei, Y. Wang, and N. Cao. HypoForge: A self-improving multi-agent framework for automated
      hypothesis generation and testing via scientific skill learning. arXiv preprint arXiv:2608.25770, 2026. doi:
      10.48550/arXiv.2608.25770. URL https://arxiv.org/abs/2608.25770.
[274] Y. Qin, S. Liang, Y. Ye, K. Zhu, L. Yan, Y. Lu, Y. Lin, X. Cong, X. Tang, B. Qian, S. Zhao, L. Hong,
      R. Tian, R. Xie, J. Zhou, M. Gerstein, D. Li, Z. Liu, and M. Sun. ToolLLM: Facilitating large language
      models to master 16000+ real-world APIs. In International Conference on Learning Representations, 2024.
      URL https://openreview.net/forum?id=dHng2O0Jjr.
[275] W. Qu, Z. Fan, J. Liu, J. Zhou, J. Shen, Y. Fu, and D. Liu. RSI-Env: An open-ended environment for recursive
      self-improvement of agents, 2026. URL https://arxiv.org/abs/2611.01736.
[276] Y. Qu and M. Lu. Bilevel autoresearch: Meta-autoresearching itself. arXiv preprint arXiv:2603.23420, 2026.
      doi: 10.48550/arXiv.2603.23420. URL https://arxiv.org/abs/2603.23420.
[277] R. Rafailov, A. Sharma, E. Mitchell, C. D. Manning, S. Ermon, and C. Finn. Direct preference optimization:
      Your language model is secretly a reward model. In Advances in Neural Information Processing Systems,
      volume 36, pages 53728–53741. Curran Associates, Inc., 2023. doi: 10.52202/075280-2338. URL https://procee
      dings.neurips.cc/paper_files/paper/2023/file/a85b405ed65c6477a4fe8302b5e06ce7-Paper-Conference.pdf.
[278] B. Rank, H. Bhatnagar, A. Prabhu, S. Eisenberg, K. Nguyen, M. Bethge, and M. Andriushchenko. Post-
      TrainBench: Can LLM agents automate LLM post-training? arXiv preprint arXiv:2603.08640, 2026. doi:
      10.48550/arXiv.2603.08640. URL https://arxiv.org/abs/2603.08640.
[279] D. Rao and C. Callison-Burch. Decision models vs. LLMs as rubric judges: Cheaper, faster, and wrong in
      the same places. arXiv preprint arXiv:2609.29769, 2026. doi: 10.48550/arXiv.2609.29769. URL https:
      //arxiv.org/abs/2609.29769v3.
[280] A. Razzhigaev, A. Gritsaev, A. Kaznacheev, N. Dragunov, R. Yampolskiy, and A. Kuznetsov. Ouroboros: A
      self-developing frontier coding agent with reviewed core evolution. arXiv preprint arXiv:2608.08311, 2026. doi:
      10.48550/arXiv.2608.08311. URL https://arxiv.org/abs/2608.08311.
[281] Z. Ren, Y. Chen, D. Guo, G. Rong, T. Li, R. B. Xiong, Q. Lan, W. Wang, L. Nanbo, Y. Yang, M. Zhuge, and
      J. Schmidhuber. Self-improvements in modern agentic systems: A survey. arXiv preprint arXiv:2607.13104,
      2026. URL https://arxiv.org/abs/2607.13104.
[282] Z. Ren, R. Li, X. Zhang, Z. Pang, S. Ren, and J. Zhang. Evigraph: Evidence-guided autonomous research
      agents, 2026. URL https://arxiv.org/abs/2608.04738.
[283] M. Robeyns, M. Szummer, and L. Aitchison. A self-improving coding agent. arXiv preprint arXiv:2504.15228,
      2025. doi: 10.48550/arXiv.2504.15228. URL https://arxiv.org/abs/2504.15228.
[284] F. Roesner and T. Kohno. Reflections on trusting trust, revisited: Contaminating self-modifying AI coding
      agents with poisoned benchmarks. arXiv preprint arXiv:2609.17817, 2026. doi: 10.48550/arXiv.2609.17817.
      URL https://arxiv.org/abs/2609.17817.




                                                         50
[285] B. Romera-Paredes, M. Barekatain, A. Novikov, M. Balog, M. P. Kumar, E. Dupont, F. J. R. Ruiz, J. S.
      Ellenberg, P. Wang, O. Fawzi, P. Kohli, and A. Fawzi. Mathematical discoveries from program search with
      large language models. Nature, 625(7995):468–475, 2024. doi: 10.1038/s41586-023-06924-6. URL https:
      //www.nature.com/articles/s41586-023-06924-6.
[286] A. D. Rosario and K. Atef. Jev-as-a-judge for RAG claim verification: Confidence-gated cascading between a
      non-generative verifier and a frontier LLM. arXiv preprint arXiv:2610.20634, 2026. URL https://arxiv.org/
      abs/2610.20634.
[287] RSI-Exam Team. RSI-Exam: Benchmarking recursive self-improvement through executable research. Official
      software repository and evaluation protocol, 2026. URL https://github.com/aiming-lab/RSI-Exam. Accessed:
      2026-10-19.
[288] Y. Ruan, C. Lu, N. Xu, Y. He, Y. Chen, J. Zhang, J. Xuan, J. Pan, Q. Fang, H. Gao, X. Shen, N. Ye,
      Q. Zhang, and Y. Mo. An automatic end-to-end chemical synthesis development platform powered by large
      language models. Nature Communications, 15(1):10160, 2024. doi: 10.1038/s41467- 024- 54457-x. URL
      https://pmc.ncbi.nlm.nih.gov/articles/PMC11585555/.
[289] M. Samvelyan, R. Kirk, V. Kurin, J. Parker-Holder, M. Jiang, E. Hambro, F. Petroni, H. Küttler, E. Grefenstette,
      and T. Rocktäschel. MiniHack the planet: A sandbox for open-ended reinforcement learning research. arXiv
      preprint arXiv:2109.13202, 2021. doi: 10.48550/arXiv.2109.13202. URL https://arxiv.org/abs/2109.13202.
[290] T. Schick, J. Dwivedi-Yu, R. Dessì, R. Raileanu, M. Lomeli, E. Hambro, L. Zettlemoyer, N. Cancedda, and
      T. Scialom. Toolformer: Language models can teach themselves to use tools. In Advances in Neural Information
      Processing Systems, volume 36, 2023. doi: 10.52202/075280-2997. URL https://proceedings.neurips.cc/pap
      er/2023/hash/d842425e4bf79ba039352da0f658a906-Abstract-Conference.html.
[291] J. Schmidhuber. Goedel machines: Self-referential universal problem solvers making provably optimal self-
      improvements. arXiv preprint arXiv:cs/0309048, 2003. doi: 10.48550/arXiv.cs/0309048. URL https://arxiv.
      org/abs/cs/0309048v5. Version 5, revised 2006.
[292] B. Sengupta. Self-evolving agents with anytime-valid certificates. arXiv preprint arXiv:2607.00871, July 2026.
      doi: 10.48550/arXiv.2607.00871. URL https://arxiv.org/abs/2607.00871. First posted 1 July 2026.
[293] L. Shang, M. Xu, Y. Sun, T. Xia, L. Hu, L. Xu, and N. Zheng. When self-evolution backfires: Pre-commit
      gating against skill contamination in LLM agents. arXiv preprint arXiv:2608.05810, 2026. doi: 10.48550/arX
      iv.2608.05810. URL https://arxiv.org/abs/2608.05810.
[294] Y. Shang, Y. Li, K. Zhao, L. Ma, J. Liu, F. Xu, and Y. Li. AgentSquare: Automatic LLM agent search in
      modular design space. In International Conference on Learning Representations, 2025. URL https://arxiv.or
      g/abs/2410.06153.
[295] Z. Shang, L.-Y. Ge, and L.-Z. Guo. GraphSkillAA: Attribution-guided skill-graph updating with targeted
      validation and rollback. arXiv preprint arXiv:2609.20455, 2026. URL https://arxiv.org/abs/2609.20455.
[296] S. Shao, Q. Ren, C. Qian, B. Wei, D. Guo, J. Yang, X. Song, L. Zhang, W. Zhang, D. Liu, and J. Shao. Your
      agent may misevolve: Emergent risks in self-evolving llm agents, 2026. URL https://arxiv.org/abs/2509.26354.
[297] Z. Shao, P. Wang, Q. Zhu, R. Xu, J. Song, X. Bi, H. Zhang, M. Zhang, Y. K. Li, Y. Wu, and D. Guo. DeepSeek-
      Math: Pushing the limits of mathematical reasoning in open language models. arXiv preprint arXiv:2402.03300,
      2024. doi: 10.48550/arXiv.2402.03300. URL https://arxiv.org/abs/2402.03300v3.
[298] Q. Shen, Z. Huang, V. Kamanuru, A. Aliev, J. Rainton, A. Awelkair, Z. Zeng, J. Li, S. Dong, Y. Yuan,
      B. Ma, Q. Zhang, J. Fu, Y. Mao, W. Fan, P. Nie, P. Torr, B. Ghanem, C. Hu, J. L. Li, U. Thakker, and
      G. Li. SETA: Scaling environments for terminal agents. arXiv preprint arXiv:2607.10891, 2026. URL https:
      //arxiv.org/abs/2607.10891.
[299] Y. Shen, H. Sun, and J.-F. Ton. Active reward modeling: Adaptive preference labeling for large language
      model alignment. In Proceedings of the 42nd International Conference on Machine Learning, volume 267, pages
      54410–54430, 2025. URL https://proceedings.mlr.press/v267/shen25c.html.
[300] Y. Shen, Y. Wang, K. Feng, Q. Ni, J. Li, M. Hsu, J. Zhang, D. Chen, Y. Bian, and Z. Wu. DuplexAgent-RSI:
      Recursive harness improvement for full-duplex voice agent collaboration. arXiv preprint arXiv:2610.11299, 2026.
      URL https://arxiv.org/abs/2610.11299.




                                                         51
[301] H. Shi, X. Yuan, and B. Liu. Evolving programmatic skill networks. arXiv preprint arXiv:2601.03509, 2026.
      doi: 10.48550/arXiv.2601.03509. URL https://arxiv.org/abs/2601.03509.
[302] J. Shi, S. Tao, Y. Wu, Z. Wang, J. Zhang, J. Liu, X. Lei, X. Zhang, S. Fang, Z. Tan, T. Cai, J. Fang, J. Huang,
      Y. Wang, J. Liu, Y. Zhang, J. Yang, Z. Li, S. Yan, W. Huang, and G. Zhang. S3 Gym: Can LLMs turn self-testing
      and self-judging into self-improvement? arXiv preprint arXiv:2608.31100, 2026. doi: 10.48550/arXiv.2608.31100.
      URL https://arxiv.org/abs/2608.31100.
[303] W. Shi, Y. Wang, Y. Zhao, Y. Chen, F. Feng, X. Hao, X. Su, Q. Gu, H. Su, X. Cai, and X. He. AJ-Bench:
      Benchmarking agent-as-a-judge for environment-aware evaluation. arXiv preprint arXiv:2604.18240, 2026. doi:
      10.48550/arXiv.2604.18240. URL https://arxiv.org/abs/2604.18240v1.
[304] Y. Shi, Y. Chen, Z. Lu, Y. Miao, S. Liu, Q. Gu, X. Cai, X. Wang, and A. Zhang. Skill1: Unified evolution of
      skill-augmented agents via reinforcement learning. arXiv preprint arXiv:2605.06130, 2026. doi: 10.48550/arX
      iv.2605.06130. URL https://arxiv.org/abs/2605.06130.
[305] Y. Shi, Z. Liang, K. Panaganti, D. Yu, W. Yu, and H. Mi. Learning to build the environment: Self-evolving
      reasoning RL via verifiable environment synthesis. arXiv preprint arXiv:2605.14392, 2026. URL https://arxi
      v.org/abs/2605.14392.
[306] N. Shinn, F. Cassano, A. Gopinath, K. Narasimhan, and S. Yao. Reflexion: Language agents with verbal
      reinforcement learning. In Advances in Neural Information Processing Systems, volume 36, 2023. URL https:
      //proceedings.neurips.cc/paper_files/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Con
      ference.html.
[307] A. Singh, J. D. Co-Reyes, R. Agarwal, A. Anand, P. Patil, X. Garcia, P. J. Liu, J. Harrison, J. Lee, K. Xu,
      A. Parisi, A. Kumar, A. Alemi, A. Rizkowsky, A. Nova, B. Adlam, B. Bohnet, G. Elsayed, H. Sedghi, I. Mordatch,
      I. Simpson, I. Gur, J. Snoek, J. Pennington, J. Hron, K. Kenealy, K. Swersky, K. Mahajan, L. Culp, L. Xiao,
      M. L. Bileschi, N. Constant, R. Novak, R. Liu, T. Warkentin, Y. Qian, Y. Bansal, E. Dyer, B. Neyshabur,
      J. Sohl-Dickstein, and N. Fiedel. Beyond human data: Scaling self-training for problem-solving with language
      models. Transactions on Machine Learning Research, 2024. doi: 10.48550/arXiv.2312.06585. URL https:
      //arxiv.org/abs/2312.06585.
[308] A. Skoutnev, K. Acharya, G. Longhitano, M. Udell, K. Ellis, and I. Drori. Twin: Playing an unknown game
      with a test-time digital twin. arXiv preprint arXiv:2608.14490, 2026. URL https://arxiv.org/abs/2608.14490.
[309] T. Smith. The little scientist: What does the scientific method buy an LLM agent?        arXiv preprint
      arXiv:2608.16951, 2026. doi: 10.48550/arXiv.2608.16951. URL https://arxiv.org/abs/2608.16951.
[310] X. Song, H. Chang, G. Dong, Y. Zhu, J.-R. Wen, and Z. Dou. EnvScaler: Scaling tool-interactive environments
      for LLM agent via programmatic synthesis. In Findings of the Association for Computational Linguistics: ACL
      2026, pages 8326–8357. Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026.findings-acl.407.
      URL https://aclanthology.org/2026.findings-acl.407/.
[311] D. Srikanth, B. Zhao, D. Xu, Y. Wu, and Z. Jiang. Recursive self-improvement of AI research agents. arXiv
      preprint arXiv:2609.26457, 2026. doi: 10.48550/arXiv.2609.26457. URL https://arxiv.org/abs/2609.26457.
[312] G. Starace, O. Jaffe, D. Sherburn, J. Aung, J. S. Chan, L. Maksin, R. Dias, E. Mays, B. Kinsella, W. Thompson,
      J. Heidecke, A. Glaese, and T. Patwardhan. PaperBench: Evaluating AI’s ability to replicate AI research. arXiv
      preprint arXiv:2504.01848, 2025. doi: 10.48550/arXiv.2504.01848. URL https://arxiv.org/abs/2504.01848.
[313] E. Stengel-Eskin, A. Prasad, and M. Bansal. ReGAL: Refactoring programs to discover generalizable abstrac-
      tions. In Proceedings of the 41st International Conference on Machine Learning, volume 235 of Proceedings of
      Machine Learning Research, pages 46605–46624. PMLR, 2024. URL https://proceedings.mlr.press/v235/ste
      ngel-eskin24a.html.
[314] N. Stiennon, L. Ouyang, J. Wu, D. M. Ziegler, R. Lowe, C. Voss, A. Radford, D. Amodei, and P. Christiano.
      Learning to summarize from human feedback. In Advances in Neural Information Processing Systems, volume 33,
      2020. doi: 10.48550/arXiv.2009.01325. URL https://proceedings.neurips.cc/paper_files/paper/2020/file
      /1f89885d556929e98d3ef9b86448f951-Paper.pdf.
[315] H. Su, S. Diao, X. Lu, M. Liu, J. Xu, X. Dong, Y. Fu, P. Belcak, H. Ye, H. Yin, Y. Dong, E. Bakhturina,
      T. Yu, Y. Choi, J. Kautz, and P. Molchanov. ToolOrchestra: Elevating intelligence via efficient model and
      tool orchestration. In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of



                                                         52
     Proceedings of Machine Learning Research, pages 115934–115956. PMLR, 2026. URL https://proceedings.ml
     r.press/v306/su26d.html.
[316] J. Su, G. Zhang, J.-J. Shao, C. Pang, T. Yao, I. Tsang, H. Yin, and S. Yan. CoEvo-RSI: When harnesses evolve,
      which models should follow? arXiv preprint arXiv:2610.25078, 2026. URL https://arxiv.org/abs/2610.25078.
[317] M. Suzgun, M. Yuksekgonul, F. Bianchi, D. Jurafsky, and J. Zou. Dynamic cheatsheet: Test-time learning with
      adaptive memory. In Proceedings of the 19th Conference of the European Chapter of the Association for Com-
      putational Linguistics (Volume 1: Long Papers), pages 7080–7106. Association for Computational Linguistics,
      2026. doi: 10.18653/v1/2026.eacl-long.333. URL https://aclanthology.org/2026.eacl-long.333/.
[318] K. Swanson, W. Wu, N. L. Bulaong, J. E. Pak, and J. Zou. The virtual lab of AI agents designs new SARS-
      CoV-2 nanobodies. Nature, 646:716–723, 2025. doi: 10.1038/s41586-025-09442-9. URL https://doi.org/10.1
      038/s41586-025-09442-9.
[319] A. Sygkounas, R. Hazra, A. Persson, P. Zuidberg dos Martires, and A. Loutfi. COvolve: Adversarial co-evolution
      of large-language-model-generated policies and environments via two-player zero-sum game. In Proceedings of
      the Genetic and Evolutionary Computation Conference, GECCO ’26, pages 338–347. ACM, 2026. doi: 10.1145/
      3795095.3805144. URL https://arxiv.org/abs/2603.28386.
[320] N. J. Szymanski, B. Rendy, Y. Fei, R. E. Kumar, T. He, D. Milsted, M. J. McDermott, M. Gallant, E. D. Cubuk,
      A. Merchant, H. Kim, A. Jain, C. J. Bartel, K. Persson, Y. Zeng, and G. Ceder. An autonomous laboratory for
      the accelerated synthesis of inorganic materials. Nature, 624(7990):86–91, 2023. doi: 10.1038/s41586-023-067
      34-w. URL https://doi.org/10.1038/s41586-023-06734-w.
[321] R. Takanobu, R. Liang, and M. Huang. Multi-agent task-oriented dialog policy learning with role-aware reward
      decomposition. In Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics,
      pages 625–638. Association for Computational Linguistics, 2020. doi: 10.18653/v1/2020.acl-main.59. URL
      https://aclanthology.org/2020.acl-main.59/.
[322] Z. Tan, L. Sun, Z. Shi, Y. Liu, J. Wu, N. Brooks, J. Qian, X. Shang, S. Huang, Y. Ding, Y. Liao, M. Li,
      Q. Sun, S. Liu, X. Rong, X. Yu, Z. Chen, H. Geng, C. Li, A. Wang, Z. Tu, R. Tang, Y. Zhan, E. Jiang,
      Y. Wu, J. Zhang, X. Liang, F. Wu, H. Zhang, A. Marlow, and G. Wan. MetaRSI / RSI2 : A meta-recursive
      self-improving system for recursive self-improving systems themselves. arXiv preprint arXiv:2609.06396, 2026.
      doi: 10.48550/arXiv.2609.06396. URL https://arxiv.org/abs/2609.06396.
[323] H. Tang, D. Key, and K. Ellis. WorldCoder, a model-based LLM agent: Building world models by writing code
      and interacting with the environment. In Advances in Neural Information Processing Systems, volume 37, pages
      70148–70212. Curran Associates, Inc., 2024. doi: 10.52202/079017-2243. URL https://proceedings.neurips.
      cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html.
[324] L. Tang, P. Laban, and G. Durrett. MiniCheck: Efficient fact-checking of LLMs on grounding documents. In
      Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, pages 8818–8847,
      2024. doi: 10.18653/v1/2024.emnlp-main.499. URL https://aclanthology.org/2024.emnlp-main.499/.
[325] L. Tang, C. Rashtchian, C.-S. Ferng, A. Tomkins, D.-C. Juan, and T. Vu. WikiSkill: Compiling agent experience
      into persistent knowledge for skill evolution. arXiv preprint arXiv:2608.27454, 2026. URL https://arxiv.org/
      abs/2608.27454.
[326] Y. Tang, C. Yang, S. Liu, Z. Xiang, Z. Chen, Q. Zhang, and J. Su. Saas: Self-aware reinforcement learning for
      over-search mitigation in agentic search, 2026. URL https://arxiv.org/abs/2605.29796.
[327] H. Trivedi, T. Khot, M. Hartmann, R. Manku, V. Dong, E. Li, S. Gupta, A. Sabharwal, and N. Balasubramanian.
      AppWorld: A controllable world of apps and people for benchmarking interactive coding agents. arXiv preprint
      arXiv:2407.18901, 2024. doi: 10.48550/arXiv.2407.18901. URL https://arxiv.org/abs/2407.18901.
[328] D. Tu, H. Hao, H. Yang, Y. Chen, Y. Yang, Y. Sun, X. Liu, F. Shen, Q. Gu, H. Su, and X. Cai. ScaleEnv:
      Scaling environment synthesis from scratch for generalist interactive tool-use agent training. In Proceedings
      of the 43rd International Conference on Machine Learning, volume 306 of Proceedings of Machine Learning
      Research, pages 122403–122432. PMLR, 2026. URL https://proceedings.mlr.press/v306/tu26a.html.
[329] G. Tyen, H. Mansoor, V. Carbune, P. Chen, and T. Mak. LLMs cannot find reasoning errors, but can correct
      them given the error location. In Findings of the Association for Computational Linguistics: ACL 2024, pages
      13894–13908. Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.findings-acl.826. URL
      https://aclanthology.org/2024.findings-acl.826/.


                                                        53
[330] V. Ursekar, A. Shanker, Y. Maurya, S. Yasser, V. S. Kalmath, V. Chatrath, and Y. Xue. HarnessOpt-Bench:
      Evaluating LLMs at harness optimization. arXiv preprint arXiv:2608.06301, 2026. doi: 10.48550/arXiv.2608.
      06301. URL https://arxiv.org/abs/2608.06301.
[331] Y. Vishe, R. Surana, X. Jiang, Z. Huang, X. Li, N. L. Kuang, T. Yu, R. A. Rossi, J. Shang, J. McAuley, and
      J. Wu. Skill-R1: Agent skill evolution via reinforcement learning. arXiv preprint arXiv:2605.09359, 2026. doi:
      10.48550/arXiv.2605.09359. URL https://arxiv.org/abs/2605.09359.
[332] M. Wadhwa, Z. Sprague, C. Malaviya, P. Laban, J. J. Li, and G. Durrett. EvalAgent: Discovering implicit
      evaluation criteria from the web. In Conference on Language Modeling, 2025. doi: 10.48550/arXiv.2504.15219.
      URL https://arxiv.org/abs/2504.15219v2.
[333] B. Wang, W. Su, H. Tian, H. Kong, T. Yang, T. Yao, Q. Pan, Y. Wu, Q. Ai, M. Zhang, and Y. Liu. Co-evolving
      LLM evaluators and policies via DynamicRubric. arXiv preprint arXiv:2607.20083, 2026. doi: 10.48550/arXiv
      .2607.20083. URL https://arxiv.org/abs/2607.20083v2.
[334] C. Wang, Z. Yu, X. Xie, W. Yao, R. Fang, S. Qiao, K. Cao, G. Zheng, X. Qi, P. Zhang, and S. Deng. SkillX:
      Automatically constructing skill knowledge bases for agents. arXiv preprint arXiv:2604.04804, 2026. doi: 10.4
      8550/arXiv.2604.04804. URL https://arxiv.org/abs/2604.04804.
[335] G. Wang, Y. Xie, Y. Jiang, A. Mandlekar, C. Xiao, Y. Zhu, L. Fan, and A. Anandkumar. Voyager: An open-
      ended embodied agent with large language models. Transactions on Machine Learning Research, March 2024.
      doi: 10.48550/arXiv.2305.16291. URL https://openreview.net/pdf?id=ehfRiF0R3a.
[336] H. Wang, Y. Cai, W. Chen, J. Chi, H. Sun, Q. Dai, Y.-H. Hung, X. Guo, J. Ren, R. Yao, Z. Liu, M. Long,
      Y. Duan, J. Gao, J. Lyu, F. Liu, and J. Wu. Code as worlds: Agentic discovery of executable world representa-
      tions for physical reasoning. arXiv preprint arXiv:2608.27549, 2026. URL https://arxiv.org/abs/2608.27549.
[337] J. Wang, J. Guo, Y. Xiang, J. Yuan, M. Dong, H. Kobayashi, S. Chang, C. K. Reddy, and J. Jiang. EvoBelief:
      Falsifiable world models for self-improving LLM agents. arXiv preprint arXiv:2610.12789, 2026. URL https:
      //arxiv.org/abs/2610.12789.
[338] J. Wang, Q. Yan, Y. Wang, Y. Tian, S. S. Mishra, Z. Xu, M. Gandhi, P. Xu, and L. L. Cheong. Reinforcement
      learning for self-improving agent with skill library. In Proceedings of the 64th Annual Meeting of the Associa-
      tion for Computational Linguistics (Volume 1: Long Papers), pages 1529–1550. Association for Computational
      Linguistics, 2026. doi: 10.18653/v1/2026.acl-long.69. URL https://aclanthology.org/2026.acl-long.69/.
[339] J. Wang, K. Zheng, Y. Liu, Y. Cao, Q. Zhang, J. Chen, H. Yang, and Q. Chen. SERPO: Self-evolving rubric
      policy optimization for open-ended test-time reinforcement learning. arXiv preprint arXiv:2607.26873, 2026.
      doi: 10.48550/arXiv.2607.26873. URL https://arxiv.org/abs/2607.26873v2.
[340] K. Wang, W. Hou, Y. Yan, H. Jia, Z. Zhong, B. Ren, Y. Chen, S. Zhang, Y. Shen, J. Xiao, Y. Yang, Y. Zhuang,
      and H. Fan. Diving into reliable self-evolving agents: A survey. Preprints, September 2026. doi: 10.20944/pre
      prints202609.0913.v1. URL https://doi.org/10.20944/preprints202609.0913.v1.
[341] P. Wang, L. Li, L. Chen, Z. Cai, D. Zhu, B. Lin, Y. Cao, L. Kong, Q. Liu, T. Liu, and Z. Sui. Large language
      models are not fair evaluators. In Proceedings of the 62nd Annual Meeting of the Association for Computational
      Linguistics (Volume 1: Long Papers), pages 9440–9450, 2024. doi: 10.18653/v1/2024.acl-long.511. URL
      https://aclanthology.org/2024.acl-long.511/.
[342] R. Wang, J. Lehman, J. Clune, and K. O. Stanley. Paired open-ended trailblazer (POET): Endlessly generating
      increasingly complex and diverse learning environments and their solutions. arXiv preprint arXiv:1901.01753,
      2019. doi: 10.48550/arXiv.1901.01753. URL https://arxiv.org/abs/1901.01753.
[343] T. Wang, I. Kulikov, O. Golovneva, P. Yu, W. Yuan, J. Dwivedi-Yu, R. Y. Pang, M. Fazel-Zarandi, J. Weston,
      and X. Li. Self-taught evaluators. arXiv preprint arXiv:2408.02666, 2024. doi: 10.48550/arXiv.2408.02666.
      URL https://arxiv.org/abs/2408.02666v2.
[344] W. Wang, P. Kattakinda, and S. Feizi. Do agent optimizers compound? a continual-learning evaluation on
      Terminal-Bench 2.0. arXiv preprint arXiv:2607.14004, 2026. doi: 10.48550/arXiv.2607.14004. URL https:
      //arxiv.org/abs/2607.14004.
[345] W. Wang, P. Piękos, N. Li, F. Laakom, Y. Chen, M. Ostaszewski, M. Zhuge, and J. Schmidhuber. Huxley-Gödel
      Machine: Human-level coding agent development by an approximation of the optimal self-improving machine.




                                                         54
     In International Conference on Learning Representations (ICLR), 2026. doi: 10.48550/arXiv.2510.21614. URL
     https://arxiv.org/abs/2510.21614.
[346] X. Wang, P. Gao, C. Peng, R. Hu, and C. Gao. CodeVisionary: An agent-based framework for evaluating large
      language models in code generation. arXiv preprint arXiv:2504.13472, 2025. doi: 10.48550/arXiv.2504.13472.
      URL https://arxiv.org/abs/2504.13472v2.
[347] Y. Wang, Y. Kordi, S. Mishra, A. Liu, N. A. Smith, D. Khashabi, and H. Hajishirzi. Self-Instruct: Aligning
      language models with self-generated instructions. In Proceedings of the 61st Annual Meeting of the Association
      for Computational Linguistics (Volume 1: Long Papers), pages 13484–13508. Association for Computational
      Linguistics, 2023. doi: 10.18653/v1/2023.acl-long.754. URL https://aclanthology.org/2023.acl-long.754/.
[348] Y. Wang, Z. Yu, Z. Zeng, L. Yang, C. Wang, H. Chen, C. Jiang, R. Xie, J. Wang, X. Xie, W. Ye, S. Zhang,
      and Y. Zhang. PandaLM: An automatic evaluation benchmark for LLM instruction tuning optimization. In
      International Conference on Learning Representations, 2024. doi: 10.48550/arXiv.2306.05087. URL https:
      //arxiv.org/abs/2306.05087v2.
[349] Y. Wang, S. Liu, J. Fang, and Z. Meng. EvoAgentX: An automated framework for evolving agentic workflows.
      arXiv preprint arXiv:2507.03616, 2025. doi: 10.48550/arXiv.2507.03616. URL https://arxiv.org/abs/2507.0
      3616.
[350] Y. Wang, Y. Tang, B. Liu, X. Liu, and D. Shang. When LLM reward design fails: Diagnostic-driven refinement
      for sparse structured RL. arXiv preprint arXiv:2605.28918, 2026. doi: 10.48550/arXiv.2605.28918. URL
      https://arxiv.org/abs/2605.28918v2.
[351] Y. Wang, L. Xia, R. Liu, Z. Zhang, H. Wu, Y. Yang, J. He, Y. Guo, and K. Lei. SAGE: A statistical acceptance
      gate for self-evolving agents. arXiv preprint arXiv:2609.36043, Sept. 2026. doi: 10.48550/arXiv.2609.36043.
      URL https://arxiv.org/abs/2609.36043. First posted 28 September 2026.
[352] Y. Wang, T. Xie, K. Shen, M. Wang, and L. Yang. RLAnything: Forge environment, policy, and reward model
      in completely dynamic RL system. arXiv preprint arXiv:2602.02488, 2026. URL https://arxiv.org/abs/2602
      .02488.
[353] Y. Wang, Z. Zhang, M. Chi, K. Yu, Y. Li, M. Peng, B. Tong, C. Zhang, Y. Zhou, and J. Li. EvoMemBench:
      Benchmarking agent memory from a self-evolving perspective. arXiv preprint arXiv:2605.18421, 2026. doi:
      10.48550/arXiv.2605.18421. URL https://arxiv.org/abs/2605.18421.
[354] Y. Wang, H. Zhu, Z. Hu, Y. Yuan, Z. Chen, S. Senthil, H. Hajishirzi, Y. Tsvetkov, N. A. Smith, P. Dasigi, and
      T. Xiao. Rethinking the evaluation of harness evolution for agents. arXiv preprint arXiv:2607.12227, 2026. doi:
      10.48550/arXiv.2607.12227. URL https://arxiv.org/abs/2607.12227.
[355] Z. Wang and Y. Gao. JEV as a judge for agent trace security: An empirical comparison with generative LLM
      judges. arXiv preprint arXiv:2609.34862, 2026. URL https://arxiv.org/abs/2609.34862.
[356] Z. Wang, G. Neubig, and D. Fried. TroVE: Inducing verifiable and efficient toolboxes for solving programmatic
      tasks. In Proceedings of the 41st International Conference on Machine Learning, volume 235 of Proceedings of
      Machine Learning Research, pages 51177–51191. PMLR, 2024. URL https://proceedings.mlr.press/v235/wan
      g24az.html.
[357] Z. Wang, X. Wang, S. Ye, J. Li, S. Chen, Y. Shi, R. Wang, J. Zhang, C. Wang, K. Wu, M. Qi, K. Cai, X. Gu, and
      Z. Zheng. RSIHub: A composable framework for agent-evolution methods. arXiv preprint arXiv:2610.32253,
      2026. URL https://arxiv.org/abs/2610.32253.
[358] Z. Wang, C. Xu, B. Liu, Y. Wang, S. Han, Z. Yao, H. Yao, and Y. He. Agent world model: Infinity synthetic
      environments for agentic reinforcement learning. In Proceedings of the 43rd International Conference on Machine
      Learning, volume 306 of Proceedings of Machine Learning Research, pages 131469–131511. PMLR, 2026. URL
      https://proceedings.mlr.press/v306/wang26jh.html.
[359] Z. Wang, M. Yan, J. Bi, S. Yan, V. Tresp, and Y. Ma. MetaSkill-Evolve: Recursive self-improvement of LLM
      agents via two-timescale meta-skill evolution. arXiv preprint arXiv:2607.05297, 2026. doi: 10.48550/arXiv.260
      7.05297. URL https://arxiv.org/abs/2607.05297.
[360] Z. Z. Wang, A. Gandhi, G. Neubig, and D. Fried. Inducing programmatic skills for agentic tasks. In Conference
      on Language Modeling, 2025. URL https://openreview.net/forum?id=lsAY6fWsog.




                                                         55
[361] T. Wei, N. Sachdeva, B. Coleman, Z. He, Y. Bei, X. Ning, M. Ai, Y. Li, J. He, E. H. Chi, C. Wang, S. Chen,
      F. Pereira, W.-C. Kang, and D. Z. Cheng. Evo-Memory: Benchmarking LLM agent test-time learning with
      self-evolving memory. arXiv preprint arXiv:2511.20857, 2025. doi: 10.48550/arXiv.2511.20857. URL https:
      //arxiv.org/abs/2511.20857.
[362] Y. Wei, O. Duchenne, J. Copet, Q. Carbonneaux, L. Zhang, D. Fried, G. Synnaeve, R. Singh, and S. I. Wang.
      SWE-RL: Advancing LLM reasoning via reinforcement learning on open software evolution. arXiv preprint
      arXiv:2502.18449, 2025. doi: 10.48550/arXiv.2502.18449. URL https://arxiv.org/abs/2502.18449.
[363] Y. Wei, Z. Huang, R. Xu, H. Wang, and W. W. Xing. EvoMAS: Heuristics in the loop—evolving smarter
      agentic workflows. In T. Zhang, M. Dudik, M. Jaggi, A. Agarwal, S. Li, D. Schuurmans, J. Zhu, F. Berkenkamp,
      H. Dong, and A. Bietti, editors, Proceedings of the 43rd International Conference on Machine Learning, volume
      306 of Proceedings of Machine Learning Research, pages 133736–133763. PMLR, 06–11 Jul 2026. URL https:
      //proceedings.mlr.press/v306/wei26m.html.
[364] Y. Wei, Z. Sun, E. Mcmilin, J. Gehring, D. W. Zhang, G. Synnaeve, D. Fried, L. Zhang, and S. Wang. Toward
      training superintelligent software agents through self-play SWE-RL. In Proceedings of the 43rd International
      Conference on Machine Learning, volume 306 of Proceedings of Machine Learning Research, pages 134075–
      134095. PMLR, 2026. URL https://proceedings.mlr.press/v306/wei26x.html.
[365] Z. Wei, W. Yao, B. Peng, D. Wang, Q. Wu, H. Cheng, Y. Meng, and J. Gao. Self-evolving coding agents via
      harness-policy optimization. arXiv preprint arXiv:2610.22791, 2026. URL https://arxiv.org/abs/2610.22791.
[366] X. Wen and B. Wang. D-World: An explicit world-language-action model with recursive self-improvement under
      dual control. arXiv preprint arXiv:2610.17114, 2026. URL https://arxiv.org/abs/2610.17114.
[367] Z. Weng, A. Antoniades, D. Nathani, Z. Zhang, X. Pu, and X. E. Wang. Group-evolving agents: Open-ended
      self-improvement via experience sharing. arXiv preprint arXiv:2602.04837, 2026. URL https://arxiv.org/ab
      s/2602.04837.
[368] P. Whitfill and C. Wu. Will compute bottlenecks prevent an intelligence explosion?       arXiv preprint
      arXiv:2507.23181, 2025. doi: 10.48550/arXiv.2507.23181. URL https://arxiv.org/abs/2507.23181.
[369] H. Wijk, T. Lin, J. Becker, S. Jawhar, N. Parikh, T. Broadley, L. Chan, M. Chen, J. Clymer, J. Dhyani,
      E. Ericheva, K. Garcia, B. Goodrich, N. Jurkovic, H. Karnofsky, M. Kinniment, A. Lajko, S. Nix, L. Sato,
      W. Saunders, M. Taran, B. West, and E. Barnes. RE-Bench: Evaluating frontier AI R&D capabilities of language
      model agents against human experts. arXiv preprint arXiv:2411.15114, 2024. doi: 10.48550/arXiv.2411.15114.
      URL https://arxiv.org/abs/2411.15114.
[370] B. Wu, E. Meij, and E. Yilmaz. Beyond static toolsets: Self-evolving LLM tool agents via continual docu-
      mentation adaptation. In Findings of the Association for Computational Linguistics: ACL 2026, pages 21519–
      21539. Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026.f indings- acl.1082. URL
      https://aclanthology.org/2026.findings-acl.1082/.
[371] D. Wu, H. Wang, W. Yu, Y. Zhang, K.-W. Chang, and D. Yu. LongMemEval: Benchmarking chat assistants on
      long-term interactive memory. arXiv preprint arXiv:2410.10813, 2024. doi: 10.48550/arXiv.2410.10813. URL
      https://arxiv.org/abs/2410.10813.
[372] J. Wu, J. Zhu, M. Hu, F. Liu, and J. Pan. MedRSI: Recursive self-improvement for medical agents via clinically
      aligned self-evolution. arXiv preprint arXiv:2609.24838, 2026. URL https://arxiv.org/abs/2609.24838.
[373] S. Wu, J. Ren, Y. Li, H.-S. Li, C. Yang, X. Ma, Y. Zhang, W. Gu, J. Yang, R. Batista-Navarro, C. Zhang, X. Liu,
      M. Zhou, B. Dai, and C. Lin. ModularRSI: Modular and generalizable recursive harness self-improvement. arXiv
      preprint arXiv:2609.14857, Oct. 2026. doi: 10.48550/arXiv.2609.14857. URL https://arxiv.org/abs/2609.1
      4857. Revised 9 October 2026; first posted 14 September 2026.
[374] T. Wu, W. Yuan, O. Golovneva, J. Xu, Y. Tian, J. Jiao, J. E. Weston, and S. Sukhbaatar. Meta-rewarding lan-
      guage models: Self-improving alignment with LLM-as-a-Meta-Judge. In Proceedings of the 2025 Conference on
      Empirical Methods in Natural Language Processing, pages 11537–11554. Association for Computational Linguis-
      tics, 2025. doi: 10.18653/v1/2025.emnlp-main.583. URL https://aclanthology.org/2025.emnlp-main.583/.
[375] W. Wu. Kepler: Auditable world models for ARC-AGI-3. arXiv preprint arXiv:2610.00834, 2026. URL
      https://arxiv.org/abs/2610.00834.




                                                         56
[376] W. Wu, M. Fu, J. You, K. Zhou, S. Liu, A. Salvi, Y. Lin, C. Zhang, X. Lan, J. Zhu, Y. Zhong, Q. She, and
      B. Huang. RSIGame: Autonomous agentic game development with recursive self-improvement. arXiv preprint
      arXiv:2609.39045, 2026. URL https://arxiv.org/abs/2609.39045.
[377] X. Wu, S. Yin, Y. Kang, X. Zhang, Q. Xu, Z. Chen, and W. Zhang. SGM: A statistical Godel machine for risk-
      controlled recursive self-modification. arXiv preprint arXiv:2510.10232, 2025. doi: 10.48550/arXiv.2510.10232.
      URL https://arxiv.org/abs/2510.10232.
[378] X. Wu, C. Yang, H. Liu, X. Lin, Z. Shi, H. Zhou, X. Jiang, C. Xu, J. Li, and J. Guo. Envs-FORGE: Frontier-
      optimized reward-grounded environment synthesis for agent RL. arXiv preprint arXiv:2608.14312, 2026. doi:
      10.48550/arXiv.2608.14312. URL https://arxiv.org/abs/2608.14312.
[379] Y. Wu, Y. Peng, Y. Chen, J. Ruan, Z. Zhuang, C. Yang, J. Zhang, M. Chen, Y. Tseng, Z. Yu, L. Chen, Y. Zhai,
      B. Liu, C. Wu, and Y. Luo. AutoWebWorld: Synthesizing infinite verifiable web environments via finite state
      machines. In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings
      of Machine Learning Research, pages 136647–136675. PMLR, 2026. URL https://proceedings.mlr.press/v3
      06/wu26ar.html.
[380] Y. Wu, Y. Yang, L. Zhou, S. Han, H. Wang, Z. Tang, X. Zhu, W. Zheng, M. Pan, X. Zhou, and F. Wu. Breaking
      the environment wall: A unified framework for preparing and evolving agent-native environments. arXiv preprint
      arXiv:2609.29773, 2026. URL https://arxiv.org/abs/2609.29773.
[381] Y. Wu, J. Zhang, J. Shi, X. Lei, Q. Gu, Y. Zhang, Z. Wang, C. He, C. Huang, M. Song, Z. Zeng, S. Wang,
      J. Liu, Y. Shi, J. Liu, S. Yan, W. Huang, G. Zhang, and W. Zhang. HarnessDev: Can LLMs create and evolve
      their own agent harness? arXiv preprint arXiv:2609.01437, 2026. doi: 10.48550/arXiv.2609.01437. URL
      https://arxiv.org/abs/2609.01437.
[382] B. Xia, M. Hu, S. Wang, J. Jin, W. Jiao, Y. Lu, K. Li, and P. Luo. Tool-Genesis: A task-driven tool creation
      benchmark for self-evolving language agent. arXiv preprint arXiv:2603.05578, 2026. doi: 10.48550/arXiv.2603.
      05578. URL https://arxiv.org/abs/2603.05578.
[383] C. S. Xia, Y. Deng, S. Dunn, and L. Zhang. Agentless: Demystifying LLM-based software engineering agents.
      arXiv preprint arXiv:2407.01489, 2024. doi: 10.48550/arXiv.2407.01489. URL https://arxiv.org/abs/2407.0
      1489.
[384] P. Xia, J. Chen, H. Wang, J. Liu, K. Zeng, Y. Wang, S. Han, Y. Zhou, X. Zhao, H. Chen, Z. Zheng, C. Xie,
      and H. Yao. SkillRL: Evolving agents via recursive skill-augmented reinforcement learning. arXiv preprint
      arXiv:2602.08234, 2026. doi: 10.48550/arXiv.2602.08234. URL https://arxiv.org/abs/2602.08234.
[385] P. Xia, R. Han, Z. Wang, Y. Chen, Y. Zhuang, Y. Lee, C. Huang, H. Yu, Z. CuiZhu, Y. Ming, H. Yao,
      B. Gokturk, T. Pfister, and C.-Y. Lee. RRSI: Regularized recursive self-improvement of agent harnesses. arXiv
      preprint arXiv:2609.24972, 2026. doi: 10.48550/arXiv.2609.24972. URL https://arxiv.org/abs/2609.24972.
[386] S. Xia, Y. Zhang, A. Chen, S. Wu, S. Yuan, and Y. Xiao. From AI assistant to AI scientist: Autonomous
      discovery of LLM-RL algorithms with LLM agents. arXiv preprint arXiv:2603.23951, 2026. doi: 10.48550/arX
      iv.2603.23951. URL https://arxiv.org/abs/2603.23951.
[387] H. Xiang, Q. Tang, L. Yu, Y. Lu, X. Han, B. He, L. Sun, B. Yu, P. Wang, H. Lin, and D. Liu. Verifiable environ-
      ments are LEGO bricks: Recursive composition for reasoning generalization. arXiv preprint arXiv:2606.12373,
      2026. URL https://arxiv.org/abs/2606.12373.
[388] Z. Xiang, Z. Chen, Y. Tang, Z. Wei, R. Ning, Y. Lin, Q. Zhang, and J. Su. MemSyco-Bench: Benchmarking
      sycophancy in agent memory. arXiv preprint arXiv:2607.01071, 2026. URL https://arxiv.org/abs/2607.01071.
[389] Z. Xiang, Y. Tang, Z. Liu, J. Chen, Z. Chen, Q. Hu, Y. Zhang, W. Grant, Q. Zhang, and J. Su. Evomemstate:
      Evolving memory state for personal agents, 2026. URL https://arxiv.org/abs/2611.03743.
[390] Z. Xiang, C. Yang, Z. Chen, Z. Wei, Y. Tang, Z. Teng, Z. Peng, Z. Li, C. Huang, Y. He, et al. A systematic survey
      of self-evolving agents: From model-centric to environment-driven co-evolution. Available at SSRN 6626878,
      2026. doi: 10.2139/ssrn.6626878. URL https://ssrn.com/abstract=6626878.
[391] T. Xie, D. Zhang, J. Chen, X. Li, S. Zhao, R. Cao, T. J. Hua, Z. Cheng, D. Shin, F. Lei, Y. Liu, Y. Xu, S. Zhou,
      S. Savarese, C. Xiong, V. Zhong, and T. Yu. OSWorld: Benchmarking multimodal agents for open-ended tasks
      in real computer environments. arXiv preprint arXiv:2404.07972, 2024. doi: 10.48550/arXiv.2404.07972. URL
      https://arxiv.org/abs/2404.07972.



                                                          57
[392] W. Xie, K. Feng, S. Fu, Y. Liu, X. Yue, and S. Zheng. ReTerm: Recovery training for self-improving terminal
      agents. arXiv preprint arXiv:2610.18484, 2026. doi: 10.48550/arXiv.2610.18484. URL https://arxiv.org/ab
      s/2610.18484.
[393] H. Xin, Z. Ren, J. Song, Z. Shao, W. Zhao, H. Wang, B. Liu, L. Zhang, X. Lu, Q. Du, W. Gao, H. Zhang, Q. Zhu,
      D. Yang, Z. Gou, Z. Wu, F. Luo, and C. Ruan. DeepSeek-Prover-V1.5: Harnessing proof assistant feedback for
      reinforcement learning and Monte-Carlo tree search. In International Conference on Learning Representations,
      volume 2025, pages 72274–72303, 2025. URL https://proceedings.iclr.cc/paper_files/paper/2025/file/b3
      b55c366d641c07180c40e4f978f311-Paper-Conference.pdf.
[394] H. Xin, X. Li, Z. Liu, Y. Yan, S. Wang, C. Yang, Y. Gu, G. Yu, and M. Sun. MetaMem: Evolving meta-memory
      for knowledge utilization through self-reflective symbolic optimization. arXiv preprint arXiv:2602.11182, 2026.
      URL https://arxiv.org/abs/2602.11182.
[395] T. Xiong, X. Hu, Y. Chen, Y. Liu, C. Wu, P. Gao, W. Liu, J. Luan, and S. Zhang. GUI-PRA: Process
      reward agent for GUI tasks. arXiv preprint arXiv:2509.23263, 2025. doi: 10.48550/arXiv.2509.23263. URL
      https://arxiv.org/abs/2509.23263v3.
[396] T. Xiong, Z. Yang, X. Wang, C.-C. Lin, R. Ma, K. Lin, Z. Wang, L. Li, C. Liu, R. Chen, R. Duraiswami,
      H. Huang, and L. Wang. Rubrics as visual-repair context for self-evolving UI-to-Code generation. arXiv
      preprint arXiv:2608.24138, 2026. URL https://arxiv.org/abs/2608.24138.
[397] C. Xu, C. Xiao, Z. Peng, X. Wang, and Y. Cao. SCALER: Synthetic scalable adaptive learning environment
      for reasoning. In Findings of the Association for Computational Linguistics: ACL 2026, pages 31905–31923.
      Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026.f indings-acl.1596. URL https:
      //aclanthology.org/2026.findings-acl.1596/.
[398] J. Xu, Z. Chen, Z. Peng, Z. Lin, W. Yuan, J. Chen, S. Li, and E. Ngai. Beyond successor accuracy: State
      retention for recursive self-improvement in recommendation. arXiv preprint arXiv:2610.07105, 2026. URL
      https://arxiv.org/abs/2610.07105.
[399] M. Xu, Z. Wang, M. Deng, Z. Li, Z. Yang, X. Zhu, Y. Liu, B. Zhu, B. Huang, C. Chen, H. Deng, F. Mi, L. Shang,
      X. Zeng, and Z. Guo. EnvFactory: Scaling tool-use agents via executable environments synthesis and robust
      RL. arXiv preprint arXiv:2605.18703, 2026. URL https://arxiv.org/abs/2605.18703.
[400] W. Xu, Z. Liang, K. Mei, H. Gao, J. Tan, and Y. Zhang. A-MEM: Agentic memory for LLM agents. In
      Advances in Neural Information Processing Systems, volume 38, 2025. doi: 10.52202/085713-0593. URL
      https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstrac
      t-Conference.html.
[401] X. Xu, K. Cheng, H. Wang, Y. Huang, Y. Xiao, Z. Chen, Z. Zhong, X. Liu, Y. Li, Q. Li, H. Lv, J. Zhang, J. Jiang,
      and Z. Lin. Drafting agents, not just tokens: Speculative recursive self-improvement for agentic systems. arXiv
      preprint arXiv:2610.16491, 2026. doi: 10.48550/arXiv.2610.16491. URL https://arxiv.org/abs/2610.16491.
[402] Z. Xu, Q. Lu, Q. Zhang, L. Qiu, I. Hong, C. Yu, W. Yao, Y. Liu, H. Jiang, L. Li, H. Yun, and T. Zhao. Ask a
      strong LLM judge when your reward model is uncertain. In Advances in Neural Information Processing Systems,
      2025. doi: 10.48550/arXiv.2510.20369. URL https://arxiv.org/abs/2510.20369v1.
[403] S. Xue, Z. Ding, Y. Shen, Y. Wang, Z. Yin, Y. Wu, Y. Chen, M. Wang, and L. Yang. PAST-Bench: Benchmark-
      ing the foundations of recursive self-improvement in personal agents. arXiv preprint arXiv:2608.04003, 2026.
      doi: 10.48550/arXiv.2608.04003. URL https://arxiv.org/abs/2608.04003.
[404] S. Xue, J. Zhong, Z. Nan, W. Li, Z. Yu, J. Ding, Q. Gao, P. Zhan, Y. Zhang, T. Cheng, Z. Yin, Y. Wu, and
      L. Yang. ScienceBuddy: Recursive-in-recursive self-improvement for interactive scientific agents. arXiv preprint
      arXiv:2609.17523, 2026. URL https://arxiv.org/abs/2609.17523.
[405] Y. Yamada, R. T. Lange, C. Lu, S. Hu, C. Lu, J. Foerster, J. Clune, and D. Ha. The AI Scientist-v2: Workshop-
      level automated scientific discovery via agentic tree search. arXiv preprint arXiv:2504.08066, 2025. doi: 10.485
      50/arXiv.2504.08066. URL https://arxiv.org/abs/2504.08066.
[406] S. Yan, X. Yang, Z. Huang, E. Nie, Z. Ding, Z. Li, X. Ma, J. Bi, K. Kersting, J. Z. Pan, H. Schuetze, V. Tresp, and
      Y. Ma. Memory-R1: Enhancing large language model agents to manage and utilize memories via reinforcement
      learning. In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume
      1: Long Papers), pages 12805–12825. Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026
      .acl-long.583. URL https://aclanthology.org/2026.acl-long.583/.


                                                           58
[407] J. Yang, C. E. Jimenez, A. Wettig, K. Lieret, S. Yao, K. Narasimhan, and O. Press. SWE-agent: Agent-
      computer interfaces enable automated software engineering. In Advances in Neural Information Processing
      Systems, volume 37, 2024. doi: 10.52202/079017-1601. URL https://proceedings.neurips.cc/paper_files/p
      aper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html.
[408] J. Yang, K. Lieret, C. E. Jimenez, A. Wettig, K. Khandpur, Y. Zhang, B. Hui, O. Press, L. Schmidt, and
      D. Yang. SWE-smith: Scaling data for software engineering agents. arXiv preprint arXiv:2504.21798, 2025. doi:
      10.48550/arXiv.2504.21798. URL https://arxiv.org/abs/2504.21798.
[409] J. Yang, C. Jiang, Y. Fu, T. Luo, C. Ren, W. Wang, K. Zhao, H. Liu, Y. Zuo, Y. Wang, Y. Fan, K. Tian, Z. Yuan,
      X. Lin, L. Sheng, R. Qiang, G. Jia, X. Lv, E. Hua, D. Lei, Y. Sun, N. Ding, B. Zhou, and K. Zhang. Frontis-MA1:
      Training an AI4AI model towards recursive self-improvement in machine learning engineering. arXiv preprint
      arXiv:2607.28568, 2026. doi: 10.48550/arXiv.2607.28568. URL https://arxiv.org/abs/2607.28568.
[410] J. Yang, I. Kong, and Y. Jo. SelfSearch: Reward-free search for self-improving agents. arXiv preprint
      arXiv:2609.37968, 2026. doi: 10.48550/arXiv.2609.37968. URL https://arxiv.org/abs/2609.37968.
[411] J. Yang, Z. Li, Y. Shi, Z. Li, R. Wang, R. Zhou, H. Mi, S. Yan, and L. Liang. Terminal-RSI: Recursive self-
      improving terminal agents via recursive self-rewrite and policy-refine. arXiv preprint arXiv:2610.22192, 2026.
      URL https://arxiv.org/abs/2610.22192.
[412] S. Yang, Z. Ma, T. Huang, Y. Hu, Y. Wang, and X. Chu. CoEvolve: Training LLM agents via agent-data
      mutual evolution. In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics
      (Volume 1: Long Papers), pages 23015–23036. Association for Computational Linguistics, 2026. doi: 10.18653
      /v1/2026.acl-long.1055. URL https://aclanthology.org/2026.acl-long.1055/.
[413] W. Yang, S. Li, Y. Qin, Y. Wang, M. Wang, S. Li, T. Yang, J. Li, J. Thomason, X. Ma, and Y. Zhao.
      SynCo: Data synthesis co-training for self-evolving LLMs via multi-agent reinforcement learning. arXiv preprint
      arXiv:2610.11345, 2026. URL https://arxiv.org/abs/2610.11345.
[414] Y. Yang, Z. Gong, W. Huang, Q. Yang, Z. Zhou, Z. Huang, Y. Li, X. Gao, Q. Dai, B. Liu, K. Qiu, Y. Yang,
      D. Chen, X. Yang, and C. Luo. SkillOpt: Executive strategy for self-evolving agent skills. arXiv preprint
      arXiv:2605.23904, 2026. URL https://arxiv.org/abs/2605.23904.
[415] Y. Yang, J. Li, Q. Pan, B. Zhan, Y. Cai, L. Du, J. Zhou, K. Chen, Q. Chen, X. Li, B. Zhang, and L. He.
      AutoSkill: Experience-driven lifelong learning via skill self-evolution. arXiv preprint arXiv:2603.01145, 2026.
      doi: 10.48550/arXiv.2603.01145. URL https://arxiv.org/abs/2603.01145.
[416] Y. Yang, J. Lu, Y. Deng, A. Yang, P. Yu, T. Yu, and F. Zhang. ToolCPT: Improving tool utilization in LLM
      agents via continuous pre-training. In Findings of the Association for Computational Linguistics: ACL 2026,
      pages 15830–15856. Association for Computational Linguistics, 2026. doi: 10.18653/v1/2026.findings-acl.776.
      URL https://aclanthology.org/2026.findings-acl.776/.
[417] S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao. ReAct: Synergizing reasoning and
      acting in language models. In International Conference on Learning Representations, 2023. URL https://open
      review.net/forum?id=WE_vluYUL-X.
[418] S. Yao, N. Shinn, P. Razavi, and K. Narasimhan. τ -bench: A benchmark for tool-agent-user interaction in
      real-world domains. arXiv preprint arXiv:2406.12045, 2024. doi: 10.48550/arXiv.2406.12045. URL https:
      //arxiv.org/abs/2406.12045.
[419] S. Ye, D. Kim, S. Kim, H. Hwang, S. Kim, Y. Jo, J. Thorne, J. Kim, and M. Seo. FLASK: Fine-grained language
      model evaluation based on alignment skill sets. In International Conference on Learning Representations, 2024.
      doi: 10.48550/arXiv.2307.10928. URL https://arxiv.org/abs/2307.10928v4.
[420] X. Yin, X. Wang, L. Pan, L. Lin, X. Wan, and W. Y. Wang. Gödel Agent: A self-referential agent framework for
      recursively self-improvement. In Proceedings of the 63rd Annual Meeting of the Association for Computational
      Linguistics (Volume 1: Long Papers), pages 27890–27913. Association for Computational Linguistics, 2025. doi:
      10.18653/v1/2025.acl-long.1354. URL https://aclanthology.org/2025.acl-long.1354/.
[421] Z. Ying, X. Wu, H. Wu, X. Zheng, H. Cheng, X. Shi, and J. Guo. Skilljack: Persistent skill backdoors in
      self-evolving agents, 2026. URL https://arxiv.org/abs/2608.03509.




                                                         59
[422] K. Yoshida, S. Kuroki, Y. Imajuku, T. Nakamura, R. Iwai, H. Goda, and T. Akiba. Feedback-to-Rubrics:
      Can we learn expert criteria from inline comments? arXiv preprint arXiv:2605.29857, 2026. URL https:
      //arxiv.org/abs/2605.29857.
[423] S. Yu, N. Tomlin, M. Abdulhai, X. Lu, D. Chong, A. Hou, D. Soylu, S. Levine, C. D. Manning, and W. Shi.
      One frozen simulator is not enough: Simulator collapse in multi-agent RL. arXiv preprint arXiv:2608.12253,
      2026. URL https://arxiv.org/abs/2608.12253.
[424] T. Yu, D. Quillen, Z. He, R. Julian, A. Narayan, H. Shively, A. Bellathur, K. Hausman, C. Finn, and S. Levine.
      Meta-World: A benchmark and evaluation for multi-task and meta reinforcement learning. arXiv preprint
      arXiv:1910.10897, 2019. doi: 10.48550/arXiv.1910.10897. URL https://arxiv.org/abs/1910.10897.
[425] T. Yu, Z. Luo, Y. Long, Y. Lu, Y. Zhou, Y. Gong, S. Cao, Y. Wu, H. Jin, Z. Zhang, Y. Yang, J. Zhu, Y. Hou,
      X. Wang, H. Yi, J. Liu, S. Wang, N. Duan, Y. Huang, L. Wang, T. Huang, and Y. Zou. When non-adversarial
      noise hurts learning: Benchmarking skill self-evolution in agents. arXiv preprint arXiv:2610.19910, 2026. doi:
      10.48550/arXiv.2610.19910. URL https://arxiv.org/abs/2610.19910.
[426] T. Yu, Z. Ou, Y. Shen, X. Li, Y. Liu, O. K. Susladkar, F. Wang, and I. Lourentzou. CoDA: Co-evolution of data
      engines and action policies. arXiv preprint arXiv:2610.22362, 2026. URL https://arxiv.org/abs/2610.22362.
[427] Y. Yu, L. Yao, Y. Xie, Q. Tan, J. Feng, Y. Li, and L. Wu. Agentic memory: Learning unified long-term and
      short-term memory management for large language model agents. In Proceedings of the 64th Annual Meeting
      of the Association for Computational Linguistics (Volume 1: Long Papers), pages 21457–21483. Association for
      Computational Linguistics, 2026. doi: 10.18653/v1/2026.acl-long.981. URL https://aclanthology.org/2026.
      acl-long.981/.
[428] Y. Yu, B. Zhu, J. Li, J. Wang, S. Zhou, and J. Chen. ReTrace: Cross-stage failure attribution for self-improving
      robotic manipulation. arXiv preprint arXiv:2610.15814, 2026. doi: 10.48550/arXiv.2610.15814. URL https:
      //arxiv.org/abs/2610.15814.
[429] L. Yuan, Y. Chen, X. Wang, Y. R. Fung, H. Peng, and H. Ji. CRAFT: Customizing LLMs by creating and
      retrieving from specialized toolsets. In International Conference on Learning Representations, 2024. URL
      https://openreview.net/forum?id=G0vdDSt9XM.
[430] W. Yuan, R. Y. Pang, K. Cho, X. Li, S. Sukhbaatar, J. Xu, and J. E. Weston. Self-rewarding language models.
      In Proceedings of the 41st International Conference on Machine Learning, volume 235, pages 57905–57923, 2024.
      URL https://proceedings.mlr.press/v235/yuan24d.html.
[431] M. Yue, Z. Liu, L. Yang, J. Zhang, Z. Liu, H. Chen, Z. Yao, S. Savarese, C. Xiong, S. Heinecke, and
      H. Wang. ToolLibGen: Scalable automatic tool creation and aggregation for LLM reasoning. arXiv preprint
      arXiv:2510.07768, 2025. doi: 10.48550/arXiv.2510.07768. URL https://arxiv.org/abs/2510.07768.
[432] A. Zala, J. Cho, H. Lin, J. Yoon, and M. Bansal. EnvGen: Generating and adapting environments via LLMs for
      training embodied agents. In First Conference on Language Modeling, 2024. doi: 10.48550/arXiv.2403.12014.
      URL https://arxiv.org/abs/2403.12014.
[433] E. Zelikman, Y. Wu, J. Mu, and N. Goodman. STaR: Bootstrapping reasoning with reasoning. In Advances in
      Neural Information Processing Systems, volume 35, 2022. doi: 10.52202/068431-1126. URL https://proceeding
      s.neurips.cc/paper_files/paper/2022/hash/639a9a172c044fbb64175b5fad42e9a5-Abstract-Conference.html.
[434] E. Zelikman, G. Harik, Y. Shao, V. Jayasiri, N. Haber, and N. D. Goodman. Quiet-STaR: Language models
      can teach themselves to think before speaking. In Conference on Language Modeling, 2024. URL https:
      //openreview.net/forum?id=oRXPiSOGH9.
[435] E. Zelikman, E. Lorch, L. Mackey, and A. T. Kalai. Self-taught optimizer (STOP): Recursively self-improving
      code generation. In First Conference on Language Modeling, 2024. doi: 10.48550/arXiv.2310.02304. URL
      https://arxiv.org/abs/2310.02304.
[436] A. Zeng, M. Liu, R. Lu, B. Wang, X. Liu, Y. Dong, and J. Tang. AgentTuning: Enabling generalized agent
      abilities for LLMs. In Findings of the Association for Computational Linguistics: ACL 2024, pages 3053–3077.
      Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.f indings- acl.181. URL https:
      //aclanthology.org/2024.findings-acl.181/.




                                                         60
[437] Y. Zeng, W. Lu, L. Liu, S. Li, Z. Qu, C. Zhu, S. Li, Z. Tan, M. Liu, H. Zhao, Z. Zhou, and J. Wu. LOGIGEN:
      Logic-driven generation of verifiable agentic tasks. arXiv preprint arXiv:2603.00540, 2026. URL https://arxi
      v.org/abs/2603.00540.
[438] Z. Zeng, H. Ivison, Y. Wang, L. Yuan, S. S. Li, Z. Ye, S. Li, J. He, R. Zhou, T. Chen, C. Zhao, Y. Tsvetkov, S. S.
      Du, N. Jaques, H. Peng, P. W. Koh, and H. Hajishirzi. RLVE: Scaling up reinforcement learning for language
      models with adaptive verifiable environments. In Proceedings of the 43rd International Conference on Machine
      Learning, volume 306 of Proceedings of Machine Learning Research, pages 153406–153428. PMLR, 2026. URL
      https://proceedings.mlr.press/v306/zeng26j.html.
[439] C. Zhang, Y. Cheng, S. Hu, C. Xiao, Y. Mao, and D. Roth. Training needs trustworthy worlds: Verified
      synthetic web environments for agent learning. arXiv preprint arXiv:2608.21898, 2026. URL https://arxiv.or
      g/abs/2608.21898.
[440] D. Zhang, S. Zhoubian, Z. Hu, Y. Yue, Y. Dong, and J. Tang. ReST-MCTS*: LLM self-training via process
      reward guided tree search. In Advances in Neural Information Processing Systems, volume 37, 2024. doi:
      10.52202/079017-2066. URL https://proceedings.neurips.cc/paper_files/paper/2024/hash/76ec4dc30e9fa
      af0e4b6093eaa377218-Abstract-Conference.html.
[441] F. Zhang, H. Wu, J. Wu, H. Qu, Z. Lian, X. Luo, Y. Zheng, B. Zhang, H. Li, and P.-A. Heng. RSIPO: Recursive
      self-improving policy optimization for agentic reinforcement learning via skill-policy co-evolution. arXiv preprint
      arXiv:2610.15772, 2026. URL https://arxiv.org/abs/2610.15772.
[442] G. Zhang, Y. Yue, Z. Li, S. Yun, G. Wan, K. Wang, D. Cheng, J. X. Yu, and T. Chen. Cut the crap: An
      economical communication pipeline for LLM-based multi-agent systems. arXiv preprint arXiv:2410.02506, 2024.
      doi: 10.48550/arXiv.2410.02506. URL https://arxiv.org/abs/2410.02506.
[443] G. Zhang, K. Chen, G. Wan, H. Chang, H. Cheng, K. Wang, S. Hu, and L. Bai. EvoFlow: Evolving diverse
      agentic workflows on the fly. arXiv preprint arXiv:2502.07373, 2025. doi: 10.48550/arXiv.2502.07373. URL
      https://arxiv.org/abs/2502.07373.
[444] G. Zhang, L. Lu, F. Xie, K. Zhu, J. Wang, Z. Xie, Z. Yu, Z. Liu, Z. Sun, Q. Li, Y. Liao, H. Chang, X. Hu,
      Q. Ren, W. Zhou, C. Hu, Y. Deng, and S. Yan. JIT-Agent: Scaling harness intelligence via just-in-time
      harness evolution. arXiv preprint arXiv:2608.25593, 2026. doi: 10.48550/arXiv.2608.25593. URL https:
      //arxiv.org/abs/2608.25593.
[445] G. Zhang, H. Ren, C. Zhan, J. Wang, H. Zhu, W. Zhou, and S. Yan. MemEvolve: Meta-evolution of agent
      memory systems. In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of
      Proceedings of Machine Learning Research, pages 158215–158234. PMLR, 2026. URL https://proceedings.ml
      r.press/v306/zhang26fa.html.
[446] H. Zhang, M. Chen, D. Zhou, C. Lv, S. Cui, F. Wu, and S. Zhou. RSIFlow: Adaptive self-improvement workflows
      with an evolving meta-agent. arXiv preprint arXiv:2610.21791, 2026. URL https://arxiv.org/abs/2610.21791.
[447] H. Zhang, S. Fan, H. P. Zou, Y. Chen, Z. Wang, J. Zhou, C. Li, W.-C. Huang, Y. Yao, K. Zheng, X. S. Liu,
      X. Li, and P. S. Yu. CoEvoSkills: Self-evolving agent skills via co-evolutionary verification. In Conference on
      Language Modeling, 2026. URL https://arxiv.org/abs/2604.01687. Accepted at COLM 2026; bibliographic
      metadata from the authors’ arXiv record.
[448] H. Zhang, Q. Long, J. Bao, T. Feng, W. Zhang, H. Yue, and W. Wang. MemSkill: Learning and evolving
      memory skills for self-evolving agents. arXiv preprint arXiv:2602.02474, 2026. doi: 10.48550/arXiv.2602.02474.
      URL https://arxiv.org/abs/2602.02474.
[449] H. Zhang, S. Zhang, K. Li, C. Zhang, Y. Chen, Y. Zhang, L. Bai, and S. Hu. Self-Harness: Harnesses that
      improve themselves. arXiv preprint arXiv:2606.09498, 2026. doi: 10.48550/arXiv.2606.09498. URL https:
      //arxiv.org/abs/2606.09498.
[450] J. Zhang, Y. Peng, F. Kong, C. Yang, Y. Wu, Z. Yu, J. Xiang, J. Ruan, J. Wang, M. Song, H. Liu, X. Tang, B. Liu,
      C. Wu, and Y. Luo. AutoEnv: Automated environments for measuring cross-environment agent learning. arXiv
      preprint arXiv:2511.19304, 2025. doi: 10.48550/arXiv.2511.19304. URL https://arxiv.org/abs/2511.19304.
[451] J. Zhang, J. Xiang, Z. Yu, F. Teng, X. Chen, J. Chen, M. Zhuge, X. Cheng, S. Hong, J. Wang, B. Zheng, B. Liu,
      Y. Luo, and C. Wu. AFlow: Automating agentic workflow generation. In International Conference on Learning
      Representations, 2025. doi: 10.48550/arXiv.2410.10762. URL https://arxiv.org/abs/2410.10762.



                                                           61
[452] J. Zhang, Z. Fu, Z. Xi, W. Jing, M. Chai, W. He, G. Zhang, C. Fan, C. An, W. Chen, Z. Liu, H. Pan, D. Zhu,
      T. Gui, Q. Zhang, and X. Huang. AgentV-RL: Scaling reward modeling with agentic verifier. arXiv preprint
      arXiv:2604.16004, 2026. doi: 10.48550/arXiv.2604.16004. URL https://arxiv.org/abs/2604.16004v1.
[453] J. Zhang, Y. Gu, J. Ruan, M. Song, Y. Peng, Z. Han, J. Xiang, Z. Wang, C. Yang, Y. Ouyang, B. Liu, C. Wu, and
      Y. Luo. Harnessing agentic evolution. arXiv preprint arXiv:2605.13821, 2026. doi: 10.48550/arXiv.2605.13821.
      URL https://arxiv.org/abs/2605.13821.
[454] J. Zhang, S. Hu, C. Lu, R. Lange, and J. Clune. Darwin Gödel Machine: Open-ended evolution of self-improving
      agents. In International Conference on Learning Representations (ICLR), 2026. doi: 10.48550/arXiv.2505.22954.
      URL https://iclr.cc/virtual/2026/poster/10007327.
[455] J. Zhang, B. Zhao, W. Yang, J. Foerster, J. Clune, M. Jiang, S. Devlin, and T. Shavrina. Hyperagents. arXiv
      preprint arXiv:2603.19461, 2026. doi: 10.48550/arXiv.2603.19461. URL https://arxiv.org/abs/2603.19461.
[456] L. Zhang, R. Zhou, D. Song, Z. Chen, Y. Tian, J. Yang, H. Ma, C. Li, G. Feng, X. Li, Y. Jin, and Y. Xu.
      HarnessCompass: Guiding automatic harness evolution toward generalizable and effective agent harnesses. arXiv
      preprint arXiv:2608.01918, 2026. URL https://arxiv.org/abs/2608.01918.
[457] M. Zhang, Q. Huang, Y. Li, Z. Wang, Q. Lin, X. Tang, and T. Shen. R2 flow: Recursive self-improvement via
      recursive skill evolution. arXiv preprint arXiv:2609.33867, 2026. URL https://arxiv.org/abs/2609.33867.
[458] M. Zhang, W. Liu, T. Shen, Z. Xiao, Z. Lin, Q. Xu, E. Cambria, X. Tang, and H. Luo. Scienceclaw: Bench-
      marking continual self-evolution of ai-for-science agents across the natural and social sciences, 2026. URL
      https://arxiv.org/abs/2610.08691.
[459] Q. Zhang, C. Hu, S. Upasani, B. Ma, F. Hong, V. Kamanuru, J. Rainton, C. Wu, M. Ji, H. Li, U. Thakker,
      J. Zou, and K. Olukotun. Agentic context engineering: Evolving contexts for self-improving language models.
      In International Conference on Learning Representations, 2026. URL https://arxiv.org/abs/2510.04618.
[460] S. Zhang, R. Li, S. Wang, P. Koehn, M. Yang, and D. F. Wong. HiMATE: A hierarchical multi-agent framework
      for machine translation evaluation. In Findings of the Association for Computational Linguistics: EMNLP 2025,
      pages 11121–11145. Association for Computational Linguistics, 2025. doi: 10.18653/v1/2025.findings-emnlp.593.
      URL https://aclanthology.org/2025.findings-emnlp.593/.
[461] S. Zhang, J. Wang, R. Zhou, J. Liao, Y. Feng, Z. Li, Y. Zheng, W. Zhang, Y. Wen, Z. Li, F. Xiong, Y. Qi, B. Tang,
      and M. Wen. MemRL: Self-evolving agents via runtime reinforcement learning on episodic memory. arXiv
      preprint arXiv:2601.03192, 2026. doi: 10.48550/arXiv.2601.03192. URL https://arxiv.org/abs/2601.03192.
[462] X. Zhang, G. Wang, Y. Cui, Z. Li, W. Qiu, B. Zhu, and P. He. Who grades the grader? co-evolving evaluation
      metrics and skills for self-improving LLM agents. arXiv preprint arXiv:2607.12790, 2026. doi: 10.48550/arXiv
      .2607.12790. URL https://arxiv.org/abs/2607.12790.
[463] X. Zhang, W. Zhang, S.-K. Ng, and Y. Deng. Self-evolving world models for LLM agent planning. In Findings
      of the Association for Computational Linguistics: EMNLP 2026, pages 47553–47577. Association for Computa-
      tional Linguistics, 2026. doi: 10.18653/2026.findings-emnlp.2221. URL https://aclanthology.org/2026.find
      ings-emnlp.2221/.
[464] Y. Zhang, M. Khalifa, S. Bhushan, G. D. Murphy, L. Logeswaran, J. Kim, M. Lee, H. Lee, and L. Wang. MLRC-
      Bench: Can language agents solve machine learning research challenges? arXiv preprint arXiv:2504.09702, 2025.
      doi: 10.48550/arXiv.2504.09702. URL https://arxiv.org/abs/2504.09702.
[465] Y. Zhang, T. Xu, S. Dai, Z. Shao, Q. Wu, and H. Wang. EVOCHAMBER: Test-time co-evolution of multi-agent
      system at individual, team, and population scales, 2026. URL https://arxiv.org/abs/2605.11136.
[466] Z. Zhang, K. Shi, S. Huang, A. Nie, Y. Zeng, Y. Zhao, Z. Fang, Q. Su, H. Qiu, W. Yang, Q. Ren, S. Zou,
      W. Huang, L. Chen, Z. Chen, and F. Zhao. SkillFlow: Benchmarking lifelong skill discovery and evolution
      for autonomous agents. arXiv preprint arXiv:2604.17308, 2026. doi: 10.48550/arXiv.2604.17308. URL
      https://arxiv.org/abs/2604.17308.
[467] Z. Zhang, Z. Wang, X. Zhang, Z. Guo, J. Li, B. Li, and Y. Lu. InfiniteWeb: Scalable web environment synthesis
      for GUI agent training. In Proceedings of the 64th Annual Meeting of the Association for Computational
      Linguistics (Volume 1: Long Papers), pages 28465–28492. Association for Computational Linguistics, 2026. doi:
      10.18653/v1/2026.acl-long.1313. URL https://aclanthology.org/2026.acl-long.1313/.




                                                          62
[468] A. Zhao, D. Huang, Q. Xu, M. Lin, Y.-J. Liu, and G. Huang. ExpeL: LLM agents are experiential learners.
      Proceedings of the AAAI Conference on Artificial Intelligence, 38(17):19632–19642, 2024. doi: 10.1609/aaai.v
      38i17.29936. URL https://ojs.aaai.org/index.php/AAAI/article/view/29936.
[469] A. Zhao, Y. Wu, T. Wu, Q. Xu, Y. Yue, M. Lin, S. Wang, Q. Wu, Z. Zheng, and G. Huang. Absolute Zero:
      Reinforced self-play reasoning with zero data. In Advances in Neural Information Processing Systems, volume 38,
      pages 117235–117298, 2025. doi: 10.52202/085713-3534. URL https://papers.nips.cc/paper_files/paper/2
      025/hash/9837dc00ff67d176373268ed48042d49-Abstract-Conference.html.
[470] H. Zhao, Z. Yu, Z. He, M. Fang, R. Tutunov, H. Bou-Ammar, W. Luo, and J. Wang. Memento 3: Model-
      based recursive self-improvement through reflective rulebooks. arXiv preprint arXiv:2610.11794, 2026. URL
      https://arxiv.org/abs/2610.11794.
[471] M. Zhao, X. Wei, Y. Shao, K. Zhou, L. Yang, S. Rao, J. Zhan, and Z. Chen. A2 Flow: Automating agentic
      workflow generation via self-adaptive abstraction operators. Proceedings of the AAAI Conference on Artificial
      Intelligence, 40(35):29930–29938, 2026. doi: 10.1609/aaai.v40i35.40240. URL https://ojs.aaai.org/index.p
      hp/AAAI/article/view/40240.
[472] B. Zheng, M. Y. Fatemi, X. Jin, Z. Z. Wang, A. Gandhi, Y. Song, Y. Gu, J. Srinivasa, G. Liu, G. Neu-
      big, and Y. Su. SkillWeaver: Web agents can self-improve by discovering and honing skills. arXiv preprint
      arXiv:2504.07079, 2025. doi: 10.48550/arXiv.2504.07079. URL https://arxiv.org/abs/2504.07079.
[473] C. Zheng, C. Xue, B. Liang, J. Yang, and C. Zhang. SEAGym: An evaluation environment for self-evolving
      LLM agents. arXiv preprint arXiv:2606.17546, 2026. doi: 10.48550/arXiv.2606.17546. URL https://arxiv.or
      g/abs/2606.17546.
[474] H. Zheng, Y. Di, R. Sadhukhan, S. Jin, and B. Chen. ServeLearnBench: How well can agents self-improve
      from serving experience? arXiv preprint arXiv:2610.07792, 2026. doi: 10.48550/arXiv.2610.07792. URL
      https://arxiv.org/abs/2610.07792.
[475] J. Zheng, D. Zhang, Y. Zhang, M. Zhang, Q. Zhang, Y. Sun, A. Zhang, X. He, T.-S. Chua, X. Hu, B. Zhou,
      C. Lu, and X. Wang. ReSI: Recursive safety improvement toward resistant and resilient AI. arXiv preprint
      arXiv:2610.12233, 2026. URL https://arxiv.org/abs/2610.12233.
[476] L. Zheng, W.-L. Chiang, Y. Sheng, S. Zhuang, Z. Wu, Y. Zhuang, Z. Lin, Z. Li, D. Li, E. P. Xing, H. Zhang,
      J. E. Gonzalez, and I. Stoica. Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. In Advances in
      Neural Information Processing Systems, 2023. doi: 10.48550/arXiv.2306.05685. URL https://arxiv.org/abs/
      2306.05685v4.
[477] T. Zheng, X. Wu, Z. Zhang, Z. He, C. Zhang, B. Coleman, R. Wei, D. Bai, H. Liu, R. Liu, X. Wang, Y. Zhuan,
      W.-C. Kang, R. Xiang, H. Huang, X. Cheng, and Y. Guo. Dream-RSI: Recursive self-improvement through
      evolving worlds. arXiv preprint arXiv:2609.14858, 2026. doi: 10.48550/arXiv.2609.14858. URL https:
      //arxiv.org/abs/2609.14858.
[478] J. Zhong, C. Wu, Z. Yu, X. Jiang, X. Li, H. Xiao, X. Dai, J. Wang, J. Zou, Z. Cui, B. Zheng, J. Xiong, Z. Zhang,
      Q. Gao, M. Morley, L. Nakayama, Q. Xu, L. Shen, T. Gui, L. A. Celi, Z. Yin, Y. Wu, and L. Yang. DiscoveryRSI:
      Recursively learning to discover valuable hypotheses, 2026. URL https://arxiv.org/abs/2610.23839.
[479] L. Zhong, Z. Wang, and J. Shang. Debug like a human: A large language model debugger via verifying
      runtime execution step by step. In Findings of the Association for Computational Linguistics: ACL 2024,
      pages 851–870. Association for Computational Linguistics, 2024. doi: 10.18653/v1/2024.findings-acl.49. URL
      https://aclanthology.org/2024.findings-acl.49/.
[480] S. Zhong, Y. Lu, J. Ning, Y. Wan, L. Feng, Y. Ao, L. F. R. Ribeiro, M. Dreyer, S. Ammirati, and C. Xiong.
      SkillLearnBench: Benchmarking continual learning methods for agent skill generation on real-world tasks. In
      Conference on Language Modeling, 2026. URL https://arxiv.org/abs/2604.20087.
[481] H. Zhou, X. Wan, R. Sun, H. Palangi, S. Iqbal, I. Vulić, A. Korhonen, and S. Ö. Arık. Multi-agent design:
      Optimizing agents with better prompts and topologies. In International Conference on Learning Representations,
      2026. URL https://arxiv.org/abs/2502.02533.
[482] K. Zhou and U. M. Sehwag. RSI control: Can AI models perform covert sabotage in the self-improvement
      process? arXiv preprint arXiv:2610.27735, 2026. URL https://arxiv.org/abs/2610.27735.




                                                         63
[483] S. Zhou, F. F. Xu, H. Zhu, X. Zhou, R. Lo, A. Sridhar, X. Cheng, T. Ou, Y. Bisk, D. Fried, U. Alon, and G. Neu-
      big. WebArena: A realistic web environment for building autonomous agents. arXiv preprint arXiv:2307.13854,
      2023. doi: 10.48550/arXiv.2307.13854. URL https://arxiv.org/abs/2307.13854.
[484] S. Zhou, T. Zhou, Y. Yang, G. Long, D. Ye, J. Jiang, and C. Zhang. WALL-E: World alignment by NeuroSym-
      bolic learning improves world model-based LLM agents. In Advances in Neural Information Processing Systems,
      volume 38, 2025. URL https://proceedings.neurips.cc/paper_files/paper/2025/hash/5e772a13ccba5255331
      240dcd99aa38b-Abstract-Conference.html.
[485] T. Zhou. Hierarchical self-improvement: A framework for task-specific evolvable agent harnesses. arXiv preprint
      arXiv:2608.08466, 2026. doi: 10.48550/arXiv.2608.08466. URL https://arxiv.org/abs/2608.08466.
[486] Y. Zhou, A. Xu, P. Wang, C. Xiong, and S. Joty. Evaluating judges as evaluators: The JETTS benchmark of
      LLM-as-Judges as test-time scaling evaluators. In Proceedings of the 42nd International Conference on Machine
      Learning, volume 267, pages 79436–79471, 2025. URL https://proceedings.mlr.press/v267/zhou25af.html.
[487] Y. Zhou, Y. Wang, Y. Dai, Q. Zhang, and X. Wang. EVISKILL: Grounding skill evolution in replayable evidence.
      arXiv preprint arXiv:2610.05030, 2026. URL https://arxiv.org/abs/2610.05030.
[488] Y. Zhou, Y. Wang, J. Fan, Z. Shu, Z. Liu, A. R. Zhang, N. Ling, and Z. Wei. Athanor: An agent-native system
      for autonomous post-training research. arXiv preprint arXiv:2610.21055, 2026. doi: 10.48550/arXiv.2610.21055.
      URL https://arxiv.org/abs/2610.21055.
[489] G. Zhu, X. Huang, P. Yin, J. Xie, S. Zhang, and D. Zhou. Bad genius: Counterfactual-guided harness evolution
      beyond task-specific shortcuts. arXiv preprint arXiv:2609.18366, 2026. doi: 10.48550/arXiv.2609.18366. URL
      https://arxiv.org/abs/2609.18366.
[490] L. Zhu, X. Wang, and X. Wang. JudgeLM: Fine-tuned large language models are scalable judges. In International
      Conference on Learning Representations, 2025. doi: 10.48550/arXiv.2310.17631. URL https://arxiv.org/abs/
      2310.17631v2.
[491] S. Zhu, S. Fan, X. Wang, W. Wu, K. Zhou, and B. Huang. Rsiagent: Autonomous exploration for recursive
      self-improvement in new environments, 2026. URL https://arxiv.org/abs/2609.15364.
[492] Y. Zhu, Z. Deng, L. Wang, J. Lu, J. Wang, Y. Li, J. Shen, and C. Ran. FinEvolveBench: A benchmark for
      self-evolving agents on low-repetition tasks with implicit rewards. arXiv preprint arXiv:2606.06960, 2026. doi:
      10.48550/arXiv.2606.06960. URL https://arxiv.org/abs/2606.06960.
[493] M. Zhuge, W. Wang, L. Kirsch, F. Faccio, D. Khizbullin, and J. Schmidhuber. GPTSwarm: Language agents
      as optimizable graphs. In Proceedings of the 41st International Conference on Machine Learning, volume 235
      of Proceedings of Machine Learning Research, pages 62743–62767. PMLR, 2024. URL https://proceedings.ml
      r.press/v235/zhuge24a.html.
[494] M. Zhuge, C. Zhao, D. R. Ashley, W. Wang, D. Khizbullin, Y. Xiong, Z. Liu, E. Chang, R. Krishnamoorthi,
      Y. Tian, Y. Shi, V. Chandra, and J. Schmidhuber. Agent-as-a-Judge: Evaluate agents with agents. In Proceedings
      of the 42nd International Conference on Machine Learning, volume 267, pages 80569–80611, 2025. URL https:
      //proceedings.mlr.press/v267/zhuge25a.html.
[495] J. Zou, L. Yang, Y. Qi, S. Chen, M. Ai, K. Shen, J. He, and M. Wang. AutoTool: Dynamic tool selection and
      integration for agentic reasoning. In Proceedings of the 43rd International Conference on Machine Learning,
      volume 306 of Proceedings of Machine Learning Research, pages 168955–168978. PMLR, 2026. URL https:
      //proceedings.mlr.press/v306/zou26p.html.
[496] Q. Zou, H. H. Lam, W. Zhao, T. Chen, Y. Tang, S. Yu, Y. Zhu, S. Anumasa, Z. Zhang, T. Zhang, C. Liu,
      Z. Jiang, A. Goyal, and D. Liu. FML-bench: A controlled study of AI research agent strategies from the
      perspective of search dynamics. arXiv preprint arXiv:2605.17373, 2026. doi: 10.48550/arXiv.2605.17373. URL
      https://arxiv.org/abs/2605.17373.




                                                         64

