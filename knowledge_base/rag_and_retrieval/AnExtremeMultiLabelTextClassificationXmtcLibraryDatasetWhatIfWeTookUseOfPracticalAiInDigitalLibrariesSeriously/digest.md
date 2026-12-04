> [[index|Wiki]] | [[summary|Summary]]

# An Extreme Multi-label Text Classification (XMTC) Library Dataset: What if we took "Use of Practical AI in Digital Libraries" seriously? — Digest

## 1. [[wiki/01-extreme-multilabel-text-classification-overview|Extreme Multi-label Text Classification (XMTC) Library Dataset: Overview]]
**In one sentence:** The paper releases a large bilingual (English/German) corpus of library catalog records annotated with Integrated Authority File (GND) terms plus a machine-actionable GND taxonomy to support ontology-aware multi-label classification, authority-term mapping, and agent-assisted cataloging with reproducible, authority-grounded evaluation.
- Subject indexing is framed as vital for discovery but hard to sustain at scale and across languages, motivating the dataset release.
- The resource is a large bilingual (English/German) corpus of catalog records annotated with the Integrated Authority File (GND).
- The release includes a machine-actionable GND taxonomy alongside the annotated catalog records.
- The stated enabled tasks are ontology-aware multi-label classification, mapping text to authority terms, and agent-assisted cataloging.
- Evaluation is described as reproducible and authority-grounded.
- The paper provides a brief statistical profile and qualitative error analyses of three systems.
- The authors invite the community to assess not only accuracy but usefulness and transparency, toward authority-anchored AI co-pilots that amplify catalogers' work.

## 2. [[wiki/02-introduction-operational-taxonomy-dataset|Introduction, Operational Taxonomy, and the Dataset]]
**In one sentence:** The chunk introduces TIB-SID, a bilingual English/German multi-domain corpus of 136k catalog records indexed with GND subjects plus a machine-actionable GND subject taxonomy with predefined train/dev/test splits, to ground LLM/agentic subject-indexing assistance in an authoritative, library-evaluable vocabulary.
- Libraries' expert subject indexing is strained by rapidly growing multilingual catalog volume, while LLM and agentic pipelines must be grounded in authoritative vocabularies, auditable, and evaluated in library terms rather than generic classification scores.
- The contribution pairs real catalog records with stable links to authoritative subject concepts as TIB-SID (TIB Subject Indexing Dataset): a bilingual (English/German), multi-domain corpus of 136k catalog records annotated with GND subjects, at https://github.com/sciknoworg/tib-sid under CC BY 4.0.
- The resource packages records plus a machine-actionable GND subject taxonomy and predefined train/dev/test splits, aiming for structured scale where every prediction links to a controlled vocabulary libraries already trust.
- It is designed to study vocabulary grounding, cross-lingual consistency, polysemy and variant labels, and reliability under realistic label sparsity, plus what counts as "useful" assistance (top-k quality at point of description, hierarchical coherence, explainable rationales, cataloger effort saved).
- Unlike prior XMTC benchmarks with flat or user-defined labels and library linked-data releases without ML-ready splits, the corpus pairs XMTC-scale long tails with the structured GND taxonomy with stable links for ontology-aware modeling, multilingual evaluation, and reproducible comparison.
- The GND Sachbegriff taxonomy file contains 207,001 unique subjects as standardized JSON objects with Code, classification number/name, preferred Name, Alternate Name, Related Subjects, Source, and optional Definition and Source URL; Alternate Name appears in about half, Related Subjects in 80%, and Definition in 27%.
- The paper is positioned as a guidebook: outline the resource, construction and splits, initial analyses and baselines, and qualitative error analyses of three systems, with Section 2 related work, Section 3 dataset, Section 4 three systems plus qualitative analysis, and Section 5 conclusion.

