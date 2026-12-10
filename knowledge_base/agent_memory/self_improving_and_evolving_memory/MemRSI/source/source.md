# MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution
> PDF pinned (not copied): https://arxiv.org/pdf/2611.36706 — work/source.pdf is 6853657 bytes (> 2 MB limit), see /Users/sergii/.local/share/agentic_factory/distill/dec-distill-09-1796363256/.
Source: https://arxiv.org/pdf/2611.36706
Kind: pdf
Fetched: 2026-12-04T05:47:38.245902+00:00
Tool: pdftotext

                                             MemRSI: Learning Self-Improving Memory Agents
                                             via Recursive Policy–Harness Evolution
                                             Litong Liu* 2 , Tianxin Wei*†1 , Yuanchen Bei3 , Sikai Cheng2 , Xuying Ning3 , Zihao Li3 , Zhining Liu3 , Jiaru
                                             Zou4 , Haonan Wang5 , Zhenrui Yue3 , Dongqi Fu1 , Jianhui Sun1 , Haixu Ma1 , Yao Zhang1 , Qifei Wang1 ,
                                             Ruiyi Li1 , Serena Li1 , Xiangjun Fan1 , Bo Peng1 , Weiwei Li1 , Lizhu Zhang1
                                             1
                                               Meta AI, 2 Georgia Institute of Technology, 3 University of Illinois Urbana-Champaign, 4 Stanford
                                             University, 5 National University of Singapore
                                             ∗
                                               Equal contribution, † Project lead.

                                             Effective memory management enables personalized agents to use historical interactions and adapt




arXiv:2611.36706v1 [cs.CL] 26 Nov 2026
                                             to evolving user needs, and recent advances in reinforcement learning (RL) have opened new oppor-
                                             tunities for learning memory management policies. However, memory policy learning typically relies
                                             on a harness designed in advance. As the policy improves, its remaining failure modes and learning
                                             needs change, while a fixed harness continues to organize interaction, feedback, and optimization
                                             according to its original design, which can limit further improvement. To address this challenge, this
                                             paper introduces MemRSI , a framework for learning self-improving personal memory agents through
                                             recursive policy–harness evolution. MemRSI builds a multimodal Memory Environment with a struc-
                                             tured Memory Bank, validated operations, source evidence, and outcome feedback; initializes the
                                             manager through Memory Policy Learning with SFT and State-Conditioned GRPO (SC-GRPO); and
                                             applies Recursive Policy–Harness Evolution, in which the manager diagnoses its own failures, revises
                                             the harness, and keeps a revision only when further learning improves memory utility. On three
                                             main multimodal long-term conversational memory benchmarks, MemRSI raises the average judge
                                             score by 8.6 points over the strongest controlled baseline. A policy trained only on Mem-Gallery also
                                             improves over its untrained manager in all seven unseen evaluation settings without adaptation, by
                                             up to 11.3 points. The benefits hold across 4B, 9B, and 27B memory managers and extend to diverse
                                             answer models, including proprietary LLMs such as GPT and Claude.

                                             Date: November 26, 2026
                                             Correspondence: Litong Liu (lliu607@gatech.edu), Tianxin Wei (tianxinwei@meta.com)




                                                    Fixed-Harness RL                                              MemRSI: Recursive Policy–Harness Evolution
                                                 Policy learning with a fixed learning harness H             The policy improves and in turn revises its learning harness , recursively.

                                                          Hand-written
                                                                                                               Harness Revision
                                                                                       Train with
                                                          rules                        fixed H
                                                                                                                  Reflect                     Propose                     Evolve
                                                          rules once set                                          on successes                a revision                  continue learning
                                                                                                Persistent        and failures                to its harness              under new H′
                                                          Fixed schema                           failures
                                                          memory fields fixed

                                                                                                                                         (πt, Ht)          (πt+1, Ht+1)       (πK, HK)
                                                          Fixed credit
                                                          & rewards
                                                          reward rules fixed
                                                                                  Manager (π)

                                                          Trajectory              H stays unchanged
                                                          rollout unit fixed                                 RSI Manager (π)
                                                                                     (only π updates)
                                                                                                                       Policy and harness co-evolve recursively
                                                       Limited feedback → Learning plateaus                        Fails → Reflects → Revises harness → Learns missed cases


                                         Figure 1 Fixed-harness RL versus MemRSI. Left: the harness stays fixed while the policy improves. Right: MemRSI uses
                                         the manager ’s successes and failures to revise the harness, continues learning, and keeps the revised policy–harness
                                         pair when validation improves.


                                                                                                              1
1   Introduction
Large language model (LLM) agents (OpenAI, 2023; Yang et al., 2025) are increasingly deployed in long-
horizon settings, such as software engineering (Yang et al., 2024b), web navigation (Zhou et al., 2024a), and
personal assistance (Wang and Chen, 2025). These settings involve interactions that often extend across many
sessions. The need for memory is particularly pronounced in personal assistance, where information shared
in early sessions may be needed only long afterward (Bei et al., 2026; Maharana et al., 2024). For example, a
user may share a photograph of a plant, later correct its name, and describe a change in its condition weeks
afterward. In such settings, relying on the entire conversation history is insufficient, as models become less
reliable over long inputs (Liu et al., 2024; Wu et al., 2025; Li et al., 2025) and the raw history leaves the
current state implicit.
Agents thus need a memory that selects and stores information across sessions. Earlier systems decide what
to remember using hand-designed rules (Packer et al., 2023; Chhikara et al., 2025; Wang and Chen, 2025).
Following the success of RL in post-training language models (Ouyang et al., 2022; DeepSeek-AI, 2025), recent
methods train a memory manager to make these decisions, using the accuracy of later answers as reward
(Yan et al., 2025; Wang et al., 2025). Subsequent work refines this sparse outcome reward with intermediate
and decision-level signals (Shen et al., 2026; Ma et al., 2026; Yan et al., 2026).
However, continued memory-policy improvement faces a central challenge: the learning and testing loop is
usually organized by a harness designed in advance, while the policy’s needs evolve. The harness determines
how the manager interacts with memory, receives feedback, and turns experience into policy updates (Shao
et al., 2024). As the policy improves, its remaining failure modes and learning needs change, but a fixed
harness cannot adjust this guidance accordingly. For memory agents, persistent state and interdependent
operations make these needs especially dependent on current behavior: a failed answer may reflect an earlier
write, a later update, retrieval, or answering (Liu et al., 2026a). Connecting outcomes to memory interactions
and supporting evidence makes it possible to identify where the harness should adapt (Sutton and Barto,
2018).
Memory research improves agents through several complementary routes. Mem0 and A-Mem use designed
prompts to extract, link, and revise memory entries (Chhikara et al., 2025; Xu et al., 2025), while MemGPT,
MIRIX, and M2 A organize memory interaction through hierarchies or specialized components (Packer et al.,
2023; Wang and Chen, 2025; Feng et al., 2026). Memory-R1 and Mem-α train memory decisions from
downstream outcomes (Yan et al., 2025; Wang et al., 2025); MemBuilder, Fine-Mem, and Memory-R2 further
improve the feedback used for learning these decisions (Shen et al., 2026; Ma et al., 2026; Yan et al., 2026).
These methods improve memory content or policy behavior within a chosen prompt, workflow, or training
design, while the procedure for further improving the manager is generally prescribed (Fig. 1, left). What
remains less explored is how the manager ’s own memory experience can guide revisions to that design as its
limitations change. Recursive self-improvement (RSI) offers a general route to this adaptation (Good, 1966;
Schmidhuber, 2007): the current manager identifies emerging weaknesses from memory construction and use,
proposes a harness revision, and learns from the revised process.
To address this mismatch, this paper introduces MemRSI , a unified framework for learning self-improving per-
sonal memory agents through recursive policy–harness evolution (Fig. 1, right). Following Memory-R1 (Yan
et al., 2025), MemRSI assigns memory construction and question answering to two models. A trainable
memory manager writes a persistent Memory Bank, and a frozen answer agent reads the bank to answer
questions. The Memory Environment integrates multimodal observations, Memory Bank, validated state
transitions, source-evidence access, and outcome feedback. The Memory Bank organizes current states, his-
torical episodes, and atomic evidence; execution and feedback records make the manager ’s behavior available
for diagnosis. Within this environment, Memory Policy Learning initializes the manager through SFT and
RL. Recursive Policy–Harness Evolution then adapts the harness to the policy’s current learning needs: the
manager diagnoses its experience, proposes a revision, and learns under the revised harness (Fig. 3). Each
revision is judged by the memory utility obtained after further learning under a fixed read protocol. Suc-
cessful policy–harness pairs guide subsequent rounds, keeping the improvement mechanism responsive to the
policy it trains.
Extensive experiments on eight evaluation settings against eleven memory baselines demonstrate the scalabil-


                                                      2
ity of MemRSI across 4B, 9B, and 27B memory managers, with an average gain of 8.6 judge points over the
strongest baseline on the three main multimodal long-term conversational memory benchmarks. Recursive
evolution further improves the outcome-trained 9B and 27B managers. The evolved 9B policy generalizes to
seven additional evaluation settings without adaptation. The resulting memories also benefit diverse answer
models, including proprietary LLMs such as GPT and Claude.
Main contributions are summarized as follows:
• Stateful Multimodal Memory Environment. We integrate a structured Memory Bank, validated memory
  interactions, original-evidence access, and controlled outcome feedback, providing a foundation for policy
  learning and diagnosis of the agent’s changing needs.
• Recursive Policy–Harness Evolution. We introduce agent-driven revisions grounded in the current manager ’s
  memory experience, retaining the revised policy–harness pair only when further learning improves memory
  utility and inheriting useful changes into subsequent rounds.
• Extensive Empirical Validation. Experiments demonstrate consistent improvements across memory managers
  from 4B to 27B parameters, strong transfer to seven additional evaluation settings without adaptation, and
  generalization across diverse answer models, including GPT and Claude.


2    Related Work
Memory for multimodal agents. Agent memory has progressed from preserving long histories to organizing
and learning reusable knowledge (Huang et al., 2026). Hierarchical and summarization-based systems extend
usable context (Packer et al., 2023; Zhong et al., 2024; Park et al., 2023), while Mem0, A-Mem, and Zep
maintain editable, linked entries (Chhikara et al., 2025; Xu et al., 2025; Rasmussen et al., 2025). Multimodal
systems organize textual and visual knowledge and recover original evidence when summaries are insufficient
(Wang and Chen, 2025; Feng et al., 2026; Zhu et al., 2026); other methods learn from audiovisual streams
or anticipate the evidence needed for future questions (Long et al., 2025; Zou et al., 2026; Sun et al., 2026).
Memory benchmarks expose the demands of temporal reasoning, knowledge updates, visual grounding, and
evidence recovery (Maharana et al., 2024; Wu et al., 2025; Bei et al., 2026; Guo et al., 2026; Liu et al., 2026a).
Following advances in RL post-training (Ouyang et al., 2022; Shao et al., 2024; DeepSeek-AI, 2025), learned
managers optimize memory decisions from downstream feedback (Yan et al., 2025; Wang et al., 2025; Yu
et al., 2026a; Du et al., 2026). Long-horizon optimization and memory-specific methods improve feedback
and credit assignment (Zhou et al., 2024b; Feng et al., 2025; Shen et al., 2026; Ma et al., 2026; Yan et al.,
2026), while CMI-Mem supplements QA rewards with a query-independent information signal (Wang et al.,
2026b). Memory construction and reading can themselves adapt: MemSkill evolves the skills that guide
extraction, and EvolveMem revises its retrieval configuration from diagnosed failures (Zhang et al., 2026c;
Liu et al., 2026b). These advances largely focus on memory organization, retrieval, or valuation under a
harness designed in advance. Yet memory operations induce persistent, interdependent state changes: a later
update can invalidate an earlier write, and a visual summary can omit evidence needed by a future question.
Stored content and aggregate answer scores alone cannot reveal which operation introduced a failure or which
source observation it misrepresented. MemRSI links current state, historical changes, and atomic multimodal
evidence to the operations that produced them, making downstream failures traceable to memory decisions
and their original sources.

