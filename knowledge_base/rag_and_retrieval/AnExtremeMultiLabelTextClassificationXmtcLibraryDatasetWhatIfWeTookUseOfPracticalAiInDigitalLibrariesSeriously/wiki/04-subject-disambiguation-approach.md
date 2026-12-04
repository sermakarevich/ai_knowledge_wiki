[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Subject Disambiguation Approach and Library Records Dataset
**In one sentence:** Structured GND term records with preferred terms, variants, related subjects, sources, and definitions improve subject disambiguation and downstream indexing, and the authors build a 136,569-record bilingual TIB library-record XMTC dataset in JSON-LD with expert GND annotations to support that task.
## Key points
- The chunk claims structured term records capturing preferred terms, variants, related subjects, sources, and definitions "improves subject disambiguation, and thus enhances downstream subject indexing performance."
- The source corpus is the TIB open-data collection (∼5.7M records at construction time), from which a ∼200,000-record open dump (TIBKAT data plus AV-Portal metadata, CC0 1.0) was cleaned to 136,569 German/English records.
- Cleaning applied four steps: langdetect over 48 detected languages retaining only German and English, removal of records without abstracts, pruning of infrequent/unsuitable types (e.g., periodicals, chapters), and removal of records missing the `dcterms:subject` tag.
- The released splits are 90,452 train / 19,949 dev / 26,168 test, balanced by record type and language, with Books dominant (100,581; 73.65%) and Articles smallest (1,748; 1.28%).
- Records are JSON-LD linked-data triples with title plus abstract (abstracts average 100–150 tokens, English generally longer; theses longest at often >140 tokens, reports shortest at ∼90–110) and creator/publisher/place/date as persistent URIs.
- Cataloging is expert-curated by 17 TIB subject specialists over 28 domains (mean 1.5 domains/record, range 1–7), top-heavy toward Social Sciences (∼24k), Economics (∼24k), and Educational Science (∼18k), with records averaging three GND subjects (range 1–39).
---
## GND term records and SKOS export
**Covers:** Section 3.2 lead-in — Figure 1 term examples and taxonomy export

Figure 1 illustrates four example subject terms from the JSON file: TOC (total organic carbon) in hydrology, Naturheilverfahren (naturopathy) in medicine, Brom-75 (bromine isotope) in physics, and Copley-Medaille (Copley Medal) in the natural sciences.

Each record captures both the preferred term and its variants — e.g., TOC lists "Total organic carbon," and Naturheilverfahren lists "Biologische Heilweise" [biological healing method] and "Naturheilweise" [natural healing method] — along with related subjects such as Summenparameter [aggregate parameter] or Naturheilkunde [natural medicine].

The Source field cites the reference from which the term originates (e.g., B 1986, Reallex. Med., or Wikipedia), while some records also include a short explanatory Definition, such as the description of the Copley Medal as an annual scientific award by the Royal Society of London.

> "Thus the structured schema preserves both lexical and contextual information."

A script to export the GND taxonomy to SKOS (Simple Knowledge Organization System) format, a W3C standard for representing controlled vocabularies in RDF, is provided at `tib-sid/GND/scripts/convert_to_skos.py`.

While the records appear in German or English, the GND subject terms themselves are predominantly in German, with English alternate names occasionally listed.

## Dataset source and preprocessing
**Covers:** Section 3.2 — Our Library Records Dataset, source and cleaning

The library-record corpus is derived from the open-data collection of the TIB – Leibniz Information Centre for Science and Technology. At the time of dataset construction, the TIB catalog comprised ∼5.7M bibliographic records and continued to grow, of which an open dump of ∼200,000 records from the TIB bibliographic holdings (TIBKAT data) was periodically released via the TIB open-data portal (listed under "The metadata as a dump" as TIBKAT data and metadata of freely available electronic collections).

The dump includes metadata from freely available electronic collections and the TIB AV-Portal (including thumbnails), and is released under CC0 1.0, allowing unrestricted reuse.

Four preprocessing steps were applied:

| Step | Detail from chunk |
|---|---|
| (i) Language identification | `langdetect` detected 48 languages in the raw dump (top five: German 108,637; English 76,735; French 1,741; Indonesian 945; Spanish 311), followed by retaining only German and English |
| (ii) Abstract filter | Removal of records without abstracts |
| (iii) Type pruning | Pruning of infrequent and/or unsuitable record types (e.g., periodicals, chapters) |
| (iv) Subject filter | Removal of records without GND subject annotations, operationalized as missing the `dcterms:subject` tag |

Language note from chunk: "Language tags in the raw dump are frequently missing or noisy; we therefore used automatic language detection. Some records remain mixed-language, but this limited noise reflects real-world metadata and does not hinder system development."

Result: the cleaned collection contains 136,569 records, described as placing it "among the largest bilingual, multi-domain XMTC corpora of cataloged library records."

Binned by decade, the corpus is overwhelmingly modern: ∼0.8k (1970s) → 3.2k (1980s) → 8.6k (1990s) → 33.2k (2000s), peaking at 65.8k (2010s) with ∼24.6k so far in the 2020s (2024 partial).

## Splits by type and language (Table 1)
**Covers:** Section 3.2 — Table 1

> "To support ML research on subject indexing, we release the dataset with predefined train/dev/test splits balanced by record type and language (90,452 / 19,949 / 26,168 records)."

Table 1 as given in the chunk (counts and relative shares (%) by split, type, and language):

| Type/Split | en | de | Total |
|---|---|---|---|
| Article | 1,738 (1.27) | 10 (0.01) | 1,748 (1.28) |
| train | 1,103 (0.81) | 7 (0.01) | 1,110 (0.81) |
| dev | 212 (0.16) | 2 (0.00) | 214 (0.16) |
| test | 423 (0.31) | 1 (0.00) | 424 (0.31) |
| Book | 44,877 (32.86) | 55,704 (40.79) | 100,581 (73.65) |
| train | 30,545 (22.37) | 35,899 (26.29) | 66,444 (48.65) |
| dev | 7,143 (5.23) | 7,466 (5.47) | 14,609 (10.70) |
| test | 7,189 (5.26) | 12,339 (9.03) | 19,528 (14.30) |
| Conference | 6,032 (4.42) | 3,693 (2.70) | 9,725 (7.12) |
| train | 4,237 (3.10) | 2,339 (1.71) | 6,576 (4.82) |
| dev | 1,015 (0.74) | 484 (0.35) | 1,499 (1.10) |
| test | 780 (0.57) | 870 (0.64) | 1,650 (1.21) |
| Report | 2,131 (1.56) | 2,509 (1.84) | 4,640 (3.40) |
| train | 1,463 (1.07) | 1,653 (1.21) | 3,116 (2.28) |
| dev | 348 (0.25) | 372 (0.27) | 720 (0.53) |
| test | 320 (0.23) | 484 (0.35) | 804 (0.59) |
| Thesis | 5,764 (4.22) | 14,111 (10.33) | 19,875 (14.55) |
| train | 3,985 (2.92) | 9,221 (6.75) | 13,206 (9.67) |
| dev | 954 (0.70) | 1,953 (1.43) | 2,907 (2.13) |
| test | 825 (0.60) | 2,937 (2.15) | 3,762 (2.75) |
| Total | 60,542 (44.34) | 76,027 (55.66) | 136,569 (100.00) |

Five main record types: Article (1,748), Book (100,581), Conference (9,725), Report (4,640), and Thesis (19,875); languages: English 60,542 and German 76,027.

## Record representation and linked-data examples
**Covers:** Section 3.2 — JSON-LD representation and annotation fields

Each library record is represented in json-ld, the JSON serialization of Linked Data, which encodes bibliographic metadata as machine-readable triples. Most records include both a title and abstract, providing input for machine-learning systems for subject indexing.

Other core bibliographic properties such as creator (`dcterms:creator`), contributor (`dcterms:contributor`), publisher (`dc:publisher`), issuing institution and place of publication (`rda:P60163`), and date of issue (`dcterms:issued`) are expressed as persistent URIs using standard vocabularies including Dublin Core, BIBO, and RDA.

Annotated GND subject tags are recorded under `dcterms:subject`, linking to controlled concept identifiers in the GND authority file. Examples given:

- Record `dev/Conference/en/3A019447183.jsonld` describes a conference paper authored by Tim Bedford (`dcterms:creator` → `gnd:171970268`), published by Oxford University Press (`dc:publisher`), and linked to subjects such as Ergodentheorie (`dcterms:subject` → `gnd:4015246-7`) and Hyperbolische Geometrie (`gnd:4161041-6`).
- Record `dev/Thesis/de/3A011101717.jsonld` represents a doctoral dissertation by Reinhard O. Greiling (`dcterms:creator` → `gnd:1090799454`), published by Lang Verlag (`dc:publisher`) in Frankfurt am Main (`rda:P60163`), with subject links to Schwarzschiefer (`dcterms:subject` → `gnd:4126782-5`) and Silur (`gnd:4181434-4`).

> "This representation supports interoperable bibliographic and semantic processing across linked-data resources."

## Cataloging workflow and domain distribution
**Covers:** Section 3.2 — cataloging practice; Section 3.3 lead-in — statistical analysis of subject annotations

A team of 17 subject specialists at the TIB covers a predefined set of 28 domains and assigns subject annotations to records in the TIB national library catalog. Domain assignment is usually semi-automatic: new records often arrive with domain metadata through the national library network; otherwise, an in-house ANNIF instance is used.

Records may carry multiple domains (range 1–7; mean 1.5, with 7 as an outlier). Distribution is top-heavy: Social Sciences (∼24k), Economics (∼24k), and Educational Science (∼18k) dominate, alongside Computer Science ∼13k and Mathematics ∼12k and a notable "Other" bucket (∼5k); specialized areas form a long tail (e.g., Mining 166; Medical Technology 589; Sports Science ∼1.3k; Materials Science ∼1.7k).

In Germany, the GND is used for subject cataloging; subject librarians assign GND terms from titles, abstracts, and — where available — full text, in a cooperative workflow across institutions and national library networks. Given sustained growth (≈15k newly indexed titles/month), the chunk notes NLP/AI offers clear potential to support this work.

In the dataset, records have on average three GND subjects; the range is 1–39 (the upper extreme is rare). The chunk introduces Table 2 as illustrating five example records with their domain and subject annotations, but the full Table 2 body falls outside this chunk.

**Covers:** Sections 3.2–3.3 opening in chunk 04-improves-subject-disambiguation-and-thus-en (GND schema/SKOS, TIB source, four preprocessing steps, 136,569-record splits, JSON-LD representation, expert cataloging and domain/subject statistics)
