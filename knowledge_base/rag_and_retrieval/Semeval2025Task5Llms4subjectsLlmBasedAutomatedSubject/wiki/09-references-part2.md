> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# References (Part 2) and Appendices A–D
**In one sentence:** This chunk gives the bibliography tail from Hu et al. through Zhang et al. plus Appendices A–D covering TIBKAT media-type definitions, the 48-language distribution, GND usage and synonym practice, and the ANNIF pilot task with ~0.65 F1.
## Key points
- Bibliography tail lists seven entries: Hu Run Dong et al. 2025a (RUC Team similar-records matching), Tian et al. 2025b (Dutir831 multi-stage LLM, pp. 367–376), Wang et al. 2024 (multilingual E5, arXiv:2402.05672), Yang et al. 2024 (Qwen2.5, arXiv:2412.15115), Yu et al. 2022 (PECOS, JMLR 23(98):1–32), Yu et al. 2024 (Arctic-embed 2.0, arXiv:2412.04506), and Zhang et al. 2024 (Jasper and Stella, arXiv:2412.19048).
- Appendix A defines seven TIBKAT media types: Book, Thesis, Conference, Report, Article, Collection, and AudioVisualDocument, each with a one-paragraph definition.
- Appendix B reports 48 languages in TIBKAT with abstracts, dominated by German (108637) and English (76735), then French (1741), Indonesian (945), Spanish (311), Italian (294), Dutch (167), and a long tail down to single records (Korean: 1; Russian: 1).
- Appendix C states all GND terms are usually in German and every TIB record regardless of language is described by them, with English preferred names possible and German names then listed under synonyms.
- Appendix C states synonyms are important for subject classification because many relevant terms are listed under synonyms, which are not always synonyms in a strong sense as term meanings shift and large corrections are rarely realized.
- Appendix C points to GND-Explorer (https://explore.gnd.network/), OGND (https://swb.bsz-bw.de/), and the LLMs4Subjects GND guide at https://github.com/jd-coderepos/llms4subjects/tree/main/gnd-how-to, noting term class saz (Sachbegriff/Topical term) is used versus swg (geographical terms).
- Appendix D states ANNIF has been used in TIB production code since start of 2024 for assigning TIB-portal records to 28 subjects, using only titles and publishers where abstracts/fulltexts are inaccessible, with overall F1 ≈ 0.65 on 14 incrementally trained subjects and little English-vs-German difference.
---
## Bibliography tail
**Covers:** chunk pp. 12–13 reference entries

| Entry | Verbatim citation detail |
| --- | --- |
| Hu Run Dong, Chen Tao, and Jia Jun Zhi. 2025a. | "RUC Team at SemEval-2025 Task 5: Fast Automated Subject Indexing: A Method Based on Similar Records Matching and Related Subject Ranking. In Proceedings of the 19th International Workshop on Semantic Evaluation (SemEval-2025), Vienna, Austria. Association for Computational Linguistics." |
| Yicen Tian, Erchen Yu, Yanan Wang, Dailin Li, jiaqi yao, Hongfei LIN, Linlin Zong, and Bo Xu. 2025b. | "Dutir831 at semeval-2025 task 5: A multi-stage llm approach to gnd subject assignment for tibkat records. In Proceedings of the 19th International Workshop on Semantic Evaluation (SemEval-2025), pages 367–376, Vienna, Austria. Association for Computational Linguistics." |
| Liang Wang, Nan Yang, Xiaolong Huang, Linjun Yang, Rangan Majumder, and Furu Wei. 2024. | "Multilingual e5 text embeddings: A technical report. arXiv preprint arXiv:2402.05672." |
| An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, et al. 2024. | "Qwen2.5 technical report. arXiv preprint arXiv:2412.15115." |
| Hsiang-Fu Yu, Kai Zhong, Jiong Zhang, Wei-Cheng Chang, and Inderjit S Dhillon. 2022. | "Pecos: Prediction for enormous and correlated output spaces. Journal of Machine Learning Research, 23(98):1–32." |
| Puxuan Yu, Luke Merrick, Gaurav Nuti, and Daniel Campos. 2024. | "Arctic-embed 2.0: Multilingual retrieval without compromise. arXiv arXiv:2412.04506." |
| Dun Zhang, Jiacheng Li, Ziyang Zeng, and Fulong Wang. 2024. | "Jasper and stella: distillation of sota embedding models. arXiv preprint arXiv:2412.19048." |

## Appendix A — TIBKAT media types
**Covers:** Appendix A definitions

| Media type | Verbatim definition in chunk |
| --- | --- |
| Book | "A comprehensive written work published as a volume or a series of volumes." |
| Thesis | "A document submitted in support of candidature for an academic degree or professional qualification, presenting the author's research and findings." |
| Conference | "Proceedings or collections of papers presented at academic conferences or symposiums." |
| Report | "Detailed and systematic accounts of research findings, often prepared for a specific audience or purpose." |
| Article | "A written composition on a specific topic, usually intended for publication in a journal or magazine." |
| Collection | "A curated assembly of documents or works, typically related by theme, subject, or author." |
| AudioVisualDocument | "Media content that combines both sound and visual components, such as videos or films." |

Additional verbatim definitions in chunk:
- "Periodical: Publications issued at regular intervals, such as journals, magazines, or newspapers."
- "Chapter: A specific section or segment of a book, usually focusing on a particular topic within the larger work."

## Appendix B — TIBKAT language distribution
**Covers:** Appendix B, 48 languages with abstracts

> "There are 48 different languages in the TIBKAT with abstracts. Their distributions are listed below."

| Language code | Count |
| --- | --- |
| de (German) | 108637 |
| en (English) | 76735 |
| fr (French) | 1741 |
| id (Indonesian) | 945 |
| es (Spanish) | 311 |
| it (Italian) | 294 |
| nl (Dutch) | 167 |
| da (Danish) | 129 |
| sq (Albanian) | 100 |
| ro (Romanian) | 93 |
| ca (Catalan) | 86 |
| fi (Finnish) | 80 |
| so (Somali) | 67 |
| sv (Swedish) | 65 |
| no (Norwegian) | 50 |
| unknown (Unknown) | 41 |
| tl (Tagalog) | 31 |
| et (Estonian) | 24 |
| pt (Portuguese) | 16 |
| sw (Swahili (macrolanguage)) | 15 |
| pl (Polish) | 15 |
| hr (Croatian) | 12 |
| lt (Lithuanian) | 10 |
| hu (Hungarian) | 10 |
| af (Afrikaans) | 10 |
| tr (Turkish) | 8 |
| sk (Slovak) | 7 |
| sl (Slovenian) | 4 |
| cy (Welsh) | 4 |
| cs (Czech) | 3 |
| lv (Latvian) | 3 |
| vi (Vietnamese) | 2 |
| he (Hebrew) | 2 |
| ko (Korean) | 1 |
| ru (Russian) | 1 |

Note: only 35 rows are enumerated with counts in the visible chunk text; the chunk header states 48 languages total.

## Appendix C — Additional details about the GND
**Covers:** Appendix C

Verbatim claims:
- "The subject specialists are usually using online services like GND-Explorer (https://explore.gnd.network/) or OGND (https://swb.bsz-bw.de/) for searching the GND."
- "There you can also restrict to Sachbegriff/Topical term (saz), which is the term class we are using for subject indexing (there are some additional term classes used, like geographical terms (swg), but to start topical terms (saz) should be sufficient)."
- "New terms are added in a cooperative process and are searchable as soon as they passed a review process."
- "A centralized resource pool and a guide for accessing the GND are provided in the LLMs4Subjects GitHub repository https://github.com/jd-coderepos/llms4subjects/tree/main/gnd-how-to."
- "Note, all terms in GND usually are in German and every TIB record regardless of its language is described by it."
- "But there are some cases, where a term is e.g. English, if the preferred naming is English. In this case a German naming can be listed under synonyms."
- "The synonyms are also important for the subject classification, as many relevant terms are listed under synonyms."
- "These are not always synonyms in a strong sense, as the GND is a growing database and meanings of terms once created do change or shift and larger corrections are rarely realized, if terms are not wrong in sense of content."
- "The GND's purpose extends to enhancing the discoverability of literature in bibliographic systems, where synonyms are also utilized, emphasizing their importance in indexing."

## Appendix D — Pilot Task (ANNIF)
**Covers:** Appendix D, TIB production use since start of 2024

Verbatim claims:
- "At TIB, ANNIF has been used in production code since the start of 2024 for the use case of assigning items from the TIB portal discovery system to one or several subject facets."
- "The TIB portal employs a multi-stage algorithm to attribute a record to one of the 28 TIB's different subjects, viz. Architecture, Civil Engineering, Biochemistry, Biology, Chemistry, Chemical Engineering, Electrical Engineering, Energy Technology, Educational Science, Earth Sciences, History, Information Technology, Literary Studies and Linguistics, Mechanical Engineering, Mathematics, Medical Technology, Plant Sciences, Philosophy, Physics, Law, Study of Religions, Social Sciences, Sports Sciences, Theology, Environmental Engineering, Traffic Engineering, Materials Science, and Economics, the last of which is the so-called automatic stage."
- "If no more salient information is available, machine learning methods are used to assign the subject(s)."
- "Previously utilizing a commercial algorithm, TIB switched to ANNIF for its customization potential and community-driven improvements."
- "The training data of ANNIF algorithms consists of document metadata from the TIB catalog, partially overlapping with the training dataset for LLMs4Subjects."
- "Since the documents to be indexed by ANNIF include many cases where abstracts or fulltexts cannot be accessed programmatically, we only consider the the titles and publishers."
- "ANNIF has shown good overall results in assigning the 14 subjects is has so far been incrementally trained on, with an overall F1 score of ≈ 0.65 for several algorithms."
- "Both English and German-language documents were considered, with little difference in performance when training both languages combined or separately."
- "Leveraging the capabilities of LLMs as a complementary approach to ANNIF marks a logical next step in the automation of subject indexing."