Self-improving agents. Self-improving agents have progressed from accumulating experience to revising their
own design and updating their own weights. With model weights fixed, agents accumulate reflections, insights,
and reusable strategies (Shinn et al., 2023; Zhao et al., 2024; Suzgun et al., 2026; Zhang et al., 2025a; Ouyang
et al., 2026), and this stored experience supports continual learning (Zheng et al., 2026; Wei et al., 2025);
MemEvolve further evolves the memory design that holds it (Zhang et al., 2026a). Beyond stored experience,
agents search over prompts, designs, or executable agent code (Yang et al., 2024a; Fernando et al., 2024; Hu
et al., 2025; Zhang et al., 2026d; Yin et al., 2025; Zelikman et al., 2024). Recent work extends this search to
agent harnesses (Lee et al., 2026a,b; Zhang et al., 2026b; Wei et al., 2026a; Ning et al., 2026), including over
continual task streams (Xiao et al., 2026; Liu et al., 2026c); SIM (Yu et al., 2026b) records the rationale and
outcomes of earlier harness edits so that optimization can continue across benchmarks and policy models.
Self-improvement also reaches the model weights: SkillRL evolves skills alongside policy training (Xia et al.,


                                                        3
2026), and Self-Improving Memory (Chen et al., 2026) has a model rewrite its own memory instructions
and then distills the improved behavior into its weights. Terminal-RSI makes this process recursive, writing
experience back into the model so that each improved terminal agent helps train its successor (Yang et al.,
2026). The training procedure and the policy can also be adapted together, an idea with a long history in
reinforcement learning: population based training evolves hyperparameters with policy weights (Jaderberg
et al., 2017), AutoRL automates such design choices more broadly (Parker-Holder et al., 2022), and Eureka
lets an LLM write reward code and refine it from training feedback (Ma et al., 2024). For LLM agents, harness
adaptation is likewise coupled with policy training, as in Self-HPO, HarnessRL, and Continual Harness (Wei
et al., 2026b; Wang et al., 2026a; Karten et al., 2026). Self-HPO selects executable revisions for the current
policy before further training; HarnessRL adapts sampling, guidance, and rubric criteria; Continual Harness
refines harness state online and updates the model from teacher-relabeled rollouts. These frameworks use
failure history to adapt execution scaffolds, experience stores, or task-level learning signals, but they are not
designed for memory. For personal memory, stored knowledge is shaped by interdependent operations, so
revising the harness well requires evidence that traces outcomes back to those operations. MemRSI defines
a memory-specific recursive framework in which the current manager uses environment states, operation
histories, and source evidence to revise its harness, which can cover how memory is built and read, what
feedback is measured, and how that feedback updates the policy; the revised policy–harness pair is retained
only when further learning improves utility under a fixed read protocol.


3     Methodology
A memory policy trained under a fixed harness eventually stops improving: the feedback that helped it early
on no longer matches the mistakes it still makes. MemRSI lets the policy revise that harness itself. The
Memory Environment records how each memory decision changes the bank and affects later answers (§3.1);
Memory Policy Learning trains a capable manager under the initial harness (§3.2); Recursive Policy–Harness
Evolution then has the manager diagnose its remaining failures, propose a harness revision, and keep it only
if learning under it improves memory quality (§3.3).
Throughout, H denotes the agent harness, which governs how the manager interacts with memory, what
feedback it receives, and how that feedback updates the policy; θ denotes the policy parameters. Memory
Policy Learning produces the initial pair (θ0 , H0 ), and Recursive Policy–Harness Evolution revises θ and H
together.

3.1   Stateful Multimodal Memory Environment
In the Memory Environment, the manager reads each session and writes changes into a persistent Memory
Bank; later, a fixed reader answers questions from that bank, and answer quality is the feedback (Fig. 2). A
deterministic executor applies validated changes, and every entry keeps links to its source evidence and to
the operations that produced it, so outcomes can be traced back to decisions.

Memory Bank. A personal memory must retain current knowledge without losing the historical and obser-
vational evidence that later questions may require. A raw transcript keeps every observation but leaves the
current state implicit (Maharana et al., 2024); a rolling summary keeps the current state but loses what it
replaced (Packer et al., 2023).
The memory bank therefore separates what is true now, how it came to be, and what was actually observed
(Fig. 2):
                                        Mt = ( St , Ht , Rt ),                                       (1)
where (i) the State St holds the currently valid knowledge about each entity and keeps only the new value
when a later observation supersedes an entry; (ii) the History Ht records what happened to the user as a
chain of dated events across sessions, preserving an order that a single state entry cannot show; and (iii) the
Records Rt store individual facts, instructions, and visual observations as atomic entries, each linked to the
session it came from.




                                                       4
                                                                  Update πθ

         Policy                    Memory rollouts: operations over sequential sessions                                        Reward
                               ADD             UPDATE             NOOP               ADD              UPDATE                    Answer
                                                                                                                                RQA
                      τj                                                                                            Rj
                           candidate:                         nothing worth      alternatives:       current             correct answers to
  Memory Manager                              RAV4 →
                           RAV4                               writing            CR-V, Tucson        choice:             held-out questions
                                              too noisy
        πθ                 photo, caption                                                            Honda CR-V

                               t=1                t=2              t=3               t=4                t=T                     Image Rimg
                                                                                                                                (optional)
   Sessions s1:T                                          write         read
                                                                                                                         identifies the
                                State                     History                   Records                Answer        right image
                                                                                                           Agent
                           what is true now         what changed, when         what was observed
                                                                                                                                Format
                           • current choice:        • initially considered     • 05-01 saw Toyota
                                                                                                                                Rfmt
                             Honda CR-V               RAV4                       RAV4
    • multi-session        • RAV4 ruled out         • switched to CR-V         • 05-15 test drive,       reward
      dialogue               (noisy)                  after test drive           felt noisy             questions        emits well-formed
    • text + images                                                                                                      write-action batch
                                                           Memory Bank Mt

Figure 2 Memory Environment. The manager writes one transaction per session to the Memory Bank, forming a write
trajectory τj . SC-GRPO compares transactions sampled for the same session from a shared memory state (§3.2), each
scored by RQA , the optional Rimg , and Rfmt .


The manager described next maintains all three layers through ADD, UPDATE, DELETE, and NOOP
operations (Yan et al., 2025).

Memory management. In long-horizon personal assistance, a conversation is a sequence of sessions s1:T ,
each containing dialogue and images. The memory manager πθ (the manager for short) reads each incoming
session st together with a view of the existing memory bank Mt−1 . It then writes a transaction at , an ordered
sequence of memory operations. The executor validates operation types, layers, and source references, and
applies accepted operations to the persistent bank:

                                                      at ∼ πθ (· | st , Mt−1 ),
                                                                                                                                              (2)
                                                    Mt = Execute(Mt−1 , at ).

At question time, the environment’s frozen retriever selects entries and their original source evidence from
MT for a question q, and an answer agent produces the answer from them. The objective is to learn manager
parameters θ that maximize the expected answer quality,

                                                                                                          (3)
                                                                                  
                            max E(s1:T ,q)∼pdata Eτ ∼Pθ (·|s1:T ) Score(q, MT (τ )) ,
                                    θ

where pdata is the distribution of conversation–question pairs, τ = (a1 , . . . , aT ) is the write trajectory gener-
ated by Eq. 2, and Score(q, MT (τ )) is the quality of the answer produced by the answer agent from MT .

Source-linked answering. Compressed entries may omit details a future question needs. Each retrieved entry
therefore carries source links that resolve the corresponding dialogue rounds and images, so the answer agent
can inspect evidence that a summary may omit.

Provenance for self-improvement. A wrong answer may originate from an early omission, a later update,
or a record that was never retrieved. The final bank alone does not identify the responsible decision. We
therefore preserve source links, the operation history and replaced versions, and the entries exposed to the
reader for each question. With these records, a wrong answer can be traced back to the entries the reader
saw, the operations that wrote them, and the observations they came from. This reveals, for example, a
description that lacks visual support, an update that overwrote earlier knowledge, or evidence that was never


                                                                      5
                                                     MemRSI: Recursive Policy–Harness Evolution
                                                                                                                                                           A: Memory Environment

       Sessions                                    Operation batch                          Memory Bank Mt                                Question q          Answer Agent

                                                     ADD       UPDATE                  State             what is true now
                                                                                                                                              Retrieve
                                                                                       History           what changed, when                   evidence
                              Manager             DELETE         NOOP                                                                                                               Answer ŷ
      text + images               πθ                                                   Records           what was observed                                         frozen

          next-round manager                              read current memory



                                                                      3                                                                         4
      1                       2                                                                                                                                              5
                                                                                                  Revise Harness
              Trace                        Diagnose                                                                                                    Continue Learning
                                                                                                                                                                                    Validate
                                                                                                  Harness H → H′                                       under H′

          Operations
                                  Failure Patterns & Gaps                                                                                                                        fixed protocol
                                                                                                                                                       Policy Optimization
          Evidence                                                           Memory                    Learning         Optimization                                             if better: retain
                                   QA          Source     Memory
                                                                           Environment                  Signals            Setup                       Iterative Updates         (θ′, H′)
                                  Errors      Evidence   Operations
          QA scores
                                                                          Structure · Retrieval     Rewards · Credit   Objectives · Updates                                      else: keep
          Source-linked log            Learning Bottlenecks                                                                                         θ′ Candidate Policy θ′       (θk, Hk)
                                                                                     Propose & Verify Revisions
                       Next round (k + 1)
                                                                                 Retained (θk+1, Hk+1)

               Evolve the pair:                            policy parameters θ                                         and                                   harness H

                                                                                                                                      B: Recursive Policy–Harness Evolution

Figure 3 Overview of MemRSI. (A) The manager builds source-linked memory for future answering. (B) Outcomes
are traced to operations and evidence. The manager diagnoses them, proposes a harness revision, and keeps it if
validation improves. Step 3 lists the revisable components: memory environment (H mem ), learning signals (H sig ),
and optimization setup (H opt ).


retrieved. Because execution is deterministic, the trace also supports controlled tests: remove a suspected
operation, replay the rest, and see whether the answer changes.

3.2       Memory Policy Learning
Memory Policy Learning produces the initial pair (θ0 , H0 ) in two steps. SFT establishes valid transaction
structure, layers, operations, and source references; SC-GRPO then trains preferences among executable
memory decisions under the fixed initial harness H0 until validation performance saturates. We denote the
resulting policy E0 ; its parameters are θ0 . Its executed decisions and outcomes become the evidence from
which the later revisions start.

Environment-generated SFT data. We generate SFT examples with Gemini 3.1 Pro inside the Memory
Environment, so that demonstrations follow its observation and writing interface. Each example pairs a
multimodal session and its preceding memory state with a teacher-generated transaction in the environment’s
operation format. The teacher uses the environment specification to generate memory updates with the
appropriate layers and source references; audited transactions provide the supervision targets. SFT optimizes
transaction tokens while excluding the session and memory prompts from the loss. This aligns the manager
with executable memory behavior before downstream utility optimization.

State-Conditioned GRPO. A reliable comparison must isolate the current session’s memory decisions from
the history they inherit. We instantiate Group Relative Policy Optimization (GRPO) (Shao et al., 2024) at
the session level, conditioning each rollout group on the same historical memory state. We call this State-
Conditioned GRPO (SC-GRPO). For session st , the historical environment state is built from preceding
sessions and includes the current bank Mt−1 . The manager generates G independent rollouts from this
shared history; each rollout consists of a transaction and its execution on a private copy of the environment




                                                                                                   6
state:
                                  (j)
                                at      ∼ πθ (· | st , Mt−1 ),
                                (j)                 (j)
                                                                                                           (4)
                               Mt = Execute(Mt−1 , at ),                 j = 1, . . . , G.
Thus candidates face the same observed past and differ in their current memory decisions. Each candidate
bank is then scored by how well the frozen retriever and answer agent answer the questions assigned to this
session, Qt . A question is assigned to the session in which its last supporting clue appears, and it is never
                                     (j)
shown to the manager. Scoring Mt on Qt is thus a session-level surrogate for the objective on the final
bank MT in Eq. 3. The reward for candidate j is

                                        Rj = RQA,j − Rfmt,j + λimg Rimg,j ,                                (5)

where RQA measures answer quality and Rfmt penalizes transactions that are not well formed. Rimg is an
optional term designed for tasks that depend heavily on visual evidence, weighted by λimg . It checks visual
records against their source images and rewards descriptions that identify the right image among similar ones.
Rewards are standardized within each group,
                                                                             G
                                               Rj − R̄                   1 X
                                     Aj =                  ,      R̄ =         Rj ,                        (6)
                                            std(R1:G ) + ϵ               G j=1

and the advantage Aj is applied to all tokens of transaction j through the clipped GRPO objective with KL
regularization.
Under H0 , what feedback is measured and how it is assigned are fixed before training begins. As the policy
improves, however, the mistakes it still makes change, and a feedback rule chosen in advance cannot follow
them. Once the policy saturates under H0 , further gains require revising that rule, and which revision helps
can only be seen from the failures of the trained policy.

3.3      Recursive Policy–Harness Evolution
Each round of Recursive Policy–Harness Evolution has four steps (Fig. 3): the manager reads a report on
its own failures, proposes a harness revision, trains under the revised harness for a fixed budget, and keeps
the revision only if memory quality improves. Because the proposer is the current manager, each revision
targets the failures of the current policy.

Harness components. In existing memory-training procedures, the harness, including its feedback rules, is
typically prescribed before optimization (Shen et al., 2026; Ma et al., 2026; Yan et al., 2026). We instead
evolve the pair (θ, H), where the harness has three components, H = (H mem , H sig , H opt ), each a possible
revision target (Fig. 3). H mem governs how the bank is constructed and how records are retrieved (§3.1). H sig
determines what feedback is measured, such as which outcomes are scored and how they become rewards.
H opt determines how that feedback enters the policy update, such as how rewards become advantages and
how the update is regularized. Which components are worth revising is left to the recursive process rather
than fixed in advance (§4.4). Learning under H for B optimizer updates is written
                                                            (B)
                                                     θ′ = UH (θ).                                          (7)

Across revisions, the update budget B and the evaluation read path stay fixed.

Diagnosis from memory traces. The manager uses evidence from its current decisions to choose what to
revise. The report Dk combines training statistics with traces linking exposed entries to their writing opera-
tions, versions, and original observations. These traces expose stale states, missing updates, or unsupported
descriptions and point to the harness component worth revising.




                                                            7
