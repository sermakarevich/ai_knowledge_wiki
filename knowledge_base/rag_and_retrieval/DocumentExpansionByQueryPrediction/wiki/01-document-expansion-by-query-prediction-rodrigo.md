> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Document Expansion by Query Prediction

**In one sentence:** The paper proposes doc2query — predicting which queries a document could answer with a vanilla sequence-to-sequence model trained on query–relevant-document pairs and appending those predictions to the document before indexing — so that retrieval alone approaches the effectiveness of expensive neural re-rankers while remaining much faster, achieving state of the art on MS MARCO and TREC CAR when combined with re-ranking.

## Key points

- The method predicts queries for a given document with a vanilla sequence-to-sequence model trained on datasets of query and relevant-document pairs, then expands the document with those predictions prior to indexing.
- All documents in the corpus are expanded, indexed, and searched as before: the predicted query is concatenated to the original document text (e.g., cinnamon document + "does cinnamon lower blood sugar?") and retrieved with a standard search engine.
- From a question-answering perspective, expansion terms are questions the document can potentially answer, directly targeting the "vocabulary mismatch" problem where user query terms differ from terms in relevant documents.
- The approach enriches the document representation before indexing, as an alternative to query expansion (which enriches the query representation while holding the document representation static) and to exact term-match initial retrieval.
- Combined with a highly-effective re-ranking component, the method achieves state of the art on two retrieval tasks: competitive with the best results on the MS MARCO leaderboard (Bajaj et al., 2016) and best-known results on TREC CAR (Dietz et al., 2017).
- In a latency-critical regime, retrieval results alone (without re-ranking) approach the effectiveness of more computationally expensive neural re-rankers but are much faster.
- The authors claim this is the first successful application of document expansion using neural networks they are aware of, built with relatively simple models and existing open-source toolkits, with code at https://github.com/nyu-dl/dl4ir-doc2query.

---

## Abstract

> "One technique to improve the retrieval effectiveness of a search engine is to expand documents with terms that are related or representative of the documents' content."

> "From the perspective of a question answering system, this might comprise questions the document can potentially answer."

> "Following this observation, we propose a simple method that predicts which queries will be issued for a given document and then expands it with those predictions with a vanilla sequence-to-sequence model, trained using datasets consisting of pairs of query and relevant documents."

> "By combining our method with a highly-effective re-ranking component, we achieve the state of the art in two retrieval tasks."

> "In a latency-critical regime, retrieval results alone (without re-ranking) approach the effectiveness of more computationally expensive neural re-rankers but are much faster."

Paper header in chunk: Rodrigo Nogueira (Tandon School of Engineering, NYU), Wei Yang and Jimmy Lin (David R. Cheriton School of Computer Science, University of Waterloo), Kyunghyun Cho (Courant Institute / Center for Data Science, NYU; Facebook AI Research; CIFAR Azrieli Global Scholar). arXiv:1904.08375v2 [cs.IR] 25 Sep 2019. Reproduction code: https://github.com/nyu-dl/dl4ir-doc2query.

**Covers:** Abstract.

## Doc2query overview (Figure 1)

- Input: Document — e.g., "Researchers are finding that cinnamon reduces blood sugar levels naturally when taken daily..."
- Output: Predicted Query — e.g., "does cinnamon lower blood sugar?" via Doc2query.
- Expanded Doc: original document text concatenated with the predicted query ("Concatenate" step), then indexed ("Index" step).
- Retrieval: a user's query (e.g., "foods and supplements to lower blood sugar") goes to the Search Engine over the expanded index to return "Better Retrieved Docs."
- Figure caption (verbatim): "Given a document, our Doc2query model predicts a query, which is appended to the document. Expansion is applied to all documents in the corpus, which are then indexed and searched as before."

**Covers:** Figure 1 and surrounding overview text.

## Introduction — vocabulary mismatch

> "The 'vocabulary mismatch' problem, where users use query terms that differ from those used in relevant documents, is one of the central challenges in information retrieval."

- Before neural retrieval models, the problem was most often tackled with query expansion, where an initial round of retrieval provides useful terms to augment the original query.
- Continuous vector-space representations and neural networks no longer depend on discrete one-hot representations, but most scalable search engines still use exact term match between queries and documents for initial retrieval.
- This paper explores enriching the document representation (prior to indexing): given a document, a sequence-to-sequence model generates possible questions the document might answer.
- Stated contributions in the chunk:
  1. First successful application of document expansion using neural networks that the authors are aware of.
  2. Competitive with the best results on the MS MARCO official leaderboard (Bajaj et al., 2016); best-known results on TREC CAR (Dietz et al., 2017).
  3. Document expansion shown to be more effective than query expansion on these two datasets.
  4. Accomplished with relatively simple models using existing open-source toolkits for easy replication.

**Covers:** Section 1 Introduction (vocabulary mismatch, query vs. document expansion, contributions).

**Covers:** Paper header, abstract, Doc2query overview and introduction (vocabulary mismatch).
