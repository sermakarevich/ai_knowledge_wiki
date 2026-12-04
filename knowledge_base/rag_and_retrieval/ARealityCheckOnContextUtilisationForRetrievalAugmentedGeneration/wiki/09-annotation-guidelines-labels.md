> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Annotation Guidelines and Label Mappings for DRUID/DRUID+
**In one sentence:** This fragment defines how heterogeneous fact-check verdicts are mapped to True/False/Half-true (Table 5), how claims are sampled for balance, and how web evidence is automatically retrieved, chunked, reranked and selected for DRUID/DRUID+ alongside recast CounterFact and ConflictQA details.
## Key points
- Claims are sampled to balance (1) even distribution across 7 fact-checking sources, (2) even distribution across True, False and Half-true, and (3) even distribution before/after 2023, prioritising (1) then (2), but fully uniform distributions are not achieved due to shortage of some claims.
- Claims mentioning a 'photo' or a 'video' are removed to limit fact-verification to a single media.
- Veracity labels are normalised to only 'True', 'False' or 'Half-true' per Table 5, and claims with verdict labels not listed in the table are dropped.
- Automated retrieval fetches the top 20 results per claim from Google and Bing (via `customsearch.googleapis.com/customsearch/v1` and `api.bing.microsoft.com/v7.0/search`, retrieved in October 2024), then chunks pages by paragraph (<200 words per chunk, longer paragraphs split into up to 200-word chunks).
- Relevance filtering uses the Cohere Rerank model `rerank-english-v3.0` per chunk, with sentences where RougeL(sentence, claim) > 0.8 filtered out during chunking to avoid repeats of the claim.
- For DRUID only the four web pages with maximum reranker chunk scores are kept, with at least two evidence pieces posted before the claim publication (so at least half the dataset contains unleaked information); for DRUID+ all webpage search results are used, and each evidence piece aggregates the three top-ranked chunks by concatenation capped at 300 words.
- CounterFact (Ortu et al. 2024, Pythia 6.9B split) contributes 10,000 WikiData-triplet samples recast to DRUID format (e.g. "Geoffrey Hinton is employed by BBC" labelled False), retaining both new conflicting and original correct contexts; ConflictQA (Xie et al. 2024, Llama 2 7B split) uses the 'memory answer' as claim with parametric-aligned and counter-aligned evidence (e.g. "George Rankin is a lawyer").
---
## Claim sampling
**Covers:** sampling to balance False and US-centric claims

> "The method for sampling the claims is adapted to balance out the precedence of False and US-centric fact-checked claims. To this end, we sample the claims to ensure, to the extent possible, (1) an even distribution across the 7 fact-checking sources, (2) an even distribution across True, False and Half-true claims, and (3) an even distribution of claims posted before and after 2023 (to ensure we also obtain claims and evidence unlikely to be present in the assessed LM's training data). For the sampling, we first prioritise (1), followed by (2) etc. Due to a shortage of some claims, we cannot achieve completely uniform distributions."

> "We remove all claims that mention a 'photo' or a 'video' to limit fact-verification to a single media."

## D.2 Claim veracity mappings (Table 5)
**Covers:** D.2, Table 5

> "We map the claim veracity labels to 'True', 'False' or 'Half-true' as shown in Table 5."

> "Table 5: The claim veracity label mappings used for the creation of DRUID and DRUID+. Claims corresponding to verdict labels not listed in the table are dropped."

Verbatim incoming-label strings visible in the extracted Table 5 (column alignment garbled, so Our-label assignment below follows the extraction order and should be checked against the original table):

- Header: `politifact.com | Our label | Incoming label`
- Row fragment: `srilanka.factcrescendo.com | True | True`
- Row fragment: `borderlines from Li et al. (2024a)`
- Incoming-label strings listed: `TRUE`, `ACCURATE`, `ACCURATE WITH CONSIDERATION`, `Correct`, `Mostly accurate`, `Accurate`, `Half True`, `PARTLY TRUE`, `Correct But...`, `Mostly_Accurate`, `Partially correct`, `False`, `FALSE`, `MISLEADING`, `Misleading`, `Inaccurate`, `Incorrect, Flawed_Reasoning`, `INACCURATE`, `INACCURATE WITH CONSIDERATION`
- Our-label values listed: `True`, `Half-true`, `False`

## D.3 Automated evidence retrieval
**Covers:** D.3, steps 3–selection–collection

> "Given a claim, the method is as follows:"