Algorithm 1 Recursive memory-agent self-improvement
Require: initial manager θ0 and harness H0 (§3.2); update budget B; rounds K; validation score V
 1: for k = 0, . . . , K − 1 do
 2:        Dk ← diagnostic report from the training rollouts of πθk , traced through the memory bank
 3:        rk ∼ πθk (· | Dk , Hk )                                                ▷ manager proposes a revision
 4:        Hk′ ← Hk ⊕ rk                                                                          ▷ implement
 5:        if Hk′ fails verification then
 6:            (θk+1 , Hk+1 ) ← (θk , Hk ); continue
 7:        end if
                    (B)
 8:        θk′ ← UH ′ (θk )                                                                      ▷ train under the revised harness
                       k
 9:        if V (θk′ ) > V (θk ) then
10:            (θk+1 , Hk+1 ) ← (θk′ , Hk′ )                                                                   ▷ promote the pair
11:        else
12:        (θk+1 , Hk+1 ) ← (θk , Hk )                                                                                    ▷ reject
13:     end if
14: end for
15: return (θK , HK )


Revision hypotheses and executable constraints. The current manager turns its diagnosis into an executable
revision:
                                 rk ∼ πθk (· | Dk , Hk ), Hk′ = Hk ⊕ rk ,                              (8)
where Hk ⊕ rk denotes the harness with the revision applied. A proposal identifies its target weakness,
changed component, and expected learning effect. For example, a diagnosis that the bank confuses similar
images could lead to a revision of how records are constructed (H mem ), of which outcomes are scored (H sig ),
or of how the resulting rewards update the policy (H opt ); a proposal may change several components at once.
Before policy learning, each revision is checked to run on the intended decisions and produce finite learning
signals; a revision that fails is rejected without training.

Selection for learning gains. A revision’s value shows only after the policy has learned under it, so selection
compares memory utility after adaptation. With the evaluation protocol held fixed, the gain of a candidate
revision is                                                  
                                                    (B)
                                   ∆Vk (rk ) = V UHk ⊕rk (θk ) − V (θk ).                                    (9)
In each round, one candidate that passes the checks is trained from the retained checkpoint. Writing θk′ =
  (B)
UH ′ (θk ), the manager and harness advance together only if the gain is positive:
      k
                                                            (
                                                                (θk′ , Hk′ ),   ∆Vk (rk ) > 0,
                                         (θk+1 , Hk+1 ) =                                                                     (10)
                                                                (θk , Hk ),     otherwise,
where V is a validation score on conversations held out from policy training and defined before evolution starts.
Reusing these conversations makes the gate a development signal; matched-continuation controls separately
assess the effect of revision beyond the extra updates. A rejected revision leaves the pair unchanged, and the
next proposal starts from the same pair. We index retained pairs as E0 , E1 , . . ., so Ei is the pair after the
i-th accepted revision. Algorithm 1 summarizes the loop.

Recursive coupling. Each improvement changes which failures remain, so the next proposal must come from
the updated agent. The retained manager stays the proposer in Eq. 8: its new memory outcomes refresh
the diagnostic evidence, while Hk+1 carries the useful mechanisms forward. Each revision therefore builds
on both the current behavior and the revisions before it (§4.4).


4         Experiments
In this section, we conduct comprehensive experiments to address three research questions:


                                                                    8
• RQ1: Memory quality. Does MemRSI outperform memory baselines, and how much does each of its com-
  ponents contribute?
• RQ2: Generalization. Does learned memory transfer across benchmarks, answer agents, manager sizes, and
  model families?
• RQ3: Recursive evolution. How much does Recursive Policy–Harness Evolution improve an SC-GRPO
  policy, and what changes drive those gains?

4.1   Setup
Benchmarks and protocol. Experiments are conducted on three main benchmarks: Mem-Gallery (Bei et al.,
2026) for long-term multimodal conversational memory, MemEye (Guo et al., 2026) for fine-grained visual
evidence and temporal change, and LoCoMo (Maharana et al., 2024) for reasoning over extended multi-
session dialogue. Five further settings measure transfer without target training or checkpoint selection:
MemLens (Ren et al., 2026), LongMemEval (Wu et al., 2025), LongMemEval-v2 Web and Enterprise (Wu et al.,
2026), and PersonaMem (Jiang et al., 2025). Together with MemEye and LoCoMo, these give seven settings
unseen by the Mem-Gallery policy. The default answer agent is Qwen3.5-9B, with the same prompt and
decoding for the controlled memory baselines; every answer is graded by a frozen Llama-3.3 judge. MemRSI
retrieves ten evidence units with GME (Zhang et al., 2025b) and resolves their original source rounds.

Baselines and metrics. To evaluate the effectiveness of MemRSI , we compare it with eleven representative
memory baselines in two categories. (i) Training-free memory systems: Full Memory (Text), FIFO, RAG (Bei
et al., 2026), Generative Agents (Park et al., 2023), MemGPT (Packer et al., 2023), Full Memory (Multimodal),
NGM (Fisher, 2025), AUGUSTUS (Jain et al., 2025), and UniversalRAG (Yeo et al., 2026). These methods cover
full-history, structured memory, and retrieval-based approaches. (ii) Trained memory managers: Memory-
R2 (Yan et al., 2026) and MemAgent (Yu et al., 2026a), which optimize memory management through
learned policies. For fair comparisons, all eleven baselines use the same frozen answer agent, while retaining
their respective memory construction and retrieval mechanisms. We additionally include GPT-5.6 Luna
and Claude Sonnet 5 as frontier model references, which perform memory writing and question answering
using their own models and are reported separately from the controlled baselines. The primary metric is
the judge score, defined as the mean grade assigned by a frozen Llama-3.3 judge under a five-level rubric.
We report overall and question-family-level judge scores, while PersonaMem uses normalized multiple-choice
exact match.

Implementation. The default manager is Qwen3.5-9B, and Gemma4-4B and Qwen3.8-27B test other sizes
and model families. We compare four manager stages, each adding one component: MemRSI -Env (Memory
Environment; Env in compact plots), MemRSI -Warmup (+SFT), SC-GRPO (E0 ), and MemRSI (+Recursive
Policy–Harness Evolution). In the main table, MemRSI denotes the final policy trained on each benchmark.
The transfer study uses only the Mem-Gallery-trained policy. Full settings appear in Appendix A.

4.2   Memory Quality (RQ1)
The Memory Environment already gives a strong memory before any training. With no post-training, MemRSI -
Env matches or exceeds the strongest training-free method on all three benchmarks and outperforms both
trained baselines on two of them (Table 1). Its lead is largest on LoCoMo, where questions connect events
scattered across many sessions and the dated History layer keeps them in order, and smallest on Mem-Gallery,
where human-written captions already make visual evidence easy to find.
MemRSI achieves the best score on all three benchmarks. MemRSI averages 77.5, 8.6 points above the strongest
baseline, UniversalRAG, and also outperforms GPT and Claude, which write and answer with their own
frontier models. Where the gain comes from differs by benchmark. On LoCoMo, the layered bank of
MemRSI -Env already supplies most of the margin; on Mem-Gallery, most of it comes from training, led by
reasoning questions that combine several pieces of evidence (78.5 to 85.5).
Sparse memories score well on questions that call for declining. Two question families reverse the usual ranking:
Mem-Gallery management, which includes answer-refusal questions, and LoCoMo open–robustness, which
includes questions the history cannot answer. FIFO answers almost no direct LoCoMo question (3.4) yet has


                                                       9
                                          Mem-Gallery                     MemEye                           LoCoMo
 Method / Model
                                  Ext.   Reas.   Mgmt.    Avg.    Y1     Y2     Y3    Avg.    Dir.   Comp.-T.    Open-R.   Avg.

 Frontier capacity references
 GPT-5.6 Luna                     89.4    74.1     86.9   85.2   64.8   62.6   74.8   64.6    76.5        70.4      59.6   70.0
 Claude Sonnet 5                  86.2    84.8     81.7   85.2   62.4   52.8   64.5   57.2    76.5        71.7      70.0   73.2
 Training-free memory methods
 Full Memory (Text)               39.0    23.4     74.6   38.7   19.1   24.5   38.9   23.7    24.5        21.1      80.4   38.9
 FIFO                             20.5     3.7     70.9   24.7   28.4   23.2   33.9   26.1     3.4         5.1      84.5   25.6
 RAG                              50.7    57.0     82.1   56.3   32.5   29.4   52.7   32.9    58.1        44.4      79.5   60.2
 Generative Agents                29.8    21.5     78.7   33.7   27.5   22.0   46.4   27.2    14.2        15.1      84.5   33.2
 MemGPT                           48.3    51.6     78.0   53.0   33.9   28.0   47.3   27.2    58.7        43.1      78.6   59.8
 Full Memory (Multimodal)         34.6    11.2     67.2   33.5   33.9   29.8   45.5   32.4    13.8        11.4      80.6   32.3
 NGM                              88.1    70.1     87.3   83.3   74.8   52.4   79.8   62.6    48.7        35.6      79.8   53.3
 AUGUSTUS                         66.1    61.4     79.5   67.4   67.5   46.6   72.7   55.9    44.7        33.3      81.1   51.0
 UniversalRAG                     90.1    70.6     73.5   83.3   75.8   52.8   76.4   63.4    58.2        44.6      78.6   60.0
 External trained managers
 Memory-R2                        75.8    49.1     83.6   74.0   80.0   62.1   81.4   67.0    53.3        39.8      77.4   55.8
 MemAgent                         36.3    18.2     79.9   40.3   35.1   28.2   35.7   33.6    27.3        22.2      82.8   38.6
 Ours: Qwen3.5-9B memory policy
 MemRSI-Env                       84.4    78.5     89.9   83.8   73.1   57.7   75.4   64.6    71.1        56.4      78.8   68.8
 MemRSI-Warmup                    85.8    77.8     82.1   83.2   73.4   63.8   75.0   68.1    72.9        60.9      80.2   71.3
 MemRSI                           89.3    85.5     87.3   88.0   80.4   64.0   75.5   70.6    76.3        64.5      80.7   74.0


Table 1 Answer quality on the three main benchmarks (Llama-3.3 judge, %). Ext./Reas./Mgmt.: extraction/reason-
ing/management; Y1–Y3: MemEye levels; Dir./Comp.-T./Open-R.: direct/compositional–temporal/open–robustness.
Controlled methods share the Qwen3.5-9B answer agent; GPT and Claude write and answer with their own models.
MemRSI -Env uses the Memory Environment without post-training, and MemRSI -Warmup adds SFT. Bold marks
the best average, computed over all questions including categories not shown.


                   Memory Environment                        Memory Policy Learning          Recursive Policy–Harness Evolution

 Free-form memory (w/o Environment) 78.20                 + SFT           83.22          Matched continuation       84.36
 Structured memory (MemRSI -Env)    83.80                 + Standard GRPO 81.65          Fixed best-evolved harness 86.33
                                                          + SC-GRPO (E0 ) 85.62          Recursive evolution (E4 )  88.03

Table 2 Component ablation on Mem-Gallery. Judge scores (%) with the Qwen3.5-9B manager and answer agent.


the best open–robustness score (84.5); on Mem-Gallery it scores 3.7 on reasoning but 70.9 on management. A
memory that keeps little gives the answer agent little to work with, so it often declines, and on these questions
declining is correct. A richer memory pulls the other way: when the bank holds many related observations, the
answer agent more often finds something that looks relevant and answers instead of declining. Accordingly,
answer refusal is the category where MemRSI drops most relative to MemRSI -Env on Mem-Gallery (90.5 to
86.9; Table 4), while refusals on questions that the evidence does support remain rare (Fig. 15). The lower
scores on these families therefore reflect how much the bank exposes, not missing knowledge.
Each of the three components of MemRSI contributes, and each has a natural weaker alternative. Table 2 replaces
each component of §3 with a simpler choice on Mem-Gallery. Letting the manager write free-form notes,
without layers, validated operations, or source links, gives 78.2; the structured bank alone raises this to 83.8.
SFT then teaches the manager to write valid transactions, and SC-GRPO rewards banks that lead to correct
answers (Ranzato et al., 2016), reaching 85.6. Standard GRPO, which rolls out whole conversations instead
of single sessions from a shared state, produces long and noisy rollouts and stops at 81.7. On top of the
saturated policy, Recursive Policy–Harness Evolution adds 2.4 points, more than either fixed-harness control
(§4.4).
The learned bank is both smaller and more useful than a retrieval store. UniversalRAG stores retrieval units
for the whole history, whereas the manager decides what to keep, merge, or replace. In twelve of fourteen
histories, the learned bank uses fewer tokens, typically about half as many (median reduction 48.4%), and it
still answers better on every benchmark (Fig. 9). On MemEye, where the two banks are about the same size,
the learned bank still scores about 10% higher, so the gain comes from what is stored rather than how much.




                                                                 10
     Method                         Mem-Gallery MemEye LoCoMo MemLens LongMemEval LME-v2 Web LME-v2 Enterprise PersonaMem
     Ours (MemRSI )                       88.0            69.7       71.9     63.1                           81.6                 53.9               52.7             72.7
     Ours (MemRSI -Env)                   83.8            64.6       68.8     52.7                           76.8                 52.4               41.4             61.6
     UniversalRAG                         83.3            63.4       60.0     59.4                           72.4                 26.8               27.8             72.7
     NGM                                  83.3            62.6       53.3     57.4                           63.8                 22.0               19.3             72.5

Table 3 Cross-dataset transfer under a fixed answer protocol. One Mem-Gallery-trained policy is reused without target
 adaptation. PersonaMem reports normalized MCQ exact match; all other datasets report the judge score.



                                        Env          Trained                                                                  Env bank             MemRSI bank

                           Mem-Gallery                             MemEye                                                            89.4 (+4.8)
                                  +4.2        +1.1                                                          90      88.0 (+4.2)                      88.3 (+6.3)
                  90




                                                                                          Judge score (%)
Judge score (%)
                                                                     +6.0    +3.8
                  70                                       +20.2                                            86                                                     84.4 (+3.8)
                         +23.9

                                                                                                                                         84.6
                  50                                                                                        82         83.8
                                                                                                                                                        82.0
                  30                                                                                                                                                  80.6
                                                                                                            78
                       Gemma     Qwen     Qwen          Gemma       Qwen    Qwen                                      Qwen               Qwen        GPT-5.6        Claude
                         4B       9B       27B            4B         9B      27B                                       9B                 27B         Luna         Sonnet 5


 Figure 4 Manager generalization. Judge scores of Env and                                  Figure 5 Answer-agent generalization. Mem-Gallery judge
 trained managers, each trained on the evaluated bench-                                    scores when four answer agents read the same evolved 9B
 mark and read by the Qwen3.5-9B answer agent. Labels                                      bank (filled markers) or the matching Env bank (hollow
 give gains over Env.                                                                      markers). Labels give gains.


 4.3                   Generalization (RQ2)
 Beyond accuracy on the training benchmarks, a useful memory policy should also generalize to new histories,
 model backbones, and answer agents. This section therefore applies the Mem-Gallery policy to unseen
 benchmarks, repeats policy learning with other manager backbones, and reads the learned memory with
 other answer agents.
 One policy trained on Mem-Gallery improves memory in all eight settings. We apply the Mem-Gallery manager
 unchanged to each target history, with no target training or checkpoint selection. It improves over MemRSI -
 Env on Mem-Gallery and in all seven unseen settings and matches or exceeds UniversalRAG and NGM
 throughout (Table 3). The gains are largest where histories are long or heterogeneous: 10.4 points on
 MemLens, 11.3 on LongMemEval-v2 Enterprise, and 11.1 points of exact match on PersonaMem (Fig. 10).
 LongMemEval-v2 shows the contrast most clearly: its web and enterprise histories are far from conversational,
 and the two retrieval baselines fall to 24.0 on average, consistent with the reported bias of retrieval pipelines
 toward conversational context (Wu et al., 2026), while the learned memory stays at 53.3. What transfers is
 therefore how the manager organizes a history, not a fit to particular questions.
 Policy learning benefits managers of different sizes and model families. With the answer agent fixed, training
improves every manager on both Mem-Gallery and MemEye (Fig. 4). The smaller the manager, the larger
the gain: Gemma4-4B improves by more than 20 points on both benchmarks, Qwen3.5-9B by 4–6, and
Qwen3.8-27B by 1–4. An untrained small model writes poor memory and has the most to gain, but even the
27B manager, which already writes a strong bank, still improves.
The learned memory remains useful when the answer agent changes. We keep the evolved 9B bank fixed and
 change who reads it: two Qwen models, GPT, and Claude (Fig. 5). Every answer agent scores 3.8 to 6.3
 points higher with the learned bank than with the MemRSI -Env bank. The improvement therefore lies in
 the memory itself rather than in a fit to the 9B answer agent used during training.




                                                                                     11
       9B answer agent                     27B answer agent        Fixed best-evolved harness        9B recipe transfer        GPT proposer            Matched continuation

                                 (a) 9B manager                     (b) 9B controls                   (c) 27B manager                        (d) 27B controls

                        89                                 89                                89                                     89




      Judge score (%)
                        87                                 87                                87                                     87


                        85                                 85                                85                                     85


                        83                                 83                                83                                     83

                             Env E0   E1    E2   E3   E4        Env E0   E1   E2   E3   E4        Env E0    E1    E2      E3   E4        Env E0   E1     E2   E3   E4

Figure 6 Recursive Policy–Harness Evolution of 9B and 27B managers (Mem-Gallery judge score, %). Env is MemRSI -Env,
E0 the SC-GRPO policy, and E1 –E4 the retained revisions; the 27B manager keeps E2 after the second round. (a,c)
Scores under the 9B and 27B answer agents. (b) Retraining from SFT with the best-evolved harness fixed, plotted at
the training lengths of E0 , E2 , and E4 . (d) Endpoints of the 9B recipe and GPT-proposed revisions after two rounds
on 27B. Red dashed lines mark matched continuation.


4.4              Recursive Policy–Harness Evolution (RQ3)
The preceding results do not separate recursive evolution from the training that precedes it. We therefore
start from SC-GRPO policies trained to saturation (E0 ) and ask two questions: does evolving the harness
keep improving the policy, and is the gain due to the revisions rather than to further training?
Recursive evolution keeps improving after fixed-harness training has saturated.    For the 9B manager, each
retained revision raises the score, from 85.6 at E0 to 88.0 at E4 (Fig. 6a). This gain is larger than what SFT
and SC-GRPO together add over MemRSI -Env. The 27B manager shows the same pattern more sharply:
fixed-harness SC-GRPO leaves its score unchanged under the 9B answer agent, and the improvement comes
only once the harness is revised (Fig. 6c).
The gain comes from revising the harness, not from training longer. Two controls give the policy the same extra
training without recursive revision (Fig. 6b,d). Matched continuation keeps training E0 under the initial
harness, and the score drops below E0 for both managers: further training under the initial harness brings
no additional gain. The second control takes the final evolved harness and trains a new policy with it from
SFT. If the evolved harness were simply a better fixed recipe, this should reach E4 . Instead, training is
unstable and never reaches E4 . One likely reason is that each revision was designed for the failures of the
policy at that point; applied from the start, it acts on a policy that has not yet developed the behavior those
revisions were meant to refine. The harness is useful because it evolves together with the policy.
Revisions work best for the policy that proposed them. For the 27B manager, we compare its own revisions
with two alternatives: applying the 9B revision sequence, and letting GPT propose revisions (Fig. 6d). Both
alternatives improve over E0 , but the 27B manager ’s own revisions end highest. Revisions found for the 9B
manager only partly fit the 27B manager, whose failures differ. GPT is a stronger general model, yet in
this comparison its proposals end slightly below those of the 27B manager itself, suggesting that having the
policy diagnose its own behavior and propose its own revisions can matter as much as the strength of the
proposer.
A stronger answer agent reveals more of the improvement. Revisions are selected with the 9B answer agent, yet
the same banks also improve under the 27B answer agent, often by more (Fig. 6a,c). For the 27B manager,
the gain over MemRSI -Env doubles when the 27B agent reads the bank, reaching 89.8. The 9B agent thus
cannot use all of what the improved memory contains, and selection with it, if anything, understates the
improvement.
Effective revisions refine the feedback the policy learns from. All four retained revisions modify H sig or H opt ,
and each refines the credit structure of its parent (Fig. 7a). E1 replaces the session-level reward, shared by
all operations, with per-operation credit measured by replaying the transaction without each operation. E2
measures that credit on the final bank instead of right after the session, and gives the largest gain: a write’s
value often shows only later, for example when a subsequent update overwrites what an earlier question


                                                                                        12
                                            H sig     H opt          H sig + H opt     H mem

                                     (a) Retained revisions                                          (b) Memory-harness revisions
    E1 Per-operation credit              +0.30
                                                                                     Memory Build     −4.58
    E2 Final-bank feedback                                          +1.05
E3 State-change grouping            +0.24
                                                                                     Memory Read                       −1.00
 E4 Support-only variance                                  +0.82

                              0   0.25      0.5     0.75      1.0                                   −6        −4        −2        0
                                  Judge gain over parent (pts)                                      Judge change after training (pts)
Figure 7 Effects of recursive harness revisions. (a) Judge gain of each retained revision over its parent, colored by the
revised component. (b) Judge change after training under the two memory-harness (H mem ) searches: Memory Build
changes the bank structure, and Memory Read changes only reward-time retrieval. Table 7 lists all searched attempts.


needed. E3 groups credit around the operations that change memory state, and E4 restricts variance control
to operations whose credit is actually measured. Read together, the sequence moves from one score per
session toward credit for each decision, measured where its consequences appear. Each step was proposed
from the failures that remained after the previous revision, refining the credit structure progressively rather
than specifying it at once. After SC-GRPO saturates, the bottleneck is attributing answer outcomes to
individual memory decisions.
Revising the memory harness instead disrupts learning. To understand why the effective revisions concentrate
on credit, we run the same recursive process restricted to H mem , in two settings (Fig. 7b). In Memory Build,
revisions change how the bank is structured, for example linking each record to more source rounds and
images. The score falls by 4.6 points: the new structure changes the states the policy had learned to handle,
so it must relearn them, and the added links introduce redundant records. In Memory Read, revisions change
the retrieval used to compute the training reward. The reward rises during search, but the score falls by
1.0 point under the fixed retrieval of formal evaluation: better retrieval raised the reward without the policy
writing a better bank. Both failures share a cause. Changing the memory structure alters the environment
the policy acts in, and changing the reward-time retrieval alters what the reward measures; neither improves
what the policy learns from its own decisions, which is what the credit revisions do.


5     Conclusion and Limitations
MemRSI introduces a framework in which a memory manager and the harness that trains it improve together.
A stateful Memory Environment organizes multimodal experience into State, History, and Records with
source provenance, and Memory Policy Learning with SFT and SC-GRPO establishes a capable manager
on it. Recursive Policy–Harness Evolution then lets the manager diagnose its own memory experience and
revise the harness it learns from. MemRSI achieves the highest score among controlled methods on three
benchmarks and exceeds both frontier references, and recursive evolution brings further gains beyond policy
learning under a fixed harness. A single policy selected on Mem-Gallery generalizes to unseen benchmarks
and answer agents, policy learning carries over to other manager backbones, and the learned memory is on
average more compact than raw retrieval. The analysis shows how successive revisions turn memory outcomes
into more useful feedback for the manager ’s next updates.

Limitations and future work. MemRSI is developed primarily for personal assistance, in which a single
memory manager maintains memory over multimodal conversations. Other forms of agent memory are
evaluated through transfer to web-agent trajectories, and settings such as embodied or multi-agent systems
may involve additional forms of interaction and feedback in the harness. The recursive evolution study uses
9B and 27B managers and Mem-Gallery as the source benchmark. The retained revisions all change feedback
and policy updates, while revisions to the memory harness did not help in our searches; other environments
may favor different components. Future work could apply recursive evolution to other memory environments,
such as procedural memory in web and embodied agents. It can also scale the evolution search with larger
budgets and more efficient strategies to explore more harness components.


                                                                    13
References
Yuanchen Bei, Tianxin Wei, Xuying Ning, Yanjun Zhao, Zhining Liu, Xiao Lin, Yada Zhu, Hendrik Hamann, Jingrui
  He, and Hanghang Tong. Mem-Gallery: Benchmarking multimodal long-term conversational memory for MLLM
  agents. In Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1:
  Long Papers), pages 40750–40784, San Diego, California, United States, July 2026. Association for Computational
  Linguistics. doi: 10.18653/v1/2026.acl-long.1892. https://aclanthology.org/2026.acl-long.1892/.
