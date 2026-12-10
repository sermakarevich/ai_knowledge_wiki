> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References (middle section) and Figure 12

**In one sentence:** This chunk contains no conclusion or argument, only the middle of the reference list (Lee et al. 2019 through Wang et al. 2020) plus a plot, Figure 12, showing how six models score by answer position on the 20-document, unambiguous-question subset.

## Key points
- The chunk is mostly bibliography; the plan labelled it "Conclusion, limitations", but the text holds neither. It is the middle of the reference list, with a figure that landed in the middle of it.
- Figure 12 is titled "Language model performance on a unambiguous subset of questions." The setting is 20 total retrieved documents (~4K tokens, unambiguous questions).
- Figure 12 plots accuracy (y-axis, ticks 60, 65, 70, 75) against "Position of Document with the Answer" (x-axis: 1st, 5th, 10th, 15th, 20th).
- Six models are in the legend: claude-1.3, claude-1.3-100k, gpt-3.5-turbo-0613, gpt-3.5-turbo-16k-0613, mpt-30b-instruct, longchat-13b-16k.
- The chunk gives no data values for the curves, only the axes and legend, so no per-model numbers can be stated here.
- Section "B Random Distractors in Multi-Document QA" begins at the end of the chunk, with no body text yet.
- The references cluster around long-context modelling, retrieval-augmented LMs, and tool use: Press et al. on ALiBi and Shortformer, Sun et al. 2021 "Do long-range language models actually use long-range context?", Ram et al. 2023 on in-context retrieval-augmented LMs, and Schick et al. on Toolformer.

---

## Figure 12
- Caption: "Figure 12: Language model performance on a unambiguous subset of questions."
- Header: "20 Total Retrieved Documents (~4K tokens, unambiguous questions)".
- Axes: Accuracy (60–75) vs. position of the document with the answer (1st, 5th, 10th, 15th, 20th).

| Legend model |
|---|
| claude-1.3 |
| claude-1.3-100k |
| gpt-3.5-turbo-0613 |
| gpt-3.5-turbo-16k-0613 |
| mpt-30b-instruct |
| longchat-13b-16k |

## References in this chunk (as printed)
- Kenton Lee, Ming-Wei Chang, and Kristina Toutanova. 2019. Latent retrieval for weakly supervised open domain question answering. ACL.
- Mina Lee, Percy Liang, and Qian Yang. 2022. CoAuthor: Designing a human-AI collaborative writing dataset for exploring language model capabilities. CHI.
- Dacheng Li et al. 2023. How long can open-source LLMs truly promise on context length?
- Alex Mallen et al. 2023. When not to trust language models: Investigating effectiveness of parametric and non-parametric memories. ACL.
- Sewon Min et al. 2020. AmbigQA: Answering ambiguous open-domain questions. EMNLP.
- Ori Ram et al. 2023. In-context retrieval-augmented language models. ArXiv:2302.00083.
- Ohad Rubin and Jonathan Berant. 2023. Long-range language modeling with self-retrieval. ArXiv:2306.13421.
- Chinnadhurai Sankar et al. 2019. Do neural dialog systems use the conversation history effectively? An empirical study. ACL.
- Timo Schick et al. 2023. Toolformer: Language models can teach themselves to use tools.
- Uri Shaham et al. 2023. ZeroSCROLLS: A zero-shot benchmark for long text understanding. ArXiv:2305.14196.
- Vatsal Sharan et al. 2018. Prediction with a short memory. STOC.
- Weijia Shi et al. 2023. REPLUG: Retrieval-augmented black-box language models. ArXiv:2301.12652.
- Kurt Shuster et al. 2022. BlenderBot 3: a deployed conversational agent that continually learns to responsibly engage. ArXiv:2208.03188.
- Simeng Sun et al. 2021. Do long-range language models actually use long-range context? EMNLP.
- Yi Tay et al. 2023. UL2: Unifying language learning paradigms. ArXiv:2205.05131.
- Romal Thoppilan et al. 2022. LaMDA: Language models for dialog applications. ArXiv:2201.08239.
- Hugo Touvron et al. 2023a. LLaMA: Open and efficient foundation language models. ArXiv:2302.13971.
- Hugo Touvron et al. 2023b. Llama 2: Open foundation and fine-tuned chat models. ArXiv:2307.09288.
- Ashish Vaswani et al. 2017. Attention is all you need. NeurIPS.
- Sinong Wang et al. 2020. Linformer: Self-attention with linear complexity. ArXiv:2006.04768.
- Michael Poli et al. 2023. Hyena hierarchy: Towards larger convolutional language models. ICML.
- Ofir Press, Noah A. Smith, and Mike Lewis. 2021. Shortformer: Better language modeling using shorter inputs. ACL.
- Ofir Press, Noah A. Smith, and Mike Lewis. 2022. Train short, test long: Attention with linear biases enables input length extrapolation. ICLR.
- Guanghui Qin, Yukun Feng, and Benjamin Van Durme. 2023. The NLP task effectiveness of long-range transformers. EACL.
- Colin Raffel et al. 2020. Exploring the limits of transfer learning with a unified text-to-text Transformer. JMLR 21(140):1–67.

**Covers:** end of the first reference column through "B Random Distractors in Multi-Document QA" heading (references Lee et al. 2019 to Wang et al. 2020, plus Figure 12).
