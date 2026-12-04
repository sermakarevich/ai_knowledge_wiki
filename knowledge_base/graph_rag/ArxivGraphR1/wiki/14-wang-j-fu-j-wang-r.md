[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References batch 3 — Wang, Fu, Wang et al., plus Appendix A prompts start
**In one sentence:** This chunk lists the Wang-through-Zhuang reference entries (Pike-RAG, CausalRAG, Medical Graph RAG, surveys, GraphRAG-Bench, NodeRAG, Qwen3, GraphSearch, HotpotQA, hallucination survey, E2GraphRAG, LlamaFactory, LinearRAG) and opens Appendix A with the knowledge-hypergraph construction and agentic reasoning prompts.
## Key points
- Wang, J. et al. (2025a) is cited as Pike-RAG: specialized knowledge and rationale augmented generation, arXiv 2501.11551.
- Wang, N. et al. (2025b) is cited as CausalRAG integrating causal graphs into RAG, published in Findings of ACL 2025, pp. 22680–22693, with doi 10.18653/v1/2025.findings-acl.1165.
- Wu, J. et al. (2025) is cited as Medical Graph RAG for evidence-based medical LLM via graph RAG, in ACL 2025 Volume 1 Long Papers, pp. 28443–28467, doi 10.18653/v1/2025.acl-long.1381.
- Xiao, Y. et al. (2025) GraphRAG-Bench, Xu, T. et al. (2025) NodeRAG with heterogeneous nodes, Zhao, Y. et al. (2025b) E2GraphRAG, and Zhuang, L. et al. (2025) LinearRAG are cited as graph-RAG efficiency/benchmark works with arXiv IDs 2506.02404, 2504.11544, 2505.24226, and 2510.10114.
- Appendix A.1 states Graph-R1 reuses the same n-ary relation-extraction prompt as HyperGraphRAG (Luo et al., 2025a) but streamlines construction by skipping confidence-score calculations and adopting a simpler semantic-retrieval method to reduce cost while maintaining equivalent representation.
- The A.1 extraction prompt instructs splitting text into knowledge segments formatted as ("hyper-relation"{tuple_delimiter}<knowledge_segment>) and entities formatted as ("entity"{tuple_delimiter}<entity_name>{tuple_delimiter}<entity_type>{tuple_delimiter}<entity_description>), delimited by **{record_delimiter}** and closed with {completion_delimiter}.
- The A.2 agentic reasoning prompt requires reasoning inside <think>...</think>, optional repeated queries via <query>...</query>, and the final answer inside <answer>...</answer>, per the quoted user instruction to query the knowledge base as many times as wanted.
---
## References — Wang through Zhuang entries
**Covers:** References batch 3 (Wang, Fu, Wang et al.)

| Citation in chunk | Work and venue / identifier |
|---|---|
| Wang, J., Fu, J., Wang, R., Song, L., and Bian, J. 2025a | Pike-RAG: specialized knowledge and rationale augmented generation, https://arxiv.org/abs/2501.11551 |
| Wang, N., Han, X., Singh, J., Ma, J., and Chaudhary, V. 2025b | CausalRAG: Integrating causal graphs into retrieval-augmented generation, Findings of ACL 2025, pp. 22680–22693, ISBN 979-8-89176-256-5 |
| Wu, J., Zhu, J., Qi, Y., Chen, J., Xu, M., et al. | Medical graph RAG: Evidence-based medical LLM via graph RAG, Proc. 63rd ACL (Vol. 1: Long Papers), pp. 28443–28467, July 2025 |
| Wu, X. | A comprehensive survey on learning from rewards for LLMs, Findings of EMNLP 2025, pp. 17847–17875 |
| Xiao, Y., Dong, J., Zhou, C., et al. 2025 | Graphrag-bench: Challenging domain-specific reasoning for evaluating graph RAG, https://arxiv.org/abs/2506.02404 |
| Xu, D., Chen, W., Peng, W., et al. | Large language models for generative information extraction: a survey, Front. Comput. Sci., 18(6), Nov. 2024 |
| Xu, T., Zheng, H., Li, C., et al. 2025 | Noderag: Structuring graph-based rag with heterogeneous nodes, https://arxiv.org/abs/2504.11544 |
| Yang, A., Li, A., Yang, B., et al. 2025a | Qwen3 technical report, https://arxiv.org/abs/2505.09388 |
| Yang, C., Wu, X., Lin, X., et al. 2025b | Graphsearch: An agentic deep searching workflow for graph RAG, https://arxiv.org/abs/2509.22009 |
| Yang, Z., Qi, P., Zhang, S., et al. 2018 | HotpotQA: A dataset for diverse, explainable multi-hop question answering, EMNLP 2018, pp. 2369–2380 |
| Zhang, Y., Li, Y., Cui, L., et al. 2025 | Siren's song in the ai ocean: A survey on hallucination in LLMs, Computational Linguistics, 51(4):1373–1418 |
| Zhao, W. X., Zhou, K., Li, J., et al. 2025a | A survey of large language models, https://arxiv.org/abs/2303.18223 |
| Zhao, Y., Zhu, J., Guo, Y., He, K., and Li, X. 2025b | E2graphrag: Streamlining graph-based rag for high efficiency and effectiveness, https://arxiv.org/abs/2505.24226 |
| Zheng, Y., Zhang, R., Zhang, J., Ye, Y., and Luo, Z. 2024 | LlamaFactory: Unified efficient fine-tuning of 100+ language models, ACL 2024 Vol. 3 System Demonstrations, pp. 400–410 |
| Zhuang, L., Chen, S., Xiao, Y., et al. 2025 | Linearrag: Linear graph retrieval augmented generation on large-scale corpora, https://arxiv.org/abs/2510.10114 |

## Appendix A — Prompts Used in Graph-R1 (start)
**Covers:** Appendix A.1–A.2, Figures 8–9, Equation 4 and Table 1 references

> "As shown in Figure 8, we use the same n-ary relation-extraction prompt as HyperGraphRAG (Luo et al., 2025a). Moreover, we streamline knowledge-hypergraph construction by skipping confidence-score calculations and adopting a simpler semantic-retrieval method, reducing construction costs while maintaining equivalent knowledge-representation."

> "Figure 8. Prompt for n-ary relation extraction πext in Equation 4."

Verbatim A.1 goal and format lines:
> "-Goal-"
> "Given a text document that is potentially relevant to this activity and a list of entity types, identify all entities of those types from the text and all relationships among the identified entities."
> "Use {language} as output language."
> "Format each knowledge segment as ("hyper-relation"{tuple_delimiter}<knowledge_segment>)"
> "Format each entity as ("entity"{tuple_delimiter}<entity_name>{tuple_delimiter}<entity_type>{tuple_delimiter}<entity_description>)"
> "Return output in {language} as a single list of all the entities and relationships identified in steps 1 and 2. Use **{record_delimiter}** as the list delimiter."
> "When finished, output {completion_delimiter}"

> "The initial knowledge-reasoning prompt has been shown in Table 1. Through several rounds of interaction with the environment, the Graph-R1 agent keeps adding information, readying the prompt for the next exchange. As shown in Figure 9, we present a case of the final prompt produced by the full agentic knowledge-reasoning process."

Verbatim A.2 user instruction:
> "Answer the given question. You can query from knowledge base provided to you to answer the question. You can query knowledge as many times as you want."
> "You must first conduct reasoning inside <think>...</think>. If you need to query knowledge, you can set a query statement between <query>...</query> to query from knowledge base after <think>...</think>."
> "When you have the final answer, you can output the answer inside <answer>...</answer>."