Tong Chen, Chuanyang Jin, Eryk Helenowski, Weizhe Yuan, Jason Weston, Ilia Kulikov, Xian Li, and Swarnadeep
  Saha. Self-improving memory: Meta-optimization and harness distillation for continual learning agents. Blog post,
  RAM @ Meta AI, 2026. https://facebookresearch.github.io/RAM/blogs/self_improving_memory/.
Prateek Chhikara, Dev Khant, Saket Aryan, Taranjeet Singh, and Deshraj Yadav. Mem0: Building production-ready
  AI agents with scalable long-term memory. arXiv preprint arXiv:2504.19413, 2025.
DeepSeek-AI. DeepSeek-R1: Incentivizing reasoning capability in LLMs via reinforcement learning. arXiv preprint
  arXiv:2501.12948, 2025.
Yiming Du, Baojun Wang, Yifan Xiang, Zhaowei Wang, Wenyu Huang, Boyang Xue, Bin Liang, Xingshan Zeng,
  Fei Mi, Haoli Bai, Lifeng Shang, Jeff Z. Pan, Yuxin Jiang, and Kam-Fai Wong. Memory-T1: Reinforcement
  learning for temporal reasoning in multi-session agents. In The Fourteenth International Conference on Learning
  Representations, 2026. arXiv:2512.20092.
Junyu Feng, Binxiao Xu, Jiayi Chen, Mengyu Dai, Cenyang Wu, Haodong Li, Bohan Zeng, Yunliu Xie, Hao Liang,
  Ming Lu, and Wentao Zhang. M2A: Multimodal memory agent with dual-layer hybrid memory for long-term
  personalized interactions, 2026. https://arxiv.org/abs/2602.07624.
Lang Feng, Zhenghai Xue, Tingcong Liu, and Bo An. Group-in-group policy optimization for LLM agent training. In
  Advances in Neural Information Processing Systems, 2025. arXiv:2505.10978.
Chrisantha Fernando, Dylan Banarse, Henryk Michalewski, Simon Osindero, and Tim Rocktäschel. Promptbreeder:
  Self-referential self-improvement via prompt evolution. In International Conference on Machine Learning, 2024.
  arXiv:2309.16797.
Matthew Fisher. Neural graph memory: A structured approach to long-term memory in multimodal agents. Zenodo
 preprint, 2025.
