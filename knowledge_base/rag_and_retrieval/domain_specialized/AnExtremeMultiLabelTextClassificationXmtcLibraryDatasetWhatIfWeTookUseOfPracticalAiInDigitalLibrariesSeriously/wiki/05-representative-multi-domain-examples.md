[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Representative Multi-Domain Examples and Subject-Space Characterization (Table 2 Context)
**In one sentence:** The chunk frames Table 2 as multi-domain, multi-subject library-record examples showing only title metadata with links to full JSON-LD, then statistically characterizes the subject space through split overlap, long-tail sparsity, distributional divergence, and polysemy, before introducing three representative XMTC systems.
## Key points
- Table 2 is described as representative multi-domain, multi-subject annotations where only title metadata are shown for compactness with links to full JSON-LD records.
- From nearly 200,000 GND Sachbegriff subjects, 41,218 unique subjects appear, with 6,164 occurring in all three splits, evidencing pronounced long-tail sparsity.
- Split overlap is quantified as Jaccard ≈ 0.36 (Train–Dev 0.3687, Train–Test 0.3608, Dev–Test 0.3668) and weighted Tanimoto 0.2064 / 0.2530 / 0.3771.
- Distributional divergence spans KL 2–5 nats (KL(Train|Dev)=4.34, KL(Train|Test)=4.69 vs KL(Dev|Train)=1.99, KL(Test|Train)=1.89), JSD 0.16 / 0.18 / 0.26, and χ² ≈ 37k–49k with p<0.001.
- Exact-string polysemy is rare: 65 occurrences (0.03%) among 207,001 codes for preferred labels, rising to 2,181 (0.52%) when alternate labels are included.
- At cosine ≥ 0.90 (N=203,763 after excluding acronym/code-like labels), Gemma-300m and Jina-v2-DE give sparse graphs (mean degree ≈ 0.11–0.15, max ≤ 83) while E5-small gives dense neighborhoods (name-view mean 38.77, max 1.49K).
- The task is framed as retrieving up to 20 GND subjects per title+abstract record, ranked by confidence and evaluated primarily with nDCG@k, with a partial score table showing System 1 / 2 / 3 nDCG values.
---
## Table 2 framing
**Covers:** Table 2 caption/description

> "Table 2: Representative examples of multi-domain, multi-subject annotations from the library records dataset. Only the title metadata are shown for compactness; links point to the full JSON-LD records."

No individual Table 2 record rows are present in this chunk body beyond that caption statement.

## Overlap and long-tail phenomenon
**Covers:** Section 3.3.1

- "From the nearly 200,000 subjects in the GND Sachbegriff, 41,218 unique subjects appear in our dataset (per-split counts released here)."
- Annotations span "traditional subjects (Literatur, Architektur, Philosophie) and contemporary ones (Digitalisierung, Nachhaltigkeit, Künstliche Intelligenz)".
- "6,164 subjects occur in all three splits, evidencing pronounced long-tail sparsity."
- High-frequency labels (e.g., "Literatur, Architektur, Unternehmen") coexist with specialized ones (e.g., "Robotik, Bioinformatik, Feminismus"), "requiring models to handle few-shot and zero-shot generalization rather than rely on balanced head classes."
- "The corpus bridges humanities, social sciences, and technical domains but is dominated by a long tail."

| Metric | Train–Dev | Train–Test | Dev–Test |
|---|---|---|---|
| Jaccard | 0.3687 | 0.3608 | 0.3668 |
| Tanimoto | 0.2064 | 0.2530 | 0.3771 |

Table 3: "Jaccard and Tanimoto scores showing subject overlap across dataset splits." Chunk states Jaccard gives "≈ 0.36, i.e., about one third" shared subjects, while "Lower Tanimoto reflect that even shared subjects occur at different rates."

## Distributional divergence
**Covers:** Section 3.3.2

- Measures used: "KL divergence (Kullback and Leibler, 1951), Jensen–Shannon divergence (JSD; link), and the Chi-Squared (χ²) test (Pearson, 1900)."
- "KL spans 2–5 nats—KL(Train|Dev)=4.34, KL(Train|Test)=4.69 vs. KL(Dev|Train)=1.99, KL(Test|Train)=1.89—indicating Train covers a broader subject set while Dev/Test are narrower reweightings."
- "JSD indicates moderate shifts (0.16 Train–Dev, 0.18 Train–Test, 0.26 Dev–Test)."
- "χ² statistics of ≈ 37k–49k with p<0.001 confirm differences are systematic rather than random variation."
- Implication stated: "models must handle uneven frequencies and underrepresented topics—favoring regularization, calibration, and shift-aware validation and reporting."

## Assessing polysemy
**Covers:** Section 3.3.3

- Polysemy is operationalized "as string identity shared across distinct GND identifiers."
- Preferred labels only: "exceedingly rare—65 occurrences (0.03%) among 207,001 codes", e.g., "Alakaluf is the preferred label for both gnd:1071000497 (ethnographic group, Kawésqar) and gnd:4001008-9 (broader folk-cultural classification), indicating parallel cataloging rather than genuine sense ambiguity."
- Including alternate labels: "raises the incidence to 2,181 (0.52%)", e.g., "Abwasseranalyse,Kennzahl ('wastewater analysis, indicator') spans seven entries—gnd:4145594-0 (Biochemischer Sauerstoffbedarf), gnd:4147637-2 (Chemischer Sauerstoffbedarf), gnd:4185748-3 (Totaler Sauerstoffbedarf), gnd:4360165-0 (DOC), gnd:4381803-1 (TOC), gnd:4586442-1 (Pges. ICP), gnd:4586443-3 (TNb)—each denoting a measurement indicator"; "similarly, SPSS,WINDOWS,Programm appears across five records for successive software versions."
- Stated conclusion: "duplicate strings predominantly reflect terminological reuse across related entities rather than true polysemy; consequently, alternate labels broaden retrieval but should not be treated as interchangeable with preferred labels."
- Embedding screen: acronym/code-like labels excluded, "leaving N = 203,763 subjects from 207,001"; graph edge = "cosine similarity exceeds 0.90"; "degree ≥ 2 ... is a more pronounced signal of possible polysemy than isolated pairs."
- Encoders compared: "Google's EmbeddingGemma-300m", "multilingual-E5-small", "jina-v2-base-de".

| Model | View | N(≥1) | N(≥2) | Mean | Max |
|---|---|---|---|---|---|
| Gemma-300m | name | ∼19.8K | ∼4.0K | 0.15 | 83 |
| Gemma-300m | context | ∼15.7K | ∼3.6K | 0.13 | 75 |
| E5-small | name | ∼195.7K | ∼188.1K | 38.77 | 1.49K |
| E5-small | context | ∼165.8K | ∼147.0K | 24.62 | 800 |
| Jina-v2-DE | name | ∼15.0K | ∼2.8K | 0.11 | 36 |
| Jina-v2-DE | context | ∼14.5K | ∼3.7K | 0.13 | 53 |

Table 4: "Semantic-similarity graph at cosine ≥ 0.90 (topK=50), N = 203,763 subjects. N(≥1): count of subjects that have at least one similar neighbor; N(≥2): subjects with at least two similar neighbors (stronger polysemy signal)."
- Chunk states E5 "produces very dense neighborhoods ... which is useful for retrieval but tends to overstate polysemy by grouping topical associates and word-family variants", with examples: "Vergrößerung links to 76 items", "Zeit pulls a long tail of compounds/contexts (Zeitmessung, Zeitraum, Zeitalter, Zeitzone, Zeitarbeit, ...)", "Differenzierung balloons to 160 neighbors."
- Gemma/Jina "yield much sparser graphs (mean degree ≈ 0.11–0.15, max ≤ 83)"; overall "with conservative encoders (Gemma/Jina) at a strict 0.90 cosine, only ≈1–2% of subjects participate in multi-item clusters (degree ≥ 2) while about 90–93% have no near neighbor at all."

## Three systems: task and approaches (partial in chunk)
**Covers:** Section 4 / 4.1 (partial)

- Task: "given a record consisting of a title and abstract, a system should retrieve up to 20 relevant subjects from the GND taxonomy, ranked in descending order of confidence"; "evaluated over the top-k predicted subjects"; primary metric "nDCG@k (Normalized Discounted Cumulative Gain)".
- Three systems named: "LA2I2F (Salfinger et al., 2025), KIFSPrompt (Kähler et al., 2025), and Annif (Suominen et al., 2025)."
- System 1: "reframes multi-label classification as semantic retrieval in a shared 768-dimensional embedding space using sentence-transformers/all-mpnet-base-v2"; embeds "training records (title + abstract) and subject labels (names + alternates)"; combines "ontological reasoning" (query vs subject embeddings) and "analogical reasoning" (similar records → transfer subjects); candidates "merged, deduplicated, and ranked by embedding distance."
- System 2: "four-stage pipeline combining retrieval-augmented few-shot prompting with controlled vocabulary mapping and ranking"; "Retrieve. The input record is embedded with the multilingual BGE-M3 model ... and a Weaviate vector" (chunk truncates here).
- Partial score table present in chunk:

| Team Name | k=5 | k=10 | k=15 | k=20 |
|---|---|---|---|---|
| System 1 | 0.3639 | 0.3977 | 0.4143 | 0.4247 |
| System 2 | 0.4919 | 0.4880 | 0.4879 | 0.4879 |
| System 3 | 0.6020 | 0.6391 | 0.6560 | 0.6652 |
