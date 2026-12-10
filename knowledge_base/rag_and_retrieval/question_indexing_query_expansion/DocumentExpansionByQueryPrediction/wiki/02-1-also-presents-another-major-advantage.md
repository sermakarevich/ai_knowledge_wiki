> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Pre-Index Expansion Advantage, Related Work, and the Doc2query Method
**In one sentence:** Document expansion performed before indexing improves term-based retrieval without neural inference at query time, and the paper implements this as Doc2query — a transformer that predicts 10 queries per document to append before BM25 indexing and optional BERT re-ranking.
## Key points
- Expansion is performed prior to indexing, so retrieved output can be returned as-is with noticeable improvement over a "bag of words" baseline without expensive, slow neural inference at retrieval time, or further re-ranked with a neural model.
- The approach keeps "term-based retrieval then happens exactly as before": neural networks augment document representations before indexing, and the already-good term-based output can still be re-ranked by a state-of-the-art neural model.
- Pre-neural retrieval was mostly limited to keyword ("one-hot") matching, with latent semantic indexing and successors never gaining significant traction, while vocabulary-mismatch fixes such as relevance feedback, query expansion, and statistical-translation term modeling focused on enhancing query representations.
- Document-side enrichment was less popular because the corpus must be re-indexed every time the expansion technique changes, whereas query manipulations happen at retrieval time; its success was mixed, with Billerbeck and Zobel (2005) concluding query expansion is consistently more effective.
- Modern neural rankers use continuous representations and highly non-linear relevance models, but because inference over every document per query is impractical, nearly all implementations deploy them as re-rankers over BM25 initial candidates from inverted indexes.
- Doc2query trains a sequence-to-sequence transformer on (query, relevant document) pairs to map document terms to a query, using Moses tokenizer plus BPE, truncating documents to 400 tokens and queries to 100 tokens.
- After training, 10 queries per document are predicted with top-k random sampling (Fan et al., 2018) and appended with no special markup distinguishing original text from predicted queries; expanded documents are indexed and retrieved with BM25, optionally re-ranked with BERT as in Nogueira and Cho (2019).
- Evaluation uses MS MARCO (8.8M passages from Bing top-10 for 1M queries; ~500k training pairs, ~6,900 dev/test queries, labels public only for dev; metric MRR@10) and TREC-CAR (query is Wikipedia title + section title, ground truth is paragraphs in that section; all English Wikipedia paragraphs except abstracts; first four of five folds as training ~3M queries, remaining as validation ~700k, test ~2,250 queries from TREC-CAR 2017; metric MAP), with BM25 via Anserini over top-1000 passages and RM3 / BERT comparison conditions.
---
## Pre-indexing advantage
**Covers:** Section 1 tail ("also presents another major advantage...")

The chunk states the enrichment "is performed prior to indexing", so:

- Retrieved output "can be further re-ranked using a neural model to greatly enhance effectiveness" or "can also be returned as-is."
- As-is results "already yield a noticeable improvement in effectiveness over a 'bag of words' baseline without the need to apply expensive and slow neural network inference at retrieval time."

The broader retrieval setup is quoted verbatim:

> "due to the size of most corpora and the impracticality of applying inference over every document in response to a query, nearly all implementations today deploy neural networks as re-rankers over initial candidate sets retrieved using standard inverted indexes and a term-based ranking model such as BM25 (Robertson et al., 1994)."

And the paper's fit:

> "Our work fits into this broad approach, where we take advantage of neural networks to augment document representations prior to indexing; term-based retrieval then happens exactly as before."

> "retrieved results can still be re-ranked by a state-of-the-art neural model (Nogueira and Cho, 2019), but the output of term-based ranking already appears to be quite good. In other words, our document expansion approach can leverage neural networks without their high inference-time costs."

## Related work
**Covers:** Section 2 Related Work

- Prior to continuous vector-space representations and neural ranking models, retrieval was "mostly limited to keyword matching (i.e., 'one-hot' representations)"; alternatives "such as latent semantic indexing (Deerwester et al., 1990) and its various successors never really gained significant traction."
- Vocabulary-mismatch workarounds included "relevance feedback (Rocchio, 1971), query expansion (Voorhees, 1994; Xu and Croft, 2000), and modeling term relationships using statistical translation (Berger and Lafferty, 1999)"; these "share in their focus on enhancing query representations to better match documents."
- This work instead enriches document representations (Tao et al., 2006; Pickens et al., 2010; Efron et al., 2012), "which works particularly well for speech (Singhal and Pereira, 1999) and multi-lingual retrieval, where terms are noisy."
- Document expansion was less popular because it is "less amenable to rapid experimentation": "The corpus needs to be re-indexed every time the expansion technique changes (typically, a costly process); in contrast, manipulations to query representations can happen at retrieval time (and hence are much faster)."
- Success was mixed: "Billerbeck and Zobel (2005) explore both query expansion and document expansion in the same framework and conclude that the former is consistently more effective."
- New neural ranking models offer solutions "based on continuous word representations and the ability to learn highly non-linear models of relevance" (overviews by Onal et al., 2018 and Mitra and Craswell, 2019a).

## Method: Doc2query
**Covers:** Section 3 Method: Doc2query

