> [[index|Wiki]] | [[summary|Summary]]
# From RAG to Memory: Non-Parametric Continual Learning for Large Language Models — Digest
## 1. [[wiki/01-overview-from-rag-to-memory|From RAG to Memory: Non-Parametric Continual Learning]]
**In one sentence:** The paper argues that standard RAG cannot mimic human long-term memory's sense-making and associativity, that prior structure-augmented RAG fixes those gaps only at the cost of factual memory, and proposes HippoRAG 2 — PPR plus deeper passage integration and online LLM use — to outperform standard RAG on all three with a 7% associative-memory gain.
## Key points
- Continual learning with LLMs is hard because parametric knowledge is distributional: new knowledge is incompletely absorbed and old knowledge is catastrophically forgotten.
- RAG circumvents this by accessing new information non-parametrically without altering parametric representations, making it the de facto continual-learning solution for production systems.
- Standard RAG's reliance on simple vector retrieval fails to capture sense-making and associativity, the two vital aspects of interconnected human long-term memory.
- Sense-making is defined as the ability to interpret larger, more complex, or uncertain contexts; associativity is the capacity to draw multi-hop connections between disparate pieces of knowledge.
- Recent structure-augmented RAG methods use an LLM to summarize passage groups or build a knowledge graph, improving sense-making and associativity, but their factual-memory performance drops considerably below standard RAG.
- HippoRAG 2 builds on HippoRAG's Personalized PageRank algorithm and adds deeper passage integration plus more effective online LLM use to fix that deterioration.
- HippoRAG 2 is claimed to comprehensively outperform standard RAG on factual, sense-making, and associative memory tasks, including a 7% improvement in associative memory over the state-of-the-art embedding model.
## 2. [[wiki/02-related-work-and-hipporag-foundations|Related Work and HippoRAG Foundations (PageRank / PPR)]]
**In one sentence:** HippoRAG 2 keeps HippoRAG's OpenIE knowledge graph and Personalized PageRank retrieval but fixes its lack of query-based contextualization and other structure-augmented methods' narrow robustness, yielding broad gains without losing factual memory.
## Key points
- HippoRAG 2 explicitly "leverages the strength of HippoRAG's OpenIE and Personalized PageRank (PPR) methodologies" while adding query-based contextualization via passages and triple selection plus LLM filtering of irrelevant triples.
- All previous structure-augmented methods underperform the strongest embedding-based RAG methods on all three benchmark types (associativity / multi-hop QA, sense-making / discourse understanding, factual memory / simple QA).
- Failure modes are task-specific: HippoRAG drops most on large-scale discourse understanding "due to its lack of query-based contextualization," while RAPTOR deteriorates on simple and multi-hop QA "due to the noise introduced into the retrieval corpora by its LLM summarization mechanism."
- The chunk reports "an average 7 point improvement over standard RAG in associativity tasks while showing no deterioration and even slight improvements in factual memory and sense-making tasks," with robustness to different retrievers and to strong open-source and proprietary LLMs.
- Continual learning for LLMs falls into three categories (Shi et al., 2024): continual fine-tuning, model editing, and RAG; fine-tuning suffers "catastrophic forgetting" and high cost of frequent updates, while model editing is lightweight but "highly localized."
- RAG is framed as the scalable non-parametric alternative because it "retrieves relevant external information at inference time, allowing for real-time adaptation to new knowledge"; NV-Embed-v2 (Lee et al., 2025) serves as the primary embedding comparison.
- GraphRAG and LightRAG use a KG "to expand the retrieval corpus itself," whereas HippoRAG 2 uses the KG "to aid in the retrieval process," introducing less LLM-generated noise that deteriorates single- and multi-hop QA.
- HippoRAG's online retrieval extracts query named entities with the LLM neocortex, links them via the retrieval encoder to KG seed nodes, and runs PPR with reset probabilities biased toward those seed nodes and their neighborhoods for context-based retrieval.
## 3. [[wiki/03-offline-indexing-openie-graph|Offline Indexing: OpenIE Graph with Phrase and Passage Nodes]]
**In one sentence:** HippoRAG 2 builds its open KG offline by extracting unconstrained OpenIE triples with an LLM, linking synonyms by embedding similarity, and combining phrase nodes with passage nodes so the index holds both conceptual and contextual information.
## Key points
- Offline indexing follows a two-stage structure inherited from HippoRAG: offline indexing plus online retrieval, as shown in Figure 2.
- Step 1 extracts triples from each passage with an LLM using OpenIE, with relations and entities generated without constraints or schema, arranged into a schema-less KG or hippocampal index.
- Subjects and objects of triples are called phrases, and the edge connecting them is called the relation edge.
- Step 2 adds synonym edges: the retrieval encoder evaluates phrase pairs within the KG and links those with vector similarity above a predefined threshold.
- Synonym edges link synonyms across different passages, facilitating integration of old and new knowledge during learning.
- Step 3 combines the phrase-based KG with the original passages, so the final open KG incorporates both conceptual and contextual information (§3.2).
- The chunk diagnoses the prior flaw as entity-centric: context loss during indexing and inference plus difficulties in semantic matching, addressed by refinements including concept-context integration, context-aware retrieval via KG structure beyond isolated nodes, and recognition memory for seed-node selection.
## 4. [[wiki/04-online-retrieval-triple-filtering|Online Retrieval: Triple Linking, Recognition Filtering, and PPR]]
**In one sentence:** HippoRAG 2 links the full query to triples for deeper context, filters them with LLM recognition memory, and runs PPR from phrase plus passage seed nodes to rank passages.
## Key points
- Phrase nodes act as sparse coding of extracted concepts while dense coding in the KG represents the originating context, integrated via passage nodes.
- Each corpus passage becomes a passage node connected by a context edge labeled "contains" to all phrases derived from that passage, keeping HippoRAG's offline indexing process while enriching graph structure.
- Query-to-KG linking is reframed because NER-based parsing is concept-centric and underutilizes contextual signals; three methods are considered: NER to Node, Query to Node, and Query to Triple.
- By default HippoRAG 2 adopts query-to-triple: the entire query is matched to triples with text embeddings since triples encapsulate contextual relationships among concepts.
- Recognition memory is modeled as a two-step process: 1) Query to Triple retrieves top-k triples T with the embedding model, 2) Triple Filtering uses an LLM to filter T and generate triples T ′ ⊆ T.
- Online retrieval selects up to k phrase nodes by average ranking scores across the filtered triples they originate from, plus all passage nodes as seed nodes to aid multi-hop reasoning.
- Reset probabilities use ranking scores for phrase nodes and embedding-similarity-proportional scores for passage nodes adjusted by a weight factor, then PPR is executed and passages ranked by PageRank scores.
- If no triples are available, the fallback is direct top-ranked passage retrieval with the embedding model; detailed prompts are in Appendix A, a pipeline example in Appendix B, and PPR initialization in Appendix G.1.
## 5. [[wiki/05-datasets-and-experimental-setup|Datasets and Experimental Setup]]
**In one sentence:** The paper evaluates factual-memory retention, associativity, and sense-making with three dataset categories — simple QA (NQ, PopQA), multi-hop QA (MuSiQue, 2WikiMultihopQA, HotpotQA, LV-Eval), and discourse understanding (NarrativeQA) — scored by passage recall@5 and token F1 using Llama-3.3-70B-Instruct plus NV-Embed-v2.
## Key points
- Three challenge types map to three abilities: simple QA tests recall of factual knowledge, multi-hop QA tests associativity across pieces of information, and discourse understanding tests sense-making over lengthy narratives.
- Simple QA uses 1,000 randomly collected queries from NaturalQuestions (Wang et al., 2024) and 1,000 from PopQA (Mallen et al., 2023), with corpus from the December 2021 Wikipedia dump.
- PopQA is described as especially entity-centric with less frequent entities than NaturalQuestions, making it a test of entity recognition and retrieval in single-hop QA.
- Multi-hop QA uses 1,000 random queries each from MuSiQue, 2WikiMultihopQA, and HotpotQA (following HippoRAG), plus all 124 queries from LV-Eval (hotpotwikiqa-mixup 256k, Yuan et al., 2024).
- LV-Eval uses keyword and phrase replacements to minimize knowledge leakage and overfitting, and its long-form contexts are segmented into shorter passages while keeping the same RAG setup as other multi-hop datasets.
- Discourse understanding uses only NarrativeQA (full-length novels), with 10 lengthy documents and 293 queries randomly selected and a retrieval corpus collected as in LV-Eval.
- Retrieval is scored by passage recall@5 (following HippoRAG) and QA by token-based F1 (following MuSiQue), with HippoRAG 2 implemented with Llama-3.3-70B-Instruct for extraction/filtering, NV-Embed-v2 as retriever, DSPy MIPROv2-tuned filtering over top-5 triples, and QA over top-5 passages with GPT-4o-mini or Llama-3.3-70B-Instruct.
## 6. [[wiki/06-qa-and-retrieval-results|QA and Retrieval Results]]
**In one sentence:** Using Llama-3.3-70B-Instruct as QA reader, HippoRAG 2 achieves the highest average QA F1 and the highest retrieval recall on most datasets, beating the strongest dense retriever NV-Embed-v2 by 9.5% F1 on 2Wiki and 3.1% on LV-Eval in QA and by 5.0% and 13.9% Recall@5 on MuSiQue and 2Wiki.
## Key points
- QA setup uses Llama-3.3-70B-Instruct as the QA reader, and HippoRAG 2 "achieves the highest average F1 score, demonstrating robustness across different settings."
- Large embedding models outperform smaller ones, with NV-Embed-v2 (7B) scoring 6.6% higher on average than GTR (T5-base).
- Structure-augmented RAG methods have lower computational costs but "excel mainly in simple QA while struggling in complex cases."
- HippoRAG 2 outperforms NV-Embed-v2 by 9.5% F1 on 2Wiki and by 3.1% F1 on the challenging LV-Eval dataset.
- Extended QA in Table 8 (Appendix C, EM and F1 with Llama or GPT-4o-mini, with extractor or triple filter) shows GPT-4o-mini follows Llama's trend, with NV-Embed-v2 outperforming structure-augmented methods except HippoRAG in multi-hop QA, while HippoRAG 2 outperforms all other methods across nearly all settings.
- In retrieval (Table 3), large 7B embedding models beat classic smaller LM-based models like Contriever and GTR by at least 9.8% higher F1.
- Reproducing HippoRAG with Llama-3.3-70B-Instruct and NV-Embed-v2 gives only minimal gains (+1.3% F1 over the original paper); it achieves the highest Recall@5 on PopQA but generally lags behind recent dense retrievers and HippoRAG 2.
- HippoRAG 2 achieves the highest recall scores across most datasets, with +5.0% Recall@5 on MuSiQue and +13.9% Recall@5 on 2Wiki compared to NV-Embed-v2.
## 7. [[wiki/07-ablations-and-continual-learning|Dense-Retriever Robustness, Qualitative Analysis, and Conclusion]]
**In one sentence:** HippoRAG 2 consistently beats direct dense retrieval across retrievers, shows consistent gains in continual learning on simple and associative tasks, illustrates its advantage in qualitative single- and multi-hop examples, and is presented as a PPR plus deeper passage-integration framework for long-term memory.
## Key points
- Table 7 passage recall@5 on a MuSiQue subset: GTE-Qwen2-7B-Instruct 63.6 dense vs 68.8 HippoRAG 2, GritLM-7B 66.0 vs 71.6, and NV-Embed-v2 (7B) 69.7 vs 74.7.
- HippoRAG 2 surpasses direct dense retrieval across various retrievers, with gains described as robust regardless of the specific dense retriever used.
- Figure 3 continual-learning result: HippoRAG 2 improvements over NV-Embed-v2 remain remarkably consistent in both simple (NQ) and associative (MuSiQue) settings.
- Both methods retain strong performance on simple QA (solid lines) as more knowledge is introduced, while performance on the more complex associative task (dotted lines) degrades at a similar rate as more information is introduced.
- The chunk states this divergence underscores the importance of incorporating varied task complexities into future continual-learning benchmarks.
- Single-hop example "In what city was I. P. Paul born?": NV-Embed-v2 ranks the query entity "I. P. Paul" top 1 with an answer-sufficient passage, while HippoRAG 2 directly finds "Thrissur" when linking triples and places that entity's passage second, called a perfect retrieval result.
- Multi-hop example "What county is Erik Hort's birthplace a part of?": NV-Embed-v2 identifies "Erik Hort" but that alone cannot answer the two-step question, while HippoRAG 2 retrieves a passage titled "Montebello" during the query-to-triple step containing geographic information implying the answer, also ranked at the top in subsequent graph search.
## 8. [[wiki/08-references-a-m|References A–M: Llama 3, Memory, Editing, and Graph-Enhanced RAG]]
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
## 9. [[wiki/09-references-n-z-proceedings|References N–Z: Proceedings, QA Datasets and Continual-Learning Works]]
**In one sentence:** This chunk is a bibliography slice listing references from Klein (2006) through Robertson & Walker, covering continual-learning/pretraining works, embedding/retrieval models, LLM-serving and PyTorch infrastructure, and NAACL/ACL/EMNLP/ICLR/NeurIPS proceedings entries.
## Key points
- Kwon et al. (2023) is cited for efficient LLM serving memory management with PagedAttention, in Proceedings of the ACM SIGOPS 29th Symposium on Operating Systems Principles.
- Lee et al. (2025) NV-embed and Li et al. (2023) multi-stage contrastive text embeddings are cited as generalist/general embedding-model works, with NV-embed at ICLR 2025 and Li et al. as arXiv:2308.03281.
- Li et al. (2024) Tic-LM is cited as a multi-year benchmark for continual pretraining of language models, in the NeurIPS 2024 Workshop on Scalable Continual Learning for Lifelong Foundation Models.
- Liska et al. (2022) StreamingQA is cited as a benchmark for adaptation to new knowledge over time in QA models, in ICML vol. 162, pp. 13604–13622.
- Mallen et al. (2023) is cited for investigating parametric vs. non-parametric memories ("When not to trust language models"), in ACL 2023 Vol. 1, pp. 9802–9822.
- Ni et al. (2022) large dual encoders paper is cited as generalizable retrievers, in EMNLP 2022, pp. 9844–9855.
- Muennighoff et al. (2025) generative representational instruction tuning and Lü (2024) BM25S eager sparse scoring are cited as retrieval/lexical-search works.
- Robertson & Walker and Paszke et al. (2019) are cited as foundational retrieval (2-Poisson probabilistic weighted retrieval, SIGIR) and PyTorch infrastructure (NeurIPS 2019, pp. 8024–8035) works.
## 10. [[wiki/10-references-sigir-and-retrieval-methods|References Tail and Appendices A–E: Prompts, Pipeline, and Extended Results]]
**In one sentence:** This chunk contains the bibliography tail from Roth to Zhong plus the appendices roadmap and the openings of Appendices A–E, including the triple-filter prompt, HippoRAG 2 pipeline example description, GPT-4o-mini QA/retrieval results, graph statistics, and a 100-sample error analysis.
## Key points
- The bibliography tail lists works from Roth et al. (continual multimodal pretraining, 2024) through Zhong et al. (MQuAKE, EMNLP 2023), including Sarthi et al. RAPTOR (ICLR 2024), Thakur et al. BEIR (NeurIPS Datasets and Benchmarks 2021), and Trivedi et al. MuSiQue (TACL 10:539–554, 2022).
- The appendices roadmap lists Appendix A: LLM Prompts, Appendix B: HippoRAG 2 Pipeline Example, Appendix C: Detailed Experimental Results, Appendix D: Graph Statistics, Appendix E: Error Analysis, Appendix F: Cost and Efficiency, and Appendix G: Implementation Details and Hyperparameters.
- Appendix C reports that with GPT-4o-mini for indexing and QA reading, HippoRAG 2 leads on MuSiQue and 2Wiki benchmarks and shows superior performance on NarrativeQA and LV-Eval tasks, with LV-Eval noted as having reduced knowledge leakage.
- Appendix C states that HippoRAG 2 exhibits comparable or enhanced F1 scores versus the strong NV-Embed-v2 retriever, particularly excelling on LV-Eval, and that recall@2 improvement trends in Table 9 match those for recall@5.
- Appendix E analyzes 100 samples with recall@5 less than 1.0, finding 26% 2-hop, 41% 3-hop, and 33% 4-hop questions, with triple filtering and graph search identified as the two main error sources.
- Recognition-memory failures quantified in Appendix E are 7% with no supporting-document phrase matched before triple filtering, 26% with no match after filtering, 8% showing a decreased match proportion after filtering, and 18% left with zero triples after filtering.
- The triple-filter prompt instructs selection of up to 4 relevant facts in JSON format `{"fact": [["s1", "p1", "o1"], ...]}` or `{"fact": []}` when none are relevant, using only candidate-list facts without generating new ones.
## 11. [[wiki/11-appendix-worked-multihop-example|Appendix Worked Multi-hop Example]]
**In one sentence:** The appendix traces multi-hop QA through LLM triple filtering (e.g., Gloria / Old Guard / Aulad), a full Erik Hort PPR pipeline, Table 8 QA scores where HippoRAG 2 leads, and a cost analysis showing efficiency tradeoffs.
## Key points
- Triple filtering removes irrelevant OpenIE facts: e.g., for "Do both films Gloria (1980 Film) and A New Life (Film) have directors from the same country?" it keeps only ("gloria","written and directed by","john cassavetes") and ("a new life","directed by","alan alda").
- For "What is the date of death of the director of film The Old Guard (1960 Film)?" filtering keeps only ("the old guard","directed by","gilles grangier") plus the 1960 French comedy film type triple.
- For "When is the composer of film Aulad (1968 Film)'s birthday?" filtering keeps only ("aulad","has music composed by","chitragupta shrivastava") plus the 1968 Hindi drama type triple.
- The Erik Hort worked pipeline shows Query-to-Triple keeping only ("Erik Hort","born in","Montebello") and ("Erik Hort","born in","New York"), seeding PPR with ("Montebello",1.0), ("Erik Hort",0.995), ("New York",0.989), and returning Montebello, New York (Rockland County) as top passages.
- Table 8 (EM/F1, Llama-3.3-70B-Instruct) gives HippoRAG 2 Avg 48.0/59.8 vs NV-Embed-v2 45.9/57.0, GritLM-7B 44.9/56.1, and HippoRAG 42.8/53.1; with GPT-4o-mini HippoRAG 2 Avg is 44.3/58.1.
- Error analysis finds only 2% of samples lack supporting-passage phrases in one-hop neighbors of linked nodes, and in 50% of samples at least half of linked phrase nodes appear in supporting documents, but graph search still fails (e.g., "Philippe, Duke of Orléans" key phrase identified yet top-5 retrieval imperfect).
- Cost on MuSiQue (11k docs, Llama-3.3-70B-Instruct on 4x H100 via vLLM) shows HippoRAG 2 uses far fewer tokens than LightRAG/GraphRAG, is much faster than GraphRAG/LightRAG but slightly slower than RAPTOR/HippoRAG, with higher memory from fact embeddings deemed acceptable.
## 12. [[wiki/12-appendix-kg-stats-and-extra-results|Appendix: KG Stats and Extra Results]]
**In one sentence:** This appendix chunk reports extended QA scores across NQ/PopQA/MuSiQue/2Wiki/HotpotQA, per-dataset knowledge-graph sizes for two OpenIE LLMs, two MuSiQue failure cases, MuSiQue indexing/QA cost versus baselines, and the PPR initialization plus hyperparameters used by HippoRAG 2.
## Key points
- HippoRAG 2 (Llama-3.3-70B-Instruct) achieves the highest average in the extended QA table at 61.1 / 78.2, ahead of NV-Embed-v2 (7B) at 58.9 / 73.4 and GritLM-7B at 57.3 / 72.2.
- On multi-hop sets HippoRAG 2 (Llama-3.3-70B-Instruct) scores 56.1 / 74.7 on MuSiQue, 76.2 / 90.4 on 2Wiki, and 83.5 / 96.3 on HotpotQA, versus HippoRAG (Llama-3.3-70B-Instruct) at 41.2 / 53.2, 71.9 / 90.4, and 60.4 / 77.3.
- On simple QA, HippoRAG (GPT-4o-mini) is weak on NQ at 21.6 / 45.1 while HippoRAG 2 (GPT-4o-mini) reaches 44.4 / 76.4 on NQ and 43.5 / 52.2 on PopQA.
- PPR seeding uses at most 5 phrase nodes ranked by average filtered-triple score plus all passage nodes as seeds; if recognition memory returns an empty triple list, HippoRAG 2 skips graph search and returns top embedding-model passages.
- Reset probabilities are phrase-node ranking scores directly and passage-node embedding-similarity scores multiplied by the Section 6.2 weight factor; final passage ranking uses PageRank scores of passage nodes via python-igraph.
- KG scale (Table 10) is dominated by synonym edges (e.g., MuSiQue Llama-3.3-70B-Instruct: 1,125,951 synonym edges of 1,399,367 total edges; 96,944 total nodes) and GPT-4o-mini extracts more phrase nodes than Llama-3.3-70B-Instruct on every listed corpus.
- On MuSiQue (11,656 passages), HippoRAG 2 indexing uses 9.2M input / 3.0M output tokens and 99.5 min indexing plus 1.2 sec/query and 9.9 GB QA GPU memory, versus GraphRAG at 115.5M (1255.4%) input / 36.1M (1203.3%) output / 277.0 min (278.4%) and LightRAG at 68.5M (744.6%) / 18.3M (610.0%) / 235.0 min (236.2%).
- Tuned hyperparameters (Table 13, on 100 MuSiQue training examples) are synonym threshold 0.8, PPR damping factor 0.5, and temperature 0.0.
## 13. [[wiki/13-appendix-implementation-details|Appendix Implementation Details: Comparison Methods and Hyperparameters (G.2)]]
**In one sentence:** The appendix specifies the implementation stack and GraphRAG/LightRAG baseline configuration used for consistent evaluation, with PyTorch plus HuggingFace for dense retrievers, BM25s for BM25, default indexing hyperparameters, HippoRAG's QA prompt applied to graph baselines, and QA tuning on the same 100 samples as Appendix G.1.
## Key points
- Dense retrievers are implemented with PyTorch (Paszke et al., 2019) and HuggingFace (Wolf et al., 2019).
- BM25 is implemented with BM25s (Lù, 2024).
- GraphRAG (Edge et al., 2024) and LightRAG (Guo et al., 2024) use their default hyperparameters and prompts.
- The same QA prompt that HippoRAG 2 adopts from HippoRAG (Gutiérrez et al., 2024) is applied to rephrase the original responses of GraphRAG and LightRAG for consistent evaluation.
- Default indexing hyperparameters are kept for GraphRAG and LightRAG.
- QA hyperparameter tuning is performed on the same 100 samples as Appendix G.1.
- Table 14 records identical QA/indexing settings for both baselines on Mode (Local), Response Type (Short phrase), Top-k Phrases for QA (60), Chunk Token Size (1,200), and Chunk Overlap Token Size (100), with graph-specific extras only on one side.
## The argument in five moves
1. RAG is the de facto non-parametric continual-learning solution, but vector-only retrieval lacks the sense-making and associativity of human long-term memory.
2. Prior structure-augmented RAG improves one memory dimension at the cost of another — HippoRAG lacks query contextualization, RAPTOR adds summarization noise, and GraphRAG/LightRAG expand rather than aid retrieval.
3. HippoRAG 2 fixes this with an offline OpenIE graph joining phrase (sparse) and passage (dense) nodes via relation, synonym, and context edges, plus online query-to-triple linking, LLM recognition-memory filtering, and PPR from joint phrase-plus-passage seeds.
4. Across NQ/PopQA (factual), NarrativeQA (sense-making), and MuSiQue/2Wiki/HotpotQA/LV-Eval (associativity) with recall@5 and F1, HippoRAG 2 tops NV-Embed-v2 and all structure-augmented baselines, robustly across retrievers, readers, and continual-learning growth.
5. Worked pipelines, ablations, KG statistics, and cost/error analysis show how the gains arise and where they break — triple-filter precision and graph search remain the main errors — at far lower tokens/time than GraphRAG/LightRAG, positioning PPR plus deeper passage integration as the path toward true long-term memory.
