---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject

### Q1. What is the LLMs4Subjects shared task, its input/output, and its catalog and taxonomy?
> [!tip]- Answer
> > LLMs4Subjects asks LLM-based systems to recommend a top-k ranked list of GND subjects from a record's title and abstract, covering English and German scientific and technical records. It is defined on the TIBKAT open-access subset of about 100,000 records drawn from 5.7 million TIBKAT records as of March 2025. Records are annotated with the Gemeinsame Normdatei (GND) integrated authority file regardless of full-text language. See [[wiki/01-task-overview-and-research-questions|Task Overview and Research Framing]].

### Q2. What prior automated classification approaches frame the task, and what is the ANNIF toolkit?
> [!tip]- Answer
> > Prior work includes Springer's CSO classifier using syntactic and semantic analysis of titles, abstracts, and keywords against the Computer Science Ontology, plus citation metadata, topic modeling, embeddings, deep learning, and citation analysis. LLM use for subject classification remains largely unexplored despite established NLP use in digital libraries. ANNIF from the National Library of Finland trains traditional ML models on a chosen taxonomy and metadata, performs well on papers and books but struggles on older or diverse material, and is adopted by several national libraries. See [[wiki/01-task-overview-and-research-questions|Task Overview and Research Framing]].

### Q3. What are the four research questions and the planned second iteration of LLMs4Subjects?
> [!tip]- Answer
> > RQ1 compares multilingual versus monolingual models on bilingual tagging, RQ2 tests training data size and diversity effects, RQ3 contrasts RAG approaches versus finetuning, and RQ4 compares small versus large language models. A key observation is that LLM advantages over traditional ML for subject indexing remain debatable. The planned second iteration therefore focuses on energy- and compute-efficient LLMs. See [[wiki/02-background-dataset-construction|Background and Dataset Construction]].

### Q4. How was the official 123,589-record corpus built from the TIBKAT query?
> [!tip]- Answer
> > The reproducible TIBKAT query for records with abstracts and GND indexing returned 189,665 records across nine media types, dominated by Book (136,434) and Thesis (31,859), with 48 detected languages led by German (108,637) and English (76,735). The official corpus retained only German and English records and excluded the four least-represented media types, yielding 123,589 records. Excluded data is kept as supplementary data and the final dataset is on GitHub. See [[wiki/02-background-dataset-construction|Background and Dataset Construction]].

### Q5. How does expert GND cataloging at TIB motivate LLM assistance?
> [!tip]- Answer
> > Seventeen expert subject specialists covering 28 disciplines assign GND keywords from title, abstract, and full text under descriptive plus subject cataloging, working collaboratively across libraries and networks. TIB adds around 15,000 new titles per month, making cataloging labor-intensive. LLM integration aims to boost efficiency, partially automate workflows, and improve usability while maintaining quality. See [[wiki/03-annotation-task-setup-collections|Annotation workflow, dataset collections, and task setup]].

### Q6. What are the all-subjects and tib-core collections and the task setup?
> [!tip]- Answer
> > The all-subjects collection covers the full open-source collection with 81,937 train and 13,666 dev records over a 204,739-subject GND taxonomy. The tib-core subset keeps only records with at least one TIB core-domain subject, with 41,902 train and 6,980 dev records over 79,427 subjects across 14 domains. Setup ran four months from October 2024 to January 2025 with a website, Google Group, and email support, drawing 33 DIP teams of which 14 submitted outputs and 12 wrote system papers. See [[wiki/03-annotation-task-setup-collections|Annotation workflow, dataset collections, and task setup]].

### Q7. Which teams topped Table 2 and what did Annif, DNB-AI, DUTIR831, and RUC Team do?
> [!tip]- Answer
> > Annif combined LLM synthetic data with an XMTC classifier ensemble (1st all-subjects, 2nd tib-core, 4th qualitative), DUTIR831 used synthesis, GND distillation, and supervised finetuning with Qwen2.5-72B-Instruct (2nd, 4th, 2nd), and RUC Team retrieved similar records as candidates with Arctic-Embed 2.0 and ChatGLM 4 (3rd, 1st, 3rd). DNB-AI used few-shot prompting over a seven-model LLM ensemble with no tib-core entry yet ranked 1st qualitatively. Rankings span quantitative all-subjects and tib-core plus qualitative review. See [[wiki/04-participant-systems-overview|Participant Systems Overview]].

### Q8. How do the Jim, LA²I²F, and TartuNLP systems work?
> [!tip]- Answer
> > Jim ensembles four BERT models (German cased/uncased, multilingual, ModernBERT base) finetuned on TIBKAT and GND data, ranking by summed confidence scores. LA²I²F fuses analogical transfer of labels from similar documents with ontology-based GND-concept matching via MPNet embeddings. TartuNLP retrieves candidates with a multilingual-e5-large-instruct bi-encoder then reranks with a finetuned mdeberta-v3-base cross-encoder. See [[wiki/04-participant-systems-overview|Participant Systems Overview]].

