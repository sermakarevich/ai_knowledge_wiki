> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Why It Happens: Architecture and Query-Aware Contextualization

**In one sentence:** After Figure 7 shows the U-shaped curve again on key-value retrieval, the paper starts asking why models are not robust to position, finding that encoder-decoder models (Flan-UL2, Flan-T5-XXL) are robust only within their training-time sequence length and then show the same U-shape, and that query-aware contextualization is the next factor examined.

## Key points
- Figure 7 (key-value retrieval) shows some models with perfect accuracy (e.g., Claude-1.3 and Claude-1.3 (100K)), but performance is often highest when relevant information is at the very start or end and "rapidly degrades" in the middle.
- LongChat-13B (16K), when the key is at the start of the context, tends to generate code to retrieve the key rather than outputting the value directly.
- Section 4 asks why models are not robust to position, with preliminary investigations into three factors: model architecture (decoder-only vs. encoder-decoder), query-aware contextualization, and instruction fine-tuning.
- The open models evaluated are all decoder-only, so at each timestep they attend only to prior tokens; the paper compares them with encoder-decoder models Flan-T5-XXL and Flan-UL2.
- Within its 2048-token training-time window, Flan-UL2 is relatively robust to position: a 1.9% absolute difference between best- and worst-case performance.
- Beyond 2048 tokens, Flan-UL2 degrades when relevant information is in the middle; Flan-T5-XXL shows a similar trend, with longer inputs causing greater middle-position degradation.
- The authors hypothesize encoder-decoder models use context better because the bidirectional encoder can process each document in the context of future documents, potentially improving relative importance estimation.
- In the main experiments the query comes after the data, so decoder-only models cannot attend to the query while contextualizing documents or key-value pairs. With query-aware contextualization, GPT-3.5-Turbo (16K) achieves perfect performance at 300 key-value pairs.

---

## Figure 7: key-value retrieval vs. context length and position

> "Although some models show perfect accuracy on this synthetic task (e.g., Claude-1.3 and Claude-1.3 (100K)), we see again that performance is often highest when relevant information is occurs at the very start or end of the context, and rapidly degrades when models must retrieve from the middle of the input context."

Lower positions are closer to the start of the input context. A related note: when the key is placed at the start, LongChat-13B (16K) tends to generate code to retrieve the key rather than outputting the value directly.

## 4 Why are language models not robust to changes in the position of relevant information?

The multi-document QA and key-value retrieval results show models "struggle to robustly access and use information in long input contexts, since performance degrades significantly when changing the position of relevant information." The preliminary investigations cover:

1. Model architecture (decoder-only vs. encoder-decoder)
2. Query-aware contextualization
3. Instruction fine-tuning

### 4.1 Effect of model architecture

The open models evaluated are all decoder-only. The paper compares them with:

| Model | Training sequence lengths |
|---|---|
| Flan-T5-XXL | 512 tokens (encoder and decoder) |
| Flan-UL2 | 512 tokens initially; extra 100K steps of pre-training with 1024 tokens; instruction fine-tuning with 2048 tokens in the encoder and 512 in the decoder |

Because these models use relative positional embeddings, they can in principle extrapolate beyond their maximum context lengths; Shaham et al. (2023) find both models can perform well with sequences of up to 8K tokens.

Figure 8 compares decoder-only and encoder-decoder models on multi-document QA with 10 (~2K tokens), 20 (~4K tokens) and 30 (~6K tokens) total retrieved documents (accuracy axis roughly 50-70), including mpt-30b-instruct, longchat-13b-16k, flan-t5-xxl and flan-ul2.

- Flan-UL2 within its 2048-token training window (left subplot): relatively robust, 1.9% absolute difference between best and worst case.
- Flan-UL2 beyond 2048 tokens (center and right): degrades when relevant information is in the middle.
- Flan-T5-XXL: similar trend; longer inputs cause greater degradation for middle placement.

Figure 8 caption: models evaluated on sequences shorter than their encoder's training-time maximum (2048 and 512 tokens, respectively) are relatively robust to position; on longer sequences "we observe a U-shaped performance curve—performance is higher when relevant information occurs at the beginning or end of the input context, as opposed to the middle."

Hypothesis: "encoder-decoder models may make better use of their context windows because their bidirectional encoder allows processing each document in the context of future documents, potentially improving relative importance estimation between documents."

### 4.2 Effect of query-aware contextualization

The multi-document QA and key-value retrieval experiments place the query (the question or the key) after the data. As a result, decoder-only models cannot attend to query tokens when contextualizing documents or key-value pairs, since the query appears only at the end.

The chunk ends in the middle of this discussion. The visible result: GPT-3.5-Turbo (16K) with query-aware contextualization achieves perfect performance when evaluated with 300 key-value pairs, alongside improved performance on the 75, 140 and 300 key-value pair settings. A figure for 20 total retrieved documents (~4K tokens, query-aware contextualization) begins but is truncated.

**Covers:** Figure 7 caption; Section 4 intro; 4.1 Effect of Model Architecture (Figure 8); start of 4.2 Effect of Query-Aware Contextualization
