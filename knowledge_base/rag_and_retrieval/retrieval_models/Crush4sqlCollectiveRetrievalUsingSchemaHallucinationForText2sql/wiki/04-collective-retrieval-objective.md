> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Collective Retrieval Objective
**In one sentence:** CRUSH4SQL retrieves schema subsets by probing an indexed schema with LLM-hallucinated tables/columns to form candidates C(x) and then selecting a budget-limited subset R(x) that collectively maximizes entropy-weighted coverage of all hallucinated probes plus schema-graph connectivity.
## Key points
- Schema D is too large to fit in an LLM prompt, LLM-as-a-service charges scale with tokens exchanged, and extraneous schema elements degrade downstream Text-to-SQL performance, so the task is to efficiently retrieve R(x) from D while maximizing recall of gold elements.
- Each table t(c1, ...) in D is exploded into t.c documents (one per column, '.' as separator), each document is embedded with pretrained SGPT (Muennighoff, 2022) or the LLM service, and D is indexed in a pre-processing step.
- Each hallucinated probe k in K(x), written as "t.c1" prefixed with table names, is converted to a vector by forming concatenation "x t.c", applying SGPT, getting per-token contextual embeddings, and average-pooling into k; nearest-neighbor search per k by cosine similarity yields candidate set C(x), with experiments showing "x t.c" improves recall versus not prefixing x.
- Returning C(x) directly (cosine baseline) is biased toward generic uninformative names such as Name and Identifier appearing across many tables, which hurts coverage, so a collective optimization over C(x) is used.
- The selected subset satisfies |R(x)| ≤ B for budget B, because a large budget raises LLM-as-a-service expense and makes generation harder for the downstream Text-to-SQL module; the objective is R(x) = argmax_{R⊆C(x),|R|=B} O1(R) + ♣O2(R) with ♣ = 1 in all experiments, expressible as a mixed integer linear program but solved with a greedy heuristic.
- Coverage O1(R(x)) = Σ_{k∈K(x)} smx(s_{kd} : d∈R(x)) uses soft maximization smx = log Σ exp(s_{kd}) to cover every informative hallucinated element, where match score s_{k,d} = (1/2)(1 + cos(k,d)) σ(H̄ − H(k)) damps high-entropy probes via sigmoid of (average entropy H̄ minus H(k)).
- Connectivity O2(R(x)) = Σ_{d∈R(x)} smx(e(d,d′) : d′∈R(x)) uses scalar e(d,d′) = γ (non-zero constant) for column pairs in the same table or connected by a foreign key, and smx is used instead of summing all pairs to prevent quadratically growing rewards for large subgraphs.
---
## Why retrieve a subset R(x)
**Covers:** Chunk §2 problem framing through §3 intro example

Three stated reasons the full D cannot be used:

> "(1) The size of D is significantly larger than can be fitted in a prompt to a LLM. (2) LLM-as-a-service usually charges usage fees in proportion to the number of tokens exchanged with the client. (3) The performance of even in-house (L)LMs or other Text-to-SQL systems degrade when extraneous schema elements are presented as possible candidates for inclusion in the SQL query."

Task statement in chunk:

> "In this paper we focus on the task of efficiently retrieving R(x) from D, while maximizing the recall of gold schema elements in R(q(x))."

Example question x = `Count the number of members in the Bootup Baltimore Club older than 18`, whose gold elements include `Age`, `Club description`, and `Club members`; matching requires lexical/syntactic reasoning: extract segments like `older than 18` and `Bootup Baltimore Club`, generalize the first to likely element `Age`, and match the second not verbatim to `Club description` rather than string-matching `Bootup Baltimore`.

Two-phase design stated:

> "In the first phase, we transform x into an intermediate form K(x) comprising of multiple generalized segments leveraging an LLM. In the second phase, we use K(x) to retrieve from the DB schema D suitable schema element subset R(x), by approximately optimizing a combinatorial objective that collectively maximizes coverage of all elements of K(x)."

## Schema indexing
**Covers:** Chunk §2 indexing paragraph

- Quote: "We assume that the schema D is indexed in a pre-processing step."
- "Each table t(c1, ...) in the database D is exploded into the form t.c for each column, where '.' is a separator character."
- "Each column now acts as a 'document' d in an information retrieval system, except that we will retrieve sets of documents."
- "Each document is sent into a pre-trained transformer, SGPT (Muennighoff, 2022), or the LLM service to get an embedding d."

## Retrieving candidate set C(x)
**Covers:** Chunk §3.2–§3.2.1

Goal quote: "In this stage our goal is to retrieve a subset R(x) from D so that collectively R(x) is closest to the hallucinated schema K in the context of x. First, we retrieve a candidate set C(x) using K as probes on the indexed embeddings in D, and then we collectively match C(x) to K(x)."

K(x) form: "K(x) consists of a set of hallucinated tables with their hallucinated columns, each of the form t(c1, ...). These are written out as a set of 't.c1' column names prefixed with table names. Henceforth, we regard K(x) as a set of such hallucinated texts {k}."

Conversion steps quoted from chunk:

> "1: form concatenation "x t.c" / 2: apply a pretrained transformer, SGPT (Muennighoff, 2022) / 3: get per-token contextual embedding vectors / 4: average-pool per-token embeddings into k"

Additional facts:

- "(Through experiments, we will show that using the form "x t.c" improves recall, compared to not prefixing x.)"
- "At this stage, K(x) has been converted into a bag of vectors {k}. We perform a nearest neighbor search on D using each key vector k, and retain some number of top matches per probe k based on cosine similarity of their embeddings."
- "This gives us the candidate set C(x) of schema elements from D. See Figure 1."