Irving John Good. Speculations concerning the first ultraintelligent machine. In Advances in Computers, volume 6,
   pages 31–88. Academic Press, 1966.
Minghao Guo, Qingyue Jiao, Zeru Shi, Yihao Quan, Boxuan Zhang, Danrui Li, Liwei Che, Wujiang Xu, Shilong
  Liu, Zirui Liu, Mubbasir Kapadia, Vladimir Pavlovic, Jiang Liu, Mengdi Wang, Yiyu Shi, Dimitris N. Metaxas,
  and Ruixiang Tang. MemEye: A visual-centric evaluation framework for multimodal agent memory, 2026. https:
 //arxiv.org/abs/2605.15128.
Shengran Hu, Cong Lu, and Jeff Clune. Automated design of agentic systems. In International Conference on Learning
  Representations, 2025.
Wei-Chieh Huang, Weizhi Zhang, Yueqing Liang, Yuanchen Bei, Yankai Chen, Tao Feng, Zhen Tan, Yu Wang, Tianxin
 Wei, Shanglin Wu, et al. A survey of agent memory in the second half: Towards self-evolving and long-horizon
 agents. Transactions on Machine Learning Research, 2026.
Max Jaderberg, Valentin Dalibard, Simon Osindero, Wojciech M. Czarnecki, Jeff Donahue, Ali Razavi, Oriol Vinyals,
 Tim Green, Iain Dunning, Karen Simonyan, et al. Population based training of neural networks. arXiv preprint
 arXiv:1711.09846, 2017.
Jitesh Jain, Shubham Maheshwari, Ning Yu, Wen-mei Hwu, and Humphrey Shi. Augustus: An llm-driven multimodal
   agent system with contextualized user memory. arXiv preprint arXiv:2510.15261, 2025.
Bowen Jiang, Zhuoqun Hao, Young-Min Cho, Bryan Li, Yuan Yuan, Sihao Chen, Lyle Ungar, Camillo J. Taylor, and
  Dan Roth. Know me, respond to me: Benchmarking LLMs for dynamic user profiling and personalized responses
  at scale, 2025. https://arxiv.org/abs/2504.14225.
Seth Karten, Joel Zhang, Tersoo Upaa Jr, Ruirong Feng, Wenzhe Li, Chengshuai Shi, Chi Jin, and Kiran Vodrahalli.
  Continual harness: Online adaptation for self-improving foundation agents. arXiv preprint arXiv:2605.09998, 2026.




                                                        14
Hyunin Lee, Jinglue Xu, Jeffrey Seely, Donghyun Lee, Matei Zaharia, and Yujin Tang. Recursive harness self-
  improvement. arXiv preprint arXiv:2607.15524, 2026a. https://arxiv.org/abs/2607.15524.
Yoonho Lee, Roshen Nair, Qizheng Zhang, Kangwook Lee, Omar Khattab, and Chelsea Finn. Meta-harness: End-to-
  end optimization of model harnesses. arXiv preprint arXiv:2603.28052, 2026b.
Yangning Li, Weizhi Zhang, Yuyao Yang, Wei-Chieh Huang, Yaozu Wu, Junyu Luo, Yuanchen Bei, Henry Peng Zou,
  Xiao Luo, Yusheng Zhao, et al. A survey of rag-reasoning systems in large language models. In Findings of the
  Association for Computational Linguistics: EMNLP 2025, pages 12120–12145, 2025.
Chengzhi Liu, Yuzhe Yang, Sophia Xiao Pu, Yepeng Liu, Lin Long, Yichen Guo, Nuo Chen, Zhaotian Weng, Elena
  Kochkina, Simerjot Kaur, Charese Smiley, Xiaomo Liu, James Zou, Sheng Liu, Yuheng Bu, Songyou Peng, and
  Xin Eric Wang. WorldMemArena: Evaluating multimodal agent memory through action-world interaction, 2026a.
  https://arxiv.org/abs/2605.29341.
Jiaqi Liu, Xinyu Ye, Peng Xia, Zeyu Zheng, Cihang Xie, Mingyu Ding, and Huaxiu Yao. EvolveMem: Self-evolving
   memory architecture via AutoResearch for LLM agents. arXiv preprint arXiv:2605.13941, 2026b.
Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, and Percy Liang.
  Lost in the middle: How language models use long contexts. Transactions of the Association for Computational
  Linguistics, 12:157–173, 2024. doi: 10.1162/tacl_a_00638. https://aclanthology.org/2024.tacl-1.9/.
Zewen Liu, Zhan Shi, Yisi Sang, Bing He, Minhua Lin, Tianxin Wei, Dakuo Wang, Benoit Dumoulin, Wei Jin, and
  Hanqing Lu. Adaptive auto-harness: Sustained self-improvement for agentic system deployment on open-ended
  task streams. arXiv preprint arXiv:2606.01770, 2026c.
Lin Long, Yichen He, Wentao Ye, Yiyuan Pan, Yuan Lin, Hang Li, Junbo Zhao, and Wei Li. Seeing, listening,
  remembering, and reasoning: A multimodal agent with long-term memory, 2025. https://arxiv.org/abs/2508.09736.
Weitao Ma, Xiaocheng Feng, Lei Huang, Xiachong Feng, Zhanyu Ma, Jun Xu, Jiuchong Gao, Jinghua Hao, Renqing
 He, and Bing Qin. Fine-Mem: Fine-grained feedback alignment for long-horizon memory management, 2026.
 https://arxiv.org/abs/2601.08435.
Yecheng Jason Ma, William Liang, Guanzhi Wang, De-An Huang, Osbert Bastani, Dinesh Jayaraman, Yuke Zhu,
  Linxi Fan, and Anima Anandkumar. Eureka: Human-level reward design via coding large language models. In The
  Twelfth International Conference on Learning Representations, 2024.
Adyasha Maharana, Dong-Ho Lee, Sergey Tulyakov, Mohit Bansal, Francesco Barbieri, and Yuwei Fang. Evaluating
  very long-term conversational memory of LLM agents. In Proceedings of the 62nd Annual Meeting of the Association
  for Computational Linguistics (Volume 1: Long Papers), pages 13851–13870, Bangkok, Thailand, August 2024.
  Association for Computational Linguistics. doi: 10.18653/v1/2024.acl-long.747. https://aclanthology.org/2024.
  acl-long.747/.
Xuying Ning, Dongqi Fu, Tianxin Wei, Yuanchen Bei, Xiyuan Yang, Wujiang Xu, Yueqi Song, Bingxuan Li, Zihao
  Li, Hanqing Zeng, et al. EvoHarness-RL: Learning runtime harness coordination for self-evolving agents. arXiv
  preprint arXiv:2608.05446, 2026.
OpenAI. GPT-4 technical report. arXiv preprint arXiv:2303.08774, 2023.
Long Ouyang, Jeff Wu, Xu Jiang, Diogo Almeida, Carroll L. Wainwright, Pamela Mishkin, Chong Zhang, Sandhini
  Agarwal, Katarina Slama, Alex Ray, et al. Training language models to follow instructions with human feedback.
  In Advances in Neural Information Processing Systems, volume 35, 2022.
Siru Ouyang, Jun Yan, I-Hung Hsu, Yanfei Chen, Ke Jiang, Zifeng Wang, Rujun Han, Long T. Le, Samira Daruki,
   Xiangru Tang, Vishy Tirumalashetty, George Lee, Mahsan Rofouei, Hangfei Lin, Jiawei Han, Chen-Yu Lee, and
   Tomas Pfister. ReasoningBank: Scaling agent self-evolving with reasoning memory. In The Fourteenth International
  Conference on Learning Representations, 2026. arXiv:2509.25140.
Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez.
  MemGPT: Towards LLMs as operating systems, 2023. https://arxiv.org/abs/2310.08560.
Joon Sung Park, Joseph O’Brien, Carrie Jun Cai, Meredith Ringel Morris, Percy Liang, and Michael S Bernstein.
  Generative agents: Interactive simulacra of human behavior. In Proceedings of the 36th annual acm symposium on
  user interface software and technology, pages 1–22, 2023.




                                                        15
Jack Parker-Holder, Raghu Rajan, Xingyou Song, André Biedenkapp, Yingjie Miao, Theresa Eimer, Baohe Zhang,
  Vu Nguyen, Roberto Calandra, Aleksandra Faust, Frank Hutter, and Marius Lindauer. Automated reinforcement
  learning (AutoRL): A survey and open problems. Journal of Artificial Intelligence Research, 74:517–568, 2022.
Marc’Aurelio Ranzato, Sumit Chopra, Michael Auli, and Wojciech Zaremba. Sequence level training with recurrent
 neural networks. In International Conference on Learning Representations, 2016. arXiv:1511.06732.
Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan, and Daniel Chalef. Zep: A temporal knowledge
  graph architecture for agent memory. arXiv preprint arXiv:2501.13956, 2025.
Xiyu Ren, Zhaowei Wang, Yiming Du, Zhongwei Xie, Chi Liu, Xinlin Yang, Haoyue Feng, Wenjun Pan, Tianshi
  Zheng, Baixuan Xu, et al. Memlens: Benchmarking multimodal long-term memory in large vision-language models.
  arXiv preprint arXiv:2605.14906, 2026.
Jürgen Schmidhuber. Gödel machines: Fully self-referential optimal universal self-improvers. In Ben Goertzel and
  Cassio Pennachin, editors, Artificial General Intelligence, pages 199–226. Springer, 2007.
Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y. K.
  Li, Y. Wu, and Daya Guo. DeepSeekMath: Pushing the limits of mathematical reasoning in open language models.
  arXiv preprint arXiv:2402.03300, 2024. https://arxiv.org/abs/2402.03300.
Zhiyu Shen, Ziming Wu, Fuming Lai, Shaobing Lian, and Yanghui Rao. MemBuilder: Reinforcing LLMs for long-term
  memory construction via attributed dense rewards, 2026. https://arxiv.org/abs/2601.05488.
Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion: Language agents
  with verbal reinforcement learning. In Advances in Neural Information Processing Systems, volume 36, 2023.
Jingyu Sun, Yan Lin, Yuyang Xue, Yifan Wang, Zhengtao Yao, Rui Qian, Zefeng Xu, Jiachen Li, Xianyang Liu,
  Jiancheng Pan, Jingyuan Sun, Syed Murtuza Baker, and Hongpeng Zhou. PMMC: Prospective multimodal memory
   compilation for long-term LVLM agents, 2026. https://arxiv.org/abs/2608.00962.
Richard S. Sutton and Andrew G. Barto. Reinforcement Learning: An Introduction. MIT Press, second edition, 2018.
Mirac Suzgun, Mert Yuksekgonul, Federico Bianchi, Dan Jurafsky, and James Zou. Dynamic cheatsheet: Test-time
  learning with adaptive memory. In Proceedings of the 19th Conference of the European Chapter of the Association
  for Computational Linguistics (Volume 1: Long Papers), pages 7080–7106, 2026.
Xiaoqiang Wang, Ting-En Lin, Yuchuan Wu, Pinyi Zhang, Caixin Kang, Ling Li, Bingxue Qiu, Jieping Ye, Yongbin
  Li, and Bang Liu. Harnessrl: Co-evolving policies with a just-in-time training harness for open-ended rl. arXiv
  preprint arXiv:2610.26426, 2026a. https://arxiv.org/abs/2610.26426.
Yu Wang and Xi Chen. MIRIX: Multi-agent memory system for LLM-based agents, 2025. https://arxiv.org/abs/
  2507.07957.
Yu Wang, Ryuichi Takanobu, Zhiqi Liang, Yuzhen Mao, Yuanzhe Hu, Julian McAuley, and Xiaojian Wu. Mem-α:
  Learning memory construction via reinforcement learning. arXiv preprint arXiv:2509.25911, 2025.
Yubo Wang, Qiuyu Zhao, Zenghui Sun, Shichao Dong, Jinsong Lan, Xiaoyong Zhu, Haoyang Li, Bo Zheng, and
  Lei Chen. CMI-Mem: Toward generalizable long-term memory management via CMI-augmented reinforcement
  learning, 2026b. https://arxiv.org/abs/2607.20553.
Tianxin Wei, Noveen Sachdeva, Benjamin Coleman, Zhankui He, Yuanchen Bei, Xuying Ning, Mengting Ai, Yunzhe
  Li, Jingrui He, Ed H. Chi, Chi Wang, Shuo Chen, Fernando Pereira, Wang-Cheng Kang, and Derek Zhiyuan
  Cheng. Evo-Memory: Benchmarking LLM agent test-time learning with self-evolving memory. arXiv preprint
  arXiv:2511.20857, 2025.
Tianxin Wei, Zhan Shi, Minhua Lin, Bing He, Zewen Liu, Yisi Sang, Yuanchen Bei, Xuying Ning, Jiaru Zou, Ting-Wei
  Li, Xiao Lin, Yanjun Zhao, Chi Wang, Benoit Dumoulin, Dakuo Wang, Jingrui He, and Hanqing Lu. Evo-Harness:
  Context-to-harness skill compilation for self-evolving agents. In Proceedings of the 2026 Conference on Empirical
  Methods in Natural Language Processing, pages 22343–22358. Association for Computational Linguistics, October
  2026a. doi: 10.18653/v1/2026.emnlp-main.969. https://aclanthology.org/2026.emnlp-main.969/.
