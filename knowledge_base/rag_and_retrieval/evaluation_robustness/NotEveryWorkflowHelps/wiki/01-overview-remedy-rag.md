[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Overview: REMEDY-RAG — Discover, Verify, and Assemble Workflows for Agentic RAG
**In one sentence:** Past RAG workflows can help or harm depending on post-retrieval evidence conditions, so REMEDY-RAG discovers workflows from past trajectories, verifies their incremental gain over no intervention in specific evidence regions via paired runs, and assembles only certified region–workflow assignments into a deployment map.
## Key points
- Agentic RAG uses multi-step workflows that search for, repair, and integrate evidence; a workflow provides reusable guidance and an allowed action set while the executor chooses action order and stopping point.
- Reusing past workflows by aggregate performance, query similarity, or executor confidence is unsafe because of **Workflow Reversal**: a fixed workflow helps under one post-retrieval evidence condition but harms under another, measured as sign change in expected utility gain over no intervention.
- **Success Mismatch**: high trajectory success rates can coexist with small or negative incremental workflow gains in paired audits, so success alone cannot justify deployment within an evidence region.
- **Noise Amplification Loop**: when evidence is noise-dominated, letting the executor keep retrieving to fill missing evidence can amplify noise, prolong the deficiency, and consume remaining budget.
- REMEDY-RAG has three stages: Discover extracts operational recommendations omitting question-specific entities, answers, and retrieved facts and groups them into executor-compatible candidates; Verify estimates incremental utility via paired runs and certifies region–workflow assignments on independent data; Assemble stores only assignments with positive simultaneous 95% lower confidence bounds on regional expected gain, defaulting to no intervention otherwise.
- Verification uses paired arms with the same question, initial evidence, executor, and budget against a no-guidance full-registry control with default instructions and all available actions; discovery and verification are offline, and test time needs one probe plus one lookup.
- With the same verified workflow, evidence-conditioned admission raises macro F1 from 47.0 to 50.3 across three QA benchmarks; across five benchmarks REMEDY-RAG with a frozen Qwen3-8B executor reaches 50.8 macro F1 while using 80.1% less offline adaptation compute than the strongest baseline.
- The 8B-constructed map also improves Qwen3-32B and GPT-5.4 without target-side rediscovery, reverification, or tuning, and complements policy training.
---
## Abstract and problem framing
**Covers:** Title, authors, Abstract

Paper under review at ICLR 2027 by Hua Ye, Yuqin Dai, Canran Xiao, Jun Xiao, and Yongliang Shen (Zhejiang University, Tsinghua University, Sun Yat-sen University; equal contribution by first two authors).

> "Agentic retrieval-augmented generation (RAG) uses workflows to retrieve and process evidence. However, training RAG policies is computationally expensive, while handcrafting workflows requires repeated case review and validation."

Core claim: reusing past workflows is a lighter alternative, but previously effective workflows may become counterproductive under new conditions. The paper identifies three phenomena — _Workflow Reversal_, _Success Mismatch_, and _Noise Amplification Loop_ — and proposes verifying whether a workflow helps under the evidence conditions where it is applied.

Code stated as publicly available at https://github.com/ZJU-REAL/Remedy-RAG.

## Introduction: why reuse is not free
**Covers:** §1 Introduction

- Agentic RAG extends single-shot retrieval into multi-step workflows that search for, repair, and integrate evidence.
- Workflows are typically handcrafted or encoded into executor parameters via reinforcement learning; handcrafting needs repeated engineering as corpus or executor changes, while policy training is costly and needs a fine-tunable executor.
- Deployed agents accumulate successful and failed trajectories; distilling them into reusable experience/skills is lighter and more interpretable/transferable, but task-distribution shifts can make direct reuse counterproductive — raising: "when should a discovered workflow be used?"
- Prior work shows a uniform retrieval procedure cannot adapt to different questions; some methods select by question complexity, others by uncertainty or search feedback. General point quoted:

> "whether a workflow is useful depends on the evidence conditions that arise after retrieval"

- When key facts are missing, continued retrieval or multi-hop completion can expand coverage; when evidence is already sufficient or noise-dominated, the same operations may add cost and interference. This sign change is defined as:

> "**Workflow Reversal**: the workflow helps under one post-retrieval evidence condition but harms under another."

- Therefore historical reuse cannot rely solely on aggregate performance, query similarity, or executor confidence; it must identify specific deficiencies in current post-retrieval evidence and select intervention accordingly.

![Overview of evidence-conditioned workflow reuse](images/source-p2-1.png)

Figure context from chunk (p. 1–2): "Overview of evidence-conditioned workflow reuse. A workflow may help or harm as evidence changes. REMEDY-RAG deploys it only when its regional gain over no intervention is independently certified, while keeping the executor frozen."

## Diagnosis and success-rate pitfalls
**Covers:** §1 continued (executor signals, Noise Amplification Loop, Success Mismatch)

- Two deployment questions for RAG skill reuse: (1) how to diagnose specific deficiencies in retrieved evidence and determine the repair; (2) whether a successful trajectory reflects workflow contribution or merely already-favorable evidence.
- Tested executor-derived signals do not reliably distinguish evidence conditions requiring opposing repairs.
- When allowed to choose from the workflow library, the executor may keep retrieving after unresolved initial retrieval to fill missing evidence; in noise-dominated states this amplifies noise and prolongs deficiency while consuming budget, forming a **Noise Amplification Loop**.
- Paired audits reveal **Success Mismatch**: "high trajectory success rates can coexist with small or negative incremental workflow gains."
- Deployment principle: diagnose post-retrieval evidence states and verify net utility under corresponding conditions.

## REMEDY-RAG: Discover, Verify, Assemble
**Covers:** §1 REMEDY-RAG summary + Contributions

Three-stage framework deploying workflows based on verified incremental utility over no intervention:

- **Discover** extracts operational recommendations from past trajectories, omitting question-specific entities, answers, and retrieved facts, and groups them into executor-compatible candidate workflows.
- **Verify** estimates incremental utility through paired runs with same question, initial evidence, executor, and budget in both arms, against a no-guidance full-registry control (default instructions, all actions exposed); partitions post-retrieval evidence-state space and independently certifies each provisional region–workflow assignment (one evidence-state region linked to one candidate workflow).
- **Assemble** stores assignments with positive simultaneous 95% lower confidence bounds on regional expected gain, giving approximate joint 95% one-sided coverage; discovery and verification are offline; at test time one probe and one lookup select a verified workflow or no intervention.

Contributions as listed:

- Characterize evidence-dependent utility via _Workflow Reversal_, _Noise Amplification Loop_, and _Success Mismatch_; principle: "diagnose evidence states and verify workflow gains and conditions under which they hold."
- Introduce REMEDY-RAG learning evidence regions and assignments from paired gains over no intervention, certifying fixed assignments on independent data, retaining only positive simultaneous lower-bound assignments and returning no intervention otherwise.
- Improve accuracy and efficiency over compared RAG baselines under matched budgets; the 8B-constructed map benefits larger executors and unseen domains.

## Related work
**Covers:** §2 Related Work

- **Evidence-aware and learned control in agentic RAG:** beyond single-shot RAG, adaptive systems condition retrieval/evidence processing on query complexity, document quality, or uncertainty; post-retrieval routing uses a fixed empty-result rule; agentic search interleaves reasoning and retrieval or learns multi-step policies via outcome/process supervision. These control individual operations or optimize trajectory policies, leaving incremental utility of reusable workflow specifications less explicitly characterized.
- **Self-evolving agents:** ExpeL distills insights, AWM induces reusable workflows, SkillRL/ProcMEM build evolving skill libraries, SkillGen verifies net benefit via paired executions, SAPO validates generated skills, Anything2Skill specifies invocation contracts. REMEDY-RAG differs by focusing on evidence conditions with positive incremental value, making reuse conditions part of what is learned, estimated via paired runs against the bare protocol with independent certification and deployment only where the lower confidence bound on mean gain is positive.

## Why evidence-conditioned deployment: setup and gain definitions
**Covers:** §3 opening + Experimental setup (paired-gain definitions)

- Evidence state becomes observable only after retrieval. Planned tests: whether executor signals distinguish deficiencies needing opposite repairs (§3.1), whether retrieval choices adapt and improve evidence (§3.2), and whether trajectory success reflects incremental gain (§3.3).
- Quoted roadmap: "Sections 3.1–3.2 examine how to diagnose the evidence state and why diagnosis is necessary for workflow deployment; Section 3.3 explains why success rates alone cannot justify workflow deployment within an evidence region."
- **Experimental setup (paired branching):** each comparison branches the same post-retrieval context `x0 = (q, D0)` into paired arms with matched executor, retriever, evidence, budget, and decoding seeds.
- Operation- and workflow-level gains defined verbatim as:

> "∆(a | e) = E[Ya − Y∅ | e], G(w | e) = E[U(τ[w]) − U(τ[∅]) | e]."

- Figure 2 in chunk ("Deficiency collapse," with `(SNR, Cov, Con)` = retrieval relevance percentile, coverage, contradiction; Hanley–McNeil normal-approximation 95% intervals in panel (c); `m` = absolute difference between two repairs' mean effects within each deficiency class) is garbled in text extraction — axis labels, AUC pairs (e.g., `0.861 / 0.665`, `0.601 / 0.746`), deficiency classes `hop (n=312)` and `noise (n=289)`, and a "Capacity does not close it" panel are only partially recoverable, so no numeric claim from that figure is stated here beyond its caption description.

![Deficiency collapse figure](images/source-p3-1.png)