Cosine baseline limitation:

> "A baseline method may simply return C(x). However, C(x) thus collected was observed to be biased toward generic, uninformative schema names such as Name and Identifier that appear across many tables. This hurts coverage."

## Retrieval objective: O1 coverage + O2 connectivity
**Covers:** Chunk §3.2.2, equations (3)–(6)

Budget constraint:

> "We extract from the candidate set C(x) a manageable subset R(x) with size |R(x)| ≤ B for some size budget B, that provides coverage to all parts of K, and also to reward connectivity in the schema graph on the retrieved subset."

> "Recall that a large budget not only results in a higher expense to use an LLM-as-a-service, but may also provide a more challenging generation task for the downstream Text-to-SQL module."

Coverage score:

- Assumption: "We will assume that the hallucinated schema elements are all informative, so we would like to 'cover' all of them using R(x)."
- Soft maximization: `smx(s_{kd} : d ∈ R(x)) = log Σ exp(s_{kd})` (Eq. 3).
- First objective: `O1(R(x)) = Σ_{k∈K(x)} smx(s_{kd} : d ∈ R(x))` (Eq. 4).

Connections between documents:

- "Schema elements are not isolated, but related to each other using the rich structure of the schema graph (Wang et al., 2020, Figure 2). For example, two columns may belong to the same relation, or they may belong to different tables connected by a foreign key-primary key link."
- "A scalar connectivity score e(d, d′) ≥ 0 characterizes the strength of such a connection between d, d′ ∈ C(x)."
- "In our experiments we choose e(d, d′) to be a non-zero constant γ for all column pairs that are part of the same table or connected by a foreign key."
- Second objective: `O2(R(x)) = Σ_{d∈R(x)} smx(e(d, d′) : d′ ∈ R(x))` (Eq. 5).
- "The function smx is chosen instead of directly summing e(d, d′) for all pairs in R(x) to prevent quadratically growing rewards for large subgraphs."

Overall objective (Eq. 6):

> "R(x) = argmax_{R⊆C(x), |R|=B} O1(R) + ♣ O2(R), with a balancing hyperparameter ♣."

- "It is possible to express the above optimization as a mixed integer linear program."
- "In practice, we find it expeditious to use a simple greedy heuristic."
- "Also, we fix ♣ = 1 in all experiments."

## Entropy-guided similarity s_{k,d}
**Covers:** Chunk §3.2.2 entropy paragraph, equations (1)–(2)

Motivation: "Instead of just cosine as the distance between a k ∈ K and d ∈ D, we refine the similarity to score match of rarer columns higher."

IDF analogy quote: "Consider some k ∈ K(x) that has good matches with many schema elements d ∈ C(x). In information retrieval, this is analogous to a query word with low inverse document frequency (IDF) (Manning et al., 2008), and its effect on scores should be damped down."

Construction:

- "let cos(k, d) be the cosine score between k and d. Fix k and consider the multinomial probability distribution" `P ∝ 2^{(1+cos(k,d))} / Σ_{d′∈C(x)} 2^{(1+cos(k,d′))} : d ∈ C(x)` (Eq. 1) "in the multinomial simplex Δ_{|C(x)|−1}."
- "This multinomial distribution has an entropy, which we will denote by H(k). If H(k) is large, that means k has no sharp preference for any schema element in C(x), so its impact on the perceived similarity cos(k, d) should be dialed down, inspired by TFIDF vector space model from information retrieval."
- Score (Eq. 2): `s_{k,d} = (1/2)(1 + cos(k, d)) σ(H̄ − H(k))`, "where σ(·) is the standard sigmoid shifted by the average entropy H̄ defined as the average H(k) over all k ∈ K."

## Related retrieval baselines named in chunk
**Covers:** Chunk §4 Dense Passage Retrieval / RESDSQL / LLM-ranking passages

Only what the chunk states:

- Dense Passage Retrieval (DPR) default: a language model M like SGPT (Muennighoff, 2022) or OpenAI's Similarity and Search Embeddings API (model text-embedding-ada-002) converts each string S(d) into embedding d = M(S(d)); given question x, obtain x = M(x), then retrieve K nearest neighbors of x in D as R(x) = K-NN(x, {d : d ∈ D}); limitation stated: "the top-K retrieved elements may be skewed towards capturing similarity with only a subset of the gold schema R(q(x))."
- RESDSQL (Li et al., 2023a) "selects the most relevant schema items for the encoder, using a cross-encoder (based on RoBERTa) between the question and the whole schema"; chunk notes "there is no apparent mechanism to ensure phrase discovery and (LLM knowledge mediated) measurement of coverage of question phrase with schema element descriptions."
- LLMs for ranking (Sun et al., 2023): "a properly instructed LLM can beat supervised learning-to-rank approaches"; "Notably, LLMs struggle to rank items as the size of the candidate set grows from 5 to 50."
- LLM question decomposition (Pereira et al., 2022; Khattab et al., 2022; Wolfson et al., 2020 context): Pereira uses five in-context examples and subquestions to retrieve passages; chunk contrast: "None of these methods use the notion of a hallucinated schema. They match subquestions to passages, not structured schema elements. They entrust the final collective answer extraction to an opaque LM. In contrast, we have an interpretable collective schema selection step."

**Covers:** Chunk 04-1-the-size-of-d-is: §2 subset-retrieval motivation and t.c/SGPT indexing through §3.2 collective retrieval (C(x) construction, Eqs. 1–6 with ♣=1 and greedy/MILP note) and §4 DPR/RESDSQL/LLM-ranking contrast; plus Table 1 hallucinated-K examples only as context.
