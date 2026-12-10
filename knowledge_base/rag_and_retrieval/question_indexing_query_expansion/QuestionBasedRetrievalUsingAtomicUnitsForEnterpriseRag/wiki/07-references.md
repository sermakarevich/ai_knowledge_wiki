> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References, ClapNQ Baselines, and Appendix Analyses
**In one sentence:** This chunk gives the paper's reference tail, ClapNQ HyDE baseline numbers (Table 4), an adapted RAG diagram note (Figure 3), and appendix analyses of HyDE's dependence on parametric factual knowledge plus open-source question-generation and unanswerability results (Tables 4–5, Figures 4–5).
## Key points
- Table 4 reports ClapNQ baselines with nDCG@1/3/5/10 and R@10, e.g. BM25 reaches only 18/30/35/40/67 while E5-base-v2 reaches 41/57/61/64/87.
- Adding HyDE improves both tested embedders on ClapNQ: E5-base-v2 (ours) rises from 36/51/54/58/82 to 42/57/61/63/85 and all-mpnet-base-v2 rises from 37/51/56/61/87 to 39/56/60/63/88.
- Figure 3 is described as an adapted diagram from Gao et al. (2023b) summarizing existing RAG approaches, with the authors' contribution highlighted in red in the advanced RAG panel as modifying documents before indexing via atomization and synthetic question generation.
- Appendix A argues HyDE rewrites the query as a complete hypothetical answer sentence and retrieves with it, so it works on SQuAD (public Wikipedia facts where parametric memory often generates the correct answer) but struggles on BiPaR (fictional stories outside general knowledge).
- Appendix B.1 extends BiPaR question-generation results from ChatGPT over unstructured atoms to open-source Flan-T5 models over structured atoms with all-mpnet-base-v2, finding optimal lines envelope random questions similarly to ChatGPT but with small samples random can beat optimally diverse sets.
- Table 5 reports normalized AUC (x-axis scaled 0–1) for BiPaR retrieval with random vs pruned selection, e.g. chatgpt-3.5 R@1/R@2/R@5 nAUC 0.474/0.574/0.670 random vs 0.444/0.528/0.616 pruned, and flan-t5-small 0.363/0.455/0.562 random vs 0.341/0.421/0.523 pruned.
- Appendix B.2 measures generated-question appropriateness via unanswerability using zero-shot Flan-T5-Large on the SQuAD 2.0 validation split (5,928 answerable, 5,945 unanswerable, 2,067 contexts), prompting yes-if-unanswerable and forming a binary distribution by softmax over yes/no token logits.
---
## References tail
**Covers:** bibliography entries in chunk lines 3–39

