[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References A–M: Llama 3, Memory, Editing, and Graph-Enhanced RAG
**In one sentence:** This bibliography slice (A–M) lists the cited works on Llama 3, sparse coding, interactive reading, knowledge/model editing, GraphRAG/LightRAG, HippoRAG, and dense retrieval that the survey builds on.
## Key points
- AI@Meta (2024) Llama 3 model card is cited via `https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md`.
- Beyeler et al. (2019) on neural correlates of sparse coding and dimensionality reduction appeared in PLoS Comput Biol 15(6):e1006908 with doi `10.1371/journal.pcbi.1006908`.
- Chen et al. (2023) "Walking down the memory maze: Beyond context limit through interactive reading" is cited as arXiv `2310.05029`.
- Cohen et al. (2024) on ripple effects of knowledge editing appeared in TACL 12:283–298 with doi `10.1162/tacl_a_00644`.
- Edge et al. (2024) "From local to global: A graph rag approach to query-focused summarization" is cited as arXiv `2404.16130`.
- Gu et al. (2024) on model editing harming general abilities appeared in EMNLP 2024, pp. 16801–16819, doi `10.18653/v1/2024.emnlp-main.934`.
- Guo et al. (2024) "LightRAG: Simple and fast retrieval-augmented generation" is cited as arXiv `2410.05779`.
- Gutiérrez et al. (2024) "Hipporag: Neurobiologically inspired long-term memory for large language models" appeared at NeurIPS 2024 (38th Annual Conference on Neural Information Processing Systems).
---
## Llama 3 model card
**Covers:** chunk p. 10, AI@Meta entry

| Field | Value (verbatim) |
|---|---|
| Citation head | `AI@Meta. Llama 3 model card. 2024. URL` |
| URL | `https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md` |

## Sparse coding and memory maze
**Covers:** chunk p. 10, Beyeler and Chen entries

- Beyeler, M., Rounds, E. L., Carlson, K. D., Dutt, N., and Krichmar, J. L. "Neural correlates of sparse coding and dimensionality reduction." PLoS Comput Biol, 15(6):e1006908, 2019. doi: `10.1371/journal.pcbi.1006908`.
- Chen, H., Pasunuru, R., Weston, J., and Celikyilmaz, A. "Walking down the memory maze: Beyond context limit through interactive reading, 2023." URL `https://arxiv.org/abs/2310.05029`.

## Knowledge editing and model-editing effects
**Covers:** chunk p. 10, Cohen, Hoelscher-Obermaier, and Gu entries

- Cohen, R., Biran, E., Yoran, O., Globerson, A., and Geva, M. "Evaluating the ripple effects of knowledge editing in language models." Transactions of the Association for Computational Linguistics, 12:283–298, 2024. doi: `10.1162/tacl_a_00644`. URL `https://aclanthology.org/2024.tacl-1.16/`.
- Hoelscher-Obermaier, J., Persson, J., Kran, E., Konstas, I., and Barez, F. "Detecting edit failures in large language models: An improved specificity benchmark." In Findings of ACL 2023, pp. 11548–11559, Toronto, Canada, July 2023. doi: `10.18653/v1/2023.findings-acl.733`. URL `https://aclanthology.org/2023.findings-acl.733/`.
- Gu, J.-C., Xu, H.-X., Ma, J.-Y., Lu, P., Ling, Z.-H., Chang, K.-W., and Peng, N. "Model editing harms general abilities of large language models: Regularization to the rescue." In Proceedings of EMNLP 2024, pp. 16801–16819, Miami, Florida, USA, November 2024. doi: `10.18653/v1/2024.emnlp-main.934`. URL `https://aclanthology.org/2024.emnlp-main.934/`.

## Graph-enhanced RAG and HippoRAG
**Covers:** chunk p. 10, Edge, Guo, and Gutiérrez entries

| Work | Venue / identifier (verbatim) |
|---|---|
| Edge et al. "From local to global: A graph rag approach to query-focused summarization, 2024" | URL `https://arxiv.org/abs/2404.16130` |
| Guo et al. "LightRAG: Simple and fast retrieval-augmented generation, 2024" | URL `https://arxiv.org/abs/2410.05779` |
| Gutiérrez et al. "Hipporag: Neurobiologically inspired long-term memory for large language models" | "In The Thirty-eighth Annual Conference on Neural Information Processing Systems, 2024. URL https://openreview.net/forum?id=hkujvAPVsg" |

## Continual adaptation, retrieval, and evaluation
**Covers:** chunk p. 10, Huang, Izacard, Jin, Khattab, and Kim entries

- Huang, J., Cui, L., Wang, A., Yang, C., Liao, X., Song, L., Yao, J., and Su, J. "Mitigating catastrophic forgetting in large language models with self-synthesized rehearsal." In Proc. 62nd Annual Meeting of ACL (Volume 1: Long Papers), pp. 1416–1428, Bangkok, Thailand, August 2024. doi: `10.18653/v1/2024.acl-long.77`. URL `https://aclanthology.org/2024.acl-long.77/`.
- Izacard, G., Caron, M., Hosseini, L., Riedel, S., Bojanowski, P., Joulin, A., and Grave, E. "Unsupervised dense information retrieval with contrastive learning." Trans. Mach. Learn. Res., 2022, 2022. URL `https://openreview.net/forum?id=jKN1pXi7b0`.
- Jin, X., Zhang, D., Zhu, H., Xiao, W., Li, S.-W., Wei, X., Arnold, A., and Ren, X. "Lifelong pretraining: Continually adapting language models to emerging corpora." In Proc. 2022 NAACL-HLT, pp. 4764–4780, Seattle, United States, July 2022. doi: `10.18653/v1/2022.naacl-main.351`. URL `https://aclanthology.org/2022.naacl-main.351/`.
- Khattab, O., Singhvi, A., Maheshwari, P., Zhang, Z., Santhanam, K., Vardhamanan, S., Haq, S., Sharma, A., Joshi, T. T., Moazam, H., Miller, H., Zaharia, M., and Potts, C. "DSPy: Compiling declarative language model calls into self-improving pipelines. 2024."
- Kim, Y., Yoon, J., Ye, S., Bae, S., Ho, N., Hwang, S. J., and Yun, S.-Y. "Carpe diem: On the evaluation of world knowledge in lifelong language models." In Duh, K., Gomez, (eds.), proceedings entry truncated in chunk.

**Covers:** Bibliography slice A–M: Llama, embedding models, RAPTOR/GraphRAG/LightRAG citations (plan.md row 8; chunk pp. 10–11, references only, no methods/results claims).
