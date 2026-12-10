[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Overview: LOrE Orchestration
**In one sentence:** The paper argues that long chain-of-thought reasoning suffers from exploration contraction, that existing LLMs cannot effectively orchestrate multi-agent exploration, and that the two-stage LOrE procedure trains 9B and 27B orchestrators that sustain exploration and keep improving beyond 1M test-time tokens.
## Key points
- **Exploration contraction defined:** as generated CoT grows longer, an increasing fraction of computation is spent developing and refining approaches already pursued earlier in the same CoT, rather than exploring new directions.
- **Outcome-based supervision drives contraction:** rewarding reaching a correct answer within a finite budget encourages models to settle on promising approaches and spend remaining tokens refining, verifying, or repairing them.
- **Contraction deepens with depth:** the fraction of CoT reasoning devoted to new high-level directions falls sharply with depth, and later reasoning becomes increasingly local, with recent context substantially more informative than earlier reasoning.
- **Harness scaling alone does not fix it:** reasoning harnesses coordinating multiple calls via parallel sampling, sequential compaction, and aggregation still show the rate of new directions declining sharply as more compute is spent, because discovery of new directions remains implicit within individual CoTs.
- **LOrE harness design:** an orchestrator explicitly reasons about which complementary directions to explore, delegates their execution to parallel executor agents, and uses their findings to guide subsequent exploration.
- **Existing LLMs are poor orchestrators:** they spend substantial compute solving problems themselves before delegating, propose redundant directions, and terminate exploration prematurely, and these pathologies do not reduce as model size scales, yielding only minor improvements over simple CoTs.
- **LOrE two-stage training:** (1) midtrain on synthetic exploration rollouts demonstrating focusing on exploration rather than direct problem-solving, proposing good directions, and sustaining exploration across turns; (2) multi-turn RL combining downstream task rewards with an exploration bonus.
- **Headline scaling claim:** 9B and 27B orchestrators trained with LOrE sustain broader exploration and continue improving performance as test-time compute scales beyond 1M tokens on research-level computer science, mathematics, and out-of-domain natural-science benchmarks.
---
## Figure 1 — Exploration contraction and LOrE test-time scaling
![Exploration contraction illustration](images/source-p1-1.png)

![LOrE test-time scaling plot](images/source-p1-2.png)

Verbatim caption from the chunk:

> **Figure** 1: _**(Left) Illustration of exploration contraction.**_ With standard CoT reasoning, LLMs increasingly commit to existing approaches rather than exploring new directions. **`LOrE`** trains an orchestrator LLM to spend test-time compute exploring, and delegates the resulting directions to executor LLMs. This significantly reduces exploration contraction. _**(Right) Test-time scaling**_ _**of**_ _**`LOrE`**_ _**-trained models.**_ Plot of performance gains over the corresponding models trained with standard RL and evaluated with CoT inference, averaged across TCSBench, ArxivMath, and IMO-ProofBench. **`LOrE`** enables models to scale test-time compute on difficult reasoning problems by improving exploration and reducing exploration contraction.

Table/axis text extracted in the chunk for the right panel (garbled OCR, reproduced exactly as present):

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|
|---|---|---|---|---|---|---|---|---|---|---|
|||||||||||
|||||||||||
|||||||||LO<br>LO|rE-RL-<br>rE-RL-|9B<br>27B|

> Mean tokens generated (k)

> 0

> 10

> 20

> 30

Authors and affiliations as given: **Ian Wu** [1], **Yuxiao Qu** [1], **Amrith Setlur** [1], **Shilun Li** [2], **Xuandi Ren** [2], **Satyaki Chakraborty** [3], **Venkatesan Guruswami** [2] and **Aviral Kumar** [1]; 1Carnegie Mellon University, 2University of California, Berkeley, 3Amazon AGI SF Lab. Corresponding author: _ianwu@andrew.cmu.edu_. Code repository: `https://github.com/IanYHWu/LOrE`.

## Abstract
Verbatim core claims:

> **Abstract:** LLMs have become increasingly capable of solving difficult problems, with much of this progress driven by scaling test-time compute through chain-of-thought (CoT) reasoning. However, we find that as generated CoT grows longer, an increasing fraction of computation is spent developing and refining approaches already pursued earlier in the same CoT, rather than exploring new directions. We call this phenomenon _exploration contraction_.

> Multi-agent orchestration offers a promising way to sustain further exploration: an orchestrator explicitly reasons about which directions to explore, while separate agents execute these directions in parallel. However, we find that existing LLMs struggle to orchestrate exploration effectively. They often spend substantial compute solving problems themselves, propose redundant directions, and terminate exploration prematurely, and these pathologies do not reduce as we scale model size. Consequently, multi-agent orchestration with existing LLMs yields only minor improvements over simple CoTs.

> To address this, we introduce **`LOrE`** ( _Learning to Orchestrate Exploration_ ), a two-stage procedure for training an orchestrator LLM to coordinate multi-agent exploration. We first midtrain the model on synthetic rollouts designed to instill effective orchestration behaviors. We then optimize the orchestrator via multi-turn RL, combining downstream task rewards with an exploration bonus. Our 9B and 27B orchestrators trained with **`LOrE`** sustain broader exploration and continue improving performance as test-time compute scales beyond 1M tokens on research-level benchmarks in computer science, mathematics, and the natural sciences.

## 1. Introduction
The chunk frames two complementary axes for improving exploration on difficult reasoning problems with vast search spaces:

> The most difficult reasoning problems often involve vast search spaces, where promising approaches are difficult to identify and solutions may require discovering unexpected connections between ideas [12]. Solving them requires substantial _exploration_ : a model may need to try many strategies, rule out unproductive ones, and use what it learns from one approach to guide another.

Axes quoted in the chunk:

- First, pretraining can equip models with richer abstractions and knowledge, enabling them to recognize and pursue more promising approaches directly.
- Second, mid- or post-training can teach models how to allocate test-time compute, whether through longer CoTs [47] or by coordinating multiple agents in parallel.

The paper's focus, verbatim:

> While improvements in base models have been a major driver of recent advances in reasoning [28], our focus is directed towards the second axis: given a fixed base model, how much further can we improve its reasoning by training it to explore, and what form should this exploration take?

Key introduction arguments:

- In principle a CoT can implement an arbitrarily long search process, but outcome-based supervision offers little explicit control over how models allocate test-time compute.
- Contraction is not always undesirable: developing and refining a promising approach is often necessary; the challenge is knowing when to move beyond an existing approach and make exploratory "jumps" while preserving the ability to fully develop promising solutions.
- Distributing reasoning across multiple model calls lets each call develop an approach coherently while providing opportunities to explore different directions across calls, but new-direction discovery remains implicit without explicit orchestration.
- Direct question posed: **Can current LLMs serve as effective orchestrators?** Answer in this chunk: no — they solve themselves before delegating, propose redundant directions, terminate prematurely, and scaling size does not reliably improve orchestration even though larger models solve better themselves.
- LOrE recipe restated: midtrain on synthetic exploration rollouts, then multi-turn RL with task reward and exploration bonus.
- Training uses problems from theoretical computer science and mathematics datasets; evaluation is on challenging research-level computer science and mathematics benchmarks plus out-of-domain natural science reasoning tasks.
- Forward pointer for analysis: (1) trained orchestrators exhibit substantially improved orchestration behaviors (Section 5.1); (2) both behavioral midtraining and multi-turn RL are necessary, with neither stage alone nor standard reasoning RL or existing multi-agent RL methods matching full LOrE (Section 5.2); (3) improved exploration and diversity of directions are directly responsible for LOrE's gains (Section 6).
- Footnote analogy: this notion of contraction is analogous to the notion of "idea basins" in concurrent literature [4].

**Covers:** Title, Figure 1, Abstract, Section 1 Introduction (chunk pp. 1–2); plan framing: exploration contraction in CoTs, LOrE orchestrator/executor harness, and headline 9B/27B scaling claims.
