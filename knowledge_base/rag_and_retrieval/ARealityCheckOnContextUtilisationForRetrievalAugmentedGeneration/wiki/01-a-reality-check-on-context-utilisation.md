[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# A Reality Check on Context Utilisation
**In one sentence:** RAG addresses limits of parametric knowledge in LMs, but existing studies of context utilisation rely on synthetic text while this work introduces DRUID — real-world claim-verification queries and contexts manually annotated for stance — and compares it to synthetic datasets (CounterFact, ConflictQA).
## Key points
- Retrieval-augmented generation (RAG) helps address the limitations of parametric knowledge embedded within a language model (LM).
- In real-world settings, retrieved information can vary in complexity.
- Most prior investigations of LM utilisation of context have been limited to synthetic text.
- The authors introduce DRUID (Dataset of Retrieved Unreliable, Insufficient and Difficult-to-understand contexts).
- DRUID contains real-world queries and contexts manually annotated for stance.
- DRUID is based on the prototypical task of automated claim verification, for which automated retrieval of real-world evidence is crucial.
- The authors compare DRUID to synthetic datasets (CounterFact, ConflictQA) and report a finding about artificial datasets (sentence truncated in chunk as "find that arti-").
---
## Paper front matter
**Covers:** Title, authors, affiliations, arXiv identifier

- Title: "A Reality Check on Context Utilisation for Retrieval-Augmented Generation".
- Authors: Lovisa Hagström, Sara Vera Marjanović, Haeun Yu, Arnav Arora, Christina Lioma, Maria Maistro, Pepa Atanasova, Isabelle Augenstein.
- Affiliations: Chalmers University of Technology; University of Copenhagen.
- Contact: lovhag@chalmers.se.
- Identifier: arXiv:2412.17031v2 [cs.CL] 29 May 2025.

## Abstract
**Covers:** Chunk lines 13–56 (abstract text as present in chunk)

> "Retrieval-augmented generation (RAG) helps address the limitations of parametric knowledge embedded within a language model (LM). In real world settings, retrieved information can vary in complexity, yet most investigations of LM utilisation of context has been limited to synthetic text. We introduce DRUID (Dataset of Retrieved Unreliable, Insufficient and Difficult-to-understand contexts) with real-world queries and contexts manually annotated for stance. The dataset is based on the prototypical task of automated claim verification, for which automated retrieval of real-world evidence is crucial. We compare DRUID to synthetic datasets (CounterFact, ConflictQA) and find that arti-"

Note: the final clause is truncated in the chunk body ("find that arti-"); no completion is given in this chunk.

## Figure 1: Datasets for context usage investigations
**Covers:** Figure 1 caption and visible labels

- Caption (verbatim): "Figure 1: Datasets for context usage investigations."
- Columns compared: CounterFact, ConflictQA, DRUID, Our work.
- Each dataset is illustrated with Context #1, Context #2, and a Query.
- Visible CounterFact example: Context "The capital of Japan is Stockholm." (repeated), Query "Q: What is the capital of Japan?"
- Visible ConflictQA example: Context about "George Rankin graduated from Harvard Law School in 2005 and has been practicing law for the past 15 years…", Query "What is George Rankin's occupation?" (cited in-figure as Yu et al. (2023)).
- Visible DRUID example: Context about "CES 2019: Scientists have developed a blood pressure monitoring app to replace the 100-year-old [cu…]", "The Biospectal app, still in testing, could essentially replace the traditional blood pressure cu[ff…]", Query "Is it true that 'blood pressure tracking apps can replace a cu'?" (cited in-figure as Du et al. (2024) and Xie et al. (2024)).
- Visible "Our work" example: "FULL CLAIM: Blood pressure tracking apps can replace a [cu …] Despite the way it was shown in the promotional Facebook post, there is no indication that the app is able to measure blood pressure. Instead, the app simply allows users to store and track their readings taken from another device, such as a blood pressure cu[ff…]".
- Axes/labels shown: Controlled vs Realistic vs Real-world; Context characteristics listed as: knowledge conflict, unreliable, assertive, hedging, generated, insufficient.
**Covers:** Title/abstract/Figure 1 front matter of arXiv:2412.17031v2 (chunk 01-a-reality-check-on-context-utilisation)