Zhepei Wei, Wenlin Yao, Baolin Peng, Danqing Wang, Qianhui Wu, Hao Cheng, Yu Meng, and Jianfeng Gao. Self-
  evolving coding agents via harness-policy optimization. arXiv preprint arXiv:2610.22791, 2026b. https://arxiv.
  org/abs/2610.22791.




                                                        16
Di Wu, Hongwei Wang, Wenhao Yu, Yuwei Zhang, Kai-Wei Chang, and Dong Yu. LongMemEval: Benchmarking
  chat assistants on long-term interactive memory. In The Thirteenth International Conference on Learning Repre-
  sentations, 2025. https://arxiv.org/abs/2410.10813.
Di Wu, Zixiang Ji, Asmi Kawatkar, Bryan Kwan, Jia-Chen Gu, Nanyun Peng, and Kai-Wei Chang. LongMemEval-V2:
  Evaluating long-term agent memory toward experienced colleagues. arXiv preprint arXiv:2605.12493, 2026.
Peng Xia, Jianwen Chen, Hanyang Wang, Jiaqi Liu, Kaide Zeng, Yu Wang, Siwei Han, Yiyang Zhou, Xujiang Zhao,
  Haifeng Chen, et al. SkillRL: Evolving agents via recursive skill-augmented reinforcement learning. arXiv preprint
  arXiv:2602.08234, 2026.
Yuxin Xiao, Zhiyun Lu, Jianyu Wang, Yangtian Zhang, Yang Song, Qifan Wang, and Bailin Wang. Recurrent harness
  for agentic continual learning. arXiv preprint arXiv:2610.12668, 2026.
Wujiang Xu, Zujie Liang, Kai Mei, Hang Gao, Juntao Tan, and Yongfeng Zhang. A-Mem: Agentic memory for LLM
 agents, 2025. https://arxiv.org/abs/2502.12110.
Sikuan Yan, Xiufeng Yang, Zuchao Huang, Ercong Nie, Zifeng Ding, Zonggen Li, Xiaowen Ma, Jinhe Bi, Kristian
  Kersting, Jeff Z. Pan, Hinrich Schütze, Volker Tresp, and Yunpu Ma. Memory-R1: Enhancing large language model
  agents to manage and utilize memories via reinforcement learning, 2025. https://arxiv.org/abs/2508.19828.
Sikuan Yan, Ahmed Bahloul, Ercong Nie, Susanna Schwarzmann, Riccardo Trivisonno, Volker Tresp, and Yunpu Ma.
  Memory-R2: Fair credit assignment for long-horizon memory-augmented LLM agents, 2026. https://arxiv.org/
  abs/2605.21768.
An Yang, Anfeng Li, Baosong Yang, et al. Qwen3 technical report. arXiv preprint arXiv:2505.09388, 2025.
Chengrun Yang, Xuezhi Wang, Yifeng Lu, Hanxiao Liu, Quoc V. Le, Denny Zhou, and Xinyun Chen. Large language
  models as optimizers. In International Conference on Learning Representations, 2024a.
John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press.
  SWE-agent: Agent-computer interfaces enable automated software engineering. In Advances in Neural Information
  Processing Systems, volume 37, 2024b.
Junyao Yang, Zongxia Li, Yucheng Shi, Zhongzhi Li, Ruhan Wang, Ruiwen Zhou, Haitao Mi, Shuicheng Yan, and
  Leowei Liang. Terminal-RSI: Recursive self-improving terminal agents via recursive self-rewrite and policy-refine.
  arXiv preprint arXiv:2610.22192, 2026.
Woongyeong Yeo, Kangsan Kim, Soyeong Jeong, Jinheon Baek, and Sung Ju Hwang. Universalrag: Retrieval-
 augmented generation over corpora of diverse modalities and granularities. In Proceedings of the 64th Annual
 Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 3843–3871, 2026.
Xunjian Yin, Xinyi Wang, Liangming Pan, Li Lin, Xiaojun Wan, and William Yang Wang. Gödel agent: A self-
  referential agent framework for recursively self-improvement. In Proceedings of the 63rd Annual Meeting of the
 Association for Computational Linguistics (Volume 1: Long Papers), pages 27890–27913, 2025. doi: 10.18653/v1/
  2025.acl-long.1354.
Hongli Yu, Tinghong Chen, Jiangtao Feng, Jiangjie Chen, Weinan Dai, Qiying Yu, Ya-Qin Zhang, Wei-Ying Ma,
  Jingjing Liu, Mingxuan Wang, and Hao Zhou. MemAgent: Reshaping long-context LLM with multi-conv RL-
  based memory agent. In International Conference on Learning Representations, 2026a. arXiv:2507.02259.
Xin Yu, Fei Xia, Jiaqi Pan, Youbao Tang, Chengzhi Liu, Adams Yu, Sicong Jiang, Yanfei Chen, Lingzhou Xue, and
  Ting Yu. Self-improvement memory enables continual recursive self-improvement. arXiv preprint arXiv:2611.18856,
  2026b. https://arxiv.org/abs/2611.18856.
Eric Zelikman, Eliana Lorch, Lester Mackey, and Adam Tauman Kalai. Self-taught optimizer (STOP): Recursively
  self-improving code generation. In Conference on Language Modeling, 2024. arXiv:2310.02304.
Guibin Zhang, Haotian Ren, Chong Zhan, Junhao Wang, He Zhu, Wangchunshu Zhou, and Shuicheng Yan.
  MemEvolve: Meta-evolution of agent memory systems. In Proceedings of the 43rd International Conference on
 Machine Learning, volume 306 of Proceedings of Machine Learning Research, pages 158215–158234, 2026a.
Hangfan Zhang, Shao Zhang, Kangcong Li, Chen Zhang, Yang Chen, Yiqun Zhang, Lei Bai, and Shuyue Hu. Self-
  harness: Harnesses that improve themselves. arXiv preprint arXiv:2606.09498, 2026b.
Haozhen Zhang, Quanyu Long, Jianzhu Bao, Tao Feng, Weizhi Zhang, Haodong Yue, and Wenya Wang. MemSkill:
  Learning and evolving memory skills for self-evolving agents. In Advances in Neural Information Processing Systems,
  2026c. arXiv:2602.02474.


                                                         17
Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. Darwin Gödel Machine: Open-ended evolution
  of self-improving agents. In The Fourteenth International Conference on Learning Representations, 2026d. https:
  //arxiv.org/abs/2505.22954.
Qizheng Zhang, Changran Hu, Shubhangi Upasani, Boyuan Ma, Fenglu Hong, Vamsidhar Kamanuru, Jay Rainton,
  Chen Wu, Mengmeng Ji, Hanchen Li, et al. Agentic context engineering: Evolving contexts for self-improving
  language models. arXiv preprint arXiv:2510.04618, 2025a.
Xin Zhang, Yanzhao Zhang, Wen Xie, Mingxin Li, Ziqi Dai, Dingkun Long, Pengjun Xie, Meishan Zhang, Wenjie
  Li, and Min Zhang. Bridging modalities: Improving universal multimodal retrieval by multimodal large language
  models. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), pages
  9274–9285, 2025b. arXiv:2412.16855.
Andrew Zhao, Daniel Huang, Quentin Xu, Matthieu Lin, Yong-Jin Liu, and Gao Huang. ExpeL: LLM agents are
  experiential learners. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 38, pages 19632–
  19642, 2024.
Junhao Zheng, Chengming Shi, Xidi Cai, Qiuke Li, Duzhen Zhang, Chenxing Li, Dong Yu, and Qianli Ma. Lifelong
  learning of large language model based agents: A roadmap. IEEE Transactions on Pattern Analysis and Machine
  Intelligence, 2026. doi: 10.1109/TPAMI.2025.3650546.
Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, and Yanlin Wang. MemoryBank: Enhancing large language models
 with long-term memory. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 38, 2024.
Shuyan Zhou, Frank F. Xu, Hao Zhu, Xuhui Zhou, Robert Lo, Abishek Sridhar, Xianyi Cheng, Tianyue Ou, Yonatan
  Bisk, Daniel Fried, Uri Alon, and Graham Neubig. WebArena: A realistic web environment for building autonomous
  agents. In The Twelfth International Conference on Learning Representations, 2024a.
Yifei Zhou, Andrea Zanette, Jiayi Pan, Sergey Levine, and Aviral Kumar. ArCHer: Training language model agents
  via hierarchical multi-turn RL. In International Conference on Machine Learning, 2024b.
Qiming Zhu, Shunian Chen, Rui Yu, Zhehao Wu, and Benyou Wang. From lossy to verified: A provenance-aware
  tiered memory for agents, 2026. https://arxiv.org/abs/2602.17913.
Tao Zou, Yichen He, Tian Qiu, Yuan Lin, and Hang Li. Task-focused memorization for multimodal agents, 2026.
  https://arxiv.org/abs/2605.31075.

Table of Contents

A Implementation Details                                                                                      19
    A.1   Benchmarks and Baselines . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
    A.2   Inference and Scoring . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19
    A.3   Policy Learning . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19

    A.4   Recursive Evolution Protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 19

B   Additional Results                                                                                        20
    B.1   Memory Quality (RQ1) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20

    B.2   Generalization and Source Evidence (RQ2) . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
    B.3   Recursive Evolution (RQ3) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22

C   Case Studies                                                                                              23

D Error Analysis                                                                                              27

E   Prompts                                                                                                   27




                                                       18
A     Implementation Details

A.1   Benchmarks and Baselines
Benchmark coverage. MemLens uses the pinned agent subset of 195 questions, 2,613 sessions, and 2,494
resolved images. LongMemEval-cleaned contains 500 questions, and LongMemEval-v2 keeps its browser
screenshots and question images.

Baseline adaptation. All training-free baselines share the dataset adapter and answer agent while keeping
their own storage and retrieval mechanisms. Memory-R2 uses its public checkpoint and prompt, constrained
JSON decoding, and the published no-op fallback, and MemAgent is reported as a second trained manager.
MemBuilder (Shen et al., 2026) and Memory-T1 (Du et al., 2026) are omitted because complete public
weights are unavailable.

A.2   Inference and Scoring
At evaluation, manager transactions are decoded greedily with thinking disabled (temperature 0, top-p 1, seed
42), with up to 229,376 input tokens and 32,768 output tokens in a 262,144-token engine context. Write and
update retrieval uses Qwen3-VL-Embedding-2B. For answering, each read path is frozen: evidence is ranked
by cosine similarity with gme-Qwen2-VL-2B-Instruct, ten units are selected, and their original source rounds
are merged in order without duplicates. Unless noted otherwise, the answer agent is BF16 Qwen3.5-9B with
medium thinking effort, a 32,768-token context, a 4,096-token output cap, and temperature 0; PersonaMem
uses the same context limit. Empty or truncated answers are retried once with thinking disabled and a
256-token cap. The judge score averages Llama-3.3 grades, and rounded accuracy counts grades of at least
0.5. Benchmark-specific token F1 is preserved, and PersonaMem uses normalized MCQ exact match.

A.3   Policy Learning
Policy initialization. Gemini 3.1 Pro generates demonstration transactions from each session, the current
bank, and the available operations. Mem-Gallery SFT trains for three epochs on 69 audited transactions
from six dialogues, with a seventh held out, using LoRA rank 16 and scale 32 and excluding prompt tokens
from the loss. RL uses 181 sessions and 1,091 grounded questions from 15 training dialogues. A question is
scored after its last supporting clue appears and stays hidden from the manager. Each session receives eight
rollouts at temperature 1, all starting from the same historical state and each executed on its own bank copy.
Prefix banks are generated greedily and refreshed between epochs.

Outcome learning. The reward combines answer F1 (0.85) with category-balanced answer quality (0.15) and
penalizes truncation, duplicate actions, missing EOS, excessive length, invalid image references, and missing
answer entities. A validity gate blocks positive advantage for recovered invalid writes. Each update uses eight
groups of eight rollouts, AdamW at 10−5 , gradient clipping at 1, and KL weight β = 0.03 against the policy
at the start of the round, with manager rollouts capped at 8,192 tokens. Training rewards use deterministic
answers with thinking disabled and a 256-token cap, while formal evaluation uses the frozen protocol above.

A.4   Recursive Evolution Protocol
Selection protocol. Because of the computational budget, the 9B search allows at most ten rejected revisions
(A1 –A10 ) and stops early when this limit is reached; by then, four revisions have been retained (E1 –E4 ;
Table 7). Each 9B candidate starts from its recorded parent. A completed run uses ten updates and 640
sampled trajectories on the same episode schedule, with learning rates of 10−5 and 2 × 10−6 for the first two
retained revisions and 10−6 for later searches. The BF16 Qwen3.5-9B proposer receives the current harness,
training outcomes, diagnostic evidence, and protocol constraints, and returns one revision. Revisions are
selected on 426 questions from four conversations held out from policy training; this development set is
reused across candidates. GME Top-10 retrieval, merged original-round evidence, the thinking 9B answer
agent, and the Llama-3.3 judge stay fixed. The continuation control matches the update count of the retained
path, excluding evaluations of other proposals.


                                                      19
                      Backbone         Stage          FR      VS     TTL     TR      VR     MR     KR      CD      AR     Overall

                                       Env            81.5   78.4    90.8    83.3    80.3   73.6   84.7   100.0   90.5     83.8
                      Qwen3.5-9B       Warmup         83.7   84.2    88.1   100.0    70.2   77.7   69.4   100.0   84.5     83.2
                                       MemRSI         84.2   90.3    90.5   100.0    82.7   82.4   83.3   100.0   86.9     88.0


