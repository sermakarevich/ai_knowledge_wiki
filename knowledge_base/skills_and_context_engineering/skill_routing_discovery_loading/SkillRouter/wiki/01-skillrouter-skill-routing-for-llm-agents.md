[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SkillRouter: Skill Routing for LLM Agents
**In one sentence:** On a SkillsBench-derived benchmark with ~80K overlapping skills, hiding skill implementation bodies drops routing accuracy by 37–44 percentage points, motivating SkillRouter, a compact 1.2B body-aware retrieve-and-rerank pipeline that reaches 74.0% Hit@1 at 13× fewer parameters and 5.8× faster serving than the strongest base pipeline.
## Key points
- Reusable skills package task-specific procedures, tool affordances, and execution guidance into modular blocks, but exposing all tens of thousands of skills at inference time is infeasible, creating a skill-routing problem.
- The setting has a hidden-body asymmetry: the router can inspect all skill fields (name, description, body) while the downstream agent initially sees only name and description, and a wrong shortlist leaves planning/execution little chance to recover.
- On the ~80K-skill benchmark with 75 expert-verified queries, hiding the skill body causes a 37–44 percentage point drop in routing accuracy across representative dense and reranking baselines.
- The missing signal is body-resident, not length: body-distilled descriptions remain 7–21 points below direct all-field routing, and a metadata-only encoder trained with the same data remains 14.0 points below its all-field counterpart.
- SkillRouter is a compact 1.2B body-aware retrieve-and-rerank pipeline (0.6B encoder + 0.6B reranker) achieving 74.0% Hit@1 and 70.4% R@10 versus 68.0% Hit@1 for the strongest 16B base pipeline.
- Ranking gains generalize to SkillBench-Supp (256 LLM-generated queries from three skill sources), and in an end-to-end study across four coding agents routing gains transfer to task success, with larger gains for more capable agents.
- A scaled 8B encoder + 8B reranker (16B total) configuration reaches 76.0%, and the 1.2B pipeline serves queries at sub-second median latency on a real-pool GPU benchmark.
---
## Abstract
**Covers:** Abstract

Reusable skills let agents package procedures, tool affordances, and execution guidance:

> "Reusable skills let LLM agents package task-specific procedures, tool affordances, and execution guidance into modular building blocks. As skill ecosystems grow to tens of thousands of entries, exposing every skill at inference time becomes infeasible."

Existing stacks use progressive disclosure — only names and descriptions exposed, full body hidden. The chunk examines this on a SkillsBench-derived benchmark with approximately 80K candidates with heavy overlap. Key numbers: 37–44pp drop when hiding the body; body-distilled descriptions recover part of the gap but remain 7–21 points below all-field routing; metadata-only encoder 14.0 points below all-field counterpart; SkillRouter 74.0% Hit@1, 13× fewer parameters, 5.8× faster than strongest base pipeline.

## Introduction
**Covers:** §1 Introduction

- Coding-agent products cited: Claude Code, Codex, and OpenClaw expose reusable skills as first-class capability; skill registries growing in real deployments.
- Core claim: presenting every skill is infeasible, so systems need skill routing — retrieving the right skill given a user task — a high-leverage bottleneck since "once the wrong skill shortlist is surfaced, downstream planning and execution have little chance to recover."
- Prior work (SkillsBench, ToolBench, MetaTool) studies downstream tool use, not large-pool upstream routing under hidden implementations; ToolRet (43K tools), ToolRerank, CRAFT, AgentSkillOS do not isolate which field drives routing under progressive-disclosure asymmetry.
- Scope disclaimer: "Our goal is not to claim that every skill-routing benchmark exhibits the same failure mode, but to study the practically important setting of large skill registries with heavy overlap, where many candidates can appear relevant for the same query."
- Controls listed: length-controlled attention, description-length stratification, body-distilled descriptions, metadata-only fine-tuning control — jointly ruling out text-length and training-signal explanations.
- Contributions (threefold): (1) evaluation on ~80K pool with 75-query expert-verified core set (Easy/Hard tiers) + 256-query supplementary set; (2) SkillRouter pipeline with false-negative filtering and listwise reranking loss for homogeneous pools; (3) end-to-end transfer study plus efficiency–accuracy tradeoff on GPU serving benchmark.

## Problem definition and benchmark (partial)
**Covers:** §2 Problem definition and benchmark (task and metrics; Table 1)

- Task: given query q and pool S = {s1, ..., sN}, retrieve needed set Gq; each skill has name, description, full body.
- Metrics: Hit@1 (primary top-1 metric; for multi-skill queries defined mechanically as whether any required skill is ranked first), MRR@10, Recall@K (K ∈ {10, 20, 50}; average fraction of ground-truth skills recovered), FC@10 (fraction of queries whose full ground-truth set appears in top 10).

| Type | Name | Description |
|---|---|---|
| Ground truth | speech-to-text | Transcribe audio/video locally with Whisper and return timestamped text. |
| Pool distractor | audio-transcriber | General-purpose cloud transcription service for uploaded audio files. |
| Hard distractor | video-subtitle-sync | Synchronize subtitle timing to video playback using audio cues. |

Table 1 (verbatim caption): "Illustrative benchmark example. Hard distractors remain topically plausible but fail the required function."