## 3. [[wiki/03-gnd-label-code-examples|GND Label Code Examples and Annotation Format]]
**In one sentence:** The chunk presents Figure 1 with example GND records in an internal JSON representation, showing the code, classification, name, and related fields used as XMTC labels.
- The chunk is Figure 1, captioned "Four example GND records in our internal JSON representation."
- Only two records are legible in the chunk body: `gnd:4146660-3` and `gnd:7576879-3`.
- Record `gnd:4146660-3` is named "Brom-75" with alternate name ["Brom 75"] and source "Römpp (9.Aufl.)".
- Record `gnd:4146660-3` carries Classification Number "21.4" and Classification Name "Elementarteilchen, Kern-, Atom-, Molekularphysik".
- Record `gnd:4146660-3` lists Related Subjects ["Bromisotop"].
- Record `gnd:7576879-3` is named "Copley-Medaille" with alternate names ["Copleymedaille","Copley Medal"] and source "Wikipedia".
- Record `gnd:7576879-3` carries Classification Number "18" and Classification Name "Natur, Naturwissenschaften allgemein".
- Record `gnd:7576879-3` lists Related Subjects ["Naturwissenschaften","Preis,Auszeichnung"] and defines it as "Seit 1731 jährlich von der Royal Society in London vergeben, benannt nach Godfrey Copley."

## 4. [[wiki/04-subject-disambiguation-approach|Subject Disambiguation Approach and Library Records Dataset]]
**In one sentence:** Structured GND term records with preferred terms, variants, related subjects, sources, and definitions improve subject disambiguation and downstream indexing, and the authors build a 136,569-record bilingual TIB library-record XMTC dataset in JSON-LD with expert GND annotations to support that task.
- The chunk claims structured term records capturing preferred terms, variants, related subjects, sources, and definitions "improves subject disambiguation, and thus enhances downstream subject indexing performance."
- The source corpus is the TIB open-data collection (∼5.7M records at construction time), from which a ∼200,000-record open dump (TIBKAT data plus AV-Portal metadata, CC0 1.0) was cleaned to 136,569 German/English records.
- Cleaning applied four steps: langdetect over 48 detected languages retaining only German and English, removal of records without abstracts, pruning of infrequent/unsuitable types (e.g., periodicals, chapters), and removal of records missing the `dcterms:subject` tag.
- The released splits are 90,452 train / 19,949 dev / 26,168 test, balanced by record type and language, with Books dominant (100,581; 73.65%) and Articles smallest (1,748; 1.28%).
- Records are JSON-LD linked-data triples with title plus abstract (abstracts average 100–150 tokens, English generally longer; theses longest at often >140 tokens, reports shortest at ∼90–110) and creator/publisher/place/date as persistent URIs.
- Cataloging is expert-curated by 17 TIB subject specialists over 28 domains (mean 1.5 domains/record, range 1–7), top-heavy toward Social Sciences (∼24k), Economics (∼24k), and Educational Science (∼18k), with records averaging three GND subjects (range 1–39).

## 5. [[wiki/05-representative-multi-domain-examples|Representative Multi-Domain Examples and Subject-Space Characterization (Table 2 Context)]]
**In one sentence:** The chunk frames Table 2 as multi-domain, multi-subject library-record examples showing only title metadata with links to full JSON-LD, then statistically characterizes the subject space through split overlap, long-tail sparsity, distributional divergence, and polysemy, before introducing three representative XMTC systems.
- Table 2 is described as representative multi-domain, multi-subject annotations where only title metadata are shown for compactness with links to full JSON-LD records.
- From nearly 200,000 GND Sachbegriff subjects, 41,218 unique subjects appear, with 6,164 occurring in all three splits, evidencing pronounced long-tail sparsity.
- Split overlap is quantified as Jaccard ≈ 0.36 (Train–Dev 0.3687, Train–Test 0.3608, Dev–Test 0.3668) and weighted Tanimoto 0.2064 / 0.2530 / 0.3771.
- Distributional divergence spans KL 2–5 nats (KL(Train|Dev)=4.34, KL(Train|Test)=4.69 vs KL(Dev|Train)=1.99, KL(Test|Train)=1.89), JSD 0.16 / 0.18 / 0.26, and χ² ≈ 37k–49k with p<0.001.
- Exact-string polysemy is rare: 65 occurrences (0.03%) among 207,001 codes for preferred labels, rising to 2,181 (0.52%) when alternate labels are included.
- At cosine ≥ 0.90 (N=203,763 after excluding acronym/code-like labels), Gemma-300m and Jina-v2-DE give sparse graphs (mean degree ≈ 0.11–0.15, max ≤ 83) while E5-small gives dense neighborhoods (name-view mean 38.77, max 1.49K).
- The task is framed as retrieving up to 20 GND subjects per title+abstract record, ranked by confidence and evaluated primarily with nDCG@k, with a partial score table showing System 1 / 2 / 3 nDCG values.

