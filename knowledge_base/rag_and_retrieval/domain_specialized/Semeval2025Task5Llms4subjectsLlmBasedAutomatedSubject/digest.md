> [[index|Wiki]] | [[summary|Summary]]
# SemEval-2025 Task 5: LLMs4Subjects - LLM-based Automated Subject — Digest

## 1. [[wiki/01-task-overview-and-research-questions|Task Overview and Research Framing]]
**In one sentence:** SemEval-2025 Task 5 (LLMs4Subjects) is a shared task on LLM-based automated top-k subject tagging of English and German scientific/technical records from the TIBKAT open-access catalog using the GND taxonomy, evaluated by quantitative metrics and specialist qualitative assessment.
## Key points
- The task requires LLM-based systems to recommend top-k GND subjects for scientific and technical records in English and German.
- Evaluation combines quantitative metrics (precision, recall, F1-score) with qualitative assessments by subject specialists.
- Reported results highlight the effectiveness of LLM ensembles, synthetic data generation, and multilingual processing for digital-library classification.
- The task is defined on the TIB (Leibniz Information Centre for Science and Technology) catalog TIBKAT, which holds 5.7 million records as of March 2025, with the task focusing on the ~100,000-record open-access subset of technical reports, publications, and books.
- Records are consistently annotated with subject terms from the Gemeinsame Normdatei (GND), the integrated authority file and subject taxonomy used in the German library system.
- Prior automated approaches cited include Springer's CSO classifier using syntactic and semantic analysis of abstracts, titles, and keywords against the Computer Science Ontology, plus citation metadata, topic modeling, embeddings, deep learning, and citation analysis — while LLM use for subject classification remains largely unexplored.
- The ANNIF toolkit (https://annif.org/), developed by the National Library of Finland, supports training multiple traditional ML algorithms on a chosen taxonomy and metadata with command-line, web, and REST API interfaces, performs well on scientific papers and books but struggles with older or diverse materials such as Q&A pairs or Finnish Wikipedia, and has been adopted by Sweden's National Library, the Leibniz Information Centre for Economics, and the German National Library.

## 2. [[wiki/02-background-dataset-construction|Background and Dataset Construction]]
**In one sentence:** The task builds a German/English GND subject-tagging benchmark from TIB's large collections to improve accessibility and discoverability, using 123,589 TIBKAT records filtered from 189,665 and framed by four research questions on multilinguality, data size, RAG vs finetuning, and model efficiency.
## Key points
- Task motivation is stated as "large collections, enhancing the accessibility and discoverability of information," with solutions serving "as a benchmark for applying LLMs in digital library systems."
- TIB (Leibniz Information Centre for Science and Technology and University Library) is Germany's national library for science and technology, covering Architecture, Chemistry, Computer Science, Mathematics, and Physics, plus audiovisual media and research data.
- TIBKAT open-access subset combines library-catalog bibliographic data in science and technology, metadata from freely available electronic collections, and AV-Portal thumbnail metadata, released under CC0 1.0 Universal Public Domain Dedication.
- GND (Gemeinsame Normdatei, "integrated authority file") is an international authority file used primarily by German-speaking libraries for persons, corporate bodies, conferences, geographic locations, subject headings, and works; only subject-heading (Sachbegriff) records are used, available under CC0.
- Source query to TIBKAT for records with abstracts and GND subject indexing returned 189,665 records spanning nine media types, with Book (136,434) and Thesis (31,859) dominant, and 48 detected languages led by German (108,637) and English (76,735).
- Official corpus retains only German and English records and excludes the four least-represented media types, yielding 123,589 records; excluded data is kept as supplementary data at https://github.com/jd-coderepos/llms4subjects/tree/main/shared-task-datasets.
- Key observation framing the work is that "the advantages of LLMs over traditional machine learning algorithms for subject indexing remain debatable (Kluge and Kähler, 2024)," with a planned second iteration themed on "energy- and compute-efficient LLMs."

## 3. [[wiki/03-annotation-task-setup-collections|Annotation workflow, dataset collections, and task setup]]
**In one sentence:** TIB's expert GND subject cataloging motivates the LLMs4Subjects task, which asks systems to rank top-k GND subjects from title and abstract over bilingual all-subjects (81,937 train / 13,666 dev, 204,739 subjects) and tib-core (41,902 train / 6,980 dev, 79,427 subjects) collections with setup support from October 2024 to January 2025.
## Key points
- 17 expert subject specialists covering 28 disciplines — including Architecture, Chemistry, Electrical Engineering, Mathematics, and Traffic Engineering — perform the GND subject cataloging described in the chunk.
- Subject librarians assign GND keywords from title, abstract, and full text under descriptive plus subject cataloging, working collaboratively across libraries and national library networks; Germany uses GND for cataloging literature.
- TIB adds around 15,000 new titles each month, making subject cataloging labor-intensive and motivating LLM integration to boost efficiency, partially automate workflows, and improve usability while maintaining quality.
- The task input is a record's title and abstract, the output a customizable top-k ranked list of GND subjects, with bilingual (English and German) semantic processing required.
- The all-subjects collection comprises the full TIBKAT open-source collection with 81,937 training and 13,666 development records, paired with a GND taxonomy of 204,739 subjects.
- The tib-core subset contains only records with at least one GND subject from TIB core domains: 41,902 training and 6,980 development records across 14 domains, paired with a refined taxonomy of 79,427 subjects.
- Task setup included a website, Google Group, direct email support, an organizing team of two Computer Scientists and three TIB subject specialists, a four-month timeline (October 2024–January 2025), 33 DIP teams, 14 teams submitting outputs, and 12 contributing system description papers.

## 4. [[wiki/04-participant-systems-overview|Participant Systems Overview]]
**In one sentence:** Table 2 overviews 12 teams' methods, LLMs/embeddings used, and rankings across all-subjects, tib-core, and qualitative evaluations, with detail fragments on contrastive retriever fine-tuning and the Jim, LA²I²F, and last_minute systems.
## Key points
- Annif used LLM-based synthetic data generation plus XMTC traditional classifier ensemble with Llama-3.1-8B-Instruct, ranking 1st all-subjects, 2nd tib-core, 4th qualitative.
- DNB-AI used few-shot prompting to an LLM ensemble of seven models (Llama-3.2-3B-Instruct, Llama-3.1-70B-Instruct, Mistral-7B-v0.1, Mixtral-8x7B-Instruct-v0.1, OpenHermes-2.5-Mistral-7B, Teuken-7B-instruct-research-v0.4, Llama-3.1-8B-Instruct), ranking 4th all-subjects, N/A tib-core, 1st qualitative.
- DUTIR831 used synthetic data generation, GND knowledge distillation, and supervised finetuning with Qwen2.5-72B-Instruct, ranking 2nd all-subjects, 4th tib-core, 2nd qualitative.
- RUC Team retrieved pre-indexed similar records and used their subject tags as candidates with Arctic-Embed 2.0, Llama-8B, and ChatGLM 4 (130B), ranking 3rd all-subjects, 1st tib-core, 3rd qualitative.
- Jim used a BERT model ensemble (German cased/uncased, multilingual, ModernBERT base) finetuned on TIBKAT and GND data, ranking 7th all-subjects, N/A tib-core, 5th qualitative.
- LA²I²F transferred concepts from similar documents plus concept similarity to target using Llama-3.1-8B as baseline and all-mpnet-base-v2 Sentence Transformer, ranking 6th all-subjects, 3rd tib-core, 8th qualitative.
- TartuNLP used bi-encoder candidate retrieval plus finetuned cross-encoder re-ranking with multilingual-e5-large-instruct and mdeberta-v3-base, ranking 8th all-subjects, 7th tib-core, 7th qualitative.
- Homa, last_minute, NBF, silp_nlp, and YNU-HPCC cover RAG-based ranking, rank-rerank-refine, finetuned embeddings, and sentence-transformer similarity with ranks ranging from 9th–11th all-subjects and 6th–12th qualitative as listed in Table 2.

## 5. [[wiki/05-retrieval-rerank-refine-systems|Retrieval, Rerank and Refine Systems]]
**In one sentence:** This chunk describes retrieval-centric systems that combine finetuned multilingual embeddings with Milvus/Faiss vector search, cross-encoder or Burst-Attention reranking, and LLM filtering, plus a cross-team synthesis of winning strategies.
## Key points
- One system uses Milvus vector database retrieval in three steps: finetuned stella-en-400M-v5 with Multiple Negatives Ranking Loss, granite-embedding-125m cross-encoder reranking of the top 100, and Llama-3.2-1B prompt-based filtering to the top 50.
- One system uses JinaAi/jina-embeddings-v3, a multilingual model supporting 89 languages, for English and German text with cosine similarity, reporting superior results over distiluse sentence transformers.
- NBF introduces Burst Attention, treating each embedding dimension as a token to capture inter-dimensional dependencies, trained with margin-based ranking loss plus an MLP refinement and top-k cosine-similarity search.
- RUC Team prioritizes accuracy, speed, and scalability over heavy LLM inference with Arctic-Embed 2.0 cross-lingual embeddings, Faiss inner-product nearest-neighbor search, and reranking by document similarity, term position, and title/abstract occurrence.
- TartuNLP retrieves a coarse candidate set with multilingual-e5-large-instruct bi-encoder then refines with a finetuned mdeberta-v3-base cross-encoder, nearly doubling recall versus the bi-encoder alone.
- YNU-HPCC finetunes multilingual sentence-BERT models (paraphrase-multilingual-MiniLM, -mpnet, mpnet-base) with contrastive loss and tests Balanced Positive-Negative Sampling via multi-label versus 1:1 single-label sampling.
- Leading teams Annif, DNB-AI, DUTIR831, RUC Team, and Jim shared three strategies — model ensembles, synthetic training data generation, and multilingual language models — while DUTIR831 and RUC Team used very large LLMs (Qwen2.5-72B-Instruct and ChatGLM 4 at 130B) versus 8B or fewer elsewhere.

## 6. [[wiki/06-quantitative-leaderboard-ablations|Shared Task Leaderboard Results]]
**In one sentence:** The shared task ranked systems on two leaderboards — quantitative (average recall@k over k=5–50) topped by Annif/DUTIR831/RUC Team on all-subjects and RUC Team/Annif/LA2 I2 F on tib-core, and qualitative librarian review (122 records, Y/I/N labels) topped by DNB-AI/DUTIR831/RUC Team — with record-type and language breakdowns showing articles easiest, theses hardest, and no major de/en gap.
## Key points
- Two leaderboards were provided: 1) quantitative results and 2) qualitative results, with detailed leaderboards released on the shared-task website.
- Primary quantitative ranking metric was average recall across k=5 to 50 (precision@k, recall@k, F1-score@k evaluated at k=5, 10, 15, ..., 50); systems should predict relevant subjects at lower k, ideally 5–10 with maximum 20.
- Top three by average recall for all-subjects were Annif, DUTIR831, and RUC Team; for tib-core they were RUC Team, Annif, and LA2 I2 F, with DUTIR831 fourth on tib-core and top all-subjects teams maintaining strong tib-core rankings.
- Top teams consistently predicted over half of the subject annotations in both collections; LA2 I2 F ranking third on tib-core appeared more effective on the smaller tib-core taxonomy.
- At record-type level most systems achieved high recall@5 for articles in both collections, books/conference papers/reports were similar, and theses were weakest; RUC Team had consistently high precision on articles, and LA2 I2 F's tib-core boost came from article precision second only to RUC despite comparable recall.
- At language level recall and precision showed no significant de vs en difference across teams, except RUC Team slightly better on de and LA2 I2 F better on en.
- Qualitative review covered 122 test records common to all-subjects and tib-core (10 records from each of 14 classifications), extracting top-20 GND codes labeled Y/I/N-Blank, with case 1 (Y+I correct) and case 2 (only Y correct) scored as average P@20, R@20, F1@20; top 4 ranked consistently across both cases.
- Precision@k is structurally capped because TIBKAT records average ~5 true GND subjects (perfect prediction still only 0.5 precision at k=10), so precision "would never amount to one and heavily penalizes actual system performance" yet was included for comparison.

