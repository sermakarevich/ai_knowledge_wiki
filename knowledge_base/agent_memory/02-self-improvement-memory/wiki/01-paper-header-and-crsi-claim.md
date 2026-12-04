[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Paper Header and CRSI Claim
**In one sentence:** This chunk introduces Continual Recursive Self-Improvement (CRSI) — reusing an evolved harness across compatible benchmarks or policy models — and proposes Self-Improvement Memory (SIM), a harness-optimizer memory that records why edits were made and how they performed, reporting +2.36 points average gain over harness-only continuation.
## Key points
- Harness optimization is usually studied with a fixed policy model and benchmark, so when either changes the optimizer must decide which parts of an evolved harness to reuse or revise.
- The harness alone may not explain why earlier edits were made or how they performed, which motivates keeping extra history.
- Continual Recursive Self-Improvement (CRSI) is defined as continuing existing harness-optimization methods across compatible benchmarks or policy models.
- Self-Improvement Memory (SIM) is for the harness optimizer, not the task-solving policy: it groups edits by recurring harness problem and records rationale, predicted and observed outcomes, and evaluation context.
- New attempts extend this history as optimization continues, and SIM is carried with the evolved harness into target RSI to guide reuse and revision.
- Across four domains, SIM achieves higher final scores than harness-only and root-cause-only continuation in cross-dataset and pairwise cross-model comparisons.
- Across ten independent source runs in coding, paired continuations with SIM improve final scores by an average of 2.36 points over harness-only continuation (p = 0.003).
- Figure 1b example: continuing from the same Opus-evolved harness on Gemini's workspace tasks, held-out score reaches 84.75 with SIM versus 73.42 without SIM, from 68.41 before RSI.
---
## Paper header
| Field | Value |
|---|---|
| Title | Self-Improvement Memory Enables Continual Recursive Self-Improvement |
| Date | 2026-11-13 |
| arXiv | 2611.18856v1 [cs.LG] 13 Nov 2026 |
| Authors | Xin Yu1,4,\*, Fei Xia1, Jiaqi Pan1, Youbao Tang1, Chengzhi Liu1, Adams Yu2, Sicong Jiang2, Yanfei Chen3, Lingzhou Xue4 and Ting Yu1 |
| Affiliations | 1 Google Cloud AI; 2 Google DeepMind; 3 Google Cloud AI Research; 4 The Pennsylvania State University |
| Contact | {xinyulucas, feixia, jiaqip, tangyoubao, chengzhiliu, adamsyuwei, jiangsicong, yanfeichen, yuti}@google.com, lzxue@psu.edu |
| Note | "This work was done while Xin Yu was an intern at Google." |
| Corresponding | xinyulucas@google.com |
| Copyright | © 2026 Google. All rights reserved |
| Keywords | Recursive self-improvement, agent harnesses, continual learning |

## Abstract: CRSI setting and SIM proposal
> "Harness optimization is often studied with a fixed policy model and benchmark. When either changes, the optimizer must decide which parts of an evolved harness to reuse or revise, but the harness alone may not explain why earlier edits were made or how they performed."

> "In this work, we study Continual Recursive Self-Improvement (CRSI), a setting for continuing existing harness-optimization methods across compatible benchmarks or policy models."

> "We propose Self-Improvement Memory (SIM) for the harness optimizer, rather than the task-solving policy. SIM groups edits by recurring harness problem and records their rationale, predicted and observed outcomes, and evaluation context. New attempts extend this history as optimization continues."

Result claims in chunk:
- "In our experiments across four domains, SIM achieves higher final scores than harness-only and root-cause-only continuation in cross-dataset and pairwise cross-model comparisons."
- "Across ten independent source runs in coding, paired continuations with SIM improve final scores by an average of 2.36 points over harness-only continuation (p = 0.003)."

## Figure 1: transfer and continued improvement
**Covers:** abstract figure panel plus caption text in chunk

Direct transfer path in figure: Source RSI HS → Evolved harness → Evaluate target. CRSI with SIM path: Source RSI HS + SIM → Evolved harness + SIM → Update harness + SIM → Target RSI.

CRSI target settings table from figure:

| Setting | Values |
|---|---|
| Data | Coding · Text classification |
| Policy fixed Models | Workspace · Engineering Families · Generations |
| Benchmark / split fixed | Shared harness across models |
| Panel label | "(a) Transfer and continued improvement" |

Caption claims:
- "(a) CRSI carries the evolved harness and SIM into target RSI across data or models. SIM guides reuse and revision."
- "(b) Both conditions continue RSI from the same Opus-evolved harness on Gemini's workspace tasks; arrows join measured endpoints with matched rounds and candidates."
- Held-out scores shown: Before RSI 68.41; After RSI Without SIM 73.42; After RSI With SIM 84.75.

## Introduction opening
> "An LLM agent depends on both its policy model and the harness that manages context, tools, and execution. Improving the harness can raise performance without updating model weights"

> "but finding useful changes by hand requires repeated engineering and evaluation (Lin et al., 2026; Xia et al., 2026). Recent work automates this process through recursive self-improvement (RSI), using execution feedback to repeatedly propose, evaluate, and select harness edits (Lee et al., 2026; Lin et al., 2026; Xia et al., 2026)."

Chunk ends mid-sentence at: "Although evolved harnesses can improve per-"

**Covers:** paper header, abstract, Figure 1 panels and caption, Introduction opening through "Although evolved harnesses can improve per-"