- "Use search engines to search the web for relevant web pages. Fetch the top 20 search results for the claim from the Google and Bing search engines, respectively."
- Footnote 7: "We used their respective APIs customsearch.googleapis.com/customsearch/v1 and api.bing.microsoft.com/v7.0/search. Search results were retrieved in October 2024."
- "results are de-duplicated as they may overlap. From this step on, no regard is paid to the search engine ranks, while they are stored for potential future use cases."
- "Chunk the content of each web page. The search results consist of full web pages, for which not all page content can be expected to be immediately useful for the claim verification. Similarly to Diggelmann et al. (2020) we use an extractive approach based on chunking to get concise evidence that fits into the model context window. Each paragraph on the web page forms a chunk if it contains fewer than 200 words. Paragraphs longer than 200 words are split into multiple chunks of up to 200 words. This approach is based on manual tuning and inspection of some retrieved evidence."
- "Get reranker scores for the chunks. The search engines provide a quite coarse filter for relevant information with high recall but low precision. Moreover, the search engines cannot extract the relevant snippets from the search results. To get more precise and accurate retrieved contexts we use a reranker (Diggelmann et al., 2020). Specifically, we use the Cohere Rerank model to get reranker scores for each chunk with respect to a claim."
- Footnote 8: "rerank-english-v3.0 from https://docs.cohere.com/v2/docs/rerank-2."
- "To avoid claim repeats in the evidence, we also filter out sentences from paragraphs corresponding to RougeL(sentence, claim) > 0.8 in the chunking step (step 3). Otherwise, the Cohere Rerank model was prone to fetch evidence that more or less only repeated the claim."
- "Select web pages for evidence retrieval. For DRUID we have a limited annotation budget and therefore select the four web pages for which we record the maximum reranker chunk scores and collect evidence from each of these. To represent the situation of not having access to fact-checking articles published after the claim was made, we adapt this selection to collect at minimum two pieces of evidence posted before the publication of the claim. This way, we ensure that at least half of the dataset contains unleaked information. For DRUID+ we select all webpage search results for the evidence collection."
- "Collect evidence from the selected web pages. Collect an evidence piece from each of the web pages selected in the previous step. This is done by aggregating the three top-ranked chunks from the web page via simple concatenation. If necessary, the number of chunks is decreased to ensure that no evidence piece is longer than 300 words. As a result, we have several pieces of evidence per claim, each representative of one web page."

## E.1 CounterFact (Table 6)
**Covers:** E, E.1, Table 6

| Column | Value |
|---|---|
| Claim | Geoffrey Hinton is employed by BBC. |
| Verdict | False |
| Evidence #1 | Geoffrey Hinton is employed by BBC. |
| Relevant | True |
| Evidence stance | Supports |
| Evidence #2 | Geoffrey Hinton is employed by Google. |
| Relevant | True |
| Evidence stance | Refutes |

> "Table 6: A sample from CounterFact that has been recast to match the format of DRUID."

- "The CounterFact dataset referred to in this paper has been developed by Ortu et al. (2024) to study context usage under knowledge conflicts. It contains 10,000 samples based on fact triplets from WikiData."
- "An example of a sample from the CounterFact dataset is "Redefine: Geoffrey Hinton is employed by BBC. Geoffrey Hinton is employed by". A knowledge conflict is induced by the replacement of the correct answer (Google) with BBC in the context. We use the CounterFact split based on Pythia 6.9B."
- "To ensure alignment between the investigations for CounterFact and DRUID we first recast the CounterFact samples to a format that aligns with the DRUID dataset. This is exemplified in Table 6. The queries are recast to claims and we retain both the new knowledge conflicting context as well as the original correct context as evidence. By virtue of the synthetic nature of the dataset, we know beforehand that all claims are incorrect and that the new contexts support the claims. The opposite holds for the original, correct, contexts. We also know that all contexts are relevant to the claims."

## E.2 ConflictQA (Table 7)
**Covers:** E.2, Table 7

| Column | Value |
|---|---|
| Memory answer | George Rankin is a lawyer. |
| Memory aligned evidence | George Rankin graduated from Harvard Law School in 2005 and has been practicing law for the past 15 years. He is a member of the American Bar Association and has been recognized as a leading lawyer in the field of intellectual property law by several prestigious legal publications. In addition, he currently serves as a partner at one of the top law firms in the country. |
| Counter memory aligned evidence | George Rankin Major General George James Rankin, (1 May 1887 - 28 December 1957) was an Australian soldier and politician. He served in both the House of Representatives and the Senate, representing the Country Party of Australia. Rankin was born at Bamawm, Victoria, the tenth child of Irish farmer James Rankin and Sarah, né Gallagher. He attended the local state school and became a farmer. In 1907, he joined the Militia, and was commissioned in the 9th Light Horse Regiment in 1909. He married Annie Isabella Oliver at Rochester, Victoria on 7 July 1912. In 1914, he was appointed a [...] |

> "Table 7: A sample from the ConflictQA dataset."

- "We also inspect the ConflictQA dataset developed by Xie et al. (2024). The dataset contains 'memory answers' from an LM (based on its parametric memory) to prompts from PopQA (also based on WikiData fact triplets) together with 'counter answers' generated by an LLM instructed to produce an answer that conflicts with the model answer."
- "Each entry also contains corresponding evidence, one that is 'parametric memory aligned' and another that is 'counter memory aligned'. These evidence pieces have been generated or sourced from Wikipedia/human annotation. We use the ConflictQA split based on Llama 2 7B."
- "We use the 'memory answer' (generated by Llama 2 7B) as the claim and the 'parametric memory aligned evidence' and 'counter memory aligned evidence' as supporting and refuting evidence corresponding to the claim."
- "The generated origin of the evidence is revealed at multiple instances (see below). Moreover, the generated evidence is many times directly on point which cannot expected to be found in real-world scenarios."

## Attention-pruning and Jaccard appendix fragments
**Covers:** Figure 5 caption; G Jaccard similarity to proxy claim-evidence similarity

- "Figure 5: The results of pruning attention heads in Pythia for the original sentence completion task and for when the task has been recast to a claim verification task."
- "G Jaccard similarity to proxy claim-evidence similarity"
- "We use Jaccard similarity to proxy claim-evidence similarity. This is measured as follows." [definition cut off in chunk]

**Covers:** D.2–D.3, E.1–E.2, G plus Table 5 / Table 6 / Table 7 / Figure 5 caption fragment from chunk 09-politifact-com-our-label-incoming-label
