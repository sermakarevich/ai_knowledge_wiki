[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Annotation workflow, dataset collections, and task setup
**In one sentence:** TIB's expert GND subject cataloging motivates the LLMs4Subjects task, which asks systems to rank top-k GND subjects from title and abstract over bilingual all-subjects (81,937 train / 13,666 dev, 204,739 subjects) and tib-core (41,902 train / 6,980 dev, 79,427 subjects) collections with setup support from October 2024 to January 2025.
## Key points
- 17 expert subject specialists covering 28 disciplines — including Architecture, Chemistry, Electrical Engineering, Mathematics, and Traffic Engineering — perform the GND subject cataloging described in the chunk.
- Subject librarians assign GND keywords from title, abstract, and full text under descriptive plus subject cataloging, working collaboratively across libraries and national library networks; Germany uses GND for cataloging literature.
- TIB adds around 15,000 new titles each month, making subject cataloging labor-intensive and motivating LLM integration to boost efficiency, partially automate workflows, and improve usability while maintaining quality.
- The task input is a record's title and abstract, the output a customizable top-k ranked list of GND subjects, with bilingual (English and German) semantic processing required.
- The all-subjects collection comprises the full TIBKAT open-source collection with 81,937 training and 13,666 development records, paired with a GND taxonomy of 204,739 subjects.
- The tib-core subset contains only records with at least one GND subject from TIB core domains: 41,902 training and 6,980 development records across 14 domains, paired with a refined taxonomy of 79,427 subjects.
- Task setup included a website, Google Group, direct email support, an organizing team of two Computer Scientists and three TIB subject specialists, a four-month timeline (October 2024–January 2025), 33 DIP teams, 14 teams submitting outputs, and 12 contributing system description papers.
---
## Expert subject cataloging
Subject cataloging is performed by subject librarians who, based on title, abstract, and full text, assign appropriate GND keywords to describe content as precisely as possible; this collaborative work runs across libraries and national library networks, with GND used in Germany for cataloging literature alongside descriptive cataloging (e.g., author, title, year, publisher).

> "17 expert subject specialists covering 28 disciplines — including Architecture, Chemistry, Electrical Engineering, Mathematics, Traffic Engineering, and others — ensuring broad and expert-driven subject classification."

TIB scale and motivation, verbatim:

> "With TIB adding around 15,000 new titles each month, subject cataloging is a labor-intensive task. Integrating AI-driven solutions — especially LLMs — can significantly boost efficiency, partially automate workflows, and improve usability, all while maintaining cataloging quality."

## Shared task definition
The LLMs4Subjects shared task challenged participants to develop LLM-based systems for recommending relevant subjects from the GND taxonomy to annotate TIB technical records: given title and abstract, generate a customizable top-k ranked list of relevant GND subjects, supporting bilingual (English and German) records.

The task was defined over two dataset collections, with participants free to choose all-subjects for comprehensive indexing, tib-core for focused classification, or both.

## Dataset collections
| Collection | Records (train / dev) | GND taxonomy size | Scope |
| --- | --- | --- | --- |
| all-subjects (full TIBKAT open-source collection) | 81,937 / 13,666 | 204,739 subjects | Full collection; coverage and distribution frequencies published online |
| tib-core (records with ≥1 GND subject from TIB core domains) | 41,902 / 6,980 | 79,427 subjects (refined taxonomy) | 14 domains only |

The 14 tib-core domains listed in the chunk:

| Code | Domain |
| --- | --- |
| arc | Architecture |
| bau | Civil Engineering |
| ber | Mining |
| che | Chemistry |
| cet | Chemical Engineering |
| elt | Electrical Engineering |
| fer | Materials Science |
| inf | Information Technology |
| mat | Mathematics |
| mas | Mechanical Engineering |
| med | Medical Technology |
| phy | Physics |
| tec | Engineering |
| ver | Traffic Engineering |

> "Due to the large dataset size (>100,000 records), participants could opt for a smaller subset focused on TIB's core subject classification."

## Dataset format and statistics
Both datasets were released in JSON-LD format with metadata such as title, type, abstract, and authors; the key task attribute is `dcterms:subject`, holding the GND subject headings assigned to each record.

Books were the most common record type in both language collections, with each record annotated with an average of 3 to 7 subjects.

## Task setup and participation
- Communication channels: dedicated website, Google Group for FAQs, direct email support (llms4subjects@gmail.com).
- Organizing team: two Computer Scientists and three TIB subject specialists supporting participants throughout.
- Timeline: four months, October 2024 to January 2025.
- Participation funnel: 33 teams recorded by the Declaration of Interest for Participation (DIP) survey; of these, 14 teams submitted system outputs and 12 also contributed system description papers.

## Participant systems noted in this chunk (partial)
The chunk's tail opens Section 6 (participant systems in alphabetical order, overview in Table 2) with the first entries: Annif (XMTC in Annif toolkit — Omikuji Bonsai, MLLM lexical matching, XTransformer; averaging/neural ensembles; Llama-3.1-8B-Instruct translation, synthetic data, multilingual merging), DNB-AI-Project (LLM ensemble with 8–12 few-shot examples, BGE-M3 map, summarize/rank/combine steps with Llama-3.1-8B-Instruct 0–10 relevance scoring), DUTIR831 (Qwen2.5-72B-Instruct synthesis/filtering, GND distillation, LoRA + DPO fine-tuning, BGE-M3 retrieval to 50 labels, LLM re-ranking), and Homa (RAG with OntoAligner, three-level representation, Nomic-AI embeddings, Qwen2.5-0.5B-Instruct selection) — full system details belong to chunk 04.

**Covers:** Section 4 (Shared Task Description and Dataset: §4.1 Dataset Collections, §4.2 Dataset Format and Statistics), Section 5 Task Setup, and opening of Section 6 participant systems as present in chunk 03-17-expert-subject-specialists-covering-28.
