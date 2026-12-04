---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: An Extreme Multi-label Text Classification (XMTC) Library Dataset: What if we took "Use of Practical AI in Digital Libraries" seriously?

### Q1. What resource does the paper release and what tasks does it enable?
> [!tip]- Answer
> > The paper releases a large bilingual English/German corpus of library catalog records annotated with GND terms plus a machine-actionable GND taxonomy. It enables ontology-aware multi-label classification, mapping free text to authority terms, and agent-assisted cataloging with reproducible authority-grounded evaluation. The authors invite assessment of usefulness and transparency toward authority-anchored AI co-pilots that amplify catalogers. See [[wiki/01-extreme-multilabel-text-classification-overview|Extreme Multi-label Text Classification (XMTC) Library Dataset: Overview]].

### Q2. What is TIB-SID and how is it released?
> [!tip]- Answer
> > TIB-SID (TIB Subject Indexing Dataset) is a bilingual English/German multi-domain corpus of 136k catalog records annotated with GND subjects, available at github.com/sciknoworg/tib-sid under CC BY 4.0. It ships with predefined train/dev/test splits of 90,452 / 19,949 / 26,168 records balanced by record type and language. The goal is structured scale where every prediction links to a controlled vocabulary libraries already trust. See [[wiki/02-introduction-operational-taxonomy-dataset|Introduction, Operational Taxonomy, and the Dataset]].

### Q3. What is in the GND Sachbegriff taxonomy file and how does the corpus differ from prior benchmarks?
> [!tip]- Answer
> > The taxonomy file holds 207,001 unique subjects as standardized JSON objects with Code, classification number/name, preferred Name, Alternate Name, Related Subjects, Source, and optional Definition and Source URL. Alternate Name appears in about half, Related Subjects in 80%, and Definition in 27% of records. Unlike XMTC benchmarks with flat or user-defined labels and library linked-data releases without ML-ready splits, it pairs XMTC-scale long tails with stable GND links for ontology-aware modeling and reproducible comparison. See [[wiki/02-introduction-operational-taxonomy-dataset|Introduction, Operational Taxonomy, and the Dataset]].

### Q4. What do the Figure 1 GND records gnd:4146660-3 and gnd:7576879-3 illustrate?
> [!tip]- Answer
> > Record gnd:4146660-3 is named Brom-75 with alternate name Brom 75, classification 21.4 Elementarteilchen, Kern-, Atom-, Molekularphysik, related subject Bromisotop, and source Roempp. Record gnd:7576879-3 is named Copley-Medaille with alternates Copleymedaille and Copley Medal, classification 18 Natur, Naturwissenschaften allgemein, related subjects Naturwissenschaften and Preis, Auszeichnung, and a definition of the Royal Society award since 1731. Together they show the code, classification, name, variant, related-subject, source, and definition fields used as XMTC labels. See [[wiki/03-gnd-label-code-examples|GND Label Code Examples and Annotation Format]].

### Q5. How was the 136,569-record library dataset constructed from the TIB open-data collection?
> [!tip]- Answer
> > The source was the TIB open-data collection of about 5.7M records, from which an open dump of about 200,000 TIBKAT plus AV-Portal records under CC0 1.0 was cleaned. Cleaning used langdetect over 48 languages retaining only German and English, removal of records without abstracts, pruning of infrequent types such as periodicals and chapters, and removal of records missing dcterms:subject. The result is 136,569 German/English records, described as among the largest bilingual multi-domain XMTC corpora of cataloged records. See [[wiki/04-subject-disambiguation-approach|Subject Disambiguation Approach and Library Records Dataset]].

### Q6. How are records represented and who cataloged them?
> [!tip]- Answer
> > Each record is JSON-LD linked data with title plus abstract averaging 100-150 tokens, plus creator, publisher, place, and date as persistent URIs using Dublin Core, BIBO, and RDA vocabularies. GND subject tags sit under dcterms:subject linking to authority identifiers, for example Ergodentheorie and Hyperbolische Geometrie on a conference record. Cataloging was expert-curated by 17 TIB subject specialists over 28 domains, averaging three GND subjects per record with a range of 1-39 and dominance by Books at 73.65%. See [[wiki/04-subject-disambiguation-approach|Subject Disambiguation Approach and Library Records Dataset]].

### Q7. What long-tail sparsity and split-overlap statistics characterize the subject space?
> [!tip]- Answer
> > From nearly 200,000 GND Sachbegriff subjects, only 41,218 unique subjects appear in the dataset and just 6,164 occur in all three splits, evidencing pronounced long-tail sparsity. Jaccard overlap is about 0.36 (Train-Dev 0.3687, Train-Test 0.3608, Dev-Test 0.3668) while weighted Tanimoto is lower at 0.2064/0.2530/0.3771, showing shared subjects occur at different rates. KL divergence spans 2-5 nats with JSD 0.16/0.18/0.26 and chi-squared about 37k-49k at p less than 0.001, so models must handle uneven frequencies and shift. See [[wiki/05-representative-multi-domain-examples|Representative Multi-Domain Examples and Subject-Space Characterization]].

