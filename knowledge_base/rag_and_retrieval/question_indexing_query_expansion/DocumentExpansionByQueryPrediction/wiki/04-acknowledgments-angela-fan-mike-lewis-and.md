> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendices: Transformer Training Details and Decoding Schemes (with References and Acknowledgments)
**In one sentence:** This chunk details the Appendix A transformer training configuration and the Appendix B comparison of query-decoding schemes with a peak at 10 appended queries, plus the bibliography and acknowledgments.
## Key points
- The query-prediction transformer is identical to the base model in Vaswani et al. (2017): 6 encoder and 6 decoder layers, 512 hidden units per layer, 8 attention heads, and 2048 hidden units in the feed-forward layers.
- Training uses batch size 4096 tokens for a maximum of 30 epochs, Adam (Kingma and Ba, 2014) with learning rate 10−3, β1 = 0.9, β2 = 0.998, L2 weight decay 0.01, warmup over the first 8,000 steps plus linear decay, and dropout probability 0.1 in all layers.
- Implementation uses the OpenNMT framework (Klein et al., 2017), runs on four V100 GPUs, and stops training when the train–development BLEU-score difference exceeds four points to avoid overfitting.
- Appendix B compares beam search versus top-k random sampling across beam sizes (number of generated hypotheses / queries appended: 1, 5, 10, 20), finding top-k random sampling "slightly better than beam search across all beam sizes."
- Retrieval effectiveness (MRR@10 on the MS MARCO development set, Figure 2, y-axis roughly 20.5–22) peaks when 10 predicted queries are appended to each document.
- The authors conjecture the peak occurs because "too few queries yield insufficient diversity (fewer semantic matches) while too many queries introduce noise and reduce the contributions of the original text to the document representation."
- KC was supported by NVIDIA and CIFAR and partly by Samsung Advanced Institute of Technology and Samsung Electronics, while JL was supported by NSERC of Canada.
---
## References
**Covers:** References list

The chunk is primarily a bibliography; entries present in the chunk include:

| Cited work | Venue / identifier as printed |
|---|---|
| Abdul-Jaleel et al. 2004, UMass at TREC 2004: Novelty and HARD | Proceedings of TREC 2004, Gaithersburg, Maryland |
| Bajaj et al. 2016, MS MARCO | arXiv:1611.09268 (2016) |
| Berger and Lafferty 1999, Information Retrieval as Statistical Translation | SIGIR 1999, 222–229 |
| Billerbeck and Zobel 2005, Document Expansion versus Query Expansion | 10th Australasian Document Computing Symposium, 34–41 |
| Deerwester et al. 1990, Indexing by Latent Semantic Analysis | JASIS 41, 6 (1990), 391–407 |
| Devlin et al. 2018, BERT | arXiv:1810.04805 (2018) |
| Dietz et al. 2017, TREC CAR Overview | TREC 2017 |
| Fan, Lewis, and Dauphin 2018, Hierarchical Neural Story Generation | arXiv:1805.04833 (2018) |
| Kingma and Ba 2014, Adam | arXiv:1412.6980 (2014) |
| Klein et al. 2017, OpenNMT | Proc. ACL, https://doi.org/10.18653/v1/P17-4012 |
| MacAvaney et al. 2017, Contextualized PACRR | Proceedings of TREC |
| Mitra and Craswell 2019a, Introduction to Neural IR | FnTIR 13, 1 (2019), 1–126 |
| Mitra and Craswell 2019b, Updated Duet Model | arXiv:1903.07666 (2019) |
| Nogueira and Cho 2019, Passage Re-ranking with BERT | arXiv:1901.04085 (2019) |
| Onal et al. 2018, Neural IR: End of the Early Years | Information Retrieval 21, 2-3 (June 2018), 111–182 |
| Pickens et al. 2010, Reverted Indexing | CIKM 2010, 1049–1058 |
| Robertson et al. 1994, Okapi at TREC-3 | TREC-3, Gaithersburg, Maryland, 109–126 |
| Rocchio 1971, Relevance Feedback in Information Retrieval | SMART Retrieval System, Prentice-Hall, 313–323 |
| Sennrich et al. 2015, NMT of Rare Words with Subword Units | arXiv:1508.07909 (2015) |
| Singhal and Pereira 1999, Document Expansion for Speech Retrieval | SIGIR 1999, 34–41 |
| Tao et al. 2006, Language Model IR with Document Expansion | HLT-NAACL main conference, 407–414 |
| Vaswani et al. 2017, Attention Is All You Need | NeurIPS, 5998–6008 |
| Voorhees 1994, Query Expansion Using Lexical-Semantic Relations | SIGIR 1994, 61–69 |
| Xu and Croft 2000, Improving IR with Local Context Analysis | ACM TOIS 18, 1 (2000), 79–112 |
| Yang et al. 2017, Anserini with Lucene | SIGIR 2017, 1253–1256 |
| Yang et al. 2018, Anserini Reproducible Baselines | JDIQ 10, 4 (2018), Article 16 |

## Appendix A — Architecture and Training Details
**Covers:** Appendix A

- Architecture "identical to the base model described in Vaswani et al. (2017), which has 6 layers for both encoder and decoder, 512 hidden units in each layer, 8 attention heads and 2048 hidden units in the feed-forward layers."
- "We train with a batch size of 4096 tokens for a maximum of 30 epochs."
- "We use Adam (Kingma and Ba, 2014) with a learning rate of 10−3, β1 = 0.9, β2 = 0.998, L2 weight decay of 0.01, learning rate warmup over the first 8,000 steps, and linear decay of the learning rate."
- "We use a dropout probability of 0.1 in all layers."
- "Our implementation uses the OpenNMT framework (Klein et al., 2017); training takes place on four V100 GPUs."
- "To avoid overfitting, we monitor the BLEU scores of the training and development sets and stop training when their difference is larger than four points."

## Appendix B and Figure 2 — Evaluating Various Decoding Schemes
**Covers:** Appendix B and Figure 2

- "Here we investigate how different decoding schemes used to produce queries affect the retrieval effectiveness."
- "We experiment with two decoding methods: beam search and top-k random sampling with different beam sizes (number of generated hypotheses)."
- Figure 2 caption (verbatim): "Retrieval effectiveness on the development set of MS MARCO when using different decoding methods to produce queries. On the x-axis, we vary the number of predicted queries that are appended to the original documents."
- Axes as printed: x-axis "# of queries produced (beam size)" at 1, 5, 10, 20; y-axis "MRR@10" at 20.5, 21, 21.5, 22; two series "Beam Search" and "Top-k Random Sampling".
- Result: "Top-k random sampling is slightly better than beam search across all beam sizes, and we observed a peak in the retrieval effectiveness when 10 queries are appended to the document."
- Conjecture (verbatim): "this peak occurs because too few queries yield insufficient diversity (fewer semantic matches) while too many queries introduce noise and reduce the contributions of the original text to the document representation."

## Acknowledgments
**Covers:** Acknowledgments paragraph

- "KC thanks support by NVIDIA and CIFAR and was partly supported by Samsung Advanced Institute of Technology (Next Generation Deep Learning: from pattern recognition to AI) and Samsung Electronics (Improving Deep Learning using Latent Structure)."
- "JL thanks support by the Natural Sciences and Engineering Research Council (NSERC) of Canada."

**Covers:** Conclusion, acknowledgments, references and decoding-scheme appendices (chunk 04, pp. 5–7 including Figure 2 and Appendices A–B).
