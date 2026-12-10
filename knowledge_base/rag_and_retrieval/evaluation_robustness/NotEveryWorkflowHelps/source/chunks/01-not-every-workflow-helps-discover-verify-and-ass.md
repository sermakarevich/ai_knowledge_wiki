# NOT EVERY WORKFLOW HELPS: DISCOVER, VERIFY, AND ASSEMBLE WORKFLOWS FOR AGENTIC RAG

Under review as a conference paper at ICLR 2027

## NOT EVERY WORKFLOW HELPS: DISCOVER, VERIFY, AND ASSEMBLE WORKFLOWS FOR AGENTIC RAG

**Hua Ye** [1] _[∗]_ **Yuqin Dai** [2] _[∗]_ **Canran Xiao** [3] **Jun Xiao** [1] **Yongliang Shen** [1] _[†]_

1Zhejiang University, 2Tsinghua University, 3Sun Yat-sen University
522024150103@smail.nju.edu.cn daiyq25@mails.tsinghua.edu.cn

syl@zju.edu.cn

ABSTRACT

Agentic retrieval-augmented generation (RAG) uses workflows to retrieve and process evidence. However, training RAG policies is computationally expensive, while
handcrafting workflows requires repeated case review and validation. Reusing past
workflows offers an alternative, but previously effective workflows may become
counterproductive under new conditions. We investigate failure modes in RAG
workflow reuse and identify three phenomena: _Workflow Reversal_, _Success Mis-_
_match_, and _Noise Amplification Loop_ . These findings motivate verifying whether a
workflow provides a benefit under the evidence conditions in which it is applied.
To avoid ineffective reuse, we propose REMEDY-RAG with three stages: Discover, Verify, and Assemble. It extracts workflows from past executions, learns
evidence-conditioned assignments from paired gains over no intervention, and
independently verifies these assignments. An external workflow map selects a
verified workflow or no intervention based on the initial evidence state. With the
same verified workflow, evidence-conditioned admission raises macro F1 from 47.0
to 50.3 across three QA benchmarks. Across five benchmarks, REMEDY-RAG
with a frozen Qwen3-8B executor reaches 50.8 macro F1, surpassing the strongest
baseline while using 80.1% less offline adaptation compute. The map complements
policy training and improves the performance of Qwen3-32B and GPT-5.4 without
target-side rediscovery, reverification, or tuning. These results highlight the value
of learning and verifying when past experience improves agentic RAG. The code
[is publicly available at https://github.com/ZJU-REAL/Remedy-RAG.](https://github.com/ZJU-REAL/Remedy-RAG)

1 INTRODUCTION

Agentic retrieval-augmented generation (RAG) extends traditional single-shot retrieval into multi-step
workflows that search for, repair, and integrate evidence (Trivedi et al., 2023; Jin et al., 2025; Xia
et al., 2026b). Here, a workflow provides reusable guidance and an allowed action set, while the
executor chooses the action order and stopping point. These workflows are typically handcrafted (Yan
et al., 2024; Yao et al., 2025) or encoded into executor parameters through reinforcement learning (Jin
et al., 2025; Guan et al., 2026; Xia et al., 2026b; Wang et al., 2026). Handcrafted workflows require
repeated engineering as the corpus or executor changes; policy training is costly and requires an
executor that can be fine-tuned. Meanwhile, deployed agents continually accumulate successful and
failed execution trajectories. Distilling these trajectories into reusable experience and skills offers a
lighter-weight path to constructing interpretable and transferable workflows (Zhao et al., 2024; Wang
et al., 2025b; Ma et al., 2026; Mi et al., 2026). Yet shifts in task distribution can make direct reuse of
previously effective workflows counterproductive. This raises a deployment question beyond skill
discovery and retrieval: when should a discovered workflow be used?

Prior works on agentic RAG have shown that a uniform retrieval procedure cannot adapt well
to different questions (Jeong et al., 2024). Some methods select retrieval strategies according to
question complexity, whereas others adjust subsequent behavior using model uncertainty or search
feedback (Yao et al., 2025; Hussain & Nielbo, 2026; Ye et al., 2026). Together, these studies point to
a more general fact: whether a workflow is useful depends on the evidence conditions that arise after

_∗_ Equal contribution. _†_ Corresponding author.

1

Under review as a conference paper at ICLR 2027

Figure 1: **Overview of evidence-conditioned workflow reuse.** A workflow may help or harm as
evidence changes. REMEDY-RAG deploys it only when its regional gain over no intervention is
independently certified, while keeping the executor frozen.

retrieval (Yan et al., 2024; Dai et al., 2025; Joren et al., 2025). When key facts are missing, continued
retrieval or multi-hop completion can often expand evidence coverage; when the evidence is already
sufficient or dominated by noise, the same operations may increase cost and introduce interference.
We call this sign change in a fixed workflow’s expected utility gain over no intervention **Workflow**
**Reversal** : the workflow helps under one post-retrieval evidence condition but harms under another.
Therefore, historical workflow reuse cannot rely solely on aggregate performance, query similarity,
or executor confidence. It must also identify the specific deficiencies in the current evidence after
retrieval and select an appropriate intervention accordingly.

Recent skill-reuse methods seek to provide task-appropriate procedural guidance (Ma et al., 2026;
Zhang et al., 2026; Pan et al., 2026). In RAG, however, retrieved evidence affects both workflow
selection and the final outcome, raising two questions for reliable deployment. First, how can the
system diagnose specific deficiencies in the retrieved evidence and determine the appropriate repair?
Our analyses show that the tested executor-derived signals do not reliably distinguish evidence
conditions requiring opposing repairs. When allowed to choose from the workflow library, the
executor may continue retrieving after an unresolved initial retrieval to fill missing evidence. In
noise-dominated states, this can amplify noise and prolong the deficiency while consuming the
remaining budget, forming a **Noise Amplification Loop** . Second, does a successful trajectory reflect
a workflow’s contribution or merely an already favorable evidence state? Our paired audits reveal
**Success Mismatch** : high trajectory success rates can coexist with small or negative incremental
workflow gains. These findings motivate a deployment principle: diagnose post-retrieval evidence
states and verify a workflow’s net utility under the corresponding evidence conditions.

To this end, we introduce REMEDY-RAG, a three-stage framework that deploys workflows based
on verified incremental utility over no intervention. Discover extracts operational recommendations
from past trajectories, omitting question-specific entities, answers, and retrieved facts. It groups them
into executor-compatible candidate workflows. Verify estimates incremental workflow utility through
paired runs that use the same question, initial evidence, executor, and budget in both arms, against
a no-guidance full-registry control that uses default instructions and exposes all available actions.
It partitions the post-retrieval evidence-state space and independently certifies each provisional
region–workflow assignment, which links one evidence-state region to one candidate workflow.
Assemble stores assignments with positive simultaneous 95% lower confidence bounds on regional
expected gain, providing approximate joint 95% one-sided coverage across assignments. Discovery
and verification occur offline; at test time, one probe and one lookup select a verified workflow or no
intervention.

**Contributions.**

    - We characterize evidence-dependent workflow utility through _Workflow Reversal_, _Noise_
_Amplification Loop_, and _Success Mismatch_ . These findings support a deployment principle:

diagnose evidence states and verify workflow gains and conditions under which they hold.

2

![](../images/source-p2-1.png)

Under review as a conference paper at ICLR 2027

    - We introduce REMEDY-RAG, which discovers workflows from historical trajectories
and learns evidence regions and workflow assignments from paired utility gains over no
intervention. It then certifies the fixed assignments on independent data. The resulting map
retains only assignments with positive simultaneous lower confidence bounds on regional
mean gain and returns no intervention otherwise.

    - We improve accuracy and efficiency over the compared RAG baselines under matched
budgets. The 8B-constructed map also benefits larger executors and unseen domains.

2 RELATED WORK

**Evidence-aware and learned control in agentic RAG.** Beyond single-shot RAG (Lewis et al., 2020),
adaptive systems condition retrieval and evidence processing on query complexity, document quality,
or model uncertainty (Jiang et al., 2023; Asai et al., 2024; Jeong et al., 2024; Yan et al., 2024; Su et al.,
2024; Yao et al., 2025; Ye et al., 2026). Post-retrieval routing considers needs revealed by retrieved
evidence, but uses a fixed empty-result rule (Hussain & Nielbo, 2026). Agentic search interleaves
reasoning and retrieval or learns multi-step policies through outcome or process supervision during
training (Trivedi et al., 2023; Wang et al., 2025a; Jin et al., 2025; Zhang et al., 2025; Xiong et al.,
2025). These methods primarily control individual evidence operations or optimize trajectory policies,
leaving the incremental utility of reusable workflow specifications less explicitly characterized.

**Self-evolving** **Agents.** ExpeL distills trajectory insights, while AWM induces reusable workflows (Zhao et al., 2024; Wang et al., 2025b). SkillRL and ProcMEM develop evolving skill
libraries (Xia et al., 2026a; Mi et al., 2026). SkillGen verifies net benefit through paired executions,
while SAPO validates generated skills (Ma et al., 2026; Zhang et al., 2026); Anything2Skill specifies
invocation contracts (Pan et al., 2026). REMEDY-RAG focuses on the evidence conditions under
which a learned workflow provides positive incremental value. This makes the conditions for reuse
part of what is learned from experience. We estimate these gains through paired runs against the bare
protocol and use independent certification to deploy workflows only in regions with a positive lower
confidence bound on mean utility gain.

3 WHY WORKFLOWS NEED EVIDENCE-CONDITIONED DEPLOYMENT

In agentic RAG, the evidence state becomes observable only after retrieval. We test whether executor
signals distinguish deficiencies requiring opposite repairs (§3.1), whether retrieval choices adapt
and improve evidence (§3.2), and whether trajectory success reflects incremental workflow gain
(§3.3). Sections 3.1–3.2 examine how to diagnose the evidence state and why diagnosis is necessary
for workflow deployment; Section 3.3 explains why success rates alone cannot justify workflow
deployment within an evidence region.

1.0

0.5

0.0

(S, V, K)  0.861 / 0.665

0.0 0.5 1.0
false positive rate

b  The ordering reverses

0.4

0.2

0.0

0.2

a O pposit e repairs

|c Capacity does not close it<br>evidence state 0.861<br>correctness|Col2|
|---|---|
||~~deficiency~~|

single probe GBDT hidden 32B

deficiency / correctness

u  0.601 / 0.746

![](../images/source-p3-1.png)

hop
(n=312)

noise
(n=289)

Figure 2: **Deficiency collapse.** (SNR _,_ Cov _,_ Con): retrieval relevance percentile, coverage, contradiction. In (c), bars show Hanley–McNeil normal-approximation 95% intervals (AUC _±_ 1 _._ 96 SE). In
(a), _m_ is the absolute difference between the two repairs’ mean effects within each deficiency class.

**Experimental** **setup.** Each comparison branches the same post-retrieval context _x_ 0 = ( _q, D_ 0)
into paired arms with matched executor, retriever, evidence, budget, and decoding seeds. We define

3

Under review as a conference paper at ICLR 2027

operation- and workflow-level gains as

∆( _a | e_ ) = E[ _Ya −_ _Y_ ∅ _| e_ ] _,_ _G_ ( _w_ _| e_ ) = E[ _U_ ( _τ_ _[w]_ ) _−_ _U_ ( _τ_ [∅] ) _| e_ ] _._
