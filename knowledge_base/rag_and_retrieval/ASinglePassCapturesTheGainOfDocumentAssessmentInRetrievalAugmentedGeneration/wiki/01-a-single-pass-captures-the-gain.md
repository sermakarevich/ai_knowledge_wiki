[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# A Single Pass Captures the Gain
**In one sentence:** Under a matched protocol fixing questions, candidate pools, generator, and context budget, a single assessment pass (one relevance judgment per document) captures the gain of document assessment, while repeated judgments, extra roles, and answer voting multiply LLM calls without reliable further gain.
## Key points
- Retrieval-augmented generation gives the LLM only a few retrieved documents, so outdated or misleading passages can displace useful evidence because each bad passage occupies a slot useful evidence could have filled.
- Document assessment judges or reranks candidates before generation, and recent systems spend extra LLM calls on specialized assessor roles, agent debate over conflicting evidence, or sampling several outputs.
- The paper asks how much document assessment a system with a fixed retriever and answer generator needs, since published systems differ in retrievers, prompts, and context sizes, making the value of extra calls hard to isolate.
- The matched protocol gives every recipe the same questions, same ordered candidate pools, same answer generator and prompt, and same number of documents in the answer context.
- The unfiltered baseline NF sends the first documents of the initial order, while RelScore asks an LLM assessor for one relevance score per document and sends the highest-scoring ones.
- Compared against this single pass are costlier recipes: RepeatScore averages three sampled judgments from a generic quality instruction, plus variants repeating the relevance judgment, adding consistency and conflict assessors, or voting over sampled answers.
- The reported finding in this chunk: across conflicting, entity-ambiguous, and open-domain QA with five open-weight LLMs, the single pass captures the assessment gain; the gain comes chiefly from which documents enter the context and tends to be largest under tight budgets.
- For new retrieval settings without answer labels, the paper proposes a score-entropy pilot that recommends which recipe to validate first, and on two held-out benchmarks it recommends the most accurate recipe or one nearly tied with it.
---
## Abstract
**Covers:** Title block, authors, arXiv:2611.37839v1 [cs.CL] 27 Nov 2026, Abstract

| Item | Value from chunk |
|---|---|
| Title | "A Single Pass Captures the Gain of Document Assessment in Retrieval-Augmented Generation" |
| Authors | Jungseob Lee (Korea University), Sugyeong Eo (Yonsei University Mirae Campus), Chanjun Park (Soongsil University), Hyeonseok Moon (Sookmyung Women's University), Jaehyung Seo (Konkuk University) |
| Corresponding authors | Hyeonseok Moon, Jaehyung Seo |
| Contact emails | omanma1928@korea.ac.kr, s.eo@yonsei.ac.kr, chanjun.park@ssu.ac.kr, hyns.moon@sookmyung.ac.kr, seojae777@konkuk.ac.kr |

Verbatim claims from the Abstract:

> "Retrieval-augmented generation gives a large language model (LLM) only a few retrieved documents, so outdated or misleading passages can displace useful evidence."

> "Document assessment scores the candidates before generation, and recent systems spend extra LLM calls on repeated judgments or specialized assessor roles."

> "However, it is unclear how much of this work a system with a fixed retriever and answer generator needs."

> "To answer this question, we compare assessment recipes under a matched protocol that fixes the questions, candidate pools, answer generator, and context budget."

> "Across conflicting, entity-ambiguous, and open-domain question answering with five open-weight LLMs, we find that a single assessment pass, such as one relevance judgment for each document, captures the gain of assessment, whereas repeated judgments, extra roles, and answer voting multiply the calls without a reliable further gain."

> "The gain comes chiefly from which documents enter the context and tends to be largest under tight budgets."

> "For new retrieval settings without answer labels, we propose a score-entropy pilot that recommends which recipe to validate first, and on two held-out benchmarks it recommends the most accurate recipe or one nearly tied with it."

## Introduction: the problem
**Covers:** Section 1 Introduction (partial, up to retrieved-list risks)

- RAG supplies an LLM with retrieved passages that can support its answer (Lewis et al., 2020).
- The answer context holds only a few documents.
- A retrieved list can contain outdated statements, unsupported claims, or passages about a different entity (Chen et al., 2024a; Cuconasu et al., 2024; Cattan et al., 2025).
- Verbatim mechanism: "each such passage occupies a slot that useful evidence could have filled."

## Introduction: why extra assessment calls are hard to judge
**Covers:** Section 1 Introduction (partial, assessment literature and cost)

- Document assessment judges or reranks candidates before generation (Asai et al., 2024; Yu et al., 2024; Yan et al., 2024; Chang et al., 2025; Sun et al., 2023).
- Recent systems spend more LLM calls: specialized agents to evaluate documents, agents debating conflicting evidence (Wang et al., 2025a; Hu et al., 2025; Smit et al., 2024; Lee et al., 2026c), or sampling several outputs (Wang et al., 2023; Lee et al., 2026a).
- Verbatim: "Each addition multiplies the number of LLM calls."
- The value of extra calls is difficult to isolate because published systems differ in retrievers, answer prompts, and context sizes.
- Research question verbatim: "we therefore ask how much document assessment a system with a fixed retriever and answer generator needs."

## Matched protocol and recipes (Figure 1)
**Covers:** Introduction protocol description + Figure 1 caption/diagram text

Every assessment recipe receives:

| Fixed element | Detail from chunk |
|---|---|
| Questions | Same questions |
| Candidate pools | Same ordered candidate pools |
| Answer generator and prompt | Same generator and prompt |
| Context budget | Same number of documents in the answer context |

Recipes:

| Recipe | Procedure from chunk |
|---|---|
| NF (unfiltered baseline) | Sends the first documents of the initial order; "No scoring"; "First k" |
| RelScore | Asks an LLM assessor for one relevance score for each document ("N scoring calls"), ranks by score, sends highest-scoring ones ("Top-k") |
| RepeatScore | Averages three sampled judgments from a generic quality instruction ("3N scoring calls", mean score, then top-k) |
| Further variants | Repeat the relevance judgment, add consistency and conflict assessors, or vote over sampled answers |
| Control | A single sampled judgment of each instruction, to separate the effect of the instruction from repetition |

Figure details present in chunk:

- NF path: same candidate pool (N documents) → initial order → first k → selected documents → same generator → answer.
- RelScore path: relevance prompt → N scoring calls → scores → rank by score → top-k selected documents → LLM → answer.
- RepeatScore path: generic quality prompt → 3N scoring calls → mean score → rank → top-k selected documents → answer.
- Score-entropy pilot path: unlabeled questions → relevance score histograms (axes 0–5) → mean entropy H̄ → recipe to validate first.
- Pilot rule visible in diagram: RepeatScore if "H̄ < 1.1 and known ambiguity", otherwise RelScore.
- Figure 1 caption verbatim: "Matched comparison of document-assessment recipes. All recipes share the candidate pool, answer generator, and context budget, and an unlabeled score-entropy pilot recommends which recipe to validate first."
- Evaluation scope stated in chunk: "Across three question-answering benchmarks" (benchmark names not in this chunk).
