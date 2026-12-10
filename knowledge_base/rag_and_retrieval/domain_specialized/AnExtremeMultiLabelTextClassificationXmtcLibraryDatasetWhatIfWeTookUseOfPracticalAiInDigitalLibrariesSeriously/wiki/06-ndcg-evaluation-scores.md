[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# nDCG Evaluation Scores Across Systems and Settings (Table 5)
**In one sentence:** On the released test set System 3 (hybrid ANNIF + LLM, nDCG@5 = 0.6020) beats untrained LLM pipelines, with System 2 (retrieved few-shot + map + rank, nDCG@5 = 0.4919) as the no-training baseline, and librarian spot-checks show high-ranked predictions are often topically close but not exact.
## Key points
- System 2 retrieves the L most similar same-language training documents, inserts them with GND annotations into an on-the-fly few-shot prompt for Ministral-8B-Instruct, then maps generated keywords with BGE-M3 via hybrid HNSW + BM25 search to GND subjects.
- System 2 ranks mapped terms with Llama-3.1-8B-Instruct on a 0–10 relevance scale, uses only off-the-shelf models without fine-tuning, and performs a single generation and ranking pass per record.
- System 3 combines LLMs with traditional XMTC via the ANNIF toolkit: LLM translation into monolingual English/German collections (gemma-3-4b-it, aya-expanse-8b), synthetic augmentation (four records per original per language), monolingual ensembles of Omikuji Bonsai, MLLM, and XTransformer/PECOS, plus Mistral-Small-3.1-24B-Instruct-2503 reranking and bilingual merging.
- Quantitative benchmark on the released test set: System 2 nDCG@5 = 0.4919 (untrained LLM baseline) and System 3 nDCG@5 = 0.6020 (hybrid trained benchmark); librarian feedback sets optimal list length k = 20 to balance coverage and efficiency.
- By record type at nDCG@5, System 1 is best only on articles while System 3 leads the other four types; by language, System 1 is strongest on English records while Systems 2 and 3 perform better on German.
- Qualitative spot-check of 10 records each in Linguistics, Literature Studies, Mathematics, Economics, and Traffic Engineering labels every prediction Y (correct), I (technically correct but irrelevant), or N (incorrect), scoring nDCG@5,10,15,20 for Case 1 (Y+I correct) and Case 2 (Y-only correct).
- Case 1 vs Case 2 gap shows systems capture topical proximity but struggle to separate semantically distinct subjects: System 1 over-transfers co-occurring labels (e.g. Englisch, Spanisch, Romanische Sprachen from a Deutsch record for "Sprachwissenschaft im Fokus"), System 2 fails mainly in the Map step to GND, and all systems favor plausible broad terms over precise matches.
---
## System 2 pipeline (store, complete, map, rank)
**Covers:** Table 5 header; System 2 description lines 6–23

> "store retrieves the L most similar training documents in the same language. Complete. These examples, together with their GND subject annotations, are inserted into an on-the-fly few-shot prompt for the Ministral-8B-Instruct model, which generates free-form keyword suggestions. Map. The generated keywords are embedded with BGE-M3 and mapped to GND subjects using hybrid HNSW + BM25 search (Robertson et al., 2009; Malkov and Yashunin, 2018), aligning free vocabulary to the controlled taxonomy. Rank. Finally, Llama-3.1-8B-Instruct (Dubey et al., 2024) assigns each mapped term a 0–10 relevance score used to normalize and rank the final subject list."

- Relies "entirely on off-the-shelf models without fine-tuning and performs only a single generation and ranking pass per record", like System 1.
- Chunk frames System 2 as a "clever extension of System 1's ideas by using dynamically retrieved few-shot examples to elicit strong task performance from LLMs without training."

## System 3 pipeline (ANNIF hybrid)
**Covers:** System 3 description lines 24–70

> "in contrast to systems 1 and 2, system 3 combines LLMs with traditional XMTC algorithms via the ANNIF toolkit (Suominen, 2019)."

| Step | Mechanism in chunk |
|---|---|
| Translate | Records and vocabularies translated into monolingual English and German collections using `google/gemma-3-4b-it` and `CohereLabs/aya-expanse-8b` |
| Synthesize | Several LLMs generate synthetic training data, four additional records per original entry in both languages |
| Train and predict | Two monolingual ensembles (English and German) trained with three Annif backends: Omikuji Bonsai (partitioned label-tree), MLLM (Maui-like lexical matching), XTransformer (transformer-based XMTC ranker in PECOS framework) |
| Merge and rerank | Predictions reranked with `mistralai/Mistral-Small-3.1-24B-Instruct-2503`, bilingual outputs merged to final ranked subject list |

- Described as "heavily engineered System 3 proved most effective."

## Quantitative results: Table 5, Figures 2–3
**Covers:** Section 4.2, Table 5 title, Figures 2–3 captions and findings

> "Table 5: nDCG@k scores at different ranked cutoffs for three systems on our subject indexing dataset."
> "Table 5 presents the quantitative results on our released test set for the three systems."

| System | nDCG@5 reported in chunk |
|---|---|
| System 2 (untrained LLM baseline) | 0.4919 |
| System 3 (hybrid, model-trained benchmark) | 0.6020 |

- Full per-k Table 5 cell values are not legible in this chunk body beyond the title; only the two nDCG@5 anchor numbers above are stated.
- Practical setting: "the usefulness of AI assistance depends on having the most relevant subjects appear early in a concise prediction list. Based on librarian feedback, we set the optimal list length to k = 20, balancing coverage and efficiency."
- Figure 2: "nDCG@5 scores by the five record types." Finding: "System 1 performed best on article records, while System 3 led across the other four types."
- Figure 3: "nDCG@5 scores by the two languages." Finding: "System 1 was strongest on English records, whereas Systems 2 and 3 performed better on German."

## Qualitative results: librarian spot-check (Figure 4)
**Covers:** Section 4.3, Figure 4, error analysis

> "We asked subject librarians to manually assess outputs from the three systems as a form of human spot-checking (Figure 4). Ten random test records across five domains — Linguistics, Literature Studies, Mathematics, Economics, and Traffic Engineering — were each reviewed by a specialist."
> "For every predicted subject, librarians marked Y (correct), I (technically correct but irrelevant), or N (incorrect)."

| Evaluation case | Definition in chunk |
|---|---|
| Case 1 (Figure 4a) | Y and I treated as correct; nDCG at k=5,10,15,20 |
| Case 2 (Figure 4b) | Only Y counts as correct; nDCG at k=5,10,15,20 |

- Domain pattern at nDCG@20 consistent across systems: "System 1 performed best in Economics, followed by Mathematics and Literature Studies, while Traffic Engineering lagged behind. System 2 achieved its strongest results in Mathematics and Economics, showing generally balanced performance across domains. System 3 outperformed both, reaching near-perfect scores in Economics and Mathematics and maintaining strong results across all domains, reflecting the advantage of its hybrid learning and ensemble design."
- Interpretation: "many high-ranked subjects were contextually related but not exact matches — indicating that systems, especially LLM-based ones, capture topical proximity well but still struggle to distinguish semantically distinct subjects within a record."
- Stated challenge: "promoting conceptual diversity among top-ranked predictions rather than clustering around near-synonyms."
- System 1 failure modes: analogical-reasoning branch dominated because "embeddings of training records yielded more similar distances to test records than embeddings of GND subject terms," so ontological-branch hits "were often ranked lower"; analogical branch "transferred all subjects from a similar training record, even though only some applied," e.g. in "Sprachwissenschaft im Fokus" inferring "Englisch, Spanisch, and Romanische Sprachen merely because they co-occurred with the correct label Deutsch in the retrieved record."
- System 2 failure modes: "most errors arose in the Map component linking LLM-generated keywords to GND terms, including mapping errors due to unknown or ambiguous concepts in the GND; and correctly mapped but irrelevant yet technically valid suggestions (category I)"; tendency to "produce plausible but overly broad terms rather than precise subject matches, which was also the case in many of system 3 errors."

## Conclusion stated in chunk
**Covers:** Section 5 excerpt in chunk

> "This paper introduced an XMTC dataset of library records paired with a rich subject taxonomy, offering a novel resource for subject indexing research. We presented three complementary approaches. The best scoring system relied heavily on traditional machine learning, raising questions about the applicability and generalizability of purely LLM-based approaches, which remain largely untapped."

- Future work listed: "benchmark multilingual embeddings, explore small LMs as efficient alternatives, and investigate LM distillation for practical deployment" plus evaluating "by hierarchy, transparency, and usefulness in real library work."
**Covers:** chunk 06-table-5-ndcg-k-scores-at-different.md (Table 5 title, Systems 2–3 pipelines, Sections 4.2–4.3 and 5 excerpt, Figures 2–4 captions/findings)
