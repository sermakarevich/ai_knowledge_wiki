[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# System Ensemble Pipeline: Few-Shot Generation plus Embed-and-Map
**In one sentence:** The system prompts diverse open-weight LLMs with few-shot examples to generate free keywords, maps them to the controlled vocabulary with BGE-M3 embeddings and Weaviate HNSW search, then aggregates them into an ensemble vote and ranks them by ensemble plus relevance scores.
## Key points
- The pipeline has 5 stages — complete, map, summarise, rank and combine — framed as keyword generation followed by vocabulary mapping.
- The complete stage repeats few-shot generation over diverse off-the-shelf open-weight LLMs and prompts with varying few-shot examples, each prompt holding an instruction plus 8–12 example texts with gold-standard subject terms.
- The stated dual goal of the ensemble is to improve recall via a greater overall set of generated terms and to improve precision via overlap of model×prompt combinations.
- The map stage embeds both generated keywords and target vocabulary with Chen et al. (2024)'s BGE-M3-embeddings without context sentences, then nearest-neighbour searches a Weaviate vector store with efficient HNSW search in O(log L) complexity where L is vocabulary size.
- Each keyword is mapped to the most similar subject term with its similarity stored for the summarise step; low-similarity matches can be discarded via a tunable threshold, and the store supports hybrid vector plus BM25 search.
- The summarise step aggregates per-document terms over all model×prompt combinations by summing map-stage similarities and normalising to 0–1 by dividing by the number of model×prompt combinations, yielding ensemble score s_ens.
- The final combine score is s_fin = α × s_ens + (1 − α) × s_rel with α = 0.3 learned as best-ranking, i.e. relying more on ranking than summarisation.
---
## System overview
The chunk states the approach is an enhancement of Kluge and Kähler (2024), consisting of 5 stages, "complete, map, summarise, rank and combine, as depicted in the overview in Figure 1."

Verbatim core claim:

> "Our system relies on prompting a selection of LLMs with varying examples of intellectually annotated records and asking the LLMs to similarly suggest keywords for new records."

> "To handle the challenge of the controlled vocabulary unknown to the LLMs, we first generate free keywords with generative LLMs and then map these onto the vocabulary with a smaller embedding model."

Key contribution framing:

> "the key contribution of this system is that it does not rely on only one LLM, but a combination of different language models along with varying prompts to generate the subject terms."

## Background context in chunk
- Golub (2021) is cited for fundamentals, approaches and best practices of automated subject indexing.
- Erbs et al. (2013) compared/combined multi-label classification (MLC) and keyword extraction; Toepfer and Seifert (2020) also found combination beneficial.
- Annif (Suominen, 2019) is cited as framework, with built-in methods Omikuji (partitioned-label-tree Bonsai, Khandagale et al., 2020) and MLLM (lexical approach building on Medelyan (2009)'s Maui).
- Prior work (Kluge and Kähler, 2024) with a closed-source LLM was matched or outperformed by the two Annif baselines.
- Ensemble/fusion of LLMs and of prompts is cited as promising (Jiang et al., 2023b; Lu et al., 2023; Wang et al., 2023; Fang et al., 2024; Wan et al., 2024; Tekin et al., 2024; Chen et al., 2023; Pitis et al., 2023; Hou et al., 2023; Trad and Chehab, 2024 on phishing detection).

## Complete — few-shot keyword generation
Follows the few-shot paradigm similar to Lee et al. (2023); details of LLM selection and prompt composition are deferred to Sections 4.3 and 4.4 (not in this chunk).

| Element | Value in chunk |
|---|---|
| Paradigm | Few-shot prompting, generation of keywords |
| Models | Range of diverse off-the-shelf open-weight LLMs |
| Prompts | Diverse prompts with varying few-shot examples |
| Examples per prompt | 8–12 examples of example texts + gold-standard subject terms |
| Prompt structure | Instruction + set of examples |

Stated aims versus single-model single-prompt:

- "Improve recall with an overall greater set of generated subject terms in the ensemble."
- "Improve precision by utilising the overlap of various model×prompt combinations."

## Map — embed and map to controlled vocabulary
Uses a smaller word embedding model as in Zhu and Zamani (2024).

| Element | Value in chunk |
|---|---|
| Embedding model | Chen et al. (2024)'s BGE-M3-embeddings |
| Embedded items | Both generated keywords and target vocabulary with same model, without context sentence |
| Vector store | Weaviate vector storage |
| Search | Efficient HNSW-Search (Malkov and Yashunin, 2016) in O(log L), L = vocabulary size |
| Hybrid mode | Vector search + traditional BM25 (Robertson and Zaragoza, 2009), per Cardenas (2025) |
| Output per keyword | Most similar subject term + similarity score stored for summarise step |
| Filtering | Tunable threshold discards low-similarity matches not represented in vocabulary |

## Summarise — ensemble aggregation
Each prompt and model outputs its own set of predicted subject terms per document after complete and map; summarise aggregates over all model×prompt combinations by summing map-stage similarities, normalised to 0–1 by dividing by the number of combinations, producing ensemble score s_ens as confidence measure for the later combine stage.

## Combine — ranking formula
Final score combines ensemble average and relevance scores:

> s_fin = α × s_ens + (1 − α) × s_rel (1)

Best ranking learned at α = 0.3 (Appendix A.4 referenced for details), described as "best when relying more on the ranking than on the summarisation."

## Experimental setup — data handling (partial in chunk)
- Two randomly sampled disjoint subsets (n = 1000) from union of development sets in all-subjects and tib-core collections for optimisation and analysis.
- First subset dev-opt tunes parameters like model×prompt selection and combine-parameter α; second dev-test is used for own evaluation.
- Both subsets include English and German texts and all five text types (Article, Book, Conference, Report, Thesis) with stratified sampling preserving overall development-set proportions.
- Input texts and prompts use concatenation of title and abstract as text representation.

**Covers:** Chunk 02 — Sections 1–4.1: Introduction tail, Background, System Overview through Complete/Map/Summarise/Combine formula and Data Handling start