Verbatim framing:

> "Our proposed method, which we call 'Doc2query', proceeds as follows: For each document, the task is to predict a set of queries for which that document will be relevant."

Mechanism, with exact numbers:

- Training data: "a dataset of (query, relevant document) pairs."
- Model: "a sequence-to-sequence transformer model (Vaswani et al., 2017) that takes as an input the document terms and produces a query."
- Preprocessing: "The document and target query are segmented using BPE (Sennrich et al., 2015) after being tokenized with the Moses tokenizer."
- Truncation: "we truncate each document to 400 tokens and queries to 100 tokens" to avoid excessive memory usage; architecture and training details are in Appendix A.
- Expansion: "Once the model is trained, we predict 10 queries using top-k random sampling (Fan et al., 2018) and append them to each document in the corpus."
- Markup: "We do not put any special markup to distinguish the original document text from the predicted queries."
- Retrieval: "The expanded documents are indexed, and we retrieve a ranked list of documents for each query using BM25 (Robertson et al., 1994)."
- Optional re-rank: "We optionally re-rank these retrieved documents using BERT (Devlin et al., 2018) as described by Nogueira and Cho (2019)."

## Experimental setup
**Covers:** Section 4 Experimental Setup (datasets and ranking conditions; Table 1 values reproduced; Results prose truncated in chunk)

Datasets, with exact numbers:

- MS MARCO (Bajaj et al., 2016): "a passage re-ranking dataset with 8.8M passages ... obtained from the top-10 results retrieved by the Bing search engine (from 1M queries)"; training set "contains approximately 500k pairs of query and relevant documents"; "Each query has one relevant passage, on average"; development and test sets "contain approximately 6,900 queries each, but relevance labels are made public only for the development set."
- TREC-CAR (Dietz et al., 2017): "the input query is the concatenation of a Wikipedia article title with the title of one of its sections"; "The ground-truth documents are the paragraphs within that section"; corpus is "all English Wikipedia paragraphs except the abstracts"; released dataset "has five predefined folds, and we use the first four as a training set (approx. 3M queries), and the remaining as a validation set (approx. 700k queries)"; test set "is the same as the one used to evaluate submissions to TREC-CAR 2017 (approx. 2,250 queries)."

Ranking conditions evaluated:

- BM25: "We use the Anserini open-source IR toolkit (Yang et al., 2017, 2018) to index the original (non-expanded) documents and BM25 to rank the passages"; "During evaluation, we use the top-1000 re-ranked passages."
- BM25 + Doc2query: "We first expand the documents using the proposed Doc2query method. We then index and rank the expanded documents exactly as in the BM25 method above."
- RM3: "To compare document expansion with query expansion, we applied the RM3 query expansion technique (Abdul-Jaleel et al., 2004). We apply query expansion to both unexpanded documents (BM25 + RM3) as well as the expanded documents (BM25 + Doc2query + RM3)."
- BM25 + BERT: "We index and retrieve documents as in the BM25 condition and further re-rank the documents with BERT as described in Nogueira and Cho (2019)."
- BM25 + Doc2query + BERT: "We expand, index, and retrieve documents as in the BM25 + Doc2query condition and further re-rank the documents with BERT."

Metrics: "To evaluate the effectiveness of the methods on MS MARCO, we use its official metric, mean reciprocal rank of the top-10 documents (MRR@10). For TREC-CAR, we use mean average precision (MAP)."

Table 1 as given in the chunk (main results on TREC-CAR and MS MARCO):

| Method | TREC-CAR MAP Test | MS MARCO MRR@10 Test | MS MARCO MRR@10 Dev | Retrieval Time ms/query |
|---|---|---|---|---|
| Single Duet v2 (Mitra and Craswell, 2019b) | - | 24.5 | 24.3 | 650? |
| Co-PACRR (MacAvaney et al., 2017) | 14.8 | - | - | - |
| BM25 | 15.3 | 18.6 | 18.4 | 50 |
| BM25 + RM3 | 12.7 | - | 16.7 | 250 |
| BM25 + Doc2query (Ours) | 18.3 | 21.8 | 21.5 | 90 |
| BM25 + Doc2query + RM3 (Ours) | 15.5 | - | 20.0 | 350 |
| BM25 + BERT (Nogueira and Cho, 2019) | 34.8 | 35.9 | 36.5 | 3400 |
| BM25 + Doc2query + BERT (Ours) | 36.5 | 36.8 | 37.5 | 3500 |

Table notes in chunk: Duet v2 timing is "Our measurement, in which Duet v2 takes 600ms per query, and BM25 retrieval takes 50ms"; Co-PACRR is "Best submission of TREC-CAR 2017"; BERT re-ranking uses "Google's TPUs to re-rank with BERT."

Results sentences visible in this chunk: "BM25 is the baseline. Document expansion with our method (BM25 + Doc2query) improves retrieval effectiveness by ~15% for both datasets."; "When we combine document expansion with a state-of-the-art re-ranker (BM25 + Doc2query + BERT), we achieve the best-known results to date on TREC CAR; for MS MARCO, we are near the state of the art."; the full re-ranking condition "beats BM25 + BERT alone, which verifies that the contribution" [sentence truncated in chunk].
