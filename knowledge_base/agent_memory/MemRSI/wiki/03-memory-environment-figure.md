[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Memory Environment and Manager
**In one sentence:** A memory manager reads each session plus the current memory bank, writes one validated transaction per session to build a write trajectory, and frozen retrieval plus source links turn the final bank into answers whose failures can be traced back to specific operations.
## Key points
- A conversation is a sequence of sessions s1:T with dialogue and images, and the manager writes one transaction per session to the Memory Bank, forming a write trajectory.
- Each step follows `at ∼ πθ(· | st, Mt−1)` and `Mt = Execute(Mt−1, at)`, where the executor checks operation types, layers, and source references before applying them.
- The manager maintains three layers (State, History, Records) through ADD, UPDATE, DELETE, and NOOP operations.
- At question time a frozen retriever picks entries plus their original source evidence from MT, and an answer agent answers from them; the goal is to maximize expected answer quality Score(q, MT(τ)).
- SC-GRPO compares transactions sampled for the same session from a shared memory state, each scored by RQA, the optional Rimg, and Rfmt.
- Each retrieved entry carries source links to dialogue rounds and images, so the answer agent can inspect evidence a summary may omit.
- The trace keeps source links, operation history and replaced versions, and the entries shown to the reader, allowing a wrong answer to be traced to an omission, an overwriting update, or never-retrieved evidence.
- Memory Policy Learning produces the initial pair (θ0, H0) in two steps: SFT for valid structure, then SC-GRPO under fixed H0 until validation saturates.
---
## Figure 2 — Memory Environment
**Covers:** Figure 2 caption and session flow t=1 … t=T plus Image/Rimg

The chunk shows a session flow across `t=1 t=2 t=3 t=4 t=T` with an optional Image, and State / History / Records columns:

| Layer | Meaning in chunk | Example in chunk |
|---|---|---|
| State | what is true now | current choice: Honda CR-V; RAV4 ruled out (noisy) |
| History | what changed, when | initially considered RAV4; switched to CR-V after test drive |
| Records | what was observed | 05-01 saw Toyota RAV4; 05-15 test drive, felt noisy |

Verbatim caption:

> "Figure 2 Memory Environment. The manager writes one transaction per session to the Memory Bank, forming a write trajectory τj . SC-GRPO compares transactions sampled for the same session from a shared memory state (§3.2), each scored by RQA , the optional Rimg , and Rfmt ."

Figure labels also mention `Rimg` identifies the right image, `Rfmt` emits well-formed write-action batch, and reward questions.

## Memory management
**Covers:** manager πθ, Eq. 2, executor, Eq. 3 objective

> "The manager described next maintains all three layers through ADD, UPDATE, DELETE, and NOOP operations (Yan et al., 2025)."

> "Memory management. In long-horizon personal assistance, a conversation is a sequence of sessions s1:T , each containing dialogue and images. The memory manager πθ (the manager for short) reads each incoming session st together with a view of the existing memory bank Mt−1 . It then writes a transaction at , an ordered sequence of memory operations. The executor validates operation types, layers, and source references, and applies accepted operations to the persistent bank:"

Equation 2 as given:

> "at ∼ πθ (· | st , Mt−1 ), Mt = Execute(Mt−1 , at ). (2)"

Question-time setup and objective:

> "At question time, the environment's frozen retriever selects entries and their original source evidence from MT for a question q, and an answer agent produces the answer from them."

> "max E(s1:T ,q)∼pdata Eτ ∼Pθ (·|s1:T ) Score(q, MT (τ )) , (3)"

where the chunk defines `pdata` as the distribution of conversation–question pairs, `τ = (a1 , . . . , aT )` as the write trajectory from Eq. 2, and `Score(q, MT (τ ))` as the quality of the answer produced by the answer agent from MT.

## Source-linked answering
**Covers:** source links for compressed entries

> "Source-linked answering. Compressed entries may omit details a future question needs. Each retrieved entry therefore carries source links that resolve the corresponding dialogue rounds and images, so the answer agent can inspect evidence that a summary may omit."

## Provenance for self-improvement
**Covers:** tracing wrong answers, deterministic replay tests

> "Provenance for self-improvement. A wrong answer may originate from an early omission, a later update, or a record that was never retrieved. The final bank alone does not identify the responsible decision. We therefore preserve source links, the operation history and replaced versions, and the entries exposed to the reader for each question."

> "Because execution is deterministic, the trace also supports controlled tests: remove a suspected operation, replay the rest, and see whether the answer changes."

The chunk lists the revealed failure types as: a description that lacks visual support, an update that overwrote earlier knowledge, or evidence that was never retrieved.

## Figure 3 — Recursive Policy–Harness Evolution overview
**Covers:** Figure 3 panels A/B and revision steps

Verbatim caption:

> "Figure 3 Overview of MemRSI. (A) The manager builds source-linked memory for future answering. (B) Outcomes are traced to operations and evidence. The manager diagnoses them, proposes a harness revision, and keeps it if validation improves. Step 3 lists the revisable components: memory environment (H mem ), learning signals (H sig ), and optimization setup (H opt )."

Panel labels in the chunk trace the loop: Operations, Evidence, QA scores, Source-linked log → Trace → Diagnose (Failure Patterns & Gaps, QA Errors, Source Evidence, Memory Operations, Learning Bottlenecks) → Revise Harness (Harness H → H′) → Continue Learning / Validate under H′ → Policy Optimization → Iterative Updates → retained (θk+1, Hk+1) or keep (θk, Hk), then Next round (k+1).

## 3.2 Memory Policy Learning — initial pair
**Covers:** Section 3.2 intro, SFT data, SC-GRPO setup start

> "3.2 Memory Policy Learning produces the initial pair (θ0 , H0 ) in two steps. SFT establishes valid transaction structure, layers, operations, and source references; SC-GRPO then trains preferences among executable memory decisions under the fixed initial harness H0 until validation performance saturates. We denote the resulting policy E0 ; its parameters are θ0 ."

Environment-generated SFT data:

> "Environment-generated SFT data. We generate SFT examples with Gemini 3.1 Pro inside the Memory Environment, so that demonstrations follow its observation and writing interface."

Each example pairs a multimodal session and its preceding memory state with a teacher-generated transaction; the teacher uses the environment specification for layers and source references, audited transactions provide supervision targets, and SFT optimizes transaction tokens while excluding session and memory prompts from the loss.

State-Conditioned GRPO intro:

> "State-Conditioned GRPO. A reliable comparison must isolate the current session's memory decisions from the history they inherit."

The chunk instantiates GRPO (Shao et al., 2024) at the session level, conditioning each rollout group on the same historical memory state, and starts the setup: for session st the historical state is built from preceding sessions including the current bank Mt−1, with G independent rollouts from this shared history (chunk cuts off mid-sentence).

**Covers:** chunk 03-t-1-t-2-t-3-t-4-t-t-image.md, lines 1–126 (Figure 2 through start of SC-GRPO detail)
