> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Related Work: Query Generation for Document Expansion
**In one sentence:** Early prompt-based methods (InPars, Promptagator, pairwise hard-negatives) improved unsupervised query synthesis but still fail to cover a document's distinct concepts, and CCQGen's fixed academic taxonomy fix does not transfer across domains, motivating Doc2Query++'s unsupervised topic-modeling plus four-stage pipeline for comprehensive topic coverage and balanced term augmentation.
## Key points
- InPars [5] prompts models with documents to create relevant queries for unsupervised IR datasets.
- Promptagator [14] uses few-shot learning with document-query examples to shape output styles.
- The pairwise approach [8] generates relevant queries followed by less-relevant "hard negatives" to boost retriever training.
- Despite these advancements, existing prompting "struggles to ensure comprehensive coverage of a document's distinct concepts."
- CCQGen [29] integrates a control mechanism with a pre-defined academic topic taxonomy to guide broader and more diverse concept coverage in scientific contexts.
- CCQGen's fixed taxonomy "restricts cross-domain applicability, requiring curation for new fields."
- Doc2Query++ answers with two objectives — (1) Comprehensive Topic Coverage and (2) Balanced Term Augmentation — implemented in a structured four-stage pipeline plus Dual-Index Fusion for dense retrieval.
---
## Prompt-based query-generation baselines
Early methods like InPars [5] "prompt models with documents to create relevant queries for unsupervised IR datasets, while Promptagator [14] uses few-shot learning with document-query examples to shape output styles."
Quoted mechanism for hard negatives:
> "techniques like pairwise approach, which generates relevant queries followed by less-relevant "hard negatives" to boost retriever training [8]."

**Covers:** Related-work prompting baselines — InPars [5], Promptagator [14], pairwise hard negatives [8]

## Coverage gap and CCQGen's fixed-taxonomy limit
Despite prompting evolution, "existing prompting struggles to ensure comprehensive coverage of a document's distinct concepts."
CCQGen [29] "addresses this in scientific contexts by integrating a control mechanism with a pre-defined academic topic taxonomy, guiding query generation for broader and more diverse concept coverage."
Limitation stated verbatim:
> "However, CCQGen's fixed taxonomy restricts cross-domain applicability, requiring curation for new fields."

The chunk's claimed resolution:
> "Building on our Doc2Query++ framework, this limitation is addressed through unsupervised topic modeling, enabling adaptive, domain-agnostic query generation across diverse contexts."

**Covers:** Coverage limitation and CCQGen [29] vs unsupervised domain-agnostic modeling

## Doc2Query++ objectives and four-stage pipeline (as introduced in chunk)
Section 3 introduces "Doc2Query++, a unified DE framework designed to generate queries that satisfy two critical objectives: (1) Comprehensive Topic Coverage" and "(2) Balanced Term Augmentation":
- (1) "Generated queries should collectively span all thematic areas of a document, ensuring complete topical representation."
- (2) "Queries must reinforce each document's existing key terms and introduce new, semantically relevant vocabulary to bridge lexical gaps between documents and potential user queries."

Four stages quoted from chunk:
- "(1) Sentence-level Topic Modeling & Representation Refinement: We first perform unsupervised topic modeling by clustering sentence embeddings for each document using BERTopic, identifying its latent topic set and computing initial topic representations and centroids. We then use an LLM to refine these topic representations into concise, human-readable labels via few-shot prompting."
- "(2) Keyword Extraction and Selection: We obtain two complementary keyword sets — one capturing high-level themes inferred by topic modeling and one extracting salient in-text phrases directly from each document. After merging these keyword pools into a unified candidate list, we prompt an LLM to select a focused subset that both represents the document's core topics and injects novel semantic cues."
- "(3) Topic-Coverage based Query Generation: Leveraging the topic names and focused keyword set from previous stages, we instruct an LLM to generate multiple queries per document in one pass. After generating the query sets, we apply them differently for sparse and dense retrieval methods."
- "(4) Sparse and Dense Retrieval with Expansion and Dual-Index Fusion: For sparse retrieval, we follow standard expansion by appending generated queries to document text."

**Covers:** Section 3 overview — two objectives and stages (1)-(4)

## Sparse vs dense handling and Dual-Index Fusion (fragment in chunk)
For dense retrieval the chunk states "since naive appending injects semantic noise and harms dense retrievers [51], we address this by proposing the Dual-Index Fusion strategy: maintaining separate indices for original document embeddings and query embeddings, aggregating signals via max-pooling, and fusing scores with a tunable weight."
"An overview of this pipeline is illustrated in Figure 1, providing a visual summary of the topic modeling, keyword selection, query generation, and Dual-Index Fusion components described above."

**Covers:** Section 3 stage (4) sparse/dense distinction, Dual-Index Fusion with max-pooling and tunable weight, Figure 1 reference

**Covers:** Related work: neural document expansion and prompt-based query generation baselines