| Cited work | Detail as printed |
|---|---|
| Song et al. 2024 | "EuiYul Song, Sangryul Kim, Haeju Lee, Joonkee Kim, and James Thorne. 2024. Re3val: Reinforced and reranked generative retrieval. arXiv preprint arXiv:2401.16979." |
| Sun et al. 2023 | "Weiwei Sun, Lingyong Yan, Xinyu Ma, Shuaiqiang Wang, Pengjie Ren, Zhumin Chen, Dawei Yin, and Zhaochun Ren. 2023. Is chatgpt good at search? investigating large language models as re-ranking agents. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 14918–14937." |
| Thakur et al. 2021 | "Nandan Thakur, Nils Reimers, Andreas Rücklé, Abhishek Srivastava, and Iryna Gurevych. 2021. Beir: A heterogenous benchmark for zero-shot evaluation of information retrieval models. arXiv preprint arXiv:2104.08663." |
| Touvron et al. 2023 | "Hugo Touvron, Louis Martin, Kevin Stone, Peter Albert, Amjad Almahairi, Yasmine Babaei, Nikolay Bashlykov, Soumya Batra, Prajjwal Bhargava, Shruti Bhosale, et al. 2023. Llama 2: Open foundation and fine-tuned chat models. arXiv preprint arXiv:2307.09288." |
| Vaswani et al. 2017 | "Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez, Łukasz Kaiser, and Illia Polosukhin. 2017. Attention is all you need. Advances in neural information processing systems, 30." |
| Wang et al. 2022 | "Liang Wang, Nan Yang, Xiaolong Huang, Binxing Jiao, Linjun Yang, Daxin Jiang, Rangan Majumder, and Furu Wei. 2022. Text embeddings by weakly-supervised contrastive pre-training. arXiv preprint arXiv:2212.03533." |
| Yan et al. 2021 | "Yuanmeng Yan, Rumei Li, Sirui Wang, Fuzheng Zhang, Wei Wu, and Weiran Xu. 2021. Consert: A contrastive framework for self-supervised sentence representation transfer. In Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long Papers), pages 5065–5075." |
| Yu et al. 2023a | "Jifan Yu, Xiaozhi Wang, Shangqing Tu, Shulin Cao, Daniel Zhang-Li, Xin Lv, Hao Peng, Zijun Yao, Xiaohan Zhang, Hanming Li, et al. 2023a. Kola: Carefully benchmarking world knowledge of large language models. arXiv preprint arXiv:2306.09296." |
| Yu et al. 2023b | "Wenhao Yu, Hongming Zhang, Xiaoman Pan, Kaixin Ma, Hongwei Wang, and Dong Yu. 2023b. Chain-of-note: Enhancing robustness in retrieval-augmented language models. arXiv preprint arXiv:2311.09210." |
| Zhang et al. 2022 | "Shunyu Zhang, Yaobo Liang, Ming Gong, Daxin Jiang, and Nan Duan. 2022. Multi-view document representation learning for open-domain dense retrieval. In Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 5990–6000." |
| Zhang et al. 2024 | "Tianjun Zhang, Shishir G Patil, Naman Jain, Sheng Shen, Matei Zaharia, Ion Stoica, and Joseph E Gonzalez. 2024. Raft: Adapting language model to domain specific rag. arXiv preprint arXiv:2403.10131." |
| Zhao et al. 2024 | "Penghao Zhao, Hailin Zhang, Qinhan Yu, Zhengren Wang, Yunteng Geng, Fangcheng Fu, Ling Yang, Wentao Zhang, and Bin Cui. 2024. Retrieval-augmented generation for ai-generated content: A survey. arXiv preprint arXiv:2402.19473." |

## ClapNQ baselines with HyDE (Table 4)
**Covers:** Table 4 and surrounding analysis text

> "Table 4: Baselines for ClapNQ with HyDE."

| Model | nDCG@1 | nDCG@3 | nDCG@5 | nDCG@10 | R@10 |
|---|---|---|---|---|---|
| BM25 | 18 | 30 | 35 | 40 | 67 |
| all-MiniLM-L6-v2 | 29 | 43 | 48 | 53 | 79 |
| BGE-base | 37 | 54 | 59 | 61 | 85 |
| E5-base-v2 | 41 | 57 | 61 | 64 | 87 |
| E5-base-v2 (ours) | 36 | 51 | 54 | 58 | 82 |
| + HyDE | 42 | 57 | 61 | 63 | 85 |
| all-mpnet-base-v2 | 37 | 51 | 56 | 61 | 87 |
| + HyDE | 39 | 56 | 60 | 63 | 88 |

Context quotes:
> "We select CLAPNQ (Rosenthal et al., 2024) as a recently curated RAG dataset where the knowledge store is based on publicly available information (like SQuAD)."
> "The top 5 rows are quoted directly from Rosenthal et al. (2024)."
> "It is clear for both of our implementations that HyDE demonstrates retrieval performance gains on this challenging RAG dataset."

## RAG diagram note (Figure 3)
**Covers:** Figure 3 caption

> "Figure 3: Adapted diagram from Gao et al. (2023b) to summarize existing RAG approaches. We highlight in red our contribution to the advanced RAG panel. Specifically, we modify the documents before they are indexed using atomization and synthetic question generation."

## Appendix A — Drawback of HyDE
**Covers:** Section A text

