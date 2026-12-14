> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Contrastive Learning and Multi-Column Table Encoder
**In one sentence:** Starmie encodes original and augmented column views into embedding matrices and trains them with a SimCLR-style contrastive loss, then extends this to a multi-column table encoder with table-level augmentation and TF-IDF preprocessing so that column embeddings capture table context for unionability search.
## Key points
- Original and augmented batches are encoded into column embedding matrices **_Z_ ori** and **_Z_ aug**, each of size **_N_ times embedding dimension (e.g., 768 for BERT)**.
- The single-pair loss **_ℓ_(_i_,_j_)** (Equation 1) maximizes cosine similarity of a positive pair in the numerator and minimizes similarity to all other **2_N_ − 2** elements in the denominator, with temperature **_τ_ = 0.07** in range **(0, 1]**.
- The single-column contrastive loss **Lcontrast** (Equation 2) averages **2_N_** directed terms **_ℓ_(_k_,_k_+_N_) + _ℓ_(_k_+_N_,_k_)** over the _N_ same-column view pairs.
- The multi-column encoder serializes a table by concatenating cell values with a special separator token **"<s>"** to indicate the start of each column, feeds it to a pre-trained LM such as RoBERTa with **12 or more Transformer layers**, and extracts the **"<s>"** token representations as contextualized column embeddings.
- Table-level augmentation samples a batch of tables, applies row sampling and column sampling to produce aligned column pairs as positives; Table 1 lists cell/row/column operators, and the ablation finds simple column sampling (**drop_col**) provides the best performance.
- The multi-column contrastive loss **Lmulti-column** (Equation 3) averages over the aligned-pair set **_P_** as **1/(2|_P_|) Σ _ℓ_(_i_,_j_) + _ℓ_(_j_,_i_)**, treating unaligned columns from the same table and all columns from distinct tables as negatives.
- Because LMs such as BERT support at most **512 sub-word tokens** while real columns may contain thousands or millions of tokens, Algorithm 2 preprocesses tables by TF-IDF token scoring, cell/row aggregation, and selecting top rows, cells, or tokens up to budget **_m_**.
---
## Contrastive loss for column views (Equations 1–2)
**Covers:** tail of single-column SimCLR setup through Equation 2

The chunk continues from encoding batch _X_ into column embedding vectors **_Z_ ori** and **_Z_ aug**:

> "_Z_ ori and _Z_ aug are both matrices with size _N_ times the dimension of embedding vector (e.g., 768 for BERT)."

The algorithm then:

> "leverages a _contrastive loss function_ to connect the semantics-preserving views of columns and separate representations of distinct columns (Line 6)."

Let **_Z_− = {z_i}_1≤_i_≤2_N_** be the concatenation of the two encoded views, where **z_i** is the _i_-th element of **_Z_ ori** for _i_ ≤ _N_ and the (_i_ − _N_)-th element of **_Z_ aug** for _i_ > _N_.

Single-pair loss (Equation 1):

```text
ℓ(i,j) = −log exp(sim(z_i, z_j) / τ) / Σ_{k=1}^{2N} [k≠i,k≠j] exp(sim(z_i, z_k) / τ)
```

where **sim** is a similarity function such as cosine and **_τ_** is a temperature hyper-parameter in range **(0, 1]**; the chunk states:

> "We fix _τ_ to be 0.07 empirically."

Intuition given in the chunk:

> "by minimizing this loss for a pair (z_i, z_j) that are views of the same columns, we (i) maximize the similarity score sim(z_i, z_j) in the numerator and (ii) minimize z_i's similarities with all the other elements in the denominator."

Full contrastive loss (Equation 2, Line 7):

```text
Lcontrast = 1/(2N) Σ_{k=1}^{N} [ℓ(k,k+N) + ℓ(k+N,k)]
```

where each term refers to pairs of views generated from the same column.

## Multi-column table encoder (Section 3.3, Figures 4–5)
**Covers:** Section 3.3 motivation, serialization, and contextualized embeddings

Limitation of the single-column model:

> "While the method shown in Algorithm 1 learns column representations based on values within a column itself, it cannot take the contextual information of a table into account."

Example given: a single-column model understands a column of "1997 1998 ..." as years, but depending on other columns in the same table the same column can represent:

> ""years in which a species of bird was observed in a specific area" or "years of car production", etc."