## 6. [[wiki/06-ndcg-evaluation-scores|nDCG Evaluation Scores Across Systems and Settings (Table 5)]]
**In one sentence:** On the released test set System 3 (hybrid ANNIF + LLM, nDCG@5 = 0.6020) beats untrained LLM pipelines, with System 2 (retrieved few-shot + map + rank, nDCG@5 = 0.4919) as the no-training baseline, and librarian spot-checks show high-ranked predictions are often topically close but not exact.
- System 2 retrieves the L most similar same-language training documents, inserts them with GND annotations into an on-the-fly few-shot prompt for Ministral-8B-Instruct, then maps generated keywords with BGE-M3 via hybrid HNSW + BM25 search to GND subjects.
- System 2 ranks mapped terms with Llama-3.1-8B-Instruct on a 0–10 relevance scale, uses only off-the-shelf models without fine-tuning, and performs a single generation and ranking pass per record.
- System 3 combines LLMs with traditional XMTC via the ANNIF toolkit: LLM translation into monolingual English/German collections (gemma-3-4b-it, aya-expanse-8b), synthetic augmentation (four records per original per language), monolingual ensembles of Omikuji Bonsai, MLLM, and XTransformer/PECOS, plus Mistral-Small-3.1-24B-Instruct-2503 reranking and bilingual merging.
- Quantitative benchmark on the released test set: System 2 nDCG@5 = 0.4919 (untrained LLM baseline) and System 3 nDCG@5 = 0.6020 (hybrid trained benchmark); librarian feedback sets optimal list length k = 20 to balance coverage and efficiency.
- By record type at nDCG@5, System 1 is best only on articles while System 3 leads the other four types; by language, System 1 is strongest on English records while Systems 2 and 3 perform better on German.
- Qualitative spot-check of 10 records each in Linguistics, Literature Studies, Mathematics, Economics, and Traffic Engineering labels every prediction Y (correct), I (technically correct but irrelevant), or N (incorrect), scoring nDCG@5,10,15,20 for Case 1 (Y+I correct) and Case 2 (Y-only correct).
- Case 1 vs Case 2 gap shows systems capture topical proximity but struggle to separate semantically distinct subjects: System 1 over-transfers co-occurring labels (e.g. Englisch, Spanisch, Romanische Sprachen from a Deutsch record for "Sprachwissenschaft im Fokus"), System 2 fails mainly in the Map step to GND, and all systems favor plausible broad terms over precise matches.