## 7. [[wiki/07-qualitative-evaluation-findings|Qualitative Evaluation Findings]]
**In one sentence:** Qualitative librarian evaluation on 122 shared records (k=5 to 20) ranks DNB-AI-Project first on precision with a purely LLM-based ensemble plus few-shot prompting without fine-tuning, keeps DUTIR831, RUC Team and Annif in the top four, and shows domain unevenness alongside a GPT-4o Assistant-API baseline that ranked below participants.
## Key points
- The qualitative remainder focuses on case 2, where only Y labels are treated as correct.
- Results cover 122 evaluated records shared across all-subjects and tib-core, so they do not distinguish between the two collections; silp_nlp was not evaluated qualitatively because it was submitted after the deadline.
- Figure 3 reports six metrics — P@5, R@5, F1@5, Avg. P@k, Avg. R@k, and Avg. F1@k — with k ranging from 5 to 20 in the qualitative setting.
- DNB-AI-Project emerged as the best-performing system in qualitative evaluations while DUTIR831, RUC Team, and Annif remained among the top four from the quantitative leaderboard.
- Precision measured the proportion of predicted subjects marked correct by subject librarians, while recall was adjusted to account for newly identified correct subjects not present in the gold standard.
- DNB-AI-Project achieved high precision among the top 20 recalled subjects using a purely LLM-based approach with an ensemble of LLMs and few-shot prompting requiring no fine-tuning.
- Among 14 evaluated domains, Computer Science (inf) had the highest average recall, Homa and last_minute had no predictions for Linguistics (lin) and Literature Studies (lit), most teams struggled with Engineering (tec) and Traffic Engineering (ver), and DNB-AI-Project and RUC Team were consistent across all domains while Architecture (arc) showed top-2 precision.
- The GPT-4o via Assistant API baseline retrieved 50 GND subjects per TIBKAT record from OpenAI vector stores with a strict-JSON exactly-50-tags prompt, suffered inconsistent schema and improperly formatted GND codes requiring repeated runs, and ranked below participant submissions.

