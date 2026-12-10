> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Task Overview and Research Framing
**In one sentence:** SemEval-2025 Task 5 (LLMs4Subjects) is a shared task on LLM-based automated top-k subject tagging of English and German scientific/technical records from the TIBKAT open-access catalog using the GND taxonomy, evaluated by quantitative metrics and specialist qualitative assessment.
## Key points
- The task requires LLM-based systems to recommend top-k GND subjects for scientific and technical records in English and German.
- Evaluation combines quantitative metrics (precision, recall, F1-score) with qualitative assessments by subject specialists.
- Reported results highlight the effectiveness of LLM ensembles, synthetic data generation, and multilingual processing for digital-library classification.
- The task is defined on the TIB (Leibniz Information Centre for Science and Technology) catalog TIBKAT, which holds 5.7 million records as of March 2025, with the task focusing on the ~100,000-record open-access subset of technical reports, publications, and books.
- Records are consistently annotated with subject terms from the Gemeinsame Normdatei (GND), the integrated authority file and subject taxonomy used in the German library system.
- Prior automated approaches cited include Springer's CSO classifier using syntactic and semantic analysis of abstracts, titles, and keywords against the Computer Science Ontology, plus citation metadata, topic modeling, embeddings, deep learning, and citation analysis — while LLM use for subject classification remains largely unexplored.
- The ANNIF toolkit (https://annif.org/), developed by the National Library of Finland, supports training multiple traditional ML algorithms on a chosen taxonomy and metadata with command-line, web, and REST API interfaces, performs well on scientific papers and books but struggles with older or diverse materials such as Q&A pairs or Finnish Wikipedia, and has been adopted by Sweden's National Library, the Leibniz Information Centre for Economics, and the German National Library.
---
## Abstract — task definition
**Covers:** Abstract (SemEval-2025 Task 5: LLMs4Subjects)

> "We present SemEval-2025 Task 5: LLMs4Subjects, a shared task on automated subject tagging for scientific and technical records in English and German using the GND taxonomy."

- Participants developed LLM-based systems to recommend top-k subjects.
- Evaluation used quantitative metrics (precision, recall, F1-score) and qualitative assessments by subject specialists.
- Verbatim finding: "Results highlight the effectiveness of LLM ensembles, synthetic data generation, and multilingual processing, offering insights into applying LLMs for digital library classification."

## 1 Introduction — prior automated classification
**Covers:** Section 1 Introduction, prior-work span

- Subject classification organizes books and resources by content and subject matter to facilitate retrieval and access.
- Springer Nature's CSO classifier (Salatino et al., 2019) uses syntactic and semantic analysis to categorize papers based on the Computer Science Ontology (CSO) using abstracts, titles, and keywords.
- Other cited lines: citation metadata for classification (Mahdi and Joorabchi, 2011); New Mexico State University application of topic modeling on digital news releases (Glowacka-Musial, 2022); methods ranging from embeddings (Buscaldi et al., 2017; Růžička and Sojka, 2021) and deep learning (Ahanger and Wani, 2022) to citation analysis (Small et al., 2014) and topic modeling (Bolelli et al., 2009; Griffiths and Steyvers, 2004).
- Verbatim status claim: "while the use of NLP in digital library subject classification is well-established (Gooding et al., 2019), the potential for leveraging Large Language Models (LLMs) for their extensive knowledge representation remains largely unexplored."

## 1 Introduction — ANNIF and toolkit context
**Covers:** Section 1 Introduction, ANNIF/toolkit span

| Item | Detail from chunk |
| --- | --- |
| Tool | ANNIF (https://annif.org/), developed by the National Library of Finland, as a DIY automated subject indexing tool |
| Function | Supports training multiple traditional machine learning algorithms (Suominen, 2019); users train models on a chosen subject taxonomy and metadata to generate subject headings for new documents |
| Strengths | Performed well on scientific papers and books |
| Limitations | Struggles with older or diverse materials like Q&A pairs or Finnish Wikipedia |
| Adopters | Sweden's National Library, the Leibniz Information Centre for Economics, and the German National Library |
| Interfaces | Command-line, web, and REST API; supports multiple languages and vocabularies |

## 1 Introduction — LLMs4Subjects on TIBKAT and GND
**Covers:** Section 1 Introduction, task/catalog span

| Item | Detail from chunk |
| --- | --- |
| Task | Task 5 — LLMs4Subjects — organized as a SemEval 2025 shared task to explore untapped potential of LLMs for subject classification and tagging |
| Library | Catalog of the TIB – Leibniz Information Centre for Science and Technology, Germany's national library for science and technology |
| Catalog size | TIBKAT holds 5.7 million records (as of March 2025), including bibliographic data and metadata from freely available electronic collections |
| Task subset | Around 100,000 records available as open access; the task focused on this subset |
| Record types | Various types such as technical reports, publications, and books, primarily in English and German |
| Taxonomy | Regardless of full-text language, records are consistently annotated using subject terms from the Gemeinsame Normdatei (GND), the integrated authority file and subject taxonomy used in the German library system |
| LLM rationale | LLMs offer opportunities through ability to process natural language at scale and capture nuances of complex, interdisciplinary topics; this can significantly improve accuracy and efficiency of organizing |
