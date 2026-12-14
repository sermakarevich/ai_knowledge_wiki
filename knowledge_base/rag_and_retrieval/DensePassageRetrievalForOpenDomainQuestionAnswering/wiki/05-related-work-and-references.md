> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Related Work and References
**In one sentence:** Appendices show DPR trained with distant supervision loses only ~1 point, dot-product with NLL softmax is the best similarity/loss choice, DPR and BM25 fail in qualitatively different ways, and joint retriever-reader training updates only the question encoder while using 1,600 passages per question for the retriever loss.
## Key points
- Distant supervision (top BM25 passage containing the answer as positive, using question+answer as query) degrades Natural Questions dev retrieval only slightly: Top-1 44.9% to 43.9%, Top-5 66.8% to 65.3%, Top-20 78.1% to 77.1%, Top-100 85.0% to 84.4%.
- Final DPR on Natural Questions uses passages best matching the gold context as positives; distant-supervision positives are for QA datasets with only question-answer pairs.
- Similarity/loss ablation (same hyperparameters tuned for DP+NLL baseline): DP+NLL is best at 44.9 / 66.8 / 78.1 / 85.0 (Top-1/5/20/100); DP+Triplet (margin 1) gives 41.6 / 65.0 / 77.2 / 84.5; L2+NLL gives 43.5 / 64.7 / 76.1 / 83.1; L2+Triplet gives 42.2 / 66.0 / 78.1 / 84.9.
- L2 scores are negated before softmax and question-to-positive / question-to-negative similarity signs are changed when applying triplet loss on dot-product scores.
- Qualitatively, BM25 is sensitive to highly selective keywords/phrases but misses lexical variation and semantic relations, while DPR captures semantics (e.g., "body of water" matched to "sea" and "channel" with no lexical overlap) but can miss rare salient phrases such as "Thoros of Myr".
- Joint training fixes the passage encoder and backpropagates the combined retriever+reader loss only into the question encoder, allowing use of an HNSW-based FAISS index without reindexing passages during updates.
- Joint-training setup retrieves top 100 passages per question in a batch of 16 with in-batch sharing (all retrieved vectors participate in every question's loss, effectively 1,600 passages per question for retriever loss), while the reader still uses 24 passages per question.
---
## A. Distant supervision
**Covers:** Appendix A, Distant Supervision

When training the final DPR model on Natural Questions, the positive passages are those in the collection that best match the gold context. Because some QA datasets contain only question-answer pairs, the chunk tests using passages that contain the answers as positives (the distant-supervision setting):

> "Using the question and answer together as the query, we run Lucene-BM25 and pick the top passage that contains the answer as the positive passage."

Result on the Natural Questions development set:

| Training positives | Top-1 | Top-5 | Top-20 | Top-100 |
|---|---|---|---|---|
| Gold | 44.9 | 66.8 | 78.1 | 85.0 |
| Dist. Sup. | 43.9 | 65.3 | 77.1 | 84.4 |

Table 5 in the chunk: "Retrieval accuracy on the development set of Natural Questions, trained on passages that match the gold context (Gold) or the top BM25 passage that contains the answer (Dist. Sup.)."

## B. Alternative similarity functions and triplet loss
**Covers:** Appendix B, Alternative Similarity Functions & Triplet Loss

In addition to dot product (DP) and negative log-likelihood based on softmax (NLL), the chunk experiments with Euclidean distance (L2) and triplet loss:

> "We negate L2 similarity scores before applying softmax and change signs of question-to-positive and question-to-negative similarities when applying the triplet loss on dot product scores."

The margin value of the triplet loss is set to 1. All additional experiments use the same hyperparameters tuned for the baseline (DP, NLL).

| Sim | Loss | Top-1 | Top-5 | Top-20 | Top-100 |
|---|---|---|---|---|---|
| DP | NLL | 44.9 | 66.8 | 78.1 | 85.0 |
| DP | Triplet | 41.6 | 65.0 | 77.2 | 84.5 |
| L2 | NLL | 43.5 | 64.7 | 76.1 | 83.1 |
| L2 | Triplet | 42.2 | 66.0 | 78.1 | 84.9 |

Table 6 in the chunk: "Retrieval Top-k accuracy on the development set of Natural Questions using different similarity and loss functions."

Hyperparameter note preserved verbatim:

> "Note that the retrieval accuracy for our "baseline" settings reported in Table 5 (Gold) and Table 6 (DP, NLL) is slightly better than those reported in Table 3. This is due to a better hyper-parameter setting used in these analysis experiments, which is documented in our code release."

## C. Qualitative analysis (partial in this chunk)
**Covers:** Appendix C, Qualitative Analysis (first half; continued in retrieved-passage-examples page)

General claim:

> "Although DPR performs better than BM25 in general, the retrieved passages of these two retrievers actually differ qualitatively. Methods like BM25 are sensitive to highly selective keywords and phrases, but cannot capture lexical variations or semantic relationships well. In contrast, DPR excels at semantic representation, but might lack sufficient capacity to represent salient phrases which appear rarely."

Two examples are introduced (full passage texts belong to the next chunk's page):

- "What is the body of water between England and Ireland?": BM25's top passage is irrelevant despite multiple occurrences of keywords such as _England_ and _Ireland_; DPR returns the correct answer, "presumably by matching _"body of water"_ with semantic neighbors such as _sea_ and _channel_, even though no lexical overlap exists."
- "Who plays Thoros of Myr in Game of Thrones?": BM25 does better; the salient phrase _"Thoros of Myr"_ is critical, "and DPR is unable to capture it."

## D. Joint training of retriever and reader
**Covers:** Appendix D, Joint Training of Retriever and Reader

Setup:

> "We fix the passage encoder in our joint-training scheme while allowing only the question encoder to receive backpropagation signal from the combined (retriever + reader) loss function."

This allows leveraging "the HNSW-based FAISS index for efficient low-latency retrieving, without reindexing the passages during model updates."

Loss and batching:

- Loss "largely follows ORQA's approach, which uses log probabilities of positive passages selected from the retriever model, and correct spans and passages selected from the reader model."
- Because the passage encoder is fixed, a larger number of retrieved passages can be used for the retriever loss: top 100 passages per question in a mini-batch, with in-batch-negative-style sharing where "all retrieved passages' vectors participate in the loss calculation for _all_ questions in a batch."
- Training batch size is 16, "which effectively gives 1,600 passages per question to calculate retriever loss."
- "The reader still uses 24 passages per question, which are selected" (chunk ends here).

## References present in this chunk
**Covers:** Reference entries contained in the chunk text

The chunk body consists largely of bibliography entries, including the title reference for this page's slug:

- "2019. Latent retrieval for weakly supervised open domain question answering. In _Association for Computational Linguistics (ACL)_, pages 6086-6096." (preceding author lines truncated in the chunk)
- Mike Lewis, Yinhan Liu, Naman Goyal, Marjan Ghazvininejad, Abdelrahman Mohamed, Omer Levy, Veselin Stoyanov, and Luke Zettlemoyer. 2020a. BART: Denoising sequence-to-sequence pretraining for natural language generation, translation, and comprehension. In _ACL_, pages 7871-7880.
- Patrick Lewis, Ethan Perez, Aleksandara Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Kuttler, Mike Lewis, Wen-tau Yih, Tim Rocktaschel, Sebastian Riedel, and Douwe Kiela. 2020b. Retrieval-augmented generation for knowledge-intensive NLP tasks. In _NeurIPS_.
- Yankai Lin, Haozhe Ji, Zhiyuan Liu, and Maosong Sun. 2018. Denoising distantly supervised open-domain question answering. In _ACL_, pages 1736-1745.
- Sewon Min, Danqi Chen, Hannaneh Hajishirzi, and Luke Zettlemoyer. 2019a. A discrete hard EM approach for weakly supervised question answering. In _EMNLP_.
- Sewon Min, Danqi Chen, Luke Zettlemoyer, and Hannaneh Hajishirzi. 2019b. Knowledge guided text retrieval and reading for open domain question answering. _ArXiv_, abs/1911.03868.
- Dan Moldovan et al. 2003. Performance issues and error analysis in an open-domain question answering system. _ACM TOIS_, 21(2):133-154.
- Stephen Mussmann and Stefano Ermon. 2016. Learning and inference via maximum inner product search. In _ICML_, pages 2587-2596.
- Yixin Nie, Songhe Wang, and Mohit Bansal. 2019. Revealing the importance of semantic retrieval for machine reading at scale. In _EMNLP_.
- Rodrigo Nogueira and Kyunghyun Cho. 2019. Passage re-ranking with BERT. _ArXiv_, abs/1901.04085.
- Colin Raffel et al. 2019. Exploring the limits of transfer learning with a unified text-to-text transformer. _ArXiv_, abs/1910.10683.
- Pranav Rajpurkar, Jian Zhang, Konstantin Lopyrev, and Percy Liang. 2016. SQuAD: 100,000+ questions for machine comprehension of text. In _EMNLP_, pages 2383-2392.
- Parikshit Ram and Alexander G Gray. 2012. Maximum inner-product search using cone trees. In _Proc. 18th ACM SIGKDD_, pages 931-939.
- Adam Roberts, Colin Raffel, and Noam Shazeer. 2020. How much knowledge can you pack into the parameters of a language model? _ArXiv_, abs/2002.08910.
- Stephen Robertson and Hugo Zaragoza. 2009. The probabilistic relevance framework: BM25 and beyond. _Foundations and Trends in Information Retrieval_, 3(4):333-389.
- Minjoon Seo et al. 2019. Real-time open-domain question answering with dense-sparse phrase index. In _ACL_.
- Anshumali Shrivastava and Ping Li. 2014. Asymmetric LSH (ALSH) for sublinear time maximum inner product search (MIPS). In _NIPS_, pages 2321-2329.
- Ellen M Voorhees. 1999. The TREC-8 question answering track report. In _TREC_, volume 99, pages 77-82.
- Shuohang Wang et al. 2018. R3: Reinforced ranker-reader for open-domain question answering. In _AAAI_.
- Zhiguo Wang et al. 2019. Multi-passage BERT: A globally normalized bert model for open-domain question answering. In _EMNLP_.
- Tomer Wolfson et al. 2020. Break it down: A question understanding benchmark. _TACL_.
- Lee Xiong et al. 2020a. Approximate nearest neighbor negative contrastive learning for dense text retrieval. _ArXiv_, abs/2007.00808.
- Wenhan Xiong, Hankang Wang, and William Yang Wang. 2020b. Progressively pretrained dense corpus index for open-domain question answering. _ArXiv_, abs/2005.00038.
- Wei Yang et al. 2019a. End-to-end open-domain question answering with bertserini. In _NAACL_, pages 72-77.
- Wei Yang et al. 2019b. Data augmentation for bert fine-tuning in open-domain question answering. _ArXiv_, abs/1904.06652.
- Wen-tau Yih, Kristina Toutanova, John C Platt, and Christopher Meek. 2011. Learning discriminative projections for text similarity measures. In _CoNLL_, pages 247-256.