## 8. [[wiki/08-references-part1|References Part 1: Giglou / D'Souza Through Tian Entries]]
**In one sentence:** This chunk is a bibliography span listing reference entries from Giglou / D'Souza and Glowacka-Musial through Suominen, Thakur, Salfinger and Tian, dominated by SemEval-2025 Task 5 system papers, retrieval/embedding methods, and automated subject-indexing literature.
## Key points
- The chunk contains only bibliography entries, with no methods, results, or argumentative claims beyond citation metadata.
- It lists three subject-indexing system papers for SemEval-2025 Task 5: Kluge and Kähler (2025) Dnb-ai-project LLM-ensemble, Snidaro (2025) La²i²f embedding/ontology reasoning, and Sarlak and Ansari (2025) Last minute RAG system.
- It lists two Annif-family entries: Suominen (2019) Annif DIY automated subject indexing and Suominen, Inkinen and Lehtinen (2022) Annif and Finto AI, plus Suominen et al. (2025) Annif at SemEval-2025 Task 5.
- It lists foundational retrieval/embedding references: Lewis et al. (2020) Retrieval-Augmented Generation, Reimers and Gurevych (2019) Sentence-BERT, Nussbaum et al. (2024) Nomic Embed, and Sturua et al. (2024) jina-embeddings-v3.
- It lists ontology/topic-indexing references: Giglou et al. (2025) OntoAligner toolkit, Salatino et al. (2019) CSO Classifier, Medelyan (2009) thesis on automatic topic indexing, and Glowacka-Musial (2022) topic modeling for descriptive metadata.
- It lists adjacent SemEval and NLP entries: Mao, Wang and Zhang (2025) Ynu-hpcc at SemEval-2025 Task 7, Karras, Kluge and Kähler (2024) few-shot prompting for German medical book titles, Singh, Goyal and Tiwary (2025) silp_nlp subject recommendation, Rafailov et al. (2023) DPO, Sun et al. (2024) BurstAttention, Small, Boyack and Klavans (2014) emerging topics, Mahdi and Joorabchi (2011) citation-metadata classification, Ružička and Sojka (2021) math-aware classification, and Thakur (2024) AutoTrain.
- The final two entries are truncated in the chunk: Salfinger et al. and Tian et al. entries are cut off mid-citation.