and:

> "As illustrated in the example in Figure 1, such understanding is important for deciding whether two tables are unionable or not."

Model construction:

> "Starmie combines contrastive learning with a _multi-column table encoder_ illustrated in Figure 4."

Steps stated in the chunk:

- Serialize an input table into a string by concatenating cell values from each column.
- Add a special separator token **"<s>"** to indicate the start of each column, following HuggingFace tokenizers.
- Feed the sequence to a pre-trained LM such as RoBERTa.
- Expect the **"<s>"** token, pre-trained in RoBERTa to capture sequence representations, to capture representations of columns given the table context.

Contextualization mechanism:

> "The pre-trained LM first converts the input sequence into a sequence of token embeddings independent of their context then applies 12 or more Transformer layers on top."

> "The self-attention mechanism in the Transformer layers convert the word embeddings into a sequence of _contextualized embeddings_."

These representations depend:

> "not only on the tokens themselves (e.g., '1797') but also their context (e.g., 'Albany')."

Therefore:

> "we can extract the representations of the separator tokens (i.e., '<s>') to be the contextualized column embeddings."

Figure 5 is described as **"Table-level augmentation and column alignment"** with an example table:

| State | Capital | Since |
|---|---|---|
| New York | Albany | 1797 |
| California | Sacramento | 1854 |
| Florida | Tallahassee | 1824 |

followed by column-sampling views that keep aligned pairs such as the sampled columns shown in the chunk.

## Augmentation operators and multi-column contrastive loss (Table 1, Equation 3, Figure 6)
**Covers:** SimCLR adaptation to tables, Table 1, Equation 3

Adaptation of SimCLR Algorithm 1:

> "First, we create the batches of columns (Line 3) by uniformly sampling a batch of tables from all data lake tables and form each batch of columns _B_ using all columns from the sampled tables."

> "To augment the batch _B_, instead of transforming each column independently, we apply _table-level_ augmentation operators such as row sampling and column sampling (Line 5)."

> "in the multi-column setting, the augmentation operators produce views of tables with pairs of columns that align with each other. These pairs form the positive pairs in the contrastive loss as we illustrate in Figure 5."

**Table 1: Data augmentation operators at different levels** (as given in the chunk):

| Level | Operators | Description |
|---|---|---|
| Cell | drop_cell, drop_token, swap_token, repl_token | Dropping a random cell; Dropping/swapping tokens within cells |
| Row | sample_row, shuffle_row | Sampling x% (e.g., 50) of rows; Shuffling the row order |
| Col | drop_col, drop_num_col, shuffle_col | Dropping _X_ (numeric) columns; Shuffling column order |

The chunk adds:

> "While there is a large design space of the operators, we summarize them by the levels (e.g., cell, row, column) of the table to which the operators apply."

> "The cell-level operators are general transformations also used in related tasks such as Entity Matching."

> "One can also perform more complex transformations by applying multiple operators simultaneously."

Ablation result stated:

> "in our ablation study (see Appendix B.1), we find that the simple column sampling operator (drop_col) provides the best performance."

Training with the multi-column model:

> "We then apply the multi-column model on the original and augmented views of tables to obtain the contextualized column embeddings _Z_ ori and _Z_ aug (Line 6) and compute the contrastive loss (Line 7)."

Positive/negative definition:

> "in the multi-column setting, the positive pairs (for which we maximize the similarity) consist of the aligned pairs of columns generated by the augmentation operators."

> "We minimize the similarity of all other pairs which include (i) pairs of unaligned columns from the same table and (ii) all pairs of columns from two distinct tables."

> "By doing so, the algorithm learns representations that can distinguish columns with the same/different table contexts, thus creating the positive and negative pairs shown in Figure 6."

![Contrastive learning positive and negative pairs](images/source-p5-1.png)

**Figure 6: Contrastive learning positive and negative pairs.**

Multi-column loss (Equation 3), where **_P_** is the set of indices of all aligned pairs in batch **_B_**:

```text
Lmulti-column = 1/(2|P|) Σ_{(i,j) ∈ P} [ℓ(i,j) + ℓ(j,i)]
```

## Table preprocessing (Section 3.4, Algorithm 2)
**Covers:** Section 3.4 and Algorithm 2 table preprocessing

Motivation:

