> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Instruction Tuning and the Open-Domain QA Case Study

**In one sentence:** The U-shaped position curve appears in sufficiently large models with or without instruction fine-tuning, and in an open-domain QA case study reader accuracy saturates long before retriever recall, so adding more than ~20 documents barely helps while raising latency and cost.

## Key points
- Instruction fine-tuning is not what causes the U-shape: both MPT-30B (base) and MPT-30B-Instruct show highest performance when relevant information is at the very beginning or very end of the context (Figure 10).
- MPT-30B-Instruct is uniformly better in absolute terms, and instruction fine-tuning shrinks the worst-case disparity (best vs. worst position) from nearly 10% in the base model to around 4%.
- For Llama-2, the U-shaped curve only appears in sufficiently large models: the 7B models are solely recency biased, while 13B and 70B show a U-shape (with or without supervised fine-tuning and RLHF).
- Llama-2 supervised fine-tuning plus RLHF slightly mitigates positional bias in the smaller 13B model but minimally affects the 70B model.
- In the open-domain QA case study (NaturalQuestions-Open, Contriever retriever fine-tuned on MS-MARCO), reader performance saturates long before retriever recall.
- Using more than 20 retrieved documents improves reader performance only marginally (~1.5% for GPT-3.5-Turbo, ~1% for Claude-1.3) while significantly increasing input length, latency and cost.
- The authors suggest effective reranking (pushing relevant information toward the start) or ranked list truncation (retrieving fewer documents when appropriate) as promising directions.
- The U-shape resembles the human serial-position effect (best recall of first and last list items), which is surprising because self-attention is technically equally capable of retrieving any token.

---

## Effect of instruction fine-tuning (MPT-30B vs MPT-30B-Instruct)
Figure 10: multi-document QA performance of MPT-30B-Instruct compared with its base model MPT-30B (before instruction fine-tuning). "Both models have a U-shaped performance curve, where performance is much higher when relevant information occurs at the start or end of the input context, indicating that the instruction fine-tuning process itself is not necessarily responsible for these performance trends."

| Observation | Detail |
|---|---|
| Curve shape | U-shaped for both MPT-30B and MPT-30B-Instruct |
| Absolute performance | MPT-30B-Instruct uniformly higher |
| Worst-case disparity | nearly 10% (base) → around 4% (instruct) |

Prior work found non-instruction-tuned models biased toward recent tokens (the end of the context; Khandelwal et al., 2018; Press et al., 2021), observed in next-word prediction on contiguous text, where models minimally benefit from long-range information (Sun et al., 2021). In contrast, "our results show that language models are capable of using longer-range information (i.e., the beginning of the input context) when prompted with instruction-formatted data." Hypothesis: non-instruction fine-tuned models learn to use long contexts from similarly formatted data in Internet text seen during pre-training, e.g. StackOverflow questions.

## Llama-2 with and without SFT and RLHF
| Model size | Shape of curve | Effect of SFT + RLHF |
|---|---|---|
| 7B | solely recency biased | not stated in this chunk |
| 13B | U-shaped | slightly mitigates positional bias |
| 70B | U-shaped | minimally affects trends |

The U-shaped curve "only appears in sufficiently large language models (with or without additional fine-tuning)." (Appendix E.)

## 5. Is more context always better? Open-domain QA case study
- Framing: longer input contexts are a trade-off. More information may help the task, but it also increases the content the model must reason over, potentially decreasing accuracy. Whether 16K tokens of context is beneficial is task-specific.
- Setup: standard retriever-reader. Contriever (fine-tuned on MS-MARCO) returns the k Wikipedia documents with the highest relevance score for a NaturalQuestions-Open query; the documents are simply included in the prompt.
- Metrics: retriever recall, and reader accuracy (whether any annotated answer appears in the predicted output), as a function of k. A subset of NaturalQuestions-Open is used where the long answer is a paragraph (not a table or list).
- Figure 11 models: claude-1.3, claude-1.3-100k, gpt-3.5-turbo-0613, gpt-3.5-turbo-16k-0613, mpt-30b-instruct, longchat-13b-16k, plus Contriever recall; x-axis k from 5 to 50 retrieved docs.
- Result: "Model performance saturates long before retriever recall, indicating that the models have difficulty making use of the extra retrieved documents."
- Using more than 20 documents: ~1.5% gain for GPT-3.5-Turbo and ~1% for Claude-1.3, with much longer inputs (latency and cost).
- Implication: combined with models being better at the start or end of the context, reranking and ranked list truncation (Arampatzis et al., 2009) are promising.

## 6. Related work
- **6.1 Long-context language models:** Efforts include Transformer variants with recurrence (Dai et al., 2019), factorized or low-rank attention approximations (Beltagy et al., 2020; Zaheer et al., 2020; Wang et al., 2020; Peng et al., 2021), faster exact attention with an IO-aware CUDA kernel (Dao et al., 2022), and attention-free models such as RWKV, S4 and Hyena. Many efforts use perplexity on a web corpus as a proxy for long-context ability; this work "shows that precise knowledge access on long contexts may be an added challenge."
- **6.2 How do language models use context?** Prior findings: small LSTM LMs use longer-term context increasingly coarsely (Khandelwal et al., 2018); similar in dialogue models (Sankar et al., 2019); attentive LSTMs mainly use recent history (Daniluk et al., 2017); Petroni et al. (2020) combined retrieval context with pretrained LMs; O'Connor and Andreas (2021) found information-destroying operations had marginal effects; Krishna et al. (2022) found long-context generation degenerates; Sun et al. (2021) found longer contexts improve prediction of only a few tokens, consistent with Sharan et al. (2018); Qin et al. (2023) found long-context transformers recency-biased.
- **6.3 The serial-position effect:** The U-shape connects to the psychology serial-position effect (Ebbinghaus, 1913; Murdock Jr, 1962): in free recall, humans best remember the first and last list elements. Seeing it in LMs is "perhaps surprising, since the self-attention mechanisms underlying Transformer language models is technically equally capable of retrieving any token from their contexts."

## 7. Conclusion
Performance "degrades significantly when changing the position of relevant information," and is often lowest when information is in the middle of long contexts. The authors preliminarily studied (i) model architecture, (ii) query-aware contextualization, and (iii) instruction fine-tuning, plus an open-domain QA case study finding reader performance saturates far before retriever recall. They offer new evaluation protocols for future long-context models.

Acknowledgments and the start of the reference list (Arampatzis through Petroni) follow; they are bibliographic only.

**Covers:** end of Section 4.3 (instruction fine-tuning, Figures 10), Section 5 (open-domain QA, Figure 11), Section 6 (related work), Section 7 (conclusion), acknowledgments and start of references.
