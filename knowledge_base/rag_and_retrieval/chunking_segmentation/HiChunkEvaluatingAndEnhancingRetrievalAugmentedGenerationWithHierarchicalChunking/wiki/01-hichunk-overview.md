[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# HiChunk: Evaluating and Enhancing RAG with Hierarchical Chunking — Overview
**In one sentence:** Existing RAG benchmarks suffer evidence sparsity that hides chunking quality, so the authors propose HiCBench with manually annotated multi-level chunk points and evidence-dense QA plus the HiChunk hierarchical-structuring framework with Auto-Merge retrieval to improve RAG performance.
## Key points
- RAG integrates external knowledge chunks as prompts to reduce hallucinations and handle beyond-corpus, real-time, and specialized-domain questions, but poor chunking either splits continuous fragments causing information loss or merges unrelated content harming retrieval.
- Existing RAG benchmarks are inadequate for chunking evaluation because of evidence sparsity — only ~1.7 evidence sentences per question in OHRBench (36.5 words) and GutenQA (39.3 words), versus 10.5 sentences (239.4 words) in Qasper.
- Figure 1 demonstrates the problem with `Q: When was Scott Derrickson Born?` where both a `bad chunk` and a `good chunk` yield the correct `July 16, 1966`, so sparse-evidence QA cannot discriminate chunking methods.
- Real user tasks can be evidence-dense such as enumeration or summarization, requiring chunking methods to accurately and completely segment semantically continuous fragments.
- HiCBench sources original documents from OHRBench, curates appropriate-length documents, manually annotates chunking points at various hierarchical levels, then uses LLMs plus annotated structure to synthesize evidence-dense QA pairs, extract relevant evidence sentences, and filter non-compliant samples.
- HiChunk is a multi-level document-structuring framework based on fine-tuned LLMs with iterative reasoning for extremely long documents, combined with the Auto-Merge retrieval algorithm that adaptively adjusts retrieval-chunk granularity based on the query.
- Existing chunking methods only consider linear document structure, which cannot adaptively adjust granularity during retrieval for fragments with different semantic granularity.
---
## Abstract and metadata
**Covers:** Title, authors, arXiv:2509.11552v3 [cs.CL] 9 Oct 2025, Abstract

> "Retrieval-Augmented Generation (RAG) enhances the response capabilities of language models by integrating external knowledge sources. However, document chunking as an important part of RAG system often lacks effective evaluation tools."

Paper: `HiChunk: Evaluating and Enhancing Retrieval-Augmented Generation with Hierarchical Chunking` by Wensheng Lu*, Keyu Chen*, Ruizhi Qiao, Xing Sun (Tencent Youtu Lab). Date: Sep 15, 2025. Correspondence: Ruizhi.Qiao@tencent.com. Code: https://github.com/TencentYoutuResearch/HiChunk.git. Data: https://huggingface.co/datasets/Youtu-RAG/HiCBench.

Abstract claims:

- Proposes HiCBench, which includes manually annotated multi-level document chunking points, synthesized evidence-dense QA pairs, and corresponding evidence sources.
- Introduces HiChunk framework, a multi-level document structuring framework based on fine-tuned LLMs, combined with Auto-Merge retrieval to improve retrieval quality.
- Experiments demonstrate HiCBench effectively evaluates impact of different chunking methods across entire RAG pipeline, and HiChunk achieves better chunking quality within reasonable time consumption.

## 1 Introduction — why chunking matters and why benchmarks fail
**Covers:** Section 1 Introduction (pp. 1–2)

> "RAG (Retrieval-Augmented Generation) enhances the quality of LLM responses to questions beyond their training corpus by flexibly integrating external knowledge through the retrieval of relevant content chunks as prompts [Lewis et al., 2020]."

Stated benefits: helps reduce hallucinations [Chen et al., 2024, Zhang et al., 2025], especially for real-time information [He et al., 2022] and specialized domain knowledge [Wang et al., 2023, Li et al., 2023].

Chunking mechanism:

> "Poor chunking methods may separate continuous fragments, leading to information loss, or combine unrelated information, making it more challenging to retrieve relevant content."

Optimal chunk size varies significantly across datasets (Bhat et al. [2025]).

Benchmark gap:

> "Although numerous benchmarks exist for evaluating RAG systems [Bai et al., 2024, Dasigi et al., 2021, Duarte et al., 2024, Zhang et al., 2024, Yang et al., 2018, Kočiský et al., 2018, Pang et al., 2021], they mostly focus on assessing either the retriever's capability or the reasoning ability of the response model, without effectively evaluating chunking methods."

Diagnosis: average word/sentence count of evidence shows evidence sparsity — only a few sentences relevant to the query — making datasets inadequate for evaluating chunking (Figure 1 illustration).

## Table 1 — document QA benchmark statistics
**Covers:** Section 1, Table 1

| Metric | Qasper | OHRBench | GutenQA |
|---|---|---|---|
| Numdoc | 416 | 1261 | 100 |
| Sentd (sentences/doc) | 164 | 176 | 5,373 |
| Wordd (words/doc) | 4.2k | 5.4k | 146.5k |
| Numqa | 1,372 | 8,498 | 3,000 |
| Wordq (words/query) | 8.9 | 20.6 | 16.0 |
| Worda (words/answer) | 16.0 | 5.6 | 26.0 |
| Worde (words/evidence) | 239.4 | 36.5 | 39.3 |
| Sente (sentences/evidence) | 10.5 | 1.7 | 1.7 |

Reading: OHRBench and GutenQA average only 1.7 evidence sentences per question versus 10.5 for Qasper, despite long documents (176 sentences / 5.4k words for OHRBench; 5,373 sentences / 146.5k words for GutenQA).

## Figure 1 — same answer from different chunk methods
**Covers:** Section 1, Figure 1

Figure title in chunk: `Figure 1. Different chunk methods produce same answer.`

Example documents: (1) Ed Wood film text, (2) `Scott Derrickson (born July 16, 1966) is an American director, screenwriter and producer... best known for directing horror films such as "Sinister", "The Exorcism of Emily Rose," and "Deliver Us From Evil," as well as the 2016 Marvel Cinematic Universe installment, "Doctor Strange."`, (3) Woodson, Arkansas. Question: `Q: When was Scott Derrickson Born?` A `bad chunk` and a `good chunk` both yield `July 16, 1966` (`Both right!` / LLM `July 16, 1966`), so sparse evidence cannot separate good from bad chunking.

## Contributions — HiCBench and HiChunk
**Covers:** Section 1, contributions list

1. HiCBench, a benchmark for document QA to evaluate chunker performance and impact of chunking on retrievers and response models; includes chunking points at different hierarchical levels plus evidence sources and factual answers for evidence-dense QA.
2. HiChunk framework, a document hierarchical structuring framework that allows RAG systems to dynamically adjust semantic granularity of retrieval chunks — fine-tuned LLMs for hierarchical structuring plus iterative reasoning for extremely long documents, with Auto-Merge retrieval that adaptively adjusts granularity based on the query.
3. Comprehensive evaluations on several open-source datasets and HiCBench across three dimensions: performance of chunker, retriever, and responser.

HiCBench construction pipeline per chunk: original documents from OHRBench → curate appropriate-length corpus → manually annotate multi-level chunking points for evaluation → use points to assess chunker and construct QA pairs → use LLMs + annotated structure to create evidence-dense QA → extract relevant evidence sentences and filter non-compliant samples using LLMs.

Positioning vs prior chunking:

> "Additionally, existing document chunking methods only consider linear document structure [Duarte et al., 2024, Xiao et al., 2024, Zhao et al., 2025, Wang et al., 2025], while user problems may involve fragments with different semantic granularity, and linear document structure makes it difficult to adaptively adjust during retrieval."

## 2 Related Works (opening) — Traditional Text Chunking
**Covers:** Section 2 Related Works, first paragraph (Traditional Text Chunking)

Scope: divides continuous text into meaningful units like sentences, phrases, and words, with focus on sentence-level chunking.

Cited approaches:

- [Cho et al., 2022] combines text chunking with extractive summarization using hierarchical representations and determinantal point processes (DPPs) to minimize redundancy.
- [Liu et al., 2021] pipeline integrating topical chunking with hierarchical summarization.
- [Zhang et al., 2021] adaptive sliding-window model for ASR transcripts using phonetic embeddings.

Limitation stated: these LSTM- and BERT [Devlin et al., 2019]-based methods face limitations from small context windows and single-level chunking capabilities.
