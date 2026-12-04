[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References Tail and Appendices A–E: Prompts, Pipeline, and Extended Results
**In one sentence:** This chunk contains the bibliography tail from Roth to Zhong plus the appendices roadmap and the openings of Appendices A–E, including the triple-filter prompt, HippoRAG 2 pipeline example description, GPT-4o-mini QA/retrieval results, graph statistics, and a 100-sample error analysis.
## Key points
- The bibliography tail lists works from Roth et al. (continual multimodal pretraining, 2024) through Zhong et al. (MQuAKE, EMNLP 2023), including Sarthi et al. RAPTOR (ICLR 2024), Thakur et al. BEIR (NeurIPS Datasets and Benchmarks 2021), and Trivedi et al. MuSiQue (TACL 10:539–554, 2022).
- The appendices roadmap lists Appendix A: LLM Prompts, Appendix B: HippoRAG 2 Pipeline Example, Appendix C: Detailed Experimental Results, Appendix D: Graph Statistics, Appendix E: Error Analysis, Appendix F: Cost and Efficiency, and Appendix G: Implementation Details and Hyperparameters.
- Appendix C reports that with GPT-4o-mini for indexing and QA reading, HippoRAG 2 leads on MuSiQue and 2Wiki benchmarks and shows superior performance on NarrativeQA and LV-Eval tasks, with LV-Eval noted as having reduced knowledge leakage.
- Appendix C states that HippoRAG 2 exhibits comparable or enhanced F1 scores versus the strong NV-Embed-v2 retriever, particularly excelling on LV-Eval, and that recall@2 improvement trends in Table 9 match those for recall@5.
- Appendix E analyzes 100 samples with recall@5 less than 1.0, finding 26% 2-hop, 41% 3-hop, and 33% 4-hop questions, with triple filtering and graph search identified as the two main error sources.
- Recognition-memory failures quantified in Appendix E are 7% with no supporting-document phrase matched before triple filtering, 26% with no match after filtering, 8% showing a decreased match proportion after filtering, and 18% left with zero triples after filtering.
- The triple-filter prompt instructs selection of up to 4 relevant facts in JSON format `{"fact": [["s1", "p1", "o1"], ...]}` or `{"fact": []}` when none are relevant, using only candidate-list facts without generating new ones.
---
## Bibliography tail: Roth to Zhong
**Covers:** References from truncated SIGIR entry through Zhong et al. MQuAKE

Entries present in this chunk include:

- Roth et al. — practitioner's guide to continual multimodal pretraining, NeurIPS 2024 Workshop on Scalable Continual Learning for Lifelong Foundation Models.
- Sarthi et al. — RAPTOR: recursive abstractive processing for tree-organized retrieval, ICLR 2024, Vienna, Austria, May 7-11, 2024.
- Shi et al. — continual learning of large language models survey, arXiv:2404.16789, 2024.
- Suzuki — associative learning and the hippocampus, Psychological Science Agenda, February 2005.
- Thakur et al. — BEIR heterogeneous benchmark for zero-shot information retrieval, Thirty-fifth Conference on Neural Information Processing Systems Datasets and Benchmarks Track (Round 2), 2021.
- Trivedi et al. — MuSiQue: multihop questions via single-hop question composition, TACL 10:539–554, 2022, doi:10.1162/tacl_a_00475.
- Uner and Roediger III — recall vs recognition retrieval experiences, The American Journal of Psychology, 135(1):33–43, 2022.
- Wang et al. — REAR relevance-aware retrieval-augmented framework, EMNLP 2024, Miami, FL, USA, November 12-16, 2024, pp. 5613–5626.
- Wolf et al. — HuggingFace's transformers, CoRR abs/1910.03771, 2019.
- Xie et al. — adaptive chameleon or stubborn sloth on knowledge conflicts, ICLR 2024 (Twelfth International Conference on Learning Representations).
- Yao et al. — editing large language models survey, EMNLP 2023, Singapore, December 2023, pp. 10222–10240, doi:10.18653/v1/2023.emnlp-main.632.
- Yuan et al. — LV-Eval balanced long-context benchmark with 5 length levels up to 256k, 2024, arXiv:2402.05136.
- Zhang et al. — COPR continual learning human preference, 2024, arXiv:2310.15694.
- Zhang et al. — CITB benchmark for continual instruction tuning, Findings of EMNLP 2023, pp. 9443–9455, doi:10.18653/v1/2023.findings-emnlp.633.
- Zhong et al. — MQuAKE assessing knowledge editing via multi-hop questions, EMNLP 2023, Singapore, pp. 15686–15702, doi:10.18653/v1/2023.emnlp-main.971.

## Appendices roadmap
**Covers:** Page 12–13 supplementary-material list

Verbatim list from chunk:

> Within this supplementary material, we elaborate on the following aspects:
> • Appendix A: LLM Prompts
> • Appendix B: HippoRAG 2 Pipeline Example
> • Appendix C: Detailed Experimental Results
> • Appendix D: Graph Statistics
> • Appendix E: Error Analysis
> • Appendix F: Cost and Efficiency
> • Appendix G: Implementation Details and Hyperparameters

## Appendix A: LLM Prompts
**Covers:** Appendix A intro and Figure 4 triple-filter prompt

Chunk states: "We show LLM prompts for triple filter in Figure 4, including the instruction, the few-shot demonstrations and the input format."

Verbatim instruction excerpt:

> "You are a critical component of a high-stakes question-answering system used by top researchers and decision-makers worldwide. Your task is to filter facts based on their relevance to a given query, ensuring that the most crucial information is presented to these stakeholders."

Filtering rules stated in prompt:

- "You must select up to 4 relevant facts from the provided candidate list that have a strong connection to the query, aiding in reasoning and providing an accurate answer."
- "The output should be in JSON format, e.g., {\"fact\": [[\"s1\", \"p1\", \"o1\"], [\"s2\", \"p2\", \"o2\"]]}, and if no facts are relevant, return an empty list, {\"fact\": []}."
- "You must only use facts from the candidate list and not generate new facts."

Demonstrations included (question plus before/after filter):

- "Are Imperial River (Florida) and Amaradia (Dolj) both located in the same country?" with candidate facts about imperial river / amaradia.
- "When is the director of film The Ancestor 's birthday?" filtered to `[["the ancestor","directed by","guido brignone"]]`.
- "In what geographic region is the country where Teafuone is located?" filtered to `[["teafuone","is","islet"],["teafuone","located in","nukufetau"]]`.
- "When did the director of film S.O.B. (Film) die?" filtered to `[["s o b","written and directed by","blake edwards"]]`.

## Appendix B: Pipeline Example
**Covers:** Appendix B intro (Figure 5)

Chunk states: "We show a pipeline example of HippoRAG 2 online retrieval in Figure 5, including query-to-triple, triple filtering and using seed nodes for PPR."

No further Figure 5 body is present in this chunk.

## Appendix C: Detailed Experimental Results
**Covers:** Appendix C QA and retrieval performance with GPT-4o-mini (Table 8 and Table 9)

Chunk states: "We show QA performance and retrieval performance with the proprietary model GPT-4o-mini as well as more metrics here, as shown in Table 8 and Table 9."

QA performance claims:

- "when using GPT-4o-mini for indexing and QA reading, HippoRAG 2 consistently achieves competitive EM and F1 scores across most datasets."
- "Notably, it leads in the MuSiQue and 2Wiki benchmarks."
- "Our method also demonstrates superior performance in the NarrativeQA and LV-Eval tasks."
- "When compared to the strong NV-Embed-v2 retriever, HippoRAG 2 exhibits comparable or enhanced F1 scores, particularly excelling in the LV-Eval dataset with reduced knowledge leakage."

Retrieval performance claim:

- "As shown in Table 9, the improvement trend of HippoRAG 2 in recall@2 is similar to that in recall@5."

Tables 8 and 9 themselves are not contained in this chunk.

## Appendix D: Graph Statistics
**Covers:** Appendix D intro (Table 10)

Chunk states: "We show the knowledge graph statistics using Llama-3.3-70B-Instruct or GPT-4o-mini for OpenIE in Table 10."

Table 10 itself is not contained in this chunk.

## Appendix E: Error Analysis
**Covers:** Appendix E 100-sample analysis and recognition-memory breakdown

Chunk states:

> "We provide an error analysis of 100 samples generated by HippoRAG 2 with recall@5 less than 1.0. Among these samples, 26%, 41%, and 33% are classified as 2-hop, 3-hop, and 4-hop questions, respectively. Triple filtering and the graph search algorithm are the two main sources of errors."

Recognition-memory figures:

- "In 7% of the samples, no phrase from the supporting documents is matched with the phrases obtained by the query-to-triple stage before triple filtering."
- "In 26% of the samples, no phrase from the supporting documents is matched with the phrases after triple filtering."
- "After the triple filtering step, 8% of the samples show a decrease in the proportion of phrases in the triples that match phrases from the supporting passages."
- Example cited: "the first case from Table 11 shows an empty list after triple filtering, which eliminates all relevant phrases."
- "Additionally, 18% of the samples are left with zero triples after filtering. Although not necessarily an error in filtering, this indicates that the attempt to link to" [truncated in chunk].

Table 11 itself is not contained in this chunk.