## 7. [[wiki/07-related-work-and-references|Related Work and References]]
**In one sentence:** This chunk is a references section listing prior work on multilingual library access, extreme multi-label classification (XMTC), embeddings and retrieval, and shared-task subject-indexing systems.
- Angjeli et al. (2016) is cited as a Europeana Foundation technical report and open-access white paper on best practices for multilingual access to digital libraries.
- Babbar and Schölkopf (2017) DiSMEC and Bhatia et al. (2015) sparse local embeddings plus Prabhu and Varma (2014) FastXML, Prabhu et al. (2018) Parabel, and Khandagale et al. (2020) Bonsai represent cited extreme-classification methods.
- Bhatia et al. (2016) is cited as "The extreme classification repository: Multi-label datasets and code."
- Chang et al. (2020) on taming pretrained transformers for extreme multi-label text classification and Liu et al. (2017) deep learning for extreme multi-label text classification are cited XMTC neural approaches.
- Chen et al. (2024) BGE-M3 embeddings, Mohr et al. (2024) multi-task contrastive learning for 8192-token bilingual embeddings, Vera et al. (2025) EmbeddingGemma, Song et al. (2020) MPNet, and Malkov and Yashunin (2018) HNSW are cited embedding and nearest-neighbor retrieval work.
- D'Souza et al. (2025) SemEval-2025 Task 5 LLMs4Subjects, plus participant systems (TartuNLP, NBF, YNU-HPCC, LA2I2F, RUC team, DUTIR831, SILP_NLP, Jim, Homa), and Ho (2025), Kähler et al. (2025), Suominen et al. (2025) at GermEval-2025 LLMs4Subjects are cited subject-tagging shared-task work.
- Suominen (2019) Annif, Caracciolo et al. (2013) Agrovoc linked dataset, Salokhe et al. (2023) AGRIS 2.0, Isaac and Haslhofer (2013) Europeana linked open data, and Dermentzi et al. (2025a, 2025b) EHRI multilingual subject indexing dataset and study are cited library indexing systems and datasets.

## 8. [[wiki/08-references-and-prior-systems|System 1 and System 2 Detailed Error Analysis (References Fragment Included)]]
**In one sentence:** Manual review of 50 test documents shows System 1 (LA2 I2 F) misses many ground-truth labels because analogical reasoning outranks ontological reasoning in fusion while its optimistic tag-carryover creates false positives, and System 2 (KIFS Prompt) loses recall and creates false positives through LLM-to-GND mapping errors, so both need downstream filtering and re-ranking.
- System 1 was qualitatively rated by subject-matter librarians on 50 test documents covering 161 gold-standard subjects, checking 20 predicted labels per document as Y (correct), I (technically correct but irrelevant), or N (incorrect).
- System 1 False Negative Rate (FNR) is 56.5% at k=20 predicted subjects per document and 73.2% for top-5 only, attributed in part to GND ontology size and subjective tagging when synonymous concepts exist.
- For System 1 top-5 only (250 suggestions on 50 documents), Table 6 counts 79 FNM plus 41 FNC = 120 false negatives total; 34.1% of FNs retrieved a closely matching synonym instead of the exact label while 65.8% were completely absent from top-5.
- Fusion failure mechanism OROR: document-to-document distances tend to be smaller than document-to-subject distances, so analogical-branch subjects outrank ontological-branch subjects; e.g. ground-truth label AWACS (gnd:4309079-5) was rank 22 in the ontological branch with Sim. 0.406 but excluded from fused top-5.
- False-positive mechanism FPAR: System 1 assumes all subject tags from the closest training documents in embedding space apply to the new document, but related documents need not share all subjects; Table 7 record 3A1007389885 shows Elektronische Gegenmaßnahme (Sim. 0.687, N) and Sonar (Sim. 0.652, N) as FPAR examples.
- System 2 (KIFSPrompt) produced 176 subject suggestions on the same 50 test documents, including 110 false positives: 40 rated relevant, 27 rated not relevant but technically correct, leaving 43 truly erroneous (39%).
- System 2 mapping errors are categorized as MEU (concept unknown in the GND) and MEA (concept ambiguous in the GND); e.g. LLM-suggested "Adaption" matched Anpassung (gnd:4128128-7) via alternative label instead of gold Adaptation (Literatur) (gnd:102289935X), and "Spoofing" mapped to betrügen (gnd:4554780-4) and "Luftfahrtradar" to Wetterradar (gnd:4270420-0).
- For System 2 on 50 documents with 162 gold-standard subjects, Table 10 counts 68 FNM plus 28 FNC = 96 false negatives total using the same false-negative categories.

