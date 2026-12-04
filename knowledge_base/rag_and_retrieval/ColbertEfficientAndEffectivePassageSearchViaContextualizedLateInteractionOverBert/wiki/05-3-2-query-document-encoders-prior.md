> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Query & Document Encoders Prior (ColBERT §3.2)
**In one sentence:** ColBERT shares one BERT model between query and document encoders distinguished by [Q]/[D] markers to produce bags of normalized embeddings that are scored by parameter-free MaxSim late interaction and trained with pairwise softmax cross-entropy loss.
## Key points
- ColBERT encodes each query or document "into a bag of embeddings, employing BERT-based encoders" prior to late interaction.
- A single BERT model is shared among query and document encoders, distinguished by prepending special token `[Q]` to queries and `[D]` to documents.
- Query encoding tokenizes text into BERT WordPiece tokens, places `[Q]` "right after BERT's sequence-start token [CLS]", then pads short queries with `[mask]` tokens up to length `Nq` or truncates to the first `Nq` tokens.
- Query and document bags are defined as `Eq := Normalize(CNN(BERT("[Q] q0 q1 ... ql ##...#")))` (1) and `Ed := Filter(Normalize(CNN(BERT("[D] d0 d1 ... dn"))))` (2).
- Relevance `S_q,d` is estimated "as a sum of maximum similarity computations, namely cosine similarity (implemented as dot-products due to the embedding normalization) or squared L2 distance."
- The MaxSim score is `S_q,d := sum_{i in [|Eq|]} max_{j in [|Ed|]} Eq_i . E^T_d_j` (3): max-pool over document terms, then sum over query terms.
- ColBERT "is differentiable end-to-end": it fine-tunes the BERT encoders and trains from scratch "the additional parameters (i.e., the linear layer and the [Q] and [D] markers' embeddings)" with Adam, while "our interaction mechanism has no trainable parameters."
- Training uses triples `<q, d+, d->`: ColBERT scores each document individually and is "optimized via pairwise softmax cross-entropy loss over the computed scores of d+ and d-."
---
## 3.2 Query & Document Encoders
**Covers:** §3.2 Query & Document Encoders — shared BERT, [Q]/[D] markers, query padding/truncation, Equations (1)–(2)

Prior to late interaction, ColBERT encodes each query or document into a bag of embeddings with BERT-based encoders. Quoting the chunk:

> "We share a single BERT model among our query and document encoders but distinguish input sequences that correspond to queries and documents by prepending a special token [Q] to queries and another token [D] to documents."

Query encoder procedure:

1. Tokenize query `q` into BERT-based WordPiece tokens.
2. Prepend `[Q]`, placed "right after BERT's sequence-start token [CLS]".
3. "If the query has fewer than a pre-defined number of tokens Nq, we pad it with BERT's special [mask] tokens up to length Nq (otherwise, we truncate it to the first Nq tokens)."
4. Pass the padded sequence into BERT, then apply CNN + normalization (query) or CNN + normalization + filtering (document):

| Representation | Formula (verbatim from chunk) |
|---|---|
| Query bag | `Eq := Normalize(CNN(BERT("[Q] q0 q1 ... ql ##...#")))` (1) |
| Document bag | `Ed := Filter(Normalize(CNN(BERT("[D] d0 d1 ... dn"))))` (2) |

## Late Interaction Scoring
**Covers:** §3.3 Late Interaction — MaxSim relevance score, Equation (3)

> "Given the representation of a query q and a document d, the relevance score of d to q, denoted as S_q,d, is estimated via late interaction between their bags of contextualized embeddings."

> "As mentioned before, this is conducted as a sum of maximum similarity computations, namely cosine similarity (implemented as dot-products due to the embedding normalization) or squared L2 distance."

Exact scoring equation from the chunk:

```text
S_q,d := sum_{i in [|Eq|]} max_{j in [|Ed|]} Eq_i . E^T_d_j   (3)
```

## End-to-End Training
**Covers:** §3.2 tail / training — fine-tuning scope, Adam, pairwise loss over triples

- "ColBERT is differentiable end-to-end."
- "We fine-tune the BERT encoders and train from scratch the additional parameters (i.e., the linear layer and the [Q] and [D] markers' embeddings) using the Adam [16] optimizer."
- "Notice that our interaction mechanism has no trainable parameters."
- "Given a triple <q, d+, d-> with query q, positive document d+ and negative document d-, ColBERT is used to produce a score for each document individually and is optimized via pairwise softmax cross-entropy loss over the computed scores of d+ and d-."

**Covers:** §3.2 Query & Document Encoders plus its Equations (1)–(3) scoring and pairwise training loss as given in chunk 05-3-2-query-document-encoders-prior.