### Q9. What is the Milvus three-stage retrieve, rerank, and refine pipeline?
> [!tip]- Answer
> > The pipeline finetunes stella-en-400M-v5 with Multiple Negatives Ranking Loss for Milvus vector retrieval. A granite-embedding-125m cross-encoder reranks the top 100 candidates before LLM processing. Llama-3.2-1B then filters the reranked list to the top 50 via prompt-based selection. See [[wiki/05-retrieval-rerank-refine-systems|Retrieval, Rerank and Refine Systems]].

### Q10. How do NBF Burst Attention, RUC Team, and TartuNLP differ in retrieval design?
> [!tip]- Answer
> > NBF treats each embedding dimension as a token in lightweight Burst Attention trained with margin ranking loss plus an MLP, then selects top-k by cosine similarity. RUC Team prioritizes speed and scalability with Arctic-Embed 2.0 cross-lingual embeddings, Faiss inner-product search, and reranking by document similarity, term position, and title or abstract occurrence. TartuNLP's bi-encoder plus cross-encoder nearly doubles recall versus the bi-encoder alone, confirming reranking value. See [[wiki/05-retrieval-rerank-refine-systems|Retrieval, Rerank and Refine Systems]].

### Q11. What is the quantitative leaderboard metric and who led each collection?
> [!tip]- Answer
> > Systems are ranked by average recall@k over k=5 to 50, with precision@k, recall@k, and F1@k reported at each cutoff and practical use targeting k of 5-10 up to 20. All-subjects leaders were Annif, DUTIR831, and RUC Team, while tib-core leaders were RUC Team, Annif, and LA²I²F with DUTIR831 fourth. Top teams predicted over half of gold annotations, and LA²I²F looked stronger on the smaller tib-core taxonomy. See [[wiki/06-quantitative-leaderboard-ablations|Shared Task Leaderboard Results]].

### Q12. Why is precision@k structurally capped, and what did record-type and language ablations show?
> [!tip]- Answer
> > Precision@k divides correct predictions by k, but TIBKAT records average about five true GND subjects, so perfect prediction still gives only 0.5 precision at k=10 and precision necessarily falls at larger k. Articles had the highest recall@5 while theses were weakest, with RUC Team strong on article precision and LA²I²F's tib-core boost coming from article precision. German versus English showed no major gap except RUC Team slightly better on German and LA²I²F on English. See [[wiki/06-quantitative-leaderboard-ablations|Shared Task Leaderboard Results]].

### Q13. How did qualitative librarian review work, and why did DNB-AI-Project win it?
> [!tip]- Answer
> > Specialists labeled top-20 GND codes on 122 shared records as Y (correct), I (irrelevant but technically correct), or N/Blank, scoring case 1 (Y+I correct) and case 2 (only Y correct) with average P@20, R@20, and F1@20. The top four ranked consistently across both cases, with the remainder focusing on the stricter case 2. DNB-AI-Project won on precision with a purely LLM-based ensemble plus few-shot prompting and no finetuning, supporting the premise that LLMs can generalize without extensive tuning. See [[wiki/07-qualitative-evaluation-findings|Qualitative Evaluation Findings]].

### Q14. What domain patterns and GPT-4o baseline result emerged from qualitative analysis?
> [!tip]- Answer
> > Computer Science had the highest average recall while most teams struggled on Engineering and Traffic Engineering, and Homa and last_minute had no predictions for Linguistics and Literature Studies, with DNB-AI-Project and RUC Team most consistent across domains. Architecture showed top-two precision despite recall differences. The GPT-4o Assistant-API baseline retrieving 50 GND subjects via vector stores suffered schema and GND-code formatting failures and ranked below participants, showing general-purpose RAG needs specialized robust design. See [[wiki/07-qualitative-evaluation-findings|Qualitative Evaluation Findings]].

### Q15. What does the References Part 1 span cover for system, retrieval, and indexing literature?
> [!tip]- Answer
> > It lists SemEval-2025 Task 5 system papers including DNB-AI LLM-ensemble, LA²I²F embedding and ontology reasoning, last_minute RAG, silp_nlp, and Annif augmented XMTC. Foundational retrieval references include RAG (Lewis et al. 2020), Sentence-BERT, Nomic Embed, jina-embeddings-v3, plus DPO, BurstAttention, and AutoTrain. Ontology and indexing entries cover OntoAligner, the CSO Classifier, Medelyan's thesis, and topic-modeling for metadata. See [[wiki/08-references-part1|References Part 1: Giglou / D'Souza Through Tian Entries]].

### Q16. (Evaluation) Would you recommend a retrieval-plus-rerank pipeline with synthetic data over a generic GPT-4o Assistant-API baseline for GND subject tagging?
> [!tip]- Answer
> > Recommend the specialized pipeline because top teams paired cross-lingual embeddings with Faiss or Milvus search, cross-encoder reranking, and synthetic or distilled training to top both quantitative recall and librarian-judged precision. Prefer it especially for bilingual TIBKAT records and large taxonomies where the generic baseline produced inconsistent JSON and malformed GND codes. Use the generic Assistant-API approach only for quick prototyping, not production tagging. See [[wiki/09-references-part2|References (Part 2) and Appendices A–D]].