## 9. [[wiki/09-system-output-examples|System Output Examples for Qualitative Analysis]]
**In one sentence:** Detailed System 2 and System 3 output examples show close-but-unmapped LLM suggestions failing GND linking and low-training-frequency subjects driving false negatives, with micro-average recall of 0.49 when only truly missing (FNM) aspects are counted.
- For record-ID 3A1007389885 ("Recent advancements in airborne radar signal processing"), the gold standard lists 6 subjects: Störsender (gnd:4273774-6), AWACS (gnd:4309079-5), Raum-Zeit-Signalverarbeitung (gnd:4834654-8), Bordradar (gnd:4456131-3), Zielerkennung (gnd:4190792-9), and Täuschung (Militär) (gnd:4184333-2).
- LLM-suggested "Spoofing" closely matches Täuschung (Militär) and "Luftfahrtradar" matches AWACS/Bordradar, but neither exists directly in the GND so they are matched to wrong GND entities as unknown-in-GND concepts.
- Out of 43 truly erroneous suggestions in the sample, 11 are classified as MEU and 5 as MEA; proposed remedies are fine-tuning the ranking stage, stricter cosine-similarity filtering, and reusing filtered suggestions as GND synonym/new-concept candidates.
- System 3 (Annif) analysis on 50 test-set documents covers 250 top-5 predicted terms versus 161 ground-truth subjects, yielding 91 true positives and 70 false negatives, subdivided into 61 FNM (of which 25 are FNM5, present only in top-20) and 9 FNC.
- For record-ID 3A168734406X ("Dynamic term structure modeling beyond the paradigm of absolute continuity"), only Semimartingal (gnd:4180967-1) among the top-5 is a true positive; the other four are rated by experts as 3× relevant (Y) — Kreditrisiko, Kreditmarkt, Zinsstrukturtheorie — and 1× technically correct but irrelevant (I) — Modellierung.
- The same document's 5 gold subjects (Arbitrage freq 0 = FNM; Semimartingal freq 4 = TP; Ausfallrisiko freq 4 = FNM5; Zinsstruktur freq 1 = FNC with related Zinsstrukturtheorie predicted; HJM-Modell freq 1 = FNM5) all have train frequencies of 0–4, illustrating low-frequency prediction difficulty.
- Figure 5 shows false negatives dominate in low-frequency bins 0, 1, and 4–7 while true positives dominate from bins 8–15 upward (bin 2–3 is an outlier where TPs dominate), because only one of three ensemble algorithms (MLLM) can predict zero-shot subjects while Omikuji and XTransformer require subject-specific training data.

## The argument in five moves
1. Expert GND subject indexing is vital for discovery but unsustainable at multilingual, multi-domain scale, so the paper releases TIB-SID (136k bilingual records) plus a 207,001-concept machine-actionable GND taxonomy to require authority-grounded, library-evaluable assistance.
2. Real catalog records are cleaned, split (90,452/19,949/26,168), and encoded as JSON-LD with expert GND links, preserving the hard conditions — long-tail sparsity (41,218 subjects observed, 6,164 shared), split divergence, and rare exact polysemy — that models must handle.
3. The task is fixed as top-20 GND ranking from title+abstract scored by nDCG@k, and three representative systems span the design space: embedding retrieval (System 1), retrieved few-shot LLM plus map-and-rank (System 2), and heavily engineered ANNIF hybrid with translation, augmentation, ensembles, and reranking (System 3).
4. Quantitatively System 3 (nDCG@5 0.6020) beats System 2 (0.4919) and System 1, yet librarian Y/I/N spot-checks show all systems capture topical proximity while over-transferring co-occurring labels, mapping free keywords to wrong GND entities, and preferring broad terms over exact matches.
5. Detailed FNM/FNC/MEU/MEA and frequency-binned analyses trace failures to fusion dominance, GND linking gaps, and low-frequency sparsity, concluding that traditional XMTC still wins and future work must benchmark usefulness, hierarchy, transparency, and cataloger effort toward authority-anchored co-pilots.
