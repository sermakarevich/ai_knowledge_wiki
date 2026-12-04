[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Sampling the Relevance Instruction Three Times and Extra Assessor Roles
**In one sentence:** The chunk defines repeated-sampling and extra-role assessment recipes (three relevance samples, single-sample RelOnce/QualityOnce, multi-role RoleScore with consistency and conflict scores, and answer-voting RepeatAnswer), their inference cost in model calls, and the fixed candidate pools and models used to compare them.
## Key points
- One recipe "samples the relevance instruction three times at the same temperature, while RelOnce and QualityOnce each keep a single sampled judgment of relevance and of quality, respectively."
- RoleScore tests whether judging documents from further perspectives improves on relevance alone, adding a consistency assessor that "scores each document against the evidence extracted from the other documents."
- One joint conflict call "reads the evidence of all documents and assigns each an adjustment that favors majority-supported and recent information."
- The three judgments combine as `Si = 0.5ri + 0.3ui + 0.2ci` (Eq. 2), where `ui` is the consistency score and `ci` is "the mean of ri and ui shifted by the adjustment of document i and clipped to the same 0–5 scale."
- RepeatAnswer spends its extra calls on answers instead of documents: it "samples three answers from the unchanged NF context and returns the most frequent normalized answer, following self-consistency."
- Inference work is measured in model calls: with N candidates, "RelScore, RelOnce, and QualityOnce make N assessment calls, RoleScore makes 2N + 1, and RepeatRel and RepeatScore make 3N," plus one answer call per recipe except RepeatAnswer (three answer calls, no assessment call).
- All pools are fixed before assessment and every recipe in a comparison receives the same pools in the same initial order; scoring and answering in controlled pools read "the first 1,000 characters of each passage."
---
## Repeated sampling and single-sample controls
**Covers:** sampling variants — three relevance samples vs RelOnce / QualityOnce

| Recipe | What it samples | # judgments |
|---|---|---|
| Unnamed 3-sample relevance recipe | relevance instruction three times at the same temperature | 3 |
| RelOnce | single sampled judgment of relevance | 1 |
| QualityOnce | single sampled judgment of quality | 1 |

## RoleScore: consistency and conflict assessors
**Covers:** additional assessor roles; Eq. (2)

- "RoleScore tests whether judging documents from further perspectives improves on relevance alone."
- "A consistency assessor scores each document against the evidence extracted from the other documents."
- "One joint conflict call reads the evidence of all documents and assigns each an adjustment that favors majority-supported and recent information."
- "The three judgments are combined as"
  - `Si = 0.5ri + 0.3ui + 0.2ci , (2)`
  - "where ui is the consistency score and the conflict score ci is the mean of ri and ui shifted by the adjustment of document i and clipped to the same 0–5 scale."
- "The weights favor relevance, and other combinations of the same scores select nearly the same documents, as Appendix C shows."

## Answer voting
**Covers:** RepeatAnswer

- "Answer voting. RepeatAnswer spends its extra calls on the answer instead of the documents."
- "It samples three answers from the unchanged NF context and returns the most frequent normalized answer, following self-consistency (Wang et al., 2023)."

## Inference work
**Covers:** cost in model calls

- "We measure inference work in model calls, because batching and parallel assessment make latency depend on the hardware."
- "With N candidates, RelScore, RelOnce, and QualityOnce make N assessment calls, RoleScore makes 2N + 1, and RepeatRel and RepeatScore make 3N."
- "Every recipe then makes one answer call, except RepeatAnswer, which makes three answer calls and no assessment call."

## Experimental setup: candidate pools
**Covers:** Section 4 Experimental Setup — primary benchmarks

- "We use three primary benchmarks whose candidate pools pose different problems, namely conflicting web evidence, entities that share a name, and ordinary retrieval noise."
- "All pools are fixed before assessment, and every recipe in a comparison receives the same pools in the same initial order."
- CONFLICTS (Cattan et al., 2025): "pairs each question with Google Search results collected by its authors, each reduced to its most question-relevant window of 512 tokens and dated when a date is available"; "We keep the released order and evaluate the 237 of its 458 questions that have a single annotated answer."
- RAMDocs (Wang et al., 2025a): "supplies 500 pools in which evidence for entities that share a name is mixed with misinformation and unrelated noise"; "Its released order places a correct document first in 476 pools."
- NQ Open (Kwiatkowski et al., 2019): "we query English Wikipedia search with the question, split the returned pages into passages, and keep up to ten passages ranked highest by a BM25-style lexical score (Robertson and Zaragoza, 2009), which also defines their initial order."
- "No assessor receives gold answers or evidence labels."

## Controlled distractors
**Covers:** 500 TriviaQA controlled pools

- "To vary only the kind of distractor, we build controlled pools for 500 TriviaQA questions (Joshi et al., 2017)."
- "Each pool combines up to five supplied evidence passages with five injected passages."
- "One condition injects passages generated to support a plausible wrong answer, and the other injects evidence passages of other questions."
- "Positions are shuffled once, and every recipe sees the same pool."
- "Scoring and answering read the first 1,000 characters of each passage."

## Held-out benchmarks
**Covers:** MuSiQue and AmbigQA pilot

- "We evaluate the unlabeled pilot on two further benchmarks that play no role in the primary comparisons."
- MuSiQue (Trivedi et al., 2022): "supplies multi-hop questions with paragraph pools, which we keep in their released order."
- AmbigQA (Min et al., 2020): "we build ten-document pools from the annotated Wikipedia pages and Wikipedia search results and shuffle them once."
- "Each benchmark contributes 500 questions, and the relevance scores of the first 50 form its pilot."

## Models and decoding
**Covers:** model set and decoding settings

- "Mistral-7B-Instruct-v0.3 (Jiang et al., 2023) appears in every comparison and runs all controls."
- "The main comparison adds Llama-3.1-70B-Instruct (Grattafiori et al., 2024) with AWQ quantization (Lin et al., 2023), Qwen3-4B and Qwen3-8B (Yang et al., 2025), and DeepSeek-R1-Distill-Llama-8B (DeepSeek-AI et al., 2025), and the same checkpoint assesses and answers within each comparison."
- "We choose these models to cover 4B to 70B parameters, three model families, and a reasoning-distilled model."
- "Qwen3-4B uses its original checkpoint on CONFLICTS and the Instruct-2507 release elsewhere, and Qwen3 runs without thinking."
- "Relevance judgments and answers are greedy, except that R1 answers at temperature 0.1 and also uses it" [sentence cut off in chunk].
