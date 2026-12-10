> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experimental Setup: BEIR Datasets, BM25/Contriever Config, Metrics and Baselines
**In one sentence:** The experiments use the facebook/contriever-msmarco checkpoint with FAISS inner-product search and Dual-Index Fusion (α = 0.5, n_t = 300, n_q = 1000), compare Doc2Query++ against Doc2Query, Doc2Query--, and zero/few-shot LLM baselines each generating 30 queries per document with LLaMA-3.1-8B-Instruct, and implement topic modeling with BERTopic plus KeyBERT using domain-specific SBERT encoders on three NVIDIA RTX A5000 GPUs.
## Key points
- Dense retrieval uses the `facebook/contriever-msmarco` checkpoint with embeddings indexed in FAISS for inner-product search.
- Dual-Index Fusion to mitigate query-concatenation noise uses α = 0.5, n_t = 300 and n_q = 1000.
- All document-expansion methods generate 30 queries per document for fair comparison.
- LLM-based methods including Doc2Query++ use LLaMA-3.1-8B-Instruct with temperature 0.8, generating 3 queries per prompt until 30 are reached.
- Doc2Query baseline replicates Nogueira and Lin with T5-base and top-k sampling (k = 10); Doc2Query-- generates an initial pool of 100 via Doc2Query then retains the top 30% (~30) by ELECTRA cross-encoder scores.
- Few-shot LLM baseline supplies 6 query-document example pairs in the prompt, inspired by Promptagator; Doc2Query++ samples 6 held-out examples per dataset for few-shot prompting.
- Implementation runs on three NVIDIA RTX A5000 GPUs with vLLM hosting LLaMA-3.1-8B-Instruct for topic representation fine-tuning, keyword selection, and query generation; BERTopic uses default settings and KeyBERT uses defaults except `use_mmr=true`.
- Domain-specific SBERT encoders are BioBERT for NFCorpus, SPECTER for SCIDOCS, all-mpnet-v2 for Scifact and Arguana, and Fin-MPNET for FiQA-2018.
---
## Dense index and Dual-Index Fusion config
**Covers:** the facebook/contriever-msmarco checkpoint and index embeddings in FAISS; Dual-Index Fusion parameters

> "the facebook/contriever-msmarco checkpoint and index embeddings in FAISS [17] for inner-product search. To mitigate noise from query concatenation, we apply our Dual-Index Fusion strategy (explained in Section 3.4) with 𝛼 = 0.5, 𝑛𝑡 = 300 and 𝑛𝑞 = 1000."

| Item | Value from chunk |
|---|---|
| Dense checkpoint | `facebook/contriever-msmarco` |
| Index | FAISS for inner-product search |
| Dual-Index Fusion α | 0.5 |
| Dual-Index Fusion n_t | 300 |
| Dual-Index Fusion n_q | 1000 |
| Purpose stated | mitigate noise from query concatenation |

## Baselines
**Covers:** baseline document-expansion approaches; 30 queries per document rule

> "Baselines: We compare Doc2Query++ against several document expansion approaches. For fair comparison, all methods generate 30 queries per document. LLM-based methods (including ours) use LLaMA-3.1-8B-Instruct [22] with temperature 0.8 to generate 3 queries per prompt until 30 queries are reached."

- **Doc2Query [38]:** "popular document expansion technique using seq2seq model trained on MS MARCO to generate synthetic queries and append them to the original document for lexical search. We replicate the setup of Nogueira and Lin [38] to use T5-base model and apply top-𝑘 sampling (𝑘 = 10)."
- **Doc2Query−− [21]:** "Extends Doc2Query with ELECTRA [9]-based filtering for low-relevance queries. We generate an initial pool of 100 via Doc2Query, then retain the top 30% (∼30) by cross-encoder scores."
- **Zero-shot LLM:** "As a necessary baseline—since our work uses an LLM rather than T5-we prompt the LLM with the document to generate queries without examples or filtering."
- **Few-shot LLM:** "Inspired by Promptagator [14], which demonstrates significant performance gain on 11 BEIR [48] tasks by steering the LLM toward task-specific query distributions, our few-shot baseline adopts the same setup, supplying 6 query-document example pairs in the prompt."

## Implementation details
**Covers:** GPUs, vLLM hosting, topic modeling and keyword extraction config, SBERT encoders

> "Implementation Details: All experiments ran on three NVIDIA RTX A5000 GPUs. We host LLaMA-3.1-8B-Inst [22] locally using vLLM [30], which supports all our prompt-based stages: topic representation fine-tuning, keyword selection, and query generation."

> "For topic modeling, we apply BERTopic [24] with default settings. Keyword extraction employs KeyBERT [23] with defaults, except enabling use_mmr=true for non-redundant keyword selection."

Domain-specific SBERT encoders stated in chunk:

| Dataset | Encoder |
|---|---|
| NFCorpus | BioBERT [15] |
| SCIDOCS | SPECTER [11] |
| Scifact and Arguana | all-mpnet-v2 [42] |
| FiQA-2018 | Fin-MPNET [36] |

> "For few-shot prompting in Doc2Query++, we sample 6 held-out examples per dataset, derive topics/keywords via BERTopic/KeyBERT, and manually craft queries to illustrate topic coverage."

## Main performance comparison framing present in chunk
**Covers:** Section 4.1 – 4.1.3 text included in chunk body

- 4.1.1 states: "Table 2 presents the retrieval performance of various DE approaches across both sparse and dense settings. Doc2Query++ consistently achieves superior retrieval performance, robustly outperforming all baselines across datasets and both sparse and dense retrieval settings."
- 4.1.2 states Doc2Query yields higher nDCG10 than Doc2Query-- across all datasets and retrieval types "except for FiQA-2018 under dense retrieval", and characterizes Doc2Query-- filtering as "largely in-domain specific" while Doc2Query "retains more diverse and dataset-relevant terms."
- 4.1.3 states LLM-based approaches generally outperform Doc2Query series in dense setting, Doc2Query series remains mixed but often competitive in sparse, Doc2Query++ maintains lead in both, and few-shot LLM consistently outperforms zero-shot in dense retrieval.
