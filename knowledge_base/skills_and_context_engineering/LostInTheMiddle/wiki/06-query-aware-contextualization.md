> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Query-Aware Contextualization

**In one sentence:** Placing the query both before and after the documents (query-aware contextualization) makes key-value retrieval near-perfect for all models, but barely changes the position-dependent accuracy curve in multi-document question answering, and the paper then opens a test of whether instruction fine-tuning (MPT-30B vs MPT-30B-Instruct) explains the bias toward the start of the context.

## Key points
- The motivation: decoder-only models can only attend to prior tokens at each timestep, while encoder-decoder models use a bidirectional encoder to contextualize the input and seem more robust to changes in the position of relevant information (§4.1).
- The idea tested: put the query before and after the data, so a decoder-only model can read the documents (or key-value pairs) already knowing the query.
- On the synthetic key-value retrieval task, query-aware contextualization dramatically improves performance: all models achieve near-perfect performance (the sentence is cut off in the chunk).
- Without query-aware contextualization, the worst-case key-value retrieval performance is 45.6% (Figure 7).
- On multi-document question answering, query-aware contextualization minimally affects the performance trends (Figure 9).
- In multi-document QA it slightly improves performance when the relevant information is at the very beginning of the input context, but slightly decreases performance in other settings.
- Section 4.3 asks whether instruction fine-tuning causes the start-of-context bias: instruction/task specs usually sit at the start of the input in supervised instruction fine-tuning data, which might make models weight the start more.
- To test this, the paper compares MPT-30B-Instruct with its base model MPT-30B (before instruction fine-tuning), using the same experimental setup as §2.

---

## Query-aware contextualization (end of §4.2)

**The argument for trying it.** Language models are decoder-only, so at each timestep they "can only attend to prior tokens". The text puts it this way: in contrast, "encoder-decoder models (which seem more robust to changes in the position of relevant information; §4.1) use a bidirectional encoder to contextualize input contexts". The authors ask: "can we use this observation to improve decoder-only models by placing the query before and after the data, enabling query-aware contextualization of documents (or key-value pairs)?"

**Result on key-value retrieval.** "We find that query-aware contextualization dramatically improves performance on the key-value retrieval task—all models achieve near-perfect per[formance]" (the chunk breaks off here). "In contrast, without query-aware contextualization, the worst-case performance is 45.6% (Figure 7)."

**Result on multi-document QA.**

| Task | Effect of query-aware contextualization |
|---|---|
| Key-value retrieval | Dramatic improvement; all models near-perfect; worst case without it is 45.6% (Figure 7) |
| Multi-document QA | Minimal effect on trends (Figure 9) |
| Multi-document QA, answer at the very beginning | Slight improvement |
| Multi-document QA, other positions | Slight decrease |

The text: "Despite the significant impact on key-value retrieval performance, query-aware contextualization minimally affects performance trends in the multi-document question answering task (Figure 9); it slightly improves performance when the relevant information is located at the very beginning of the input context, but slightly decreases performance in other settings."

**Figure 9 caption:** "Query-aware contextualization (placing the query before and after the documents) does not substantially improve robustness of language models to changing the position of relevant information in multi-document QA; performance slightly increases when relevant information occurs at the very beginning, but otherwise slightly decreases." The plot (accuracy, roughly 50–60 on its axis, against position of the document with the answer: 1st, 5th, 10th, 15th, 20th) shows six models: claude-1.3, claude-1.3-100k, gpt-3.5-turbo-0613, gpt-3.5-turbo-16k-0613, mpt-30b-instruct and longchat-13b-16k. Individual curve values are not readable in the chunk.

## 4.3 Effect of Instruction Fine-Tuning

**Hypothesis.** "The models we evaluated are all instruction fine-tuned—after their initial pre-training, they undergo supervised fine-tuning on a dataset of instructions and responses." The task specification and/or instruction "is commonly placed at the beginning of the input context in supervised instruction fine-tuning data, which might lead instruction fine-tuned language models to place more weight on the start of the input context."

**Experiment.** To understand the potential effect of instruction fine-tuning on how models use long input contexts, the authors compare the multi-document QA performance of MPT-30B-Instruct against its base model (before instruction fine-tuning), MPT-30B, "using the same experimental setup as §2". Figure 10 compares the two as a function of the position of the relevant information; its panel is labelled "20 Total Retrieved Documents (~4K tokens)". The numeric results are not in this chunk.

**Scale and further fine-tuning.** The text begins to say that, "to better understand the effect of additional fine-tuning and model scale", the authors also experimented with Llama-2 models of varying sizes (7B, 13B; the list continues beyond this chunk).

**Covers:** end of §4.2 (query-aware contextualization, Figures 7 and 9) and the start of §4.3 (effect of instruction fine-tuning, Figure 10). The chunk is two-column PDF text with interleaved fragments, so some sentences are cut off.