### Q8. What did the polysemy analysis find and how is the XMTC task framed?
> [!tip]- Answer
> > Exact-string polysemy across distinct GND identifiers is rare at 65 occurrences (0.03%) for preferred labels, rising to 2,181 (0.52%) with alternate labels, mostly terminological reuse rather than true sense ambiguity. At cosine 0.90 over 203,763 subjects, Gemma-300m and Jina-v2-DE give sparse graphs with mean degree 0.11-0.15 while E5-small gives dense neighborhoods with name-view mean 38.77, overstating polysemy. The task is to retrieve up to 20 GND subjects per title-plus-abstract record ranked by confidence and scored primarily with nDCG at k. See [[wiki/05-representative-multi-domain-examples|Representative Multi-Domain Examples and Subject-Space Characterization]].

### Q9. How do the System 2 and System 3 pipelines work and what nDCG@5 do they score?
> [!tip]- Answer
> > System 2 retrieves same-language similar training documents, few-shot prompts Ministral-8B-Instruct for free keywords, maps them with BGE-M3 via hybrid HNSW plus BM25 to GND, then ranks with Llama-3.1-8B-Instruct on a 0-10 scale without any fine-tuning. System 3 combines LLMs with traditional XMTC via ANNIF: translation to monolingual collections with gemma-3-4b-it and aya-expanse-8b, four synthetic records per original, Omikuji Bonsai plus MLLM plus XTransformer ensembles, and Mistral-Small-3.1-24B reranking with bilingual merging. On the test set System 2 scores nDCG@5 0.4919 as the untrained baseline while System 3 scores 0.6020, with librarian feedback setting k equals 20. See [[wiki/06-ndcg-evaluation-scores|nDCG Evaluation Scores Across Systems and Settings]].

### Q10. What did record-type, language, and librarian spot-check results show?
> [!tip]- Answer
> > By record type at nDCG@5 System 1 leads only on articles while System 3 leads the other four types, and by language System 1 is strongest on English while Systems 2 and 3 do better on German. Librarians spot-checked 10 records each in five domains, marking each prediction Y correct, I technically correct but irrelevant, or N incorrect under Case 1 (Y plus I correct) and Case 2 (Y only). The Case 1 versus Case 2 gap shows systems capture topical proximity but over-transfer co-occurring labels, fail GND mapping, and prefer broad terms over exact matches. See [[wiki/06-ndcg-evaluation-scores|nDCG Evaluation Scores Across Systems and Settings]].

### Q11. What prior literature groups does the references section cite?
> [!tip]- Answer
> > It cites XMTC methods including DiSMEC, sparse local embeddings, FastXML, Parabel, Bonsai, the extreme classification repository, and transformer approaches by Chang and Liu. It cites embeddings and retrieval work including BGE-M3, 8192-token bilingual embeddings, EmbeddingGemma, MPNet, HNSW, and BM25. It cites subject-indexing shared tasks SemEval-2025 LLMs4Subjects and GermEval-2025 systems plus library systems Annif, Agrovoc, AGRIS 2.0, Europeana, and EHRI datasets. See [[wiki/07-related-work-and-references|Related Work and References]].

### Q12. What fusion and mapping failure mechanisms explain System 1 and System 2 errors on 50 test documents?
> [!tip]- Answer
> > System 1 on 50 documents with 161 gold subjects has 56.5% false-negative rate at k equals 20 and 73.2% at top-5, with 79 FNM plus 41 FNC where 34.1% retrieved a close synonym and 65.8% were absent. Its OROR mechanism lets document-to-document distances outrank document-to-subject distances so ontological hits like AWACS at rank 22 are fused out, while FPAR carries over all tags from the nearest training record such as Sonar. System 2 produced 176 suggestions with 110 false positives of which 43 were truly erroneous, split into MEU unknown-in-GND like Spoofing to betruegen and MEA ambiguous-in-GND like Adaption to Anpassung instead of Adaptation (Literatur). See [[wiki/08-references-and-prior-systems|System 1 and System 2 Detailed Error Analysis]].

### Q13. What do the detailed System 2 and System 3 output examples reveal about low-frequency subjects?
> [!tip]- Answer
> > For record 3A1007389885 the gold has six subjects including AWACS, Bordradar, and Taehuschung (Militaer), while LLM suggestions Spoofing and Luftfahrtradar are close but unknown in GND and map to wrong entities, with 11 MEU and 5 MEA among 43 truly erroneous suggestions. System 3 on 50 documents predicts 250 top-5 terms against 161 gold subjects for 91 true positives and 70 false negatives split into 61 FNM including 25 FNM5 plus 9 FNC. For record 3A168734406X all five gold subjects have train frequencies 0-4, and Figure 5 shows false negatives dominate bins 0, 1, and 4-7 because only MLLM among the three ensemble members can predict zero-shot subjects. See [[wiki/09-system-output-examples|System Output Examples for Qualitative Analysis]].

### Q14. (Evaluation) Would you recommend the hybrid ANNIF System 3 over untrained LLM pipelines for practical GND subject indexing?
> [!tip]- Answer
> > Recommend System 3 for deployment because its nDCG@5 of 0.6020 clearly beats System 2 at 0.4919 and it leads across most record types, languages, and librarian-judged domains through translation, augmentation, ensemble training, and reranking. Prefer untrained LLM pipelines only for no-training baselines or rapid prototyping where fine-tuning cost is prohibitive. For real cataloging assistance, adopt the hybrid design but add embedding-based low-frequency coverage, stricter GND mapping filters, and hierarchy-aware usefulness evaluation. See [[wiki/06-ndcg-evaluation-scores|nDCG Evaluation Scores Across Systems and Settings]].
