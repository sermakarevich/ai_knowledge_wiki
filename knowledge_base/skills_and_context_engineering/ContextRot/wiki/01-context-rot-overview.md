> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context Rot: Overview and Experiment Design

**In one sentence:** Chroma argues that the popular Needle in a Haystack benchmark only tests easy lexical retrieval, so it hides the fact that LLM performance degrades, non-uniformly, as input length grows, and it designs controlled experiments that hold task difficulty constant and vary only input length.

## Key points
- Models with context windows in the millions of tokens (Gemini 1.5 Pro 1M, GPT-4.1 1M, Llama 4 10M) score near-perfectly on Needle in a Haystack (NIAH), which leads people to assume long-context performance is uniform.
- NIAH is a simple lexical retrieval task: a known sentence (the "needle") is hidden in unrelated text (the "haystack"), and the model must find it. It does not represent real work such as agent tasks or summarization.
- Most long-context benchmarks get harder as inputs get longer, so you cannot tell whether a drop comes from length or from difficulty; Chroma holds task complexity constant and varies only input length.
- The study covers 18 LLMs (closed-source and open-weights) and reports non-uniform degradation as input grows, even on deliberately simple tasks.
- Four controlled NIAH experiments vary needle-question similarity, distractors, needle-haystack similarity, and haystack structure (original vs shuffled).
- Two further tasks are added: conversational QA with LongMemEval, and a synthetic task where models replicate repeated words.
- Headline findings: performance degrades with length in all experiments; lower needle-question similarity speeds up the degradation; distractors have non-uniform impact; needle-haystack similarity has no uniform effect; haystack structure consistently matters.
- Each combination of needle type, haystack topic and haystack structure is tested across 8 input lengths and 11 needle positions.

---

## Framing: why NIAH is not enough
Models tested on the repeated words task: Claude Sonnet 4, GPT-4.1, Qwen3-32B, Gemini 2.5 Flash.

> "Because these models achieve near-perfect scores on widely adopted benchmarks like Needle in a Haystack (NIAH), it's often assumed that their performance is uniform across long-context tasks."

NIAH "typically assesses direct lexical matching, which may not be representative of flexible, semantically oriented tasks." The authors extend it with needles that match semantically rather than lexically, and with variations of the haystack content. Each task is "intentionally simple" and "deliberately controlled to isolate the impact of context length alone." Since real applications are more complex, the effect of input length "may be even more pronounced in practice."

Citation: Hong, Kelly; Troynikov, Anton; Huber, Jeff. *Context Rot: How Increasing Input Tokens Impacts LLM Performance*. Chroma technical report, July 2025.

## Introduction
- Long context is attractive because the model can process more information per call. Gemini 1.5 Pro introduced 1M tokens in early 2024, followed by GPT-4.1 (1M) and Llama 4 (10M).
- Existing evaluations show consistent performance across lengths but are narrow; real tasks "demand significantly more processing and reasoning over broader, often more ambiguous information."
- Design choice: "our experiments hold task complexity constant while varying only the input length."

## Contributions
- An evaluation across 18 LLMs showing nonuniform performance with increasing input length.
- A writeup of model-specific behavior with distractors and varying question-answer similarity.
- The complete codebase to replicate the results.

## Related work
| Benchmark | What it tests | Lesson |
|---|---|---|
| NIAH | Lexical retrieval | Models do well, so long context is seen as "largely solved" |
| NoLiMa | Needle-question pairs with non-lexical matches | Significant performance drops |
| AbsenceBench | Recognizing the absence of a text snippet | Degrades with input length |
| MRCR (multi-round co-reference resolution) | Retrieve the i-th instance of a user ask among similar asks in a conversation | Distractors matter, but their impact is little investigated |
| Latent List | Fixed number of Python list operations across lengths | Filler type matters: list operations that cancel each other hurt more than print statements |
| Graphwalks | BFS on a directed graph of hexadecimal hashes | Longer input means a bigger graph, so difficulty and length are confounded |

The Latent List and Graphwalks examples show why input length must be isolated as the variable.

## Needle in a Haystack extension
Classic NIAH puts a random fact in the middle of a long context and asks about it, using lexical matches between needle and question.

NoLiMa example of a latent association:
- Question: "Which character has been to Helsinki?"
- Needle: "Actually, Yuki lives next to the Kiasma museum."

The model must know the Kiasma museum is in Helsinki. 72.4% of NoLiMa pairs require such external knowledge, so it mixes non-lexical matching with world knowledge. The lexical vs non-lexical split also oversimplifies: pairs lie on a spectrum of similarity.

Definitions used throughout:
- **Distractors** are topically related to the needle but do not quite answer the question.
- **Irrelevant content** is unrelated to the needle and question.

The haystack is usually treated only as a way to scale length, which assumes its content has no effect; this is untested.

## The four experiments
| Experiment | Setup |
|---|---|
| Needle-question similarity | Cosine similarity of needle-question embeddings, averaged over five models: text-embedding-3-small, text-embedding-3-large, jina-embeddings-v3, voyage-3-large, all-MiniLM-L6-v2 |
| Impact of distractors | A high-similarity pair plus four written distractors. Baseline: needle only. Single distractor: one randomly positioned. Multiple distractors: all four randomly positioned |
| Needle-haystack similarity | Two haystacks, Paul Graham essays and arXiv papers, each with its own needles; embed the haystack, retrieve top-5 chunks per needle, average their cosine similarity, over five embedding models |
| Haystack structure | Original (natural flow of ideas) vs Shuffled (sentences randomly reordered: same topic, no logical continuity) |

## Findings stated up front
- "Across all experiments, model performance consistently degrades with increasing input length."
- "Lower similarity needle-question pairs increases the rate of performance degradation."
- Distractors have non-uniform impact, more visible at longer inputs, and models respond differently.
- Needle-haystack similarity "does not have a uniform effect on model performance, suggesting the need for further investigation."
- "The structural pattern of the haystack consistently shows an impact on how models process long inputs."

## Details
For every unique combination of needle type, haystack topic and haystack structure, each model is tested across 8 input lengths and 11 needle positions.

**Covers:** Title block, abstract, Introduction, Contributions, Related Work, Needle in a Haystack Extension, and the start of Details (chunk 1/5).