## 9. [[wiki/09-references-part2|References (Part 2) and Appendices A–D]]
**In one sentence:** This chunk gives the bibliography tail from Hu et al. through Zhang et al. plus Appendices A–D covering TIBKAT media-type definitions, the 48-language distribution, GND usage and synonym practice, and the ANNIF pilot task with ~0.65 F1.
## Key points
- Bibliography tail lists seven entries: Hu Run Dong et al. 2025a (RUC Team similar-records matching), Tian et al. 2025b (Dutir831 multi-stage LLM, pp. 367–376), Wang et al. 2024 (multilingual E5, arXiv:2402.05672), Yang et al. 2024 (Qwen2.5, arXiv:2412.15115), Yu et al. 2022 (PECOS, JMLR 23(98):1–32), Yu et al. 2024 (Arctic-embed 2.0, arXiv:2412.04506), and Zhang et al. 2024 (Jasper and Stella, arXiv:2412.19048).
- Appendix A defines seven TIBKAT media types: Book, Thesis, Conference, Report, Article, Collection, and AudioVisualDocument, each with a one-paragraph definition.
- Appendix B reports 48 languages in TIBKAT with abstracts, dominated by German (108637) and English (76735), then French (1741), Indonesian (945), Spanish (311), Italian (294), Dutch (167), and a long tail down to single records (Korean: 1; Russian: 1).
- Appendix C states all GND terms are usually in German and every TIB record regardless of language is described by them, with English preferred names possible and German names then listed under synonyms.
- Appendix C states synonyms are important for subject classification because many relevant terms are listed under synonyms, which are not always synonyms in a strong sense as term meanings shift and large corrections are rarely realized.
- Appendix C points to GND-Explorer (https://explore.gnd.network/), OGND (https://swb.bsz-bw.de/), and the LLMs4Subjects GND guide at https://github.com/jd-coderepos/llms4subjects/tree/main/gnd-how-to, noting term class saz (Sachbegriff/Topical term) is used versus swg (geographical terms).
- Appendix D states ANNIF has been used in TIB production code since start of 2024 for assigning TIB-portal records to 28 subjects, using only titles and publishers where abstracts/fulltexts are inaccessible, with overall F1 ≈ 0.65 on 14 incrementally trained subjects and little English-vs-German difference.

## The argument in five moves
1. Large-scale bilingual library cataloging at TIB motivates an LLM benchmark: 15,000 new titles per month and 5.7M TIBKAT records make expert GND indexing labor-intensive, so the task defines top-k GND tagging from title plus abstract as both a practical aid and a shared evaluation.
2. A filtered real-world corpus grounds the comparison: 189,665 TIBKAT records with abstracts and GND indexing are reduced to 123,589 German/English records, then split into the full all-subjects collection (81,937 train / 13,666 dev, 204,739 subjects) and the focused tib-core subset (41,902 train / 6,980 dev, 79,427 subjects across 14 core domains).
3. Twelve teams converge on retrieval-centric, ensemble, and augmented designs — XMTC ensembles with synthetic data, few-shot LLM ensembles, distillation plus LoRA/DPO fine-tuning, similar-record matching with cross-lingual embeddings and Faiss/Milvus search, and bi-encoder plus cross-encoder or Burst-Attention reranking with LLM refinement.
4. Dual evaluation separates ranking skill from librarian-judged quality: quantitative average recall@k crowns Annif, DUTIR831 and RUC Team on all-subjects and RUC Team, Annif and LA²I²F on tib-core with articles easiest, theses hardest and no major de/en gap, while qualitative review of 122 records crowns the fine-tuning-free DNB-AI-Project ensemble on precision ahead of DUTIR831, RUC Team and Annif.
5. The synthesis is pragmatic rather than triumphalist: multilingual training, synthetic data, and retrieval-augmented pipelines help and small well-engineered systems often rival very large LLMs, yet LLM advantages over traditional methods remain debatable and the GPT-4o Assistant-API baseline fails on reliability — motivating a second edition on energy- and compute-efficient LLMs.