Table 4 Mem-Gallery results by task category. Judge scores (%) under the fixed read path. Categories cover memory
extraction and adaptation (FR: factual retrieval, VS: visual-centric search, TTL: test-time learning), memory reasoning
(TR: temporal reasoning, VR: visual-centric reasoning, MR: multi-entity reasoning), and knowledge management (KR:
knowledge resolution, CD: conflict detection, AR: answer refusal) (Bei et al., 2026).


                                                                    Env          MemRSI

                            (a) Transaction quality                                                        (b) Source links per record
                                                                                    Mem-Gallery                          +60%
        Complete                      95.8                   98.1
                                                                                        MemEye             +24%
    Duplicate-free   92.8              94.4
                                                                                          LoCoMo                                         +136%

                      92         94          96         98          100                            0              50              100    150
                                 Transactions (%)                                                               Increase over Env (%)
Figure 8 Write quality and source links. (a) Share of the 359 session transactions, pooled over the three benchmarks,
that are complete (not truncated) and duplicate-free (no duplicate operations). (b) Increase over MemRSI -Env in
source rounds linked per record. Policies are trained on Mem-Gallery.


Credit revisions and implementation checks. The retained revisions (§4.4) all redistribute credit within a
transaction. Such a revision splits the actions a1:n of one transaction into spans with a segmentation rule
SegH and estimates the contribution ∆i of each span by bounded executor replay. A credit router CH
then redistributes the session-level group advantage Ag of Eq. 6 into span-level advantages Ae1:n , subject to
conservation:
                                        A
                                        e1:n = CH (Ag , SegH (a1:n ), ∆1:n ) ,
                                      X                                                                   (11)
                                          A
                                          ei = Ag .
                                                  i

Both SegH and CH are part of the harness and can change across revisions. Spans without replay support
receive zero credit. Before training, each revision is checked for activation, finite values, the support mask,
and conservation of credit, and it is selected by memory utility after training.

Audit trail. Proposals, diffs, training settings, checkpoints, and available evaluations are retained. Coding-
assisted repairs to trace alignment and to numerical or conservation guards are recorded separately.


B     Additional Results

B.1    Memory Quality (RQ1)
Task categories. Table 4 breaks down Mem-Gallery by task category. The largest gains over MemRSI -Env
appear in temporal reasoning, visual-centric search, and multi-entity reasoning. These categories require
locating a specific observation or combining evidence across sessions, consistent with the main finding that
post-training helps most on multi-step and temporal questions. Answer refusal is the only category with a
clear drop (90.5 to 86.9): with a richer bank, the answer agent more often finds related evidence and answers
questions it should decline (§4.2).

Write quality. After training, more transactions are complete and free of duplicates, and each record links
to more source rounds (Fig. 8). The trained manager therefore writes updates that execute as intended and
keeps the evidence links that answering later relies on.




                                                                            20
                                                                    Env           Warmup                 MemRSI

                              (a) Mem-Gallery                                         (b) MemEye                                          (c) LoCoMo
                                                                                                                           80
                  90                                              80




Judge score (%)
                                                                                                                           75
                                                                  70
                  80                                                                                                       70
                                                                  60
                                                                                                                           65
                  70                                              50
                                                                                                                           60
                         Recent        Mid            Old                 Recent               Mid          Old                 Recent           Mid         Old
                                            (d) Median token reduction                                            (e) Judge relative to UniversalRAG

   Mem-Gallery                                                                63.1% (4/4)                                   105.6%

                  MemEye                   −6.4% (2/4)                                                                               110.0%

                   LoCoMo                                              51.7% (6/6)                                                                       119.8%

                           −20         0         20         40          60           80                    100        105       110        115         120         125
                                      Reduction from UniversalRAG (%)                                             Judge relative to UniversalRAG (%)

 Figure 9 Evidence age and memory efficiency (Mem-Gallery-trained policy). (a–c) Mean judge and standard error by
 age of the latest source round. (d) Median per-history token reduction (48.4% over all 14 histories) and (e) relative
 judge against UniversalRAG, where 100% means equal quality. Parentheses count histories with smaller banks.


                                                                 Training benchmark                  Unseen setting

                                     Mem-Gallery                                      +4.2

                                 LME-v2 Enterprise                                                                                       +11.3
                                    PersonaMem*                                                                                        +11.1
                                        MemLens                                                                                  +10.4
                                         MemEye                                                +5.1
                                    LongMemEval                                            +4.8
                                         LoCoMo                               +3.1
                                     LME-v2 Web                  +1.5

                                                      0                   3                          6                 9                  12
                                                                                Gain over matched Env (points)
 Figure 10 Gains of the Mem-Gallery policy over MemRSI-Env (points). Blue: training benchmark; green: seven unseen
 settings. *PersonaMem uses normalized MCQ exact match; the other settings use the judge score.


 Memory efficiency and evidence age. Compared with UniversalRAG, the learned banks are smaller in 12
 of 14 histories and reach higher judge scores at the dataset level (Fig. 9). On MemEye, bank size relative
 to UniversalRAG varies across histories, yet the relative judge stays about 10% higher, indicating that the
 gain comes from what the bank stores rather than from storing more. Evidence-age bins are assigned after
 inference and leave retrieval unchanged. The learned policy gains on questions whose evidence appeared long
 before, showing that early observations remain accessible; since each bin holds a different group of questions,
 the bins compare question groups rather than measure memory decay (Fig. 9).

 B.2                   Generalization and Source Evidence (RQ2)
Transfer gains. The Mem-Gallery policy is reused on seven unseen settings and compared with the matching
MemRSI -Env manager in each (Fig. 10). Every setting improves, and the largest gains appear on MemLens,
LongMemEval-v2 Enterprise, and PersonaMem, whose histories are long or heterogeneous. This suggests
that the learned construction policy matters most when the raw history is hardest to organize.



                                                                                          21
                                           Text-only evidence         With source pixels

                    (a) Judge with and without source pixels                                              (b) MemEye gains by metric
                                                                                              40                +33.4
                                                                                                     +32.6
  Mem-Gallery


                                                                              Gain (points)
                                                          +0.7                                                                     +28.1
                                                                                              30
                                                                                                                          +22.2
      MemEye                                      +32.6                                       20

      LoCoMo                                                                                  10
                                                   +0.2
                                                                                               0
                0       20       40        60       80          100                                 Judge      Rounded    Token    Exact
                                                                                                                 acc.      F1      match
                                Judge score (%)
Figure 11 Contribution of source images. (a) Judge scores with and without linked pixels; memory text, captions, and
retrieval are unchanged. (b) MemEye gains in judge score, rounded accuracy (grades of at least 0.5), token F1, and
exact match. Memory comes from the Mem-Gallery-trained policy.


 Policy                                                                 Source decision                   Mem-Gallery    MemEye    LoCoMo

 SC-GRPO                                                                Starting point                          85.62      66.53       71.98
 MemRSI (E4 )                                                           Retained                               88.03       69.73       71.87
 Ordered-prefix candidate (A9)                                          Not retained                            85.74      68.59       71.59
 Trunk/branch candidate (A10)                                           Not retained                            87.21      70.70       71.12

Table 5 Transfer of candidate revisions. Judge scores (%) with the 9B answer agent. E4 is selected on Mem-Gallery;
A9 and A10 both start from E4 . MemEye (1,030 questions) and LoCoMo (1,174) serve as transfer settings outside
selection.


 Benchmark                                                                   MemRSI-Env                      SC-GRPO     MemRSI    Change

 Mem-Gallery (source)                                                                              83.8          85.6       88.0       +2.4
 Unseen settings
 MemEye                                                                                            64.6          66.5       69.7       +3.2
 MemLens                                                                                           52.7          62.4       63.1       +0.7
 LME-v2 Web                                                                                        52.4          50.1       53.9       +3.8
 LME-v2 Enterprise                                                                                 41.4          51.0       52.7       +1.7
 PersonaMem†                                                                                       61.6          70.5       72.7       +2.2
 LoCoMo                                                                                            68.8         72.0        71.9       −0.1
 LongMemEval                                                                                       76.8         84.2        81.6       −2.6

Table 6 MemRSI-Env, SC-GRPO, and MemRSI on the source and unseen settings. Both trained policies use Mem-Gallery
only, and the seven unseen settings are excluded from proposal and selection. MemEye and LoCoMo scores therefore
differ from Table 1, which reports the policy trained on each benchmark. Change is MemRSI minus SC-GRPO.
†
  PersonaMem uses normalized MCQ exact match; the other rows use the judge score.


Visual evidence. With memory text, captions, and retrieval rankings fixed, only access to the linked source
pixels is varied (Fig. 11). Restoring the pixels adds 32.6 judge points on MemEye, while Mem-Gallery
and LoCoMo change little. MemEye questions depend on fine visual details that captions and compressed
descriptions do not recover, so the source links let the manager consolidate memory without losing evidence
that an abstraction may omit.

B.3   Recursive Evolution (RQ3)
Transfer of revisions. Table 6 follows each setting from the Memory Environment through SC-GRPO to
recursive revision. SC-GRPO training on Mem-Gallery lifts most settings above MemRSI -Env, recursive
revision adds further gains in five of the seven unseen settings, and with both, MemRSI is above MemRSI -
Env on all eight. Revision is driven only by Mem-Gallery, which is multimodal, and its gains transfer best
to the other multimodal settings: MemEye and LongMemEval-v2 Web, which keeps its browser screenshots,
gain the most. The two settings without a revision gain, LoCoMo and LongMemEval, are conversational


                                                               22
 Attempt   Parent   Component       Revision                                                   Judge   Change   Decision

 E0        —        —               SC-GRPO                                                    85.62      —     Start
 A1        E0       H sig + H opt   Provenance-filtered action deletion with group centering      —       —     Stopped at 2/10
 E1        E0       H sig + H opt   Leave-one-action-out replay and action-level credit        85.92   +0.30    Retained
 A2        E0       H opt           Independent fixed five-turn chunks                         84.15   −1.47    Not retained
 A3        E1       H opt           Stateful fixed five-turn chunks                            84.86   −1.06    Not retained
 E2        E1       H sig           Measure action contributions at the final bank             86.97   +1.05    Retained
 A4        E2       H sig           Select replay counterfactuals by operation type            85.33   −1.64    Not retained
 E3        E2       H opt           Group credit at state-changing operations                  87.21   +0.24    Retained
 A5        E3       H opt           Weight segment credit by action density                    83.57   −3.64    Not retained
 A6        E3       H opt           Shrink credit by confidence                                86.74   −0.47    Not retained
 E4        E3       H opt           Restrict variance control to supported actions             88.03   +0.82    Retained
 A7        E4       H sig + H opt   Measure per-QA sign and coherence to route credit          85.09   −2.94    Not retained
 A8        E4       H sig           Estimate joint contributions of actions by coalition          —       —     Inactive
 A9        E4       H sig + H opt   Score ordered-prefix deletions and assign path credit      85.74   −2.29    Not retained
 A10       E4       H opt           Route credit by state-transition trunk and branch          87.21   −0.82    Not retained

Table 7 9B revision attempts on Mem-Gallery. Judge is reported as a percentage with the 9B answer agent; change is
in points relative to the listed parent. A1 stopped during training; A8 ended at the activation check before the first
update.


benchmarks whose questions rest mainly on text: LongMemEval has no images, and removing the source
pixels barely changes LoCoMo (Fig. 11). Two rejected candidates show that selection on one benchmark
does not always pick the best revision for another (Table 5). A10 falls short of E4 on Mem-Gallery and is
therefore not retained, but it scores highest on MemEye; A9 is below E4 on all three benchmarks.

Revision record. Table 7 classifies each 9B attempt by what it changes relative to its parent: a signal
revision changes what is scored, and an optimization revision changes how that feedback is grouped or
weighted. Attempts that end before scoring are classified by their proposal.

Memory-side search diagnostics. Construction revisions expanded coverage of source rounds and images
through provenance closure, which also introduced redundant records. Retrieval revisions changed the ev-
idence supplied to answer calls during reward computation, and their local search gains did not persist in
formal QA (Fig. 7b). Formal evaluation keeps frozen GME Top-10 retrieval and merged original-round
evidence throughout these searches.


C      Case Studies
This section examines what the evolved manager retains compared with SC-GRPO (E0 ), the policy that
recursive evolution starts from. Fig. 12 follows one question on an unseen MemEye history through the
stored note, the retrieved evidence, and the answer, Fig. 13 compares what the two policies store for a Mem-
Gallery question, and Fig. 14 follows every question about one photo-rich Mem-Gallery session. In all three
cases, the stages share the same environment, retrieval, and answer agent, only the manager differs, and
MemRSI is the policy trained on Mem-Gallery.