- Mechanism as stated: "HyDE uses the parametric memory of an LLM to re-write the query as a complete sentence that answers the query. The re-written query is then used to retrieve the relevant chunks."
- Non-sensitivity claim: "The HyDE paper emphasizes that it doesn't matter if the answer is hallucinated as the form of the hypothetical answer can expect to be aligned with the chunk containing the correct answer."
- Diagnosis: "HyDE struggles on BiPaR while working well on SQuAD" because "SQuAD is based on publicly known factual information from Wikipedia while BiPaR is based on fictional stories"; on SQuAD "the hypothesized answer often is simply the correct answer itself, leading to an artificial boost in the retrieval performance," while on BiPaR "the hypothesized answer from HyDE does not help in boosting the retrieval performance."
- CLAPNQ expectation: "CLAPNQ has been exclusively designed for long-form answers. Therefore, we expect HyDE to demonstrate significant performance gains on this dataset as the hypothesized answer is likely to be the correct answer with high overlap with the target chunk due to the length of the answer."

## Appendix B.1 — Open-source question generation systems
**Covers:** Section B.1 text, Figure 4 caption, Table 5

> "Figure 2 is presented using ChatGPT as the question generation system over the unstructured atoms. Here, we extend the results to explore the behaviour of generating questions over structured atoms from the BiPaR dataset using open-source large language models for the question generation systems."
> "We focus on the all-mpnet-base-v2 as the embedding system for retrieval."
> "The Flan-T5 (Chung et al., 2024) model series is selected as open-source models for question generation."
> "It is clear that for the selected open-source models, the optimal lines envelope the randomly selected questions in a manner similar to the closed-source ChatGPT model."
> "However, we do note that with a small sample of questions, the randomly selected set of questions outperforms the optimally diverse set for the Flan-T5 models."

> "Figure 4: Comparing question generation systems using retrieval on BiPaR with all-mpnet-base-v2 embedder and including optimal question selection."

> "Table 5: Comparison of question generation systems applied to contexts from BiPaR using all-mpnet-base-v2."

| System | Retrieval – random R@1 nAUC | R@2 nAUC | R@5 nAUC | Retrieval – pruned R@1 nAUC | R@2 nAUC | R@5 nAUC |
|---|---|---|---|---|---|---|
| chatgpt-3.5 | 0.474 | 0.574 | 0.670 | 0.444 | 0.528 | 0.616 |
| flan-t5-large | 0.414 | 0.500 | 0.610 | 0.382 | 0.461 | 0.561 |
| flan-t5-base | 0.370 | 0.460 | 0.572 | 0.349 | 0.426 | 0.531 |
| flan-t5-small | 0.363 | 0.455 | 0.562 | 0.341 | 0.421 | 0.523 |

Note: "Table 5 provides the summary statistics for the normalized area under each of these curves (nAUC) where the x axis is scaled to be between 0 and 1."

## Appendix B.2 — Unanswerability analysis
**Covers:** Section B.2 text, Figure 5 caption

> "A potential concern of the generated questions from a given question generation system is that we assume the question is appropriate for the atom on which it was generated."
> "SQuAD 2.0 (Rajpurkar et al., 2018) is annotated with answerable and unanswerable questions over reading comprehension contexts. Hence, we use the validation split of this dataset to assess a zero-shot Flan-T5-Large as an unanswerability system."
> "SQuAD 2.0 validation split consists of 5,928 answerable questions and 5,945 unanswerable questions. There are 2,067 context paragraphs in total."
> "The system is prompted to return yes if a question is unanswerable and no if unanswerable."
> "As is common with instruction-tuned models for classification tasks, a binary probability distribution is formed by applying Softmax to the logits associated with the yes and no tokens from the token vocabulary of the model."

> "Figure 5: Answerability rates for optimal (pruned) and random lines for specifically flan-t5-small as the question generation system."
> "Figure 4 subpanels are (a) R@1, (b) R@2, (c) R@5; Figure 5 subpanels are likewise (a) R@1, (b) R@2, (c) R@5 (titles only in chunk)."

**Covers:** chunk 07-euiyul-song-sangryul-kim-haeju-lee.md lines 1–123 (reference tail, Table 4, Figure 3 caption, Appendix A, Appendix B.1–B.2 with Table 5 and Figure 4–5 captions); plan.md slot 7 → 07-references.md
