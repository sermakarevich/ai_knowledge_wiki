> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Datasets and Experimental Setup
**In one sentence:** The paper evaluates factual-memory retention, associativity, and sense-making with three dataset categories — simple QA (NQ, PopQA), multi-hop QA (MuSiQue, 2WikiMultihopQA, HotpotQA, LV-Eval), and discourse understanding (NarrativeQA) — scored by passage recall@5 and token F1 using Llama-3.3-70B-Instruct plus NV-Embed-v2.
## Key points
- Three challenge types map to three abilities: simple QA tests recall of factual knowledge, multi-hop QA tests associativity across pieces of information, and discourse understanding tests sense-making over lengthy narratives.
- Simple QA uses 1,000 randomly collected queries from NaturalQuestions (Wang et al., 2024) and 1,000 from PopQA (Mallen et al., 2023), with corpus from the December 2021 Wikipedia dump.
- PopQA is described as especially entity-centric with less frequent entities than NaturalQuestions, making it a test of entity recognition and retrieval in single-hop QA.
- Multi-hop QA uses 1,000 random queries each from MuSiQue, 2WikiMultihopQA, and HotpotQA (following HippoRAG), plus all 124 queries from LV-Eval (hotpotwikiqa-mixup 256k, Yuan et al., 2024).
- LV-Eval uses keyword and phrase replacements to minimize knowledge leakage and overfitting, and its long-form contexts are segmented into shorter passages while keeping the same RAG setup as other multi-hop datasets.
- Discourse understanding uses only NarrativeQA (full-length novels), with 10 lengthy documents and 293 queries randomly selected and a retrieval corpus collected as in LV-Eval.
- Retrieval is scored by passage recall@5 (following HippoRAG) and QA by token-based F1 (following MuSiQue), with HippoRAG 2 implemented with Llama-3.3-70B-Instruct for extraction/filtering, NV-Embed-v2 as retriever, DSPy MIPROv2-tuned filtering over top-5 triples, and QA over top-5 passages with GPT-4o-mini or Llama-3.3-70B-Instruct.
---
## Simple QA
Single-entity-centred questions suited to embedding-model retrieval. 1,000 queries from NQ ("real user questions with a wide range of topics") and 1,000 from PopQA; corpus from December 2021 Wikipedia dump. Both offer "straightforward QA pairs, enabling evaluation of single-hop QA capabilities."

## Multi-hop QA
Requires "multi-passage reasoning": 1,000 queries each from MuSiQue, 2WikiMultihopQA, HotpotQA, plus all 124 LV-Eval (hotpotwikiqa-mixup 256k) queries. Unlike Wikipedia-based sets, LV-Eval "better evaluates the model's ability to synthesize knowledge from different sources" because of its replacements; its long-form contexts are segmented into shorter passages under the same RAG setup.

## Discourse understanding (NarrativeQA)
Only NarrativeQA, requiring "a cohesive understanding of a full-length novel" for "large-scale discourse understanding." Sample: 10 lengthy documents and 293 queries, with retrieval corpus collected "just as in the above LV-Eval dataset."

## Metrics
Per Sections 4.3–4.4 in chunk: "we use passage recall@5 to evaluate the retrieval task" (following HippoRAG, Gutiérrez et al., 2024) and "token-based F1 scores" for QA (following MuSiQue, Trivedi et al., 2022).

## Implementation details
HippoRAG 2 uses open-source Llama-3.3-70B-Instruct as both extraction (NER and OpenIE) and triple-filtering model with nvidia/NV-Embed-v2 as retriever; compared structure-augmented methods are reproduced with the same extractor and retriever "for a fair comparison." Triple-filter prompt tuned with DSPy MIPROv2 optimizer and Llama-3.3-70B-Instruct (prompt in Appendix A); "top-5 triples ranked by retriever for filtering" and "top-5 retrieved passages as context" for QA with GPT-4o-mini or Llama-3.3-70B-Instruct; hyperparameters follow HippoRAG defaults (details in Appendix G).

**Covers:** Paper Section 4.2 (Datasets) with 4.3 Metrics and 4.4 Implementation Details as captured in this chunk