Evidence recovery on an unseen history. In this MemEye history, the user shares three similar glucose
dashboards in Session 6 and a follow-up dashboard in Session 11. The question asks which Session-6 screen
has the same time in range as the follow-up, which requires linking two images five sessions apart (Fig. 12).
Both MemRSI -Env and E0 fail across all four option orders, whereas MemRSI answers all four correctly.
The answer options name the screens, and the question with its options is the retrieval query, so a note that
keeps a screen’s name can be retrieved for it. E0 stores the matching screen as a generic daily dashboard
without its name, and of the two matching screens retrieval returns only the follow-up. MemRSI keeps the
screen name, so retrieval returns both screens and the answer agent can compare them. Keeping the name
pays off only five sessions later, which is the kind of delayed value that E2 credits by measuring each write



                                                                23
   M    Maya                     Session 6 · Apr 12                                                                 Session 11 · Apr 24


  Tracks her blood sugar with
  a health assistant over 12                                                                 five sessions later
  sessions.

   MemEye · unseen

                                “supporting trend” “daily card grid”       “later-night trend”                     “follow-up dashboard”
                                81% in range          90% in range         85% in range                            81% in range


                                             1 Note on the supporting trend         2 Retrieved                     3 Answer
  Question
  Which Session-6 screen
  has the same time in                         “…a daily dashboard visualizing       follow-up
  range as the follow-up        SC-GRPO        glucose trends, time in range…”                                       D. None of the three
  dashboard?                    E0                                                   supporting trend                correct in 0 of 4 option orders
                                                screen name dropped
  A. Supporting trend                                                                not retrieved
  B. Daily card grid
  C. Later-night trend
  D. None of the three                         “…the user's supporting trend
                                               dashboard visualizing glucose         follow-up
                                MemRSI                                                                               A. Supporting trend
                                               trends, time in range…”
  Correct answer                E4                                                   supporting trend                correct in 4 of 4 option orders
   A. Supporting trend                          screen name kept


Figure 12 Evidence recovery on an unseen MemEye history. Top: Maya shares three similar glucose dashboards in Session 6
and a follow-up five sessions later; labels are her names for the screens, and green frames mark the two with the same
time in range. Bottom: the question, whose options name the Session-6 screens and are asked in four orders, and for
each manager, the note stored for the supporting trend (1), the matching screens retrieval returns in every order (2),
and the answer (3). MemRSI -Env fails in all four orders.


on the final bank (Fig. 7a). The policy was never trained on MemEye, and the behavior that preserves the
name was learned on Mem-Gallery.

Program recovery. In Fig. 13, Liam shares four plotting programs and the plots of the first three, and the
question shows the missing logarithm plot and asks which program draws it. Retrieval matches the question
text and the plot against the stored notes and their images. E0 attaches images to the three plots but
stores each program as a text-only fact without its image, so retrieval returns the three plots but none of the
four programs, and the answer agent picks the exponential plot. MemRSI stores each program as a visual
record with its code image, retrieval returns all four programs, and the answer agent identifies the logarithm
program.

Photo-level records. Fig. 14 comes from another held-out history, whose user is also named Liam. In Ses-
sion 16, he shares 17 photos from a nature trail: five Mexican Petunias, four Blanket Flowers, and two
lookalike sparrow species with four photos each. E0 condenses the session into a single summary that names
the species but describes no individual photo, whereas MemRSI writes one record for each photo, with its
image and what the conversation says about it. The summary is enough to name what Liam saw but not to
answer questions about individual photos: E0 undercounts both flowers, finds no image for either described
photo, and identifies the sparrow in only two of four new photos. Over all 21 questions about the session,
E0 answers 15 correctly and MemRSI answers all 21. In all three cases, the evolved manager stores more of
each observation (its name, its image, or a record of its own), and the later questions depend on exactly this
information.




                                                                     24
   L    Liam                   Session 11 · May 10                                                             IMG_007, enlarged

                              IMG_001 IMG_002         IMG_003 IMG_004         IMG_005 IMG_006     IMG_007      def function_chart(filename):
  Shares four plotting
                                                                                                                   x = np.linspace(0, 5, 300)
  programs and the plots of
  the first three.                                                                                                 y = np.log(x)
                                                                                                                   plt.plot(x, y)
   Mem-Gallery · held-out              sine                 cosine              exponential      logarithm         plt.savefig(filename)
                                   program, plot         program, plot         program, plot    program only       plt.clf()




                                              1 Note on the logarithm program            2 Retrieved                  3 Answer
  Question
  Which program in the
  shared images draws this                     TEXT-ONLY FACT · IMG_007
  plot?                                        “Liam shared a Python script
                              SC-GRPO          named plot.py that defines a               3 plots                      IMG_006
                                               function_chart function to plot
                              E0               a logarithmic curve…”                      0 of 4 programs              the exponential plot

                                                   program image not attached

  The logarithm plot, never
  shared
                                               VISUAL RECORD · IMG_007
                                               “IMG_007 shows Liam's
                              MemRSI           Python plotting script… a                  3 plots                      IMG_007
                                               logarithmic curve using
                              E4               np.log(x)…”                                4 of 4 programs              the logarithm program
  Correct answer
   IMG_007                                         program image attached


Figure 13 Program recovery on a held-out Mem-Gallery history.    Top: the program and plot images Liam shares in
Session 11, with the logarithm program enlarged; its plot is never shared. Bottom: for each manager, the record type
and note stored for the logarithm program (1), what retrieval returns for the question, namely the three plots and
how many of the four programs (2), and the answer (3).




                                                                         25
   L   Liam      Session 16 · Dec 22      17 photos from a family trip to a nature trail                                       Mem-Gallery · held-out
                                  IMG_005                        IMG_008




             Mexican Petunia ×5                        Blanket Flower ×4                    Baird's Sparrow ×4                Field Sparrow ×4


1 Notes stored for Session 16


                                         SESSION SUMMARY
                                         “On 2024-12-22, Liam took his baby on a short family trip to a nature trail. They observed and photographed
  SC-GRPO                                various wildlife, including Mexican Petunia and Blanket Flower, a butterfly, a Baird's Sparrow, and a Field
                     1 note
  E0                                     Sparrow, which the baby pointed at.”

                                          no record for any single photo



                                                   IMG_005                                 IMG_008                            IMG_010
                                                   a pale pinkish white                    a close-up of a single             a small brown-and-tan
  MemRSI                                           Mexican Petunia                         Blanket Flower with                Baird's Sparrow
                     19 notes                                                              petals like tiny flames
  E4

                                       … one record for each of the 17 photos, plus a trip summary and a plan


2 Questions about Session 16

  Question                                                                           Correct answer          SC-GRPO             MemRSI

  How many Mexican Petunia photos did Liam share?                                    5                         1                   5

  How many Blanket Flower photos did Liam share?                                     4                         2                   4

  Which image shows the pale pinkish white Mexican Petunia?                          IMG_005                   none found          IMG_005

  Which image shows a close-up of Blanket Flower with flame-like petals?             IMG_008                   none found          IMG_008


         Which species is the bird in this photo? (four new photos)                  Baird's Sparrow           2 of 4              4 of 4


  All 21 questions about Session 16, judged correct                                                            15 of 21            21 of 21


Figure 14 Photo-level records on a held-out Mem-Gallery history. Top: the 17 photos Liam shares in Session 16; green
frames mark the two photos that questions ask for by description. Middle: the notes each manager stores for the
session (1). Bottom: questions about the session (2). The species question is asked once for each of four photos of
the bird that are not in the history, so the rows include all six questions that SC-GRPO misses; the last row counts
the 21 questions about the session with a judge score of at least 0.5.




                                                                             26
  D                            Error Analysis
 After training, fewer answers fall below the judge threshold on all three benchmarks (Fig. 15). Among the
 remaining errors, visual choice and counting dominate on MemEye, while LoCoMo shows more temporal and
 answer-side reasoning errors. Refusals on questions the evidence supports stay rare at every stage. These
 error types arise when the answer agent must discriminate fine visual details or reason over time from the
 retrieved evidence, suggesting that part of the remaining gap lies on the answering side rather than in the
 stored memory.

                                                 No clue in Top-10 provenance         Choice/count error         Other reasoning/wording
                                                 Unsupported refusal                  Temporal error             No clue annotation

                                           (a) Mem-Gallery                              (b) MemEye                                   (c) LoCoMo




Answers below 0.5 (count)
                            60                         −15 (−33%)                                    −55 (−16%)                                  −50 (−18%)
                                                 50                   400       353                                   300      277
                                      46
                                                                                               305         298                             238       227
                            40                                        300
                                                             31                                                       200
                                                                      200
                            20                                                                                        100
                                                                      100

                             0                                           0                                               0
                                     Env      Warmup     MemRSI                 Env       Warmup       MemRSI                  Env     Warmup      MemRSI

  Figure 15 Error types among answers with judge score below 0.5. Each answer has one type. In the figure, “No clue
  in Top-10 provenance” denotes answers whose annotated source round was not retrieved, and “No clue annotation”
  denotes questions without an annotated source round. Labels give count changes from MemRSI -Env. Memory comes
  from the Mem-Gallery-trained policy.



  E                           Prompts
  Key excerpts of the prompts of the manager, revision proposer, answer agent, and judge are shown below;
  [. . . ] marks omitted passages, wording is condensed in places, and {braces} mark inputs filled at run time.
  In the manager prompt, entity_overview, entity_episode, and atomic memories form the State, History, and
  Records layers of the memory bank.

                       Memory manager

                            Instructions
                      You are the memory manager of a multimodal long-term conversation memory system. [. . . ] Your task is to produce the
                      memory operations justified by the new session.
                       Priorities, in order
                    - Preserve useful information faithfully. Never destroy meaningful historical evidence.
                    - Store each independently useful coherent fact, event, list, decision, procedure, or state transition as a fine-grained atomic
                     memory.
                    - Keep entity identity consistent across sessions.
                    - Represent meaningful corrections and state transitions explicitly.
                    - Preserve exact provenance and image metadata. [. . . ]
                      Three-layer memory design
                    - Every substantive information unit in the incoming dialogue must be represented by at least one grounded atomic
                     memory.
                    - For each main entity or coherent thread that meaningfully develops in the current session, ADD at most one
                     entity_episode memory describing what happened to or about that entity in this session.
                    - entity_overview is a compact current-state anchor for a canonical entity. It is not the entity’s event history and does not
                     replace entity_episode or atomic memories.
                       Operation rules
                      ADD is the normal operation for new information. UPDATE is rare. [. . . ] Correction: the old claim was actually wrong.
                      UPDATE the exact incorrect memory. Historical transition: both the old and new states were true at different times.




                                                                                          27
Preserve the old historical memory. ADD a new state_transition memory containing both states and the change time.
[. . . ] Every useful image should normally produce one atomic visual_observation memory. [. . . ]
Output
{"actions": [{"operation": "ADD|UPDATE|DELETE|NOOP", "target_memory_indices": [], "memory": {"text": [. . . ],
"metadata": {"memory_type", "main_subject", "source_dialogue_ids", "source_image_ids", "temporal_status",
[. . . ]}, "images": [[. . . ]]}}]}
 Input
Existing memories: [{index}] text: {memory text} metadata: {type, subject, sources} images: {image fields} [. . . ]
New incoming conversation: Observation {index} metadata: {session, turn, timestamp} text: {turn text} images:
{image fields} [. . . ]


Revision proposer

 User
You are the sole scientific proposer for the next frontier candidate in a controlled Recursive Policy–Harness Evolution
experiment for a multimodal personal memory manager trained with online GRPO.
Return exactly one high-confidence, bounded, experimentally testable change to the harness. This is not brainstorming,
ablation enumeration, or a proposal portfolio. One proposal may couple several implementation details only when they
realize one causal hypothesis. [. . . ] Use the appended reports and source as authoritative evidence. [. . . ] Choose the
single approach best supported by the evidence.
Preserve [. . . ] the frozen evaluation. [. . . ] Specify the change mathematically or procedurally, [. . . ] and what formal
result would retain it. Return one JSON object with the keys title, hypothesis, measured_bottleneck, algorithm, [. . . ]
{evidence packet: protocol, retained and rejected round reports, training configuration and metrics, harness source}


Answer agent

 System
You are an AI assistant evaluated on multimodal long-term conversational memory. [. . . ] If multiple pieces of information
about the same event appear in the conversation, always rely on the most recent information. [. . . ] Only answer using
information contained within the multimodal conversation. Do not hallucinate. Always remain consistent and grounded
in the dialogue history.
 User
The retrieved memory contents are as follows: [Memory {index}] timestamp: {timestamp} memory_content: {memory
text} image_id: {image id} image_content: {image} [. . . ]
Original source-round evidence for the retrieved memories follows. These are deduplicated original conversation rounds,
ordered chronologically. Use them to verify the memory summaries; if a summary conflicts with its source round, prefer
the original evidence. [Evidence Round {dialogue id}] related_memories: [{memory indices}] timestamp: {timestamp}
{original round} [. . . ]
Your task is to answer the question [. . . ] with the help of memory content. [. . . ] The current question is as follows:
{question}


Judge

 User
You are an impartial judge evaluating the memory capabilities of an AI assistant with the question-answering task. Your
task is to compare the Assistant’s Answer against the Ground Truth and assign a score of 0, 0.25, 0.5, 0.75, or 1.
Score 0 (Incorrect / Miss): The answer contradicts the Ground Truth. [. . . ]
Score 0.25 (Poor / Tangential): The answer touches on the topic but misses the core entity or key value required. [. . . ]
Score 0.5 (Partial / Vague): The answer captures the main entity or concept correctly but misses a part of the required
supporting details. [. . . ]
Score 0.75 (Good / Minor Imperfection): It misses only minor details that do not alter the main truth. [. . . ]
Score 1 (Correct / Exact): The answer is accurate, precise, and confident. [. . . ]
Question: {question} Ground Truth: {reference answer} Assistant Answer: {model answer}
Output strictly in the following JSON format: {"score": <0, 0.25, 0.5, 0.75, or 1>, "reasoning": "<short explanation>"}




                                                              28

