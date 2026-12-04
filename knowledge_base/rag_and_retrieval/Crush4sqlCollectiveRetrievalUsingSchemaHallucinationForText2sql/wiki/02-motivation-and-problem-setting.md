[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Motivation and Problem Setting
**In one sentence:** Standard single-element dense retrieval cannot subset thousand-table schemas for Text-to-SQL, so CRUSH proposes hallucinating a minimal query-adequate schema with an LLM and then collectively retrieving a small high-recall subset, formalized as finding R(x) ⊂ D with R(q(x)) ⊆ R(x) and |R(q(x))| ≪ |D|.
## Key points
- Standard dense retrieval is inadequate for schema subsetting because correct semantics demands ranking sets of schema elements rather than individual elements.
- Real schemas dwarf benchmarks: SPIDER averages 5.3 tables and 28.1 columns and SEDE 29 tables and 212 columns, versus a real social-indicators warehouse with more than 17.8 thousand columns.
- Only a small high-recall subset can be attached per question because LLM-as-a-service charges per token, full schemas do not fit prompts, and extraneous schema elements reduce generated-SQL accuracy (Li et al., 2023a).
- The Cameroon example — "What is the change in female school enrollment and GDP in Cameroon between 2010 and 2020?" — requires mapping two question atoms to tables Development indicators and Education statistics plus generalization Cameroon → Country and 2010,2020 → year.
- Multi-hop QA techniques do not scale here: HotPotQA selects 2 of 10 passages with exhaustive pairing plus all-to-attention, whereas this setting has thousands of tables, hundreds of columns per table, and up to 30 schema elements per query.
- CRUSH is two-stage: few-shot prompt an LLM to hallucinate a minimal adequate schema, then compose multiple dense retrievals probed by hallucinated elements and solve a combinatorial subset-selection objective rewarding coverage and schema-graph connectivity.
- Three new benchmarks are introduced: two semi-synthetic unions from SPIDER and BIRD (chunk states 4502 and 798 schema elements in one passage and 4502 and 768 columns in another) plus real-life SocialDB with 17844 / 17.8 thousand schema elements.
## Why entire-schema Text-to-SQL fails at scale
**Covers:** Section 1 Introduction, large-schema cost and retrieval background

State-of-the-art Text-to-SQL generators require the entire DB schema plus the user question as input (Scholak et al., 2021; Li et al., 2023a; Liu et al., 2023; Rajkumar et al., 2022), which is:

- expensive or impractical for large databases with tens of thousands of columns;
- unaffordable in prompts for a 17.8-thousand-column warehouse — only a high-recall subset can be attached;
- costly per token for LLM-as-a-service, so the subset must be as small as possible while ensuring high recall;
- harmful if too large, since admitting extraneous schema elements as candidates reduces accuracy (Li et al., 2023a).

| Setting | Tables | Columns |
|---|---|---|
| SPIDER average per schema (chunk) | 5.3 | 28.1 |
| SEDE average per schema (chunk) | 29 | 212 |
| Real-life social-indicators warehouse (chunk) | — | more than 17.8 thousand |

Retrieving a subset of passages to augment the LLM prompt is emerging (Shi et al., 2023; Ram et al., 2023), but most modules depend on standard dense passage retrieval (DPR) based on similarity between question embedding and document/schema-element embedding (Khattab and Zaharia, 2020; Nogueira et al., 2020; Muennighoff, 2022).

> Verbatim: "Standard dense retrieval techniques are inadequate for schema subsetting of a large structured database, where the correct semantics of retrieval demands that we rank sets of schema elements rather than individual elements."

> Verbatim: "Remarkably, hallucination — generally considered a nuisance — turns out to be actually useful as a bridging mechanism."

## Cameroon example and collective-coverage requirement
**Covers:** Section 1, World Bank example and multi-hop QA contrast

Example question to be answered from World Bank data (https://datacatalog.worldbank.org/):

> "What is the change in female school enrollment and GDP in Cameroon between 2010 and 2020?"

Required reasoning per chunk:

- realize GDP and female school enrollment are two key 'atoms' and match to tables Development indicators and Education statistics respectively;
- generalize Cameroon to Country, and 2010,2020 to year to match correct columns;
- this requires generalization and phrase-level matching via LLMs with world knowledge; pre-deep-NLP and 'hard' segmentation (Gupta and Bendersky, 2015) and token-decomposed deep retrieval such as ColBERT (Khattab and Zaharia, 2020) are unlikely to suffice.

> Verbatim claim: "Our setting thus requires us to retrieve, score and select sets of schema elements that collectively cover or explain the whole query."

Contrast with multi-hop QA (HotPotQA): each question comes with only 10 passages, 8 distractors and 2 to select; best systems (Li et al., 2023c; Yin et al., 2022) afford exhaustive pairing plus all-to-attention scoring, which does not scale to thousands of tables, hundreds of columns per table, and as many as 30 schema elements per query.

Illustrative hallucinated schema from chunk for this example:

- `Indicators(name, country, year)`
- `Education enrollment data(type, country, year, value)`

The chunk states the hallucinated schema contains strings significantly closer to the gold table names, used to define index probes for fast index-based retrieval of actual schema elements.

## Notation and problem statement
**Covers:** Section 2 Notation and problem statement

- Large database schema `D` consists of tables `T`, each table `t ∈ T` comprising columns `c ∈ C(t)`.
- `d` denotes a schema element ('document'), either a table or a column.
- Element `d` has textual name/description `S(d)`; column `t.c` text is concatenation `S(t).S(c)` as shown in Figure 1.
- Input includes natural-language question `x`, associated with correct ('gold') SQL `q(x)` mentioning subset `R(q(x))` from `D`.
- Almost always, `|R(q(x))| ≪ |D|`.
- Goal: retrieve small subset `R(x) ⊂ D` that includes `R(q(x))`, i.e. `R(q(x)) ⊆ R(x)`.
- `x` concatenated with `R(x)` is input to a Text-to-SQL model; there are multiple reasons to minimize `|R(x)|`.
- Final CRUSH step per chunk: approximately solve a novel combinatorial subset-selection objective with special terms to maximize coverage of distinct hallucinated-schema elements while rewarding connectivity of the selected subset in the schema graph.

## Benchmarks preview in this chunk
**Covers:** Sections 1–2 benchmark introduction (pp. 1–2 of chunk)

| Benchmark | Construction per chunk | Size stated in chunk |
|---|---|---|
| Semi-synthetic 1 (SPIDER union) | union of schemas in SPIDER | 4502 schema elements / 4502 columns |
| Semi-synthetic 2 (BIRD union) | union of schemas in BIRD | 798 schema elements in one passage; 768 columns in another passage |
| SocialDB (real-life warehouse) | sourced from actual large data warehouse / production data warehouse | 17844 schema elements / 17.8 thousand columns |

Chunk claims:

- No existing benchmarks exist for schema subsetting on large databases.
- Code and dataset at https://github.com/iMayK/CRUSH4SQL.
- Method leads to significantly higher recall than SOTA retrieval-based augmentation methods, translating to increased Text-to-SQL accuracy (detailed comparison claimed later).
- Third benchmark mitigates small-schema limitation and adds higher column-name overlap and challenging lexical gaps between question mentions and actual schema names versus SPIDER.