> "Typical pre-trained LMs like BERT support an input length of at most 512 sub-word tokens, while a column in real-world tables such as those in Open Data may contain thousands or even millions of tokens."

> "To apply the proposed techniques in Section 3.2 and 3.3 on data lake tables, we must preprocess the columns to reduce the input length to fit the token limit of LMs, while preserving their semantics."

**Algorithm 2: Table Preprocessing** (as given in the chunk):

- **Input:** A table _T_; A token scoring function such as TF-IDF TF-IDF(·); The max #tokens _m_.
- **Variables:** Preprocessing mode ∈ {"row", "cell", "token"}
- **Output:** The table _T′_ with selected rows, cells, or tokens
- **1** foreach cell _c_ ∈ _T_ do: sum over token scores
- **2** cell_score(c) ← aggregate of TF-IDF over tokens _t_ ∈ _c_
- **3** foreach row _r_ ∈ _T_ do: sum over cell scores
- **4** row_score(c) ← aggregate of cell_score(c) over cells _c_ ∈ _r_
- **5–6** if mode = "row": return top-_n_ rows with highest row_score up to length _m_
- **7–8** if mode = "cell": return top-_n_ cells with highest cell_score for each column up to length _m_/|_T_|, where |_T_| is number of columns
- **9–10** if mode = "token": return top-_n_ tokens with highest TF-IDF for each column up to length _m_/|_T_|

![Scoring formula used in table preprocessing](images/source-p6-1.png)

Procedure as described in prose:

> "It first assigns an importance score for each cell by first computing the TF-IDF scores of every token in a cell and then averaging the TF-IDF scores of all tokens."

> "Then it ranks the average cell-level scores of rows and then selects the rows to be included in the serialization result."

> "Here we finish this step in a deterministic way: by ranking in the descending order of the importance score, until we reach the token budget for each column."

The chunk notes that full details on design choices for scoring functions, row/column orders, and alignment rules are in the appendix due to space limitation.

## Online query processing and table-level matching score (Sections 4–4.1 start)
**Covers:** Section 4 introduction and start of Section 4.1 through bipartite-graph construction

Section 4 introduction:

> "In this section, we introduce how to find unionable tables based on contextualized column embeddings."

The chunk lists the online-processing roadmap:

> "We first introduce the table unionability scores and the overall workflow of online query processing in Section 4.1. Then we discuss the design choices for reducing the number of candidates using vector indices and deducing bounds for more efficient verification in Sections 4.2 and 4.3, respectively."

Scope note:

> "Note that the online processing techniques explored here are not limited to any specific column encoders, they are also applicable to other dense-vector column representation methods."

Section 4.1 setup:

> "After training a column encoder M using techniques from Section 3, we can then obtain the embedding vectors for all columns in data lake tables via model inference."

> "The column unionability score between two columns _s_ and _t_ can be calculated by using cosine similarity as F between those embedding vectors."

Aggregation motivation:

> "Motivated by the idea of _c_-alignment that aims to find a maximum set of one-to-one alignment between columns in two tables, we propose modeling table unionability as a _weighted bipartite graph matching_ problem."

Formal construction given:

> "given two tables _S_ and _T_ with _m_ and _n_ columns respectively, we construct a bipartite graph _G_ = ⟨_S_,_T_,_E_⟩ where the nodes _S_ and _T_ are the two sets of columns."

> "The edges in _E_ denote the column unionability score between each pair of columns."

> "Then table unionability score _U_(_S_,_T_) can be calculated by finding the maximum bipartite matching of graph _G_."

De-noising rule:

> "In order to remove the noise caused by dissimilar pairs of columns, we follow the de-noising strategy from fuzzy string matching by introducing a hyper-parameter _τ_ as the similarity lower bound: given two columns _s_ ∈ _S_ and _t_ ∈ _T_, there is an edge ⟨_s_,_t_⟩ ∈ _E_ iff F(_s_,_t_) ≥ _τ_."

The chunk ends at the caption:

> "**Figure 7: Example of table unionability score via maximum bipartite matching. Solid (red) lines denote the edges belonging to the maximum matching.**"

**Covers:** Sections 3.2-tail through 4.1-start: Equations 1–3, Section 3.3 multi-column encoder, Table 1 augmentation operators, Algorithm 2 preprocessing, and bipartite table-matching setup; Figures 4–7 referenced, with Figure 6 embedded.
