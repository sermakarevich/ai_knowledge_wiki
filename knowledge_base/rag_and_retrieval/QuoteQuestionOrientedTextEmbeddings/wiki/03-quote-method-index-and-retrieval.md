> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# QuOTE Method: Index Building and Retrieval
**In one sentence:** QuOTE builds its index by generating multiple questions per chunk with an LLM and storing each question-plus-chunk as a separate vector-DB document, then at query time over-retrieves top-k × M candidates and deduplicates them to top-k distinct chunks for answering.
## Key points
- Each corpus chunk is transformed into multiple (question + chunk) representations to capture diverse ways a user query can reference the same text.
- Indexing follows Algorithm 1: split the corpus into chunks/passages, call `LLMGenerateQuestions(p, NumQuestions)` per chunk, concatenate each question with its chunk (`doc ← q∥p`), and add it with `metadata={originalChunk: p}`.
- Retrieval follows Algorithm 2: embed the user query, query for `top = k × M` results, deduplicate to unique chunks, keep the top-k, and generate the answer as `LLM(UserQuery ∥ finalContexts)`.
- Question generation happens at pre-query time by prompting an LLM, where the quality and diversity of generated questions significantly affect effectiveness and prompt engineering targets specificity and coverage.
- If a user's query is semantically similar to one of a chunk's generated questions, that chunk becomes more likely to rank highly, fixing naive-RAG failures on succinct queries such as entity lookups or specific-detail extraction.
- Instead of one embedding per original chunk, every generated question (along with the original chunk) is stored and embedded in the vector database.
- Because multiple retrieved documents can map to the same underlying chunk, QuOTE over-retrieves top-k × M question-based embeddings and deduplicates to top-k distinct chunks, a step the chunk states is unique to QuOTE and not in classical RAG pipelines.
---
## QuOTE framing
QuOTE is described as in the lineage of query reformulation and multi-hop reasoning but taking "a unique perspective by focusing on question generation as a fundamental indexing strategy."
> "QuOTE can be viewed in the lineage of query reformulation [32] and multi-hop reasoning [19], but takes a unique perspective by focusing on question generation as a fundamental indexing strategy."

The stated motivation is that "the naive RAG approach can fail to capture the intent behind user queries, especially when queries are succinct (e.g., entity lookups) or require extracting specific details from a chunk."

**Covers:** Section 3, QUOTE framing
## Algorithm 1 — Building the QuOTE index
Pseudocode as given in the chunk:

```
Require: Corpus C, LLM, VectorDB, NumQuestions
1: function BuildQuoteIndex(C, LLM, VectorDB, NumQuestions)
2:     P ← SplitCorpus(C)           ⊲ Split into chunks/passages
3:     for all p ∈ P do
4:        Q ← LLMGenerateQuestions(p, NumQuestions)
5:         for all q ∈ Q do
6:             doc ← q∥p      ⊲ concatenate or store separately
7:             VectorDB.Add(doc, metadata={originalChunk: p})
8:         end for
9:     end for
10: end function
```

Key mechanism: "each generated question (plus chunk) is then stored as a separate 'document' or embedding in the vector database."

**Covers:** Algorithm 1 Building the QuOTE Index
## Question generation at pre-query time
- Split the corpus into smaller passages (or chunks).
- For each chunk, prompt an LLM to generate a set of questions that the chunk can answer.
- The chunk notes question generation is well studied in NLP, and that "quality and diversity of generated questions play a significant role in QuOTE's effectiveness."
- Implementation stated: "We use an LLM with prompt engineering (see Section 5.1) to create a representative set of questions with specificity and coverage."
- Mechanism: "By creating multiple question-based embeddings for each chunk, QuOTE better captures diverse user queries that reference the same text in different ways."

**Covers:** Section 3.1, Question Generation at Pre-Query Time
## Embedding
- "Instead of storing just the original chunk embedding, we store each generated question (along with the original chunk) in the vector database."
- The chunk states that Section 5.2 demonstrates QuOTE's performance "is agnostic to the choice of embedding model."

**Covers:** Section 3.2, Embedding
## Retrieval and deduplication at query time
Pseudocode as given in the chunk:

```
Require: UserQuery u, VectorDB, k, M
1: function QuoteQuery(u, VectorDB, k, M)
2:    u_emb ← Embed(u)
3:    R ← VectorDB.Query(u_emb, top = k × M)
4:    uniqueResults ← Deduplicate(R)
5:    finalContexts ← TopK(uniqueResults, k)
6:    answer ← LLM(UserQuery ∥ finalContexts)
7:    return answer
8: end function
```

- Rationale: "During query time, multiple retrieved 'documents' often reference the same underlying chunk. Hence, a deduplication step is necessary to ensure we select the top-k distinct chunks, avoiding wasted slots."
- Mechanism: "over-retrieve top-k × M results (for some value of M) from the question-based embeddings."
- Distinction: "(Note that this de-duplication step is unique to the QuOTE pipeline and is not a feature in classical RAG pipelines.)"

**Covers:** Section 3.3, Retrieval and Deduplication at Query Time
