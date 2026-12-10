[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# DRUID Relevance, Stance Annotation and Context-Characteristic Detection
**In one sentence:** Because DRUID uses automated retrieval rather than controlled synthesis, each evidence piece is double-annotated for relevance and stance, and context characteristics are operationalised with rule-based and LLM-prompted detectors, revealing that 50% of real retrieved contexts lack sufficient/clear stance unlike synthetic datasets.
## Key points
- Each DRUID evidence piece is double-annotated via Prolific and Potato (Pei et al., 2022) for relevance (relevant or not relevant) and six-way stance (supports, insufficient-supports, insufficient-neutral, insufficient-contradictory, insufficient-refutes, or refutes).
- Annotator compensation was approximately 9 GBP/hour, fixed per task while completion time varied, with guidelines and interface examples in Appendix M.
- Context characteristics are detected rather than synthesised: (1) rule-based methods and (2) zero-shot prompting of Cohere Command R+ (`command-r-plus`, chat-only mode), after human annotation of characteristics was abandoned for high disagreement due to subjectivity.
- For CounterFact and ConflictQA, relevance/stance are inferred: CounterFact claim-repeated evidence = supports vs correct-object-restored = refutes; ConflictQA parametric-memory-aligned = supports vs counter-memory-aligned = refutes.
- In DRUID 50% of automatically retrieved contexts do not have a clear stance or are insufficient for the query, versus synthesised samples which always assume sufficient context, despite SOTA commercial search plus Cohere modules (including `rerank-english-v3.0`) used zero-shot.
- Unreliability detection via Media Bias/Fact Check (MBFC) lists fails for 26% of DRUID and 34% of DRUID+ samples due to list sparsity, and is inapplicable to CounterFact/ConflictQA which have no evidence sources.
- Memory conflicts (parametric prediction of Supports/Refutes misaligned with evidence stance) affect 97.41% of supporting CounterFact and 71.16% of refuting ConflictQA evidence but only 58.09% of supporting DRUID evidence for Llama 3.1 8B, showing lower conflict rates in real-world retrieval.
---
## 3.3 Relevance and Stance Annotation
- Rationale (verbatim): "Since the evidence is collected using automated retrieval, as opposed to controlled synthesis, we need to assess the relevance of the retrieved information to the claim, and, if it is relevant, what stance it represents (Wang et al., 2024c)."
- Method: "we crowdsource evidence-level annotations using Prolific and Potato (Pei et al., 2022). Each evidence piece in DRUID is double annotated for relevance (relevant or not relevant) and stance to the claim (supports, insufficient-supports, insufficient-neutral, insufficient-contradictory, insufficient-refutes or refutes)."
- Details in Appendix M; compensation "approximately 9 GBP/hour (the compensation was fixed for each task while the annotator completion time varied)."

## 4 Context Characteristics
- Goal: "To understand the gap between the context provided in current diagnostic datasets for context usage and real RAG scenarios, we compare the characteristics present within our real-world dataset DRUID to the synthetic datasets CounterFact (Ortu et al., 2024) and ConflictQA (Xie et al., 2024)."

## 4.1 Detection of Context Characteristics
- Two automated types: "1) rule-based methods and 2) prompt-an-LLM methods. For the latter we zero-shot prompt the Cohere Command R+ model."
- Human trials abandoned: "Initial trials leveraging human annotations of context characteristics showed high annotator disagreements, potentially due to the subjective nature of some of the characteristics, and were consequently abandoned. Instead, we opted to operationalise the properties [...] This allows us to explore more model-based measures of context characteristics, which can be expected to have a greater impact on model context usage vis-a-vis subjective human perception of the same characteristics."
- Relevance and stance: manual for DRUID; inferred for CounterFact/ConflictQA as above.
- Claim-evidence similarity: Jaccard similarity in [0,1] where 1 is maximum similarity (Appendix G); plus `Claim-evidence overlap` (overlap of claim words with evidence words scaled by claim words) and `Repeats claim` (evidence repeats claim verbatim).
- Difficult to understand: Flesch reading ease score, claim length (characters), evidence length (characters), and model context perplexities for Llama 3.1 8B and Pythia 6.9B; "we may consider samples that correspond to high model perplexities to be confusing to the model."
- Implicit: named entities via spaCy `en_core_web_trf` (based on RoBERTa-base); `Claim entity overlap` in [0,1] "where 0 means that no NEs reappear in the evidence (maximum implicitness) and 1 means that all NEs were found in the evidence."
- Refers to external source: Command R+ prompted (`Detection by LLM`); "Initial evaluation results show this detection method to align well with human annotations of the characteristic."
- Uncertain: lexicon-based approach of Islam et al. (2020) for hedge words and hedging discourse markers (`Contains hedging` and `Contains hedging discourse`).
- Unreliable: MBFC manually curated lists to detect `Unreliable source` (questionable sources, conspiracy/pseudoscience, satire site); missing 26% DRUID / 34% DRUID+; none for CounterFact/ConflictQA.
- Additional: evidence contains word 'True' or 'False'; `Pub after claim` (evidence published after claim, per Schlichtkrull et al., 2023) for DRUID/DRUID+; `Fact-check source` (from fact-check webpage, expected leaked information) and `Gold source` (from original fact-checking site summary).

## 4.2 Analysis of Context Characteristics (partial)
- "Relevance and stance annotations for all datasets are shown in Tables 8 and 9 in the Appendix. Most contexts are annotated as relevant; however, given the more ambiguous nature of real-world queries, especially in claim verification, there is more variety in the kinds of stances presented by the context provided in DRUID: the majority of the automatically retrieved contexts (50%) do not have a clear stance or are not sufficient for addressing the query."
- Cause: "This is the consequence of using automated retrieval, for which not even state-of-the-art methods based on commercial search engines and Cohere modules are capable of consistently retrieving 'gold standard context'. Admittedly, the retrieval setup is used in a zero-shot fashion and performance may improve somewhat with additional fine-tuning, while it would not solve all insufficiency issues stemming from automated retrieval."
- Contrast: "Conversely, synthesised samples always assume sufficient context. Our results show a clear discrepancy between synthesised and real-world datasets, proving the need for real-world aligned datasets for studies of context usage."
- DRUID vs synthetic (Figure 2, Appendix I): "The synthetic CounterFact dataset has the highest Flesch reading ease scores, significantly shorter evidence lengths, frequent repetitions of the claim in [evidence]."
- Memory-conflict definition: compare parametric model prediction (no context) with stance of provided evidence; conflict if prediction and stance are either 'Refutes' or 'Supports' and do not align. Llama 3.1 8B: 97.41% supporting CounterFact, 71.16% refuting ConflictQA, 58.09% supporting DRUID; "Evidently, the rate of memory conflict is lower in real-world scenarios compared to artificial scenarios" (Pythia details in Table 21).

**Covers:** Sections 3.3–4.2 (Relevance and Stance Annotation through Analysis of Context Characteristics, partial)
