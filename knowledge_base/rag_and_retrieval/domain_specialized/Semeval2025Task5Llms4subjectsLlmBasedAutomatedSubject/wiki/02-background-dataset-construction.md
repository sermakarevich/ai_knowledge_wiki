> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Background and Dataset Construction
**In one sentence:** The task builds a German/English GND subject-tagging benchmark from TIB's large collections to improve accessibility and discoverability, using 123,589 TIBKAT records filtered from 189,665 and framed by four research questions on multilinguality, data size, RAG vs finetuning, and model efficiency.
## Key points
- Task motivation is stated as "large collections, enhancing the accessibility and discoverability of information," with solutions serving "as a benchmark for applying LLMs in digital library systems."
- TIB (Leibniz Information Centre for Science and Technology and University Library) is Germany's national library for science and technology, covering Architecture, Chemistry, Computer Science, Mathematics, and Physics, plus audiovisual media and research data.
- TIBKAT open-access subset combines library-catalog bibliographic data in science and technology, metadata from freely available electronic collections, and AV-Portal thumbnail metadata, released under CC0 1.0 Universal Public Domain Dedication.
- GND (Gemeinsame Normdatei, "integrated authority file") is an international authority file used primarily by German-speaking libraries for persons, corporate bodies, conferences, geographic locations, subject headings, and works; only subject-heading (Sachbegriff) records are used, available under CC0.
- Source query to TIBKAT for records with abstracts and GND subject indexing returned 189,665 records spanning nine media types, with Book (136,434) and Thesis (31,859) dominant, and 48 detected languages led by German (108,637) and English (76,735).
- Official corpus retains only German and English records and excludes the four least-represented media types, yielding 123,589 records; excluded data is kept as supplementary data at https://github.com/jd-coderepos/llms4subjects/tree/main/shared-task-datasets.
- Key observation framing the work is that "the advantages of LLMs over traditional machine learning algorithms for subject indexing remain debatable (Kluge and Kähler, 2024)," with a planned second iteration themed on "energy- and compute-efficient LLMs."
---
## Task motivation and research framing
**Covers:** Sections 1 (accessibility/benchmark framing, RQ1–RQ4, LLM advantage observation, efficient-LLM rerun plan)

Solutions developed "serve as a benchmark for applying LLMs in digital library systems, fostering innovation and setting new standards in the field."

"The task aligns with the goals of the SemEval series by evaluating a novel application of computational semantics essential for effective information organization and retrieval."

Four driving research questions as stated in chunk:

- "RQ1 Multilingual vs. Monolingual Models in Subject Tagging: How do multilingual pre-trained models compare to monolingual models in bilingual subject tagging tasks?"
- "RQ2 Effect of Training Data Size and Diversity: How does the size and diversity of training data affect LLM performance in subject tagging?"
- "RQ3 Role of Augmented Generation: How impactful are RAG approaches versus finetuning?"
- "RQ4 Efficiency of Language Models: How effective are small versus large LMs in performing the task?"

Verbatim outlook:

- "A key observation from the systems submitted to this shared task is that the advantages of LLMs over traditional machine learning algorithms for subject indexing remain debatable (Kluge and Kähler, 2024)."
- "we will reorganize the LLMs4Subjects shared task a second time and this time with a theme to build solutions based on energy- and compute-efficient LLMs."

## About TIB and TIBKAT open-access subset
**Covers:** Section 2 Background — About TIB; About the TIBKAT Open-access Subset

- "TIB – the Leibniz Information Centre for Science and Technology and University Library – promotes free access to knowledge, information sharing, and open scientific publications and data."
- "As Germany's national library for science and technology, including Architecture, Chemistry, Computer Science, Mathematics, and Physics, it maintains a globally unique collection, including audiovisual media and research data."
- TIBKAT subset includes "bibliographic data in science and technology from its library catalog (TIBKAT Data), metadata from freely available electronic collections, and metadata with thumbnails from the TIB AV-Portal."
- Released "under the CC0 1.0 Universal Public Domain Dedication, allowing unrestricted use."

## The GND taxonomy
**Covers:** Section 2 — The GND Taxonomy

- "The Gemeinsame Normdatei (GND, German for 'integrated authority file') is an international authority file used primarily by German-speaking library systems to catalog and link information on topics, organizations, people, and works."
- "It is publicly available for download in various formats under a CC0 license."
- "The GND's records specifically cover entities such as persons, corporate bodies, conferences, geographic locations, subject headings, and works, relevant to cultural and scientific collections."
- "For the LLMs4Subjects shared task, only the GND subject heading (Sachbegriff) records are of interest."
- Chunk notes a "how-to guide to download the latest GND file" was created because "accessing the GND for the first time for new users can be overwhelming."

## Source dataset construction
**Covers:** Section 3 Source Dataset (query, media types, languages, 123,589-record filter)

- "We queried the TIBKAT service to restrict its metadata to records containing abstracts and GND subject indexing. The query is fully reproducible via this persistent search link. It returned 189,665 records at the time of dataset creation."
- Nine media types at creation: "Book (136,434), Thesis (31,859), Conference (12,212), Report (6,711), Article (2,080), Collection (188), AudioVisualDocument (167), Periodical (57), and Chapter (11), detailed in Appendix A."
- Language detection via "langdetect Python library" identified "48 languages. The top five were German (108,637), English (76,735), French (1,741), Indonesian (945), and Spanish (311)."
- Chunk footnote caveat: "Reflecting the real-world nature of the corpus, many records contain mixed-language content and are not reliably classifiable under a single language."
- Filtering: "For the official shared task corpus, we retained only records in German and English and excluded the four least represented media types, resulting in a dataset of 123,589 records."
- "The excluded data is available as supplementary data. The final shared task dataset is available at: https://github.com/jd-coderepos/llms4subjects/tree/main/shared-task-datasets."

## Train dataset statistics (Table 1)
**Covers:** Table 1: Train dataset statistics (all-subjects/tib-core collections)

Table as given in chunk (format `all-subjects/tib-core`; subjects row as `(avg, max)`):

| statistics | lang | Article | Book | Conference | Report | Thesis |
| --- | --- | --- | --- | --- | --- | --- |
| num. records | en | 1,042/253 | 26,966/17,669 | 3,619/2,840 | 1,275/896 | 3,452/2,506 |
| num. records | de | 6/5 | 33,401/12,528 | 2,210/717 | 1,507/761 | 8,459/3,727 |
| num. subjects (avg, max) | en | (3/4, 7/6) | (3/3, 39/26) | (3/3, 14/16) | (3/3, 12/13) | (4/4, 20/19) |
| num. subjects (avg, max) | de | (3/3, 8/7) | (3/3, 27/25) | (3/4, 17/16) | (3/3, 15/15) | (4/4, 20/19) |

Caption verbatim: "Table 1: Train dataset statistics (all-subjects/tib-core collections) for the LLMs4Subjects shared task."

**Covers:** Sections 1–3 and Table 1 as present in chunk 02-1-large-collections-enhancing-the-accessibility
