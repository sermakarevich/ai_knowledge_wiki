> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# LLM-INSTRUCT at UZH Shared Task 2026: Constraint-Aware Retrieval and Selective Debate
**In one sentence:** LLM-INSTRUCT won the UZH Shared Task at ArgMining 2026 on paragraph-level argument mining in UN and UNESCO resolutions by framing the task as constrained structured prediction — narrowing the 141-tag space with metadata-aware dense retrieval, constrained decoding with per-dimension caps, selective three-agent debate, and schema validation — using only open-weight models up to 8B parameters.
## Key points
- System frames paragraph-level argument mining (preambular vs. operative classification, subset of 141 tags, directed relations) as constrained structured prediction under a strict JSON schema using only open-weight models up to 8B parameters.
- Pipeline narrows the candidate tag space with metadata-aware dense retrieval, reuses organizer-provided metadata in retrieval and per-dimension caps, projects decoding back to the retrieved set, and validates the submission schema.
- Final leaderboard run has three prediction stages (type, tag, relation) followed by a submission-safety layer; only uncertain cases escalate to a three-agent debate branch whose output is projected back onto the same admissible label set.
- Ranked 1st overall on the official leaderboard, with 1st in F1 and 5th in LLM-as-a-Judge.
- Development configuration search improved Task 1b Micro-F1 from 35.83% to 40.08% while keeping the internal Task 2 score at 4.421.
- Main lesson stated verbatim: "reducing the decision space before generation improves both accuracy and submission robustness."
- Main failure mode of early runs identified as cross-dimension over-prediction.
---
## Abstract
**Covers:** Abstract (arXiv:2607.20430v1 [cs.CL] 10 May 2026)

Presents "LLM-INSTRUCT, the winning system for the UZH Shared Task at ArgMining 2026 on paragraph-level argument mining in UN and UNESCO resolutions."

Task requirements as stated: "paragraph-type classification, prediction of a subset of 141 official tags, and directed relation prediction under a strict JSON schema setting using only open-weight models up to 8B parameters."

Method summary: "The system first narrows the candidate tag space with metadata-aware dense retrieval, then applies constrained decoding with per-dimension caps, escalates only uncertain cases to a three-agent debate branch, and finally validates the output schema."

Admissible-output narrowing: "We therefore narrow the admissible output space before final generation. Candidate retrieval narrows the tag space; organizer-provided metadata is reused in retrieval and in per-dimension caps; decoding is projected back to the retrieved set; and final validation enforces the submission schema."

Three contributions claimed:

1. "it describes the end-to-end pipeline of the first-ranked LLM-INSTRUCT submission under the official shared-task constraints."
2. "it identifies the key design choice behind the result: constraining admissible tags before generation instead of asking the model to search the full 141-tag inventory."
3. "it reports the development trajectory that exposed the main failure mode of early runs, namely cross-dimension over-prediction."

Results: "On the official leaderboard, LLM-INSTRUCT ranked 1st overall, with 1st in F1 and 5th in LLM-as-a-Judge." Development: "our configuration search further improved Task 1b Micro-F1 from 35.83% to 40.08% while keeping the internal Task 2 score at 4.421."

Lesson: "The main lesson is simple: reducing the decision space before generation improves both accuracy and submission robustness."

Code: "Our code and supporting scripts are publicly available at: https://github.com/LLM-Instruct-at-UZH-Shared-Task-2026/Method"

Authors: Phuong Huu Vu Tran (1,*,**), Long Minh Vo (2,*,**), Son Nguyen Minh Le (1), Hoang Van (2,3); affiliations: 1 Vietnamese-German University, Vietnam; 2 RMIT University Vietnam, Vietnam; 3 VANGIA INNOVATIONS, Vietnam; * equal contribution; ** corresponding authors: 10425032@student.vgu.edu.vn, s4215945@rmit.edu.vn.

## Introduction
**Covers:** Section 1 Introduction

Task: "The UZH Shared Task at ArgMining 2026 asks participants to reconstruct argumentative structure in highly formal institutional texts." For each paragraph, "a system must determine whether it belongs to the preambular or operative part of a document, assign a subset of 141 predefined thematic tags, and recover directed argumentative relations to other paragraphs in the same document."

Difficulty: "The task is difficult because the texts are long, the label inventory is closed and structured, and the submission format is strict: non-conforming JSON is not evaluated." Requirement: "the benchmark requires both semantic plausibility and schema-valid output."

Framing quote: "This benchmark is better viewed as a constrained prediction task than as open-ended text generation."

Constraint statement: "The model must reason over long institutional paragraphs, but it must also stay within a fixed label inventory, preserve paragraph indices, and produce schema-valid output."

## Related Work
**Covers:** Section 2 Related Work

Positioning: "Our system combines ideas from constrained decoding, dense retrieval, debate-style reasoning, and argument-mining pipelines."

Closest setting: "it is closest to settings that restrict admissible outputs before or during decoding (Geng et al., 2023; Liu et al., 2022), while also drawing on dense retrieval (Karpukhin et al., 2020), debate-style control (Du et al., 2024), and prior argument-mining work (Lawrence and Reed, 2020; Stab and Gurevych, 2017)."

Task difference: "The difference in this shared task is that semantic plausibility alone is not enough: predictions must also satisfy a strict output schema."

Broader context contrasts with: "structured prediction as generation (Paolini et al., 2021), end-to-end universal argument mining (Cao, 2023), fine-tuned LLM pipelines for AM (Cabessa et al., 2025), and recent LLM work on relation-based argument mining (Gorur et al., 2025)" and "end-to-end and text-to-text approaches to argument mining."

## Proposed Method — pipeline and Type stage
**Covers:** Section 3 (opening) through Section 3.1 Type stage start; Figure 1

Pipeline summary: "Figure 1 summarizes the pipeline. The final leaderboard run has three prediction stages followed by a submission-safety layer."

Design intent: "We design the pipeline to satisfy these strict task constraints while keeping generation tightly controlled."

Figure 1 elements (verbatim labels): Input document (French paragraph text, English translation, document metadata) → 1. Type stage (deterministic heuristic; preambular vs. operative) → 2. Tag stage (prototype retrieval: Dim | Cat | Code; top-k closed set + caps; LLM tag selection) → 3. Relation stage (locality + similarity candidates; LLM scoring + edge caps) → Submission safety (schema normalization; closed-set checks; JSON validation). Plus: "Selective debate in final run: 3-agent rebuttal on hard cases; project back to closed set."

Figure 1 caption quote: "The winning configuration reduces the decision space before final generation: dense retrieval creates an admissible tag set, organizer-provided metadata is encoded in the tag prototypes and reused for per-dimension caps, and high-uncertainty cases are escalated to a three-agent debate branch whose output is projected back onto the same admissible label set before final schema validation."

Type stage: "Each paragraph is first classified as preambular or operative." Development note (truncated in chunk): "In development, we found that a deterministic [heuristic...]"

**Covers:** Abstract through Section 3.1 Type stage start (chunk 01-llm-i-nstruct-at-uzh-shared-task)
